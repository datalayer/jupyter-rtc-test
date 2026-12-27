/**
 * Compare results. A difference is called one only when it is larger than
 * the threshold and the two spreads do not overlap; everything else is within
 * noise. The same rule as `jupyter_rtc_test/bench/compare.py`.
 */

import { METRICS, Metric } from './metrics';
import { groupKey, ResultRecord, Summary } from './results';

export const DEFAULT_THRESHOLD = 0.1;

export type Verdict = 'better' | 'worse' | 'noise' | 'same' | 'fact' | 'missing';

/** The ratio other/base of two summarized metrics, and what it means. */
export function judge(
  base: Summary,
  other: Summary,
  better: Metric['better'],
  threshold = DEFAULT_THRESHOLD,
): { ratio: number | null; verdict: Verdict } {
  const a = base.median;
  const b = other.median;
  if (a === b) {
    return { ratio: a ? 1 : null, verdict: 'same' };
  }
  const ratio = a ? b / a : null;
  if (better === null) {
    return { ratio, verdict: 'fact' };
  }
  const separated = other.min > base.max || other.max < base.min;
  const change = Math.abs(b - a) / Math.max(Math.abs(a), Math.abs(b));
  if (!separated || change <= threshold) {
    return { ratio, verdict: 'noise' };
  }
  return { ratio, verdict: b < a === (better === 'lower') ? 'better' : 'worse' };
}

export type Pair = { base: ResultRecord; other: ResultRecord };

/** The records of two backends that ran the same thing. */
export function pairBackends(records: ResultRecord[], base: string, other: string): Pair[] {
  const groups = new Map<string, Record<string, ResultRecord>>();
  for (const record of records) {
    const key = groupKey(record, ['backend']);
    groups.set(key, { ...groups.get(key), [record.backend]: record });
  }
  const pairs: Pair[] = [];
  for (const group of groups.values()) {
    if (group[base] && group[other]) {
      pairs.push({ base: group[base], other: group[other] });
    }
  }
  return pairs;
}

export type Row = {
  metric: string;
  label: string;
  unit: Metric['unit'];
  better: Metric['better'];
  base?: Summary;
  other?: Summary;
  ratio: number | null;
  verdict: Verdict;
};

/** One row per metric at least one of the two records has. */
export function rows(pair: Pair, metrics: string[], threshold = DEFAULT_THRESHOLD): Row[] {
  const out: Row[] = [];
  for (const name of metrics) {
    const base = pair.base.metrics[name];
    const other = pair.other.metrics[name];
    if (!base && !other) {
      continue;
    }
    const metric = METRICS[name];
    const judged =
      base && other ? judge(base, other, metric.better, threshold) : { ratio: null, verdict: 'missing' as const };
    out.push({ metric: name, label: metric.label, unit: metric.unit, better: metric.better, base, other, ...judged });
  }
  return out;
}

/** Words for a verdict: which side is lower or higher, never which one won. */
export function direction(row: Row, otherName: string): string {
  if (row.verdict === 'same') {
    return 'same';
  }
  if (row.verdict === 'noise') {
    return 'within noise';
  }
  if (row.verdict === 'better' || row.verdict === 'worse') {
    return `${otherName} ${row.other!.median < row.base!.median ? 'lower' : 'higher'}`;
  }
  return '';
}
