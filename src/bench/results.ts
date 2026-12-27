/**
 * Result sets: JSON lines, one line per cell of a matrix. The schema is the
 * one `jupyter_rtc_test/bench/results.py` writes.
 */

export const SCHEMA = 2;

export type Summary = { median: number; min: number; max: number; values: number[] };

/**
 * `diverged`: the replicas did not end equal. `wrong-value`: they ended
 * equal, on another value than expected; `difference` says how.
 */
export type Status = 'ok' | 'diverged' | 'wrong-value' | 'timeout' | 'error' | 'unsupported' | 'unavailable';

export type ResultRecord = {
  schema: number;
  run?: string;
  runtime: string;
  scenario: string;
  title: string;
  trouble: string | null;
  level: string;
  backend: string;
  size: string;
  params: Record<string, number | string>;
  seed: number;
  repetitions: number;
  warmups: number;
  started_at: string;
  status: Status;
  converged: boolean | null;
  expected: Record<string, boolean>;
  anomalies: string[];
  difference: string | null;
  error: string | null;
  cells?: number;
  metrics: Record<string, Summary>;
  environment?: Record<string, any>;
};

/** The median and spread of a metric over the repetitions. */
export function summarize(values: number[]): Summary {
  const sorted = [...values].sort((a, b) => a - b);
  const middle = sorted.length >> 1;
  const median = sorted.length % 2 ? sorted[middle] : (sorted[middle - 1] + sorted[middle]) / 2;
  return { median, min: sorted[0], max: sorted[sorted.length - 1], values };
}

export function paramsLabel(params: Record<string, number | string>): string {
  return Object.keys(params)
    .sort()
    .map(key => `${key}=${params[key]}`)
    .join(' ');
}

/** What two records must share to be compared, apart from the fields in `without`. */
export function groupKey(record: ResultRecord, without: string[] = []): string {
  const fields: Record<string, unknown> = {
    runtime: record.runtime,
    scenario: record.scenario,
    level: record.level,
    backend: record.backend,
    params: paramsLabel(record.params),
    seed: record.seed,
  };
  for (const name of without) {
    delete fields[name];
  }
  return JSON.stringify(fields);
}

/** The records of a JSON-lines result set. */
export function parseRecords(text: string): ResultRecord[] {
  const records: ResultRecord[] = [];
  text.split('\n').forEach((line, index) => {
    if (!line.trim()) {
      return;
    }
    const record = JSON.parse(line) as ResultRecord;
    if (record.schema !== SCHEMA) {
      throw new Error(`Line ${index + 1}: schema ${record.schema}, expected ${SCHEMA}`);
    }
    records.push(record);
  });
  return records;
}
