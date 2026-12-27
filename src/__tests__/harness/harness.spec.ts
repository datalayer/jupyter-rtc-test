/** The harness itself: the seeded generator, scenarios, verdicts, comparisons. */

import { createSession } from '../../bench/backends';
import { loadScenarios } from '../../bench/cli';
import { judge, pairBackends, rows } from '../../bench/compare';
import { formatValue, HEADLINE, METRICS } from '../../bench/metrics';
import { generateCells, makeCell, Oracle } from '../../bench/model';
import { parseRecords, ResultRecord, summarize } from '../../bench/results';
import { Rng, streamSeed } from '../../bench/rng';
import { percentile, runOnce } from '../../bench/runner';
import { parseScenario, resolveScenario, ScenarioError } from '../../bench/scenarios';

const SCENARIOS = loadScenarios();

describe('rng', () => {
  it('is mulberry32, as in jupyter_rtc_test/bench/rng.py', () => {
    const rng = new Rng(1);
    expect([rng.u32(), rng.u32(), rng.u32(), rng.u32()]).toEqual([
      2693262067, 11749833, 2265367787, 4213581821,
    ]);
    expect(streamSeed(1, 0)).toBe(2654435762);
    expect(new Rng(7).text(12)).toBe(new Rng(7).text(12));
  });

  it('generates seeded cells', () => {
    expect(generateCells(new Rng(3), 4, 10, 1, 5)).toEqual(generateCells(new Rng(3), 4, 10, 1, 5));
    expect(generateCells(new Rng(3), 4, 10)).not.toEqual(generateCells(new Rng(4), 4, 10));
  });
});

describe('measurements', () => {
  it('takes nearest-rank percentiles', () => {
    const values = Array.from({ length: 100 }, (_, index) => index + 1);
    expect(percentile(values, 0.5)).toBe(50);
    expect(percentile(values, 0.95)).toBe(95);
    expect(percentile(values, 0.99)).toBe(99);
    expect(percentile([7], 0.99)).toBe(7);
    expect(percentile([], 0.5)).toBe(0);
  });

  it('summarizes repetitions as median and spread', () => {
    expect(summarize([3, 1, 2])).toEqual({ median: 2, min: 1, max: 3, values: [3, 1, 2] });
    expect(summarize([4, 2]).median).toBe(3);
  });

  it('formats values', () => {
    expect(formatValue(1500, 'ns')).toBe('1.5 µs');
    expect(formatValue(2048, 'bytes')).toBe('2 KiB');
    expect(HEADLINE.every(name => name in METRICS)).toBe(true);
  });
});

describe('oracle', () => {
  it('applies edits', () => {
    const oracle = new Oracle();
    oracle.load([makeCell('a', 'abc'), makeCell('b', '')]);
    oracle.insertText(0, 1, 'X');
    oracle.deleteText(0, 0, 1);
    oracle.moveCell(0, 1);
    oracle.appendOutput(0, 'o1');
    oracle.appendOutput(0, 'o2');
    expect(oracle.toJSON()).toEqual({ cells: [makeCell('b', '', ['o1o2']), makeCell('a', 'Xbc')] });
  });
});

describe('scenarios', () => {
  it('load and resolve', () => {
    expect(Object.keys(SCENARIOS)).toEqual(
      expect.arrayContaining(['sequential-typing', 'concurrent-typing', 'late-joiner', 'real-session']),
    );
    for (const scenario of Object.values(SCENARIOS)) {
      for (const size of ['small', ...Object.keys(scenario.sizes)]) {
        const resolved = resolveScenario(scenario, size);
        expect(JSON.stringify([resolved.setup, resolved.phases])).not.toContain('$');
      }
    }
    const resolved = resolveScenario(SCENARIOS['concurrent-typing'], 'small', { clients: 7 });
    expect(resolved.params.clients).toBe(7);
    expect(resolved.phases[0].ops).toBe(resolved.params.ops);
  });

  it('fail fast on a bad format', () => {
    const base = {
      name: 'x', title: 'X', description: '', levels: ['crdt'],
      params: { clients: 1 }, setup: { cells: 1 }, phases: [], expect: [],
    };
    expect(() => parseScenario({ ...base, phases: [{ do: 'dance' }] })).toThrow(ScenarioError);
    expect(() => parseScenario({ ...base, expect: ['magic'] })).toThrow(ScenarioError);
    expect(() => resolveScenario(parseScenario({ ...base, phases: [{ do: 'type', ops: '$nope' }] }))).toThrow(
      ScenarioError,
    );
    expect(() => resolveScenario(parseScenario(base), 'small', { unknown: 1 })).toThrow(ScenarioError);
    expect(() => resolveScenario(parseScenario(base), 'huge')).toThrow(ScenarioError);
  });
});

