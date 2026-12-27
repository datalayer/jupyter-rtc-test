/**
 * Scenarios: declarative, seeded, the same for every backend and runtime.
 * The files are in `jupyter_rtc_test/scenarios`; the format is described in
 * `jupyter_rtc_test/bench/scenarios.py`.
 */

export const STEPS = [
  'type',
  'cells',
  'stream',
  'load',
  'offline',
  'online',
  'join',
  'leave',
  'churn',
  'set-source',
  'move-same',
  'reseed',
  // Played by the Python harness only: the scenarios that use them are not
  // defined at the crdt level, the one this runtime plays.
  'conflict',
  'slow',
] as const;

export const EXPECTATIONS = ['exact', 'text-length', 'unique-cell-ids', 'cell-count'] as const;
export type Expectation = (typeof EXPECTATIONS)[number];

export type Params = Record<string, number | string>;
export type Phase = { do: (typeof STEPS)[number]; [key: string]: any };

export type Scenario = {
  name: string;
  title: string;
  description: string;
  trouble?: string | null;
  levels: string[];
  params: Params;
  sizes: Record<string, Params>;
  setup: Record<string, any>;
  phases: Phase[];
  expect: Expectation[];
};

export class ScenarioError extends Error {}

function substitute(value: any, params: Params, name: string): any {
  if (typeof value === 'string' && value.startsWith('$')) {
    const key = value.slice(1);
    if (!(key in params)) {
      throw new ScenarioError(`Scenario '${name}' refers to unknown parameter '${value}'`);
    }
    return params[key];
  }
  if (Array.isArray(value)) {
    return value.map(item => substitute(item, params, name));
  }
  if (value && typeof value === 'object') {
    return Object.fromEntries(
      Object.entries(value).map(([key, item]) => [key, substitute(item, params, name)]),
    );
  }
  return value;
}

export function parseScenario(data: any): Scenario {
  for (const field of ['name', 'title', 'description', 'levels', 'params', 'setup', 'phases', 'expect']) {
    if (data[field] === undefined) {
      throw new ScenarioError(`Scenario without '${field}'`);
    }
  }
  for (const phase of data.phases) {
    if (!STEPS.includes(phase.do)) {
      throw new ScenarioError(`Scenario '${data.name}': unknown step '${phase.do}'`);
    }
  }
  for (const expectation of data.expect) {
    if (!EXPECTATIONS.includes(expectation)) {
      throw new ScenarioError(`Scenario '${data.name}': unknown expectation '${expectation}'`);
    }
  }
  return { ...data, sizes: data.sizes ?? {} } as Scenario;
}

/** The scenario with its parameters fixed and substituted. */
export function resolveScenario(scenario: Scenario, size = 'small', overrides: Params = {}): Scenario {
  const params: Params = { ...scenario.params };
  if (size !== 'small') {
    if (!scenario.sizes[size]) {
      throw new ScenarioError(`Scenario '${scenario.name}' has no size '${size}'`);
    }
    Object.assign(params, scenario.sizes[size]);
  }
  for (const [key, value] of Object.entries(overrides)) {
    if (!(key in params)) {
      throw new ScenarioError(`Scenario '${scenario.name}' has no parameter '${key}'`);
    }
    params[key] = value;
  }
  if (Number(params.clients ?? 1) < 1) {
    throw new ScenarioError('A scenario needs at least one client');
  }
  return {
    ...scenario,
    params,
    sizes: {},
    setup: substitute(scenario.setup, params, scenario.name),
    phases: substitute(scenario.phases, params, scenario.name),
  };
}
