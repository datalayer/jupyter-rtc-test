/**
 * The Node runtime of the harness: run a matrix of scenarios on the
 * TypeScript backends and write the same JSON lines as `jupyter rtc-test run`.
 *
 *   npm run bench:node -- --scenario all --level crdt --backend yjs,loro
 *
 * Reports and comparisons are made by `jupyter rtc-test report|compare`,
 * which read the result sets of both runtimes.
 */

import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';
import { BACKENDS, Backend, BackendUnavailable, createSession, Level, LEVELS, Unsupported } from './backends';
import { ResultRecord, SCHEMA, summarize } from './results';
import { NO_PROBES, Probes, runOnce, Verdict } from './runner';
import { muteYjsPrematureAccess } from './quiet';
import { parseScenario, Params, resolveScenario, Scenario } from './scenarios';

const ROOT = path.resolve(__dirname, '..', '..');
const SCENARIOS_DIR = path.join(ROOT, 'jupyter_rtc_test', 'scenarios');

const PACKAGES = ['yjs', 'y-protocols', '@jupyter/ydoc', 'loro-crdt', '@datalayer/loro-sync', '@datalayer/nbmodel'];

export function loadScenarios(directory = SCENARIOS_DIR): Record<string, Scenario> {
  const scenarios: Record<string, Scenario> = {};
  for (const file of fs.readdirSync(directory).sort()) {
    if (file.endsWith('.json')) {
      const scenario = parseScenario(JSON.parse(fs.readFileSync(path.join(directory, file), 'utf8')));
      scenarios[scenario.name] = scenario;
    }
  }
  return scenarios;
}

const collect: (() => void) | undefined = (globalThis as any).gc;

export const NODE_PROBES: Probes = {
  rssBytes: () => process.memoryUsage.rss(),
  cpuNs: () => {
    const usage = process.cpuUsage();
    return (usage.user + usage.system) * 1000;
  },
  collect: () => collect?.(),
};

function packageVersion(name: string): string | null {
  try {
    let directory = path.dirname(require.resolve(name));
    while (!fs.existsSync(path.join(directory, 'package.json'))) {
      directory = path.dirname(directory);
    }
    return JSON.parse(fs.readFileSync(path.join(directory, 'package.json'), 'utf8')).version;
  } catch {
    return null;
  }
}

export function environment(): Record<string, unknown> {
  return {
    runtime: 'node',
    node: process.version,
    v8: process.versions.v8,
    platform: `${os.type()} ${os.release()}`,
    machine: os.arch(),
    cpu: os.cpus()[0]?.model ?? null,
    cpu_count: os.cpus().length,
    memory_bytes: os.totalmem(),
    gc: { exposed: Boolean(collect) },
    versions: Object.fromEntries(PACKAGES.map(name => [name, packageVersion(name)])),
  };
}

export type CellSpec = {
  scenario: Scenario;
  size: string;
  overrides: Params;
  level: Level;
  backend: Backend;
  seed: number;
  repetitions: number;
  warmups: number;
};

/** One cell of a matrix: a scenario at a level on a backend, warmed up and repeated. */
export async function runCell(spec: CellSpec, probes: Probes = NO_PROBES): Promise<ResultRecord> {
  const scenario = resolveScenario(spec.scenario, spec.size, spec.overrides);
  const record: ResultRecord = {
    schema: SCHEMA,
    runtime: 'node',
    scenario: scenario.name,
    title: scenario.title,
    trouble: scenario.trouble ?? null,
    level: spec.level,
    backend: spec.backend,
    size: spec.size,
    params: scenario.params,
    seed: spec.seed,
    repetitions: spec.repetitions,
    warmups: spec.warmups,
    started_at: new Date().toISOString().replace(/\.\d+Z$/, 'Z'),
    status: 'ok',
    converged: null,
    expected: {},
    anomalies: [],
    difference: null,
    error: null,
    metrics: {},
  };
  if (!scenario.levels.includes(spec.level)) {
    record.status = 'unsupported';
    record.error = `Scenario ${scenario.name} is not defined at the ${spec.level} level`;
    return record;
  }
  const runs: Verdict[] = [];
  try {
    for (let i = 0; i < spec.warmups; i++) {
      await runOnce(scenario, await createSession(spec.level, spec.backend), spec.seed, probes);
    }
    for (let i = 0; i < spec.repetitions; i++) {
      runs.push(await runOnce(scenario, await createSession(spec.level, spec.backend), spec.seed, probes));
    }
  } catch (error) {
    record.status =
      error instanceof BackendUnavailable ? 'unavailable' : error instanceof Unsupported ? 'unsupported' : 'error';
    record.error = record.status === 'error' ? `${(error as Error).name}: ${(error as Error).message}` : (error as Error).message;
    return record;
  }
  record.converged = runs.every(run => run.converged);
  for (const name of Object.keys(runs[0].expected)) {
    record.expected[name] = runs.every(run => run.expected[name]);
  }
  for (const run of runs) {
    for (const anomaly of run.anomalies) {
      if (!record.anomalies.includes(anomaly)) {
        record.anomalies.push(anomaly);
      }
    }
  }
  record.cells = runs[0].cells;
  if (!record.converged) {
    record.status = 'diverged';
  } else if (!runs.every(run => run.ok)) {
    record.status = 'wrong-value';
    record.difference = record.anomalies.join('; ');
  }
  for (const name of Object.keys(runs[0].metrics)) {
    record.metrics[name] = summarize(runs.map(run => run.metrics[name]));
  }
  return record;
}

