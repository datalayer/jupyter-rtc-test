/**
 * Plays one scenario against one session and measures it: the TypeScript
 * twin of `jupyter_rtc_test/bench/runner.py`, step for step.
 *
 * The harness stays out of what it measures: an operation is timed with two
 * `performance.now()` calls around the one call into the backend, its
 * arguments are drawn before the timer starts, and nothing is logged while a
 * run is on.
 */

import { Session, Unsupported } from './backends/base';
import { Content, generateCells, Oracle } from './model';
import { Rng, streamSeed } from './rng';
import { Phase, Scenario } from './scenarios';

// Streams of the seeded generator that are not a client's.
const SETUP_STREAM = 1_000_001;
const SHARED_STREAM = 1_000_002;

const now = (): number => performance.now();
const ns = (milliseconds: number): number => Math.round(milliseconds * 1e6);

export type Verdict = {
  converged: boolean;
  expected: Record<string, boolean>;
  anomalies: string[];
  ok: boolean;
  cells: number;
  metrics: Record<string, number>;
};

/** Nearest-rank percentile of a sorted array. */
export function percentile(sorted: number[], fraction: number): number {
  if (!sorted.length) {
    return 0;
  }
  const rank = Math.max(1, Math.ceil(fraction * sorted.length - 1e-9));
  return sorted[Math.min(rank, sorted.length) - 1];
}

function sum(values: number[]): number {
  let total = 0;
  for (const value of values) {
    total += value;
  }
  return total;
}

function describeDifference(content: Content, expected: Content): string {
  const cells = content.cells;
  const wanted = expected.cells;
  if (cells.length !== wanted.length) {
    return `content differs from the expected one: ${cells.length} cells, expected ${wanted.length}`;
  }
  if (cells.some((cell, index) => cell.id !== wanted[index].id)) {
    return 'content differs from the expected one: cells in another order';
  }
  const wrong = cells.filter((cell, index) => cell.source !== wanted[index].source).length;
  if (wrong) {
    return `content differs from the expected one: ${wrong} cell sources`;
  }
  return 'content differs from the expected one: outputs';
}

export class Run {
  readonly oracle = new Oracle();
  readonly clients: number;
  readonly left = new Set<number>();
  readonly offline = new Set<number>();
  private readonly rngs = new Map<number, Rng>();
  readonly shared: Rng;
  ops = 0;
  opNs: number[] = [];
  roundNs: number[] = [];
  joinNs: number[] = [];
  reconnectNs: number[] = [];
  joinBytes = 0;
  reconnectBytes = 0;
  loadNs = 0;
  private sequence = 0;

  constructor(
    readonly scenario: Scenario,
    readonly session: Session,
    readonly seed: number,
  ) {
    this.clients = Number(scenario.params.clients);
    this.shared = new Rng(streamSeed(seed, SHARED_STREAM));
  }

  rng(client: number): Rng {
    let rng = this.rngs.get(client);
    if (!rng) {
      rng = new Rng(streamSeed(this.seed, client));
      this.rngs.set(client, rng);
    }
    return rng;
  }

  who(selector: unknown): number[] {
    const present: number[] = [];
    for (let index = 0; index < this.session.replicas.length; index++) {
      if (!this.left.has(index)) {
        present.push(index);
      }
    }
    switch (selector) {
      case 'all':
        return present;
      case 'online':
        return present.filter(index => !this.offline.has(index));
      case 'offline':
        return present.filter(index => this.offline.has(index));
      case 'writer':
        return [present[0]];
      case 'last':
        return [present[present.length - 1]];
      case 'others':
        return present.slice(0, -1);
    }
    if (Array.isArray(selector)) {
      return selector.map(Number);
    }
    throw new Error(`Unknown client selector ${JSON.stringify(selector)}`);
  }

  async settle(): Promise<void> {
    const start = now();
    await this.session.settle();
    this.roundNs.push(ns(now() - start));
  }

  // -- steps

