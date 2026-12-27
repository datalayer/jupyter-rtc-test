/**
 * The metrics of a run: what each one is, its unit, and which way is better.
 * The same table as `jupyter_rtc_test/bench/metrics.py`.
 */

export type Unit = 'ns' | 'bytes' | 'ops/s' | 'count';
export type Metric = { label: string; unit: Unit; better: 'lower' | 'higher' | null; help: string };

export const METRICS: Record<string, Metric> = {
  op_p50_ns: { label: 'Operation p50', unit: 'ns', better: 'lower', help: 'Median time of one local edit (the call into the library or model).' },
  op_p95_ns: { label: 'Operation p95', unit: 'ns', better: 'lower', help: '95th percentile of the time of one local edit.' },
  op_p99_ns: { label: 'Operation p99', unit: 'ns', better: 'lower', help: '99th percentile of the time of one local edit.' },
  op_max_ns: { label: 'Operation max', unit: 'ns', better: 'lower', help: 'Slowest local edit.' },
  round_p50_ns: { label: 'Delivery p50', unit: 'ns', better: 'lower', help: 'Median time for a round of edits to reach every replica.' },
  round_p95_ns: { label: 'Delivery p95', unit: 'ns', better: 'lower', help: '95th percentile of the time for a round of edits to reach every replica.' },
  round_p99_ns: { label: 'Delivery p99', unit: 'ns', better: 'lower', help: '99th percentile of the time for a round of edits to reach every replica.' },
  round_max_ns: { label: 'Delivery max', unit: 'ns', better: 'lower', help: 'Slowest round.' },
  round_first_ns: { label: 'Delivery, first tenth of the rounds', unit: 'ns', better: 'lower', help: 'Median time of a round over the first tenth of the rounds, when the history is short.' },
  round_last_ns: { label: 'Delivery, last tenth of the rounds', unit: 'ns', better: 'lower', help: 'Median time of a round over the last tenth of the rounds, when the history is long.' },
  convergence_ns: { label: 'Time to convergence', unit: 'ns', better: 'lower', help: 'Time for the last edits of the run to reach every replica.' },
  throughput_ops_s: { label: 'Throughput', unit: 'ops/s', better: 'higher', help: 'Edits per second over the measured time (edits and deliveries).' },
  measured_ns: { label: 'Measured time', unit: 'ns', better: 'lower', help: 'Edits, deliveries, joins and reconnections, without the harness.' },
  elapsed_ns: { label: 'Elapsed time', unit: 'ns', better: 'lower', help: 'Wall time of the run, harness included.' },
  cpu_ns: { label: 'CPU time', unit: 'ns', better: 'lower', help: 'User and system CPU time of the process during the run, harness included.' },
  update_bytes: { label: 'Update bytes', unit: 'bytes', better: 'lower', help: 'Bytes of the updates the clients sent.' },
  update_bytes_per_op: { label: 'Update bytes per edit', unit: 'bytes', better: 'lower', help: 'Update bytes divided by the number of edits.' },
  update_messages: { label: 'Update messages', unit: 'count', better: 'lower', help: 'Updates the clients sent.' },
  fanout_bytes: { label: 'Fan-out bytes', unit: 'bytes', better: 'lower', help: 'Bytes of the updates the server sent to the clients.' },
  sync_bytes: { label: 'Sync bytes', unit: 'bytes', better: 'lower', help: 'Bytes of initial syncs and catch-ups, both directions.' },
  wire_bytes: { label: 'Bytes on the wire', unit: 'bytes', better: 'lower', help: 'Update, fan-out and sync bytes.' },
  join_ns: { label: 'Join time', unit: 'ns', better: 'lower', help: 'Median time for a new client to connect and hold the document.' },
  join_bytes: { label: 'Join bytes', unit: 'bytes', better: 'lower', help: 'Bytes exchanged per joining client.' },
  reconnect_ns: { label: 'Catch-up time', unit: 'ns', better: 'lower', help: 'Median time for a returning client and the room to catch up.' },
  reconnect_bytes: { label: 'Catch-up bytes', unit: 'bytes', better: 'lower', help: 'Bytes exchanged per catch-up.' },
  load_ns: { label: 'Load time', unit: 'ns', better: 'lower', help: 'Time to write a whole notebook into the document.' },
  snapshot_bytes: { label: 'Document size', unit: 'bytes', better: 'lower', help: 'Size of the document as the library persists it, at the end.' },
  snapshot_growth_bytes: { label: 'Document growth', unit: 'bytes', better: 'lower', help: 'Document size at the end minus its size before the run.' },
  snapshot_encode_ns: { label: 'Encode time', unit: 'ns', better: 'lower', help: 'Time to encode the whole document, at the end.' },
  snapshot_decode_ns: { label: 'Decode time', unit: 'ns', better: 'lower', help: 'Time to read the encoded document into a new, empty document.' },
  content_bytes: { label: 'Content size', unit: 'bytes', better: null, help: 'Size of the content as compact JSON, at the end.' },
  rss_retained_bytes: { label: 'Memory retained', unit: 'bytes', better: 'lower', help: 'Resident memory at the end of the run minus before the session opened.' },
  rss_peak_bytes: { label: 'Peak memory', unit: 'bytes', better: 'lower', help: 'Peak resident memory of the worker process, interpreter and libraries included.' },
  gc_collections: { label: 'GC collections', unit: 'count', better: null, help: 'Garbage collector runs during the run.' },
  ops: { label: 'Edits', unit: 'count', better: null, help: 'Edits issued.' },
  rounds: { label: 'Rounds', unit: 'count', better: null, help: 'Deliveries waited for.' },
};

/** What a report shows when no metric is asked for. */
export const HEADLINE = [
  'op_p50_ns',
  'op_p95_ns',
  'op_p99_ns',
  'round_p50_ns',
  'round_p95_ns',
  'convergence_ns',
  'throughput_ops_s',
  'update_bytes_per_op',
  'wire_bytes',
  'join_ns',
  'join_bytes',
  'reconnect_ns',
  'reconnect_bytes',
  'load_ns',
  'snapshot_bytes',
  'snapshot_growth_bytes',
  'snapshot_encode_ns',
  'snapshot_decode_ns',
  'cpu_ns',
  'rss_retained_bytes',
  'rss_peak_bytes',
];

function significant(value: number): string {
  return Number(value.toPrecision(3)).toString();
}

export function formatValue(value: number, unit: Unit): string {
  if (unit === 'ns') {
    for (const [scale, name] of [[1e9, 's'], [1e6, 'ms'], [1e3, 'µs']] as const) {
      if (value >= scale) {
        return `${significant(value / scale)} ${name}`;
      }
    }
    return `${Math.round(value)} ns`;
  }
  if (unit === 'bytes') {
    for (const [scale, name] of [[2 ** 30, 'GiB'], [2 ** 20, 'MiB'], [2 ** 10, 'KiB']] as const) {
      if (value >= scale) {
        return `${significant(value / scale)} ${name}`;
      }
    }
    return `${significant(value)} B`;
  }
  const rounded = Math.round(value).toLocaleString('en-US');
  return unit === 'ops/s' ? `${rounded} ops/s` : rounded;
}