function option(args: string[], name: string, fallback: string): string {
  const index = args.indexOf(`--${name}`);
  return index >= 0 && args[index + 1] !== undefined ? args[index + 1] : fallback;
}

function list(value: string): string[] {
  return value.split(',').filter(Boolean);
}

async function main(args: string[]): Promise<number> {
  muteYjsPrematureAccess();
  const scenarios = loadScenarios();
  const wanted = list(option(args, 'scenario', 'all'));
  const names =
    wanted[0] === 'all'
      ? Object.keys(scenarios)
      : wanted[0] === 'trouble'
        ? Object.keys(scenarios).filter(name => scenarios[name].trouble)
        : wanted;
  for (const name of names) {
    if (!scenarios[name]) {
      throw new Error(`No scenario '${name}'; there are: ${Object.keys(scenarios).join(', ')}`);
    }
  }
  const levels = list(option(args, 'level', 'crdt')) as Level[];
  const backends = list(option(args, 'backend', BACKENDS.join(','))) as Backend[];
  for (const level of levels) {
    if (!LEVELS.includes(level)) {
      throw new Error(`Unknown level '${level}'; there are: ${LEVELS.join(', ')}`);
    }
  }
  for (const backend of backends) {
    if (!BACKENDS.includes(backend)) {
      throw new Error(`Unknown backend '${backend}'; there are: ${BACKENDS.join(', ')}`);
    }
  }
  const clients = list(option(args, 'clients', '')).map(Number);
  const overrides: Params = {};
  args.forEach((arg, index) => {
    if (arg === '--param') {
      const [key, value] = (args[index + 1] ?? '').split('=');
      if (!key || value === undefined) {
        throw new Error(`--param takes NAME=VALUE, not '${args[index + 1]}'`);
      }
      overrides[key] = Number.isNaN(Number(value)) ? value : Number(value);
    }
  });
  const resultsDir = option(args, 'results-dir', 'results');
  const name = option(args, 'name', new Date().toISOString().replace(/[-:]|\.\d+/g, '') + '-node');
  const file = path.join(resultsDir, `${name}.jsonl`);
  if (fs.existsSync(file)) {
    throw new Error(`${file} exists: pick another --name`);
  }
  fs.mkdirSync(resultsDir, { recursive: true });
  const env = environment();
  let notOk = 0;
  for (const scenario of names) {
    for (const level of levels) {
      for (const count of clients.length ? clients : [undefined]) {
        for (const backend of backends) {
          const record = await runCell(
            {
              scenario: scenarios[scenario],
              size: option(args, 'size', 'small'),
              overrides: count === undefined ? overrides : { ...overrides, clients: count },
              level,
              backend,
              seed: Number(option(args, 'seed', '1')),
              repetitions: Number(option(args, 'repetitions', '5')),
              warmups: Number(option(args, 'warmups', '1')),
            },
            NODE_PROBES,
          );
          record.run = name;
          record.environment = env;
          record.metrics.rss_peak_bytes = summarize([process.resourceUsage().maxRSS * 1024]);
          fs.appendFileSync(file, JSON.stringify(record) + '\n');
          if (record.status !== 'ok' && record.status !== 'unsupported') {
            notOk += 1;
          }
          const detail = record.error ?? record.anomalies.join('; ');
          process.stderr.write(
            `${scenario} · ${level} · ${backend}${count === undefined ? '' : ` · clients=${count}`}: ` +
              `${record.status}${detail ? ` (${detail})` : ''}\n`,
          );
        }
      }
    }
  }
  process.stderr.write(`Results: ${file}\n`);
  process.stdout.write(`${file}\n`);
  return notOk ? 1 : 0;
}

if (require.main === module) {
  main(process.argv.slice(2)).then(
    code => process.exit(code),
    error => {
      process.stderr.write(`${(error as Error).message}\n`);
      process.exit(2);
    },
  );
}