  async stepType(phase: Phase): Promise<void> {
    const who = this.who(phase.who ?? 'all');
    const total = Number(phase.ops);
    const perRound = Number(phase.round ?? 1);
    const chunk = Number(phase.chunk ?? 1);
    const deletion = Number(phase.delete ?? 0);
    const at = phase.at ?? 'random';
    const where = phase.cell ?? 0;
    if (Number(phase.batch ?? 1) !== 1) {
      throw new Unsupported('Batched typing runs in the Python harness');
    }
    const replicas = this.session.replicas;
    const oracle = this.oracle;
    const opNs = this.opNs;
    let done = 0;
    while (done < total) {
      const batch = Math.min(perRound, total - done);
      for (const client of who) {
        const replica = replicas[client];
        const rng = this.rng(client);
        for (let i = 0; i < batch; i++) {
          const count = replica.cellCount();
          const cell =
            where === 'own'
              ? client % count
              : where === 'random'
                ? rng.below(count)
                : Math.min(Number(where), count - 1);
          const length = replica.textLength(cell);
          if (deletion && length > 0 && rng.chance(deletion)) {
            const position = rng.below(length);
            const start = now();
            replica.deleteText(cell, position, 1);
            opNs.push(ns(now() - start));
            oracle.deleteText(cell, position, 1);
          } else {
            const position = at === 'end' ? length : at === 'start' ? 0 : rng.below(length + 1);
            const text = rng.text(chunk);
            const start = now();
            replica.insertText(cell, position, text);
            opNs.push(ns(now() - start));
            oracle.insertText(cell, position, text);
          }
        }
      }
      done += batch;
      this.ops += batch * who.length;
      await this.settle();
    }
  }

  async stepCells(phase: Phase): Promise<void> {
    const who = this.who(phase.who ?? 'all');
    const total = Number(phase.ops);
    const perRound = Number(phase.round ?? 1);
    const cellSize = Number(phase.cell_size ?? 20);
    const mix: Record<string, number> = phase.mix ?? { insert: 1, delete: 1, move: 1 };
    const kinds = ['insert', 'delete', 'move'].filter(kind => mix[kind]);
    const weights = kinds.map(kind => Number(mix[kind]));
    const weightSum = sum(weights);
    const replicas = this.session.replicas;
    const oracle = this.oracle;
    const opNs = this.opNs;
    let done = 0;
    while (done < total) {
      const batch = Math.min(perRound, total - done);
      for (const client of who) {
        const replica = replicas[client];
        const rng = this.rng(client);
        for (let i = 0; i < batch; i++) {
          const count = replica.cellCount();
          let pick = rng.below(weightSum);
          let kind = kinds[kinds.length - 1];
          for (let k = 0; k < kinds.length; k++) {
            if (pick < weights[k]) {
              kind = kinds[k];
              break;
            }
            pick -= weights[k];
          }
          if (count <= 1 && kind !== 'insert' && kinds.includes('insert')) {
            kind = 'insert';
          }
          if (kind === 'insert') {
            const index = rng.below(count + 1);
            this.sequence += 1;
            const id = `new-${client}-${this.sequence}`;
            const source = rng.text(cellSize);
            const start = now();
            replica.insertCell(index, id, source);
            opNs.push(ns(now() - start));
            oracle.insertCell(index, id, source);
          } else if (kind === 'delete') {
            const index = rng.below(count);
            const start = now();
            replica.deleteCell(index);
            opNs.push(ns(now() - start));
            oracle.deleteCell(index);
          } else {
            const from = rng.below(count);
            const to = rng.below(count);
            const start = now();
            replica.moveCell(from, to);
            opNs.push(ns(now() - start));
            oracle.moveCell(from, to);
          }
        }
      }
      done += batch;
      this.ops += batch * who.length;
      await this.settle();
    }
  }