describe.each(['yjs', 'loro'] as const)('a run on %s', backend => {
  it('is reproducible', async () => {
    const scenario = resolveScenario(SCENARIOS['concurrent-typing'], 'small', { ops: 20 });
    const first = await runOnce(scenario, await createSession('crdt', backend), 5);
    const second = await runOnce(scenario, await createSession('crdt', backend), 5);
    expect(first.ok && second.ok).toBe(true);
    expect(first.metrics.ops).toBe(80);
    for (const name of ['update_bytes', 'fanout_bytes', 'snapshot_bytes', 'content_bytes']) {
      expect(first.metrics[name]).toBe(second.metrics[name]);
    }
  });
});

// (scenario, backend) -> the expectations that do not hold at the crdt level:
// the same facts as in jupyter_rtc_test/tests/harness/test_scenarios.py.
const KNOWN: Record<string, string[]> = {
  'trouble-concurrent-move/yjs': ['exact', 'unique-cell-ids', 'cell-count'],
  'trouble-offline-move/yjs': ['text-length'],
  'trouble-reseed/yjs': ['exact', 'unique-cell-ids', 'cell-count'],
  'trouble-reseed/loro': ['exact', 'unique-cell-ids', 'cell-count'],
  'trouble-set-source/yjs': ['exact'],
  'trouble-set-source/loro': ['exact'],
};

describe.each(['yjs', 'loro'] as const)('every scenario at the crdt level on %s', backend => {
  it.each(Object.keys(SCENARIOS).filter(name => SCENARIOS[name].levels.includes('crdt')))('%s', async name => {
    const verdict = await runOnce(resolveScenario(SCENARIOS[name]), await createSession('crdt', backend), 1);
    expect(verdict.converged).toBe(true);
    const failed = Object.keys(verdict.expected).filter(expectation => !verdict.expected[expectation]);
    if (name === 'concurrent-cells' && backend === 'yjs') {
      // Random concurrent moves may or may not hit the same cell twice.
      expect(failed.filter(expectation => expectation !== 'unique-cell-ids')).toEqual([]);
    } else {
      expect(failed.sort()).toEqual((KNOWN[`${name}/${backend}`] ?? []).sort());
    }
  });
});

describe('comparison', () => {
  it('needs a gap and a threshold to call a difference', () => {
    expect(judge(summarize([10, 11, 12]), summarize([20, 21, 22]), 'lower').verdict).toBe('worse');
    expect(judge(summarize([20, 21, 22]), summarize([10, 11, 12]), 'lower').verdict).toBe('better');
    expect(judge(summarize([10, 11, 12]), summarize([20, 21, 22]), 'higher').verdict).toBe('better');
    expect(judge(summarize([10, 11, 30]), summarize([20, 21, 22]), 'lower').verdict).toBe('noise');
    expect(judge(summarize([100]), summarize([105]), 'lower').verdict).toBe('noise');
    expect(judge(summarize([5]), summarize([5]), 'lower').verdict).toBe('same');
    expect(judge(summarize([1]), summarize([2]), null).verdict).toBe('fact');
  });

  it('pairs the two backends of a result set', () => {
    const record = (backend: string, median: number): ResultRecord =>
      parseRecords(
        JSON.stringify({
          schema: 2, runtime: 'python', scenario: 's', title: 'S', trouble: null, level: 'crdt', backend,
          size: 'small', params: { clients: 2 }, seed: 1, repetitions: 3, warmups: 1, started_at: '',
          status: 'ok', converged: true, expected: {}, anomalies: [], difference: null, error: null,
          metrics: { op_p50_ns: summarize([median, median + 1, median + 2]) },
        }),
      )[0];
    const pairs = pairBackends([record('yjs', 100), record('loro', 50)], 'yjs', 'loro');
    expect(pairs).toHaveLength(1);
    const [row] = rows(pairs[0], ['op_p50_ns', 'join_ns']);
    expect(row.verdict).toBe('better');
    expect(row.ratio).toBeCloseTo(0.5, 1);
    expect(() => parseRecords('{"schema":1}')).toThrow();
  });
});