  async stepStream(phase: Phase): Promise<void> {
    const client = this.who(phase.who ?? 'writer')[0];
    const total = Number(phase.ops);
    const perRound = Number(phase.round ?? 1);
    const chunk = Number(phase.chunk ?? 40);
    const replica = this.session.replicas[client];
    const cell = Math.min(Number(phase.cell ?? 0), replica.cellCount() - 1);
    const rng = this.rng(client);
    if (Number(phase.batch ?? 1) !== 1) {
      throw new Unsupported('Batched streaming runs in the Python harness');
    }
    for (let index = 0; index < total; index++) {
      const text = rng.text(chunk);
      const start = now();
      replica.appendOutput(cell, text);
      this.opNs.push(ns(now() - start));
      this.oracle.appendOutput(cell, text);
      if ((index + 1) % perRound === 0) {
        await this.settle();
      }
    }
    this.ops += total;
    if (total % perRound) {
      await this.settle();
    }
  }

  async stepLoad(phase: Phase): Promise<void> {
    const client = this.who(phase.who ?? 'writer')[0];
    const cells = generateCells(
      this.shared,
      Number(phase.cells),
      Number(phase.cell_size ?? 0),
      Number(phase.outputs ?? 0),
      Number(phase.output_size ?? 0),
    );
    const replica = this.session.replicas[client];
    const start = now();
    replica.load(cells);
    const elapsed = ns(now() - start);
    this.opNs.push(elapsed);
    this.loadNs += elapsed;
    this.oracle.load(cells);
    this.ops += 1;
    await this.settle();
  }

  async stepOffline(phase: Phase): Promise<void> {
    for (const client of this.who(phase.who ?? 'last')) {
      await this.session.disconnect(client);
      this.offline.add(client);
    }
  }

  async stepOnline(phase: Phase): Promise<void> {
    const wire = this.session.wire;
    for (const client of this.who(phase.who ?? 'offline')) {
      const before = wire.totalBytes;
      const start = now();
      await this.session.reconnect(client);
      await this.session.settle();
      this.reconnectNs.push(ns(now() - start));
      this.reconnectBytes += wire.totalBytes - before;
      this.offline.delete(client);
    }
  }

  private async join(): Promise<void> {
    const wire = this.session.wire;
    const before = wire.totalBytes;
    const start = now();
    await this.session.join();
    await this.session.settle();
    this.joinNs.push(ns(now() - start));
    this.joinBytes += wire.totalBytes - before;
  }

  async stepJoin(phase: Phase): Promise<void> {
    for (let i = 0; i < Number(phase.count ?? 1); i++) {
      await this.join();
    }
  }

  async stepLeave(phase: Phase): Promise<void> {
    for (const client of this.who(phase.who ?? 'last')) {
      await this.session.leave(client);
      this.left.add(client);
    }
  }

  async stepChurn(phase: Phase): Promise<void> {
    const ops = Number(phase.ops ?? 20);
    for (let cycle = 0; cycle < Number(phase.cycles); cycle++) {
      const online = this.who('online');
      if (online.length > 1) {
        const last = online[online.length - 1];
        await this.session.leave(last);
        this.left.add(last);
      }
      await this.stepType({ do: 'type', who: 'writer', ops, cell: 'random', at: 'random', round: ops });
      await this.join();
    }
  }

  async stepSetSource(phase: Phase): Promise<void> {
    const who = this.who(phase.who ?? 'all');
    const cell = Number(phase.cell ?? 0);
    const text = this.shared.text(Number(phase.length ?? 80));
    for (const client of who) {
      const replica = this.session.replicas[client];
      const start = now();
      replica.setSource(cell, text);
      this.opNs.push(ns(now() - start));
    }
    this.oracle.setSource(cell, text);
    this.ops += who.length;
    await this.settle();
  }

  async stepMoveSame(phase: Phase): Promise<void> {
    const who = this.who(phase.who ?? 'all');
    const from = Number(phase.from);
    const to = Number(phase.to);
    for (const client of who) {
      const replica = this.session.replicas[client];
      const start = now();
      replica.moveCell(from, to);
      this.opNs.push(ns(now() - start));
    }
    this.oracle.moveCell(from, to);
    this.ops += who.length;
    await this.settle();
  }

  async stepReseed(_phase: Phase): Promise<void> {
    const wire = this.session.wire;
    const before = wire.totalBytes;
    const start = now();
    await this.session.reseed();
    await this.session.settle();
    this.reconnectNs.push(ns(now() - start));
    this.reconnectBytes += wire.totalBytes - before;
  }

  async play(): Promise<void> {
    const steps: Record<string, (phase: Phase) => Promise<void>> = {
      type: phase => this.stepType(phase),
      cells: phase => this.stepCells(phase),
      stream: phase => this.stepStream(phase),
      load: phase => this.stepLoad(phase),
      offline: phase => this.stepOffline(phase),
      online: phase => this.stepOnline(phase),
      join: phase => this.stepJoin(phase),
      leave: phase => this.stepLeave(phase),
      churn: phase => this.stepChurn(phase),
      'set-source': phase => this.stepSetSource(phase),
      'move-same': phase => this.stepMoveSame(phase),
      reseed: phase => this.stepReseed(phase),
    };
    for (const phase of this.scenario.phases) {
      const step = steps[phase.do];
      if (!step) {
        throw new Unsupported(`The '${phase.do}' step runs in the Python harness`);
      }
      await step(phase);
    }
  }

  /** Convergence, and the scenario's expectations against the oracle. */
  check(): Omit<Verdict, 'metrics'> & { contentBytes: number } {
    const session = this.session;
    const contents = [...session.connected]
      .sort((a, b) => a - b)
      .map(index => session.replicas[index].toJSON());
    const hub = session.hubContent();
    if (hub) {
      contents.push(hub);
    }
    const texts = contents.map(content => JSON.stringify(content));
    const reference = contents[0];
    const converged = texts.every(text => text === texts[0]);
    const anomalies: string[] = [];
    if (!converged) {
      anomalies.push('replicas differ');
    }
    const expected = this.oracle.toJSON();
    const cells = reference.cells;
    const ids = cells.map(cell => cell.id);
    const verdicts: Record<string, boolean> = {};
    for (const expectation of this.scenario.expect) {
      let ok: boolean;
      if (expectation === 'exact') {
        ok = texts[0] === JSON.stringify(expected);
        if (!ok) {
          anomalies.push(describeDifference(reference, expected));
        }
      } else if (expectation === 'unique-cell-ids') {
        const duplicates = ids.length - new Set(ids).size;
        ok = duplicates === 0;
        if (!ok) {
          anomalies.push(`${duplicates} duplicated cell ids`);
        }
      } else if (expectation === 'cell-count') {
        ok = cells.length === expected.cells.length;
        if (!ok) {
          anomalies.push(`${cells.length} cells, expected ${expected.cells.length}`);
        }
      } else {
        const lengths = new Map<string, number>();
        for (const cell of cells) {
          lengths.set(cell.id, (lengths.get(cell.id) ?? 0) + cell.source.length);
        }
        const wrong = expected.cells.filter(cell => lengths.get(cell.id) !== cell.source.length);
        ok = wrong.length === 0;
        if (!ok) {
          const got = sum(expected.cells.map(cell => lengths.get(cell.id) ?? 0));
          const wanted = sum(expected.cells.map(cell => cell.source.length));
          anomalies.push(
            `${wrong.length} cells with a source of the wrong length (${got} characters, expected ${wanted})`,
          );
        }
      }
      verdicts[expectation] = ok;
    }
    return {
      converged,
      expected: verdicts,
      anomalies,
      ok: converged && Object.values(verdicts).every(Boolean),
      cells: cells.length,
      contentBytes: new TextEncoder().encode(texts[0]).length,
    };
  }
}

function distribution(prefix: string, values: number[], metrics: Record<string, number>): void {
  const sorted = [...values].sort((a, b) => a - b);
  metrics[`${prefix}_p50_ns`] = percentile(sorted, 0.5);
  metrics[`${prefix}_p95_ns`] = percentile(sorted, 0.95);
  metrics[`${prefix}_p99_ns`] = percentile(sorted, 0.99);
  metrics[`${prefix}_max_ns`] = sorted.length ? sorted[sorted.length - 1] : 0;
}

/** What the runner needs from its host: memory and CPU readings, a collection. */
export type Probes = {
  rssBytes(): number;
  cpuNs(): number;
  collect(): void;
};

export const NO_PROBES: Probes = { rssBytes: () => 0, cpuNs: () => 0, collect: () => undefined };

/**
 * Play a resolved scenario once on a new session. Resolves with the verdicts
 * and the raw metrics of this repetition; the session is stopped.
 */
export async function runOnce(
  scenario: Scenario,
  session: Session,
  seed: number,
  probes: Probes = NO_PROBES,
): Promise<Verdict> {
  const run = new Run(scenario, session, seed);
  const setup = scenario.setup;
  const cells = generateCells(
    new Rng(streamSeed(seed, SETUP_STREAM)),
    Number(setup.cells ?? 0),
    Number(setup.cell_size ?? 0),
    Number(setup.outputs ?? 0),
    Number(setup.output_size ?? 0),
  );
  probes.collect();
  const rssStart = probes.rssBytes();
  let checked: ReturnType<Run['check']>;
  let snapshotStart: number;
  let snapshotEnd: number;
  let encodeNs: number;
  let decodeNs: number;
  let elapsed: number;
  let cpu: number;
  let rssEnd: number;
  const wire = session.wire;
  try {
    await session.start(run.clients, cells);
    run.oracle.load(cells);
    wire.reset();
    snapshotStart = session.replicas[0].snapshot().length;
    const cpuStart = probes.cpuNs();
    const wallStart = now();
    await run.play();
    elapsed = ns(now() - wallStart);
    cpu = probes.cpuNs() - cpuStart;
    rssEnd = probes.rssBytes();
    checked = run.check();
    const replica = session.replicas[0];
    const encodeStart = now();
    const snapshot = replica.snapshot();
    encodeNs = ns(now() - encodeStart);
    const decodeStart = now();
    replica.decodeSnapshot(snapshot);
    decodeNs = ns(now() - decodeStart);
    snapshotEnd = snapshot.length;
  } finally {
    await session.stop();
  }
  const measured = sum(run.opNs) + sum(run.roundNs) + sum(run.joinNs) + sum(run.reconnectNs);
  const metrics: Record<string, number> = {
    ops: run.ops,
    rounds: run.roundNs.length,
    measured_ns: measured,
    elapsed_ns: elapsed,
    cpu_ns: cpu,
    throughput_ops_s: measured ? run.ops / (measured / 1e9) : 0,
    convergence_ns: run.roundNs.length ? run.roundNs[run.roundNs.length - 1] : 0,
    update_bytes: wire.upBytes,
    update_messages: wire.upMessages,
    fanout_bytes: wire.downBytes,
    sync_bytes: wire.syncBytes,
    wire_bytes: wire.totalBytes,
    update_bytes_per_op: run.ops ? wire.upBytes / run.ops : 0,
    snapshot_bytes: snapshotEnd,
    snapshot_growth_bytes: snapshotEnd - snapshotStart,
    snapshot_encode_ns: encodeNs,
    snapshot_decode_ns: decodeNs,
    content_bytes: checked.contentBytes,
    rss_retained_bytes: Math.max(0, rssEnd - rssStart),
  };
  distribution('op', run.opNs, metrics);
  distribution('round', run.roundNs, metrics);
  const middle = (values: number[]) => [...values].sort((a, b) => a - b)[values.length >> 1];
  if (run.joinNs.length) {
    metrics.join_ns = middle(run.joinNs);
    metrics.join_bytes = run.joinBytes / run.joinNs.length;
  }
  if (run.reconnectNs.length) {
    metrics.reconnect_ns = middle(run.reconnectNs);
    metrics.reconnect_bytes = run.reconnectBytes / run.reconnectNs.length;
  }
  if (run.loadNs) {
    metrics.load_ns = run.loadNs;
  }
  const { contentBytes: _contentBytes, ...verdict } = checked;
  return { ...verdict, metrics };
}
