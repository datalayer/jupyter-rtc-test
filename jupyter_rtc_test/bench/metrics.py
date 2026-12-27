"""The metrics of a run: what each one is, its unit, and which way is better.

`src/bench/metrics.ts` holds the same table for the dashboard.
"""

from __future__ import annotations

from typing import Dict, NamedTuple, Optional


class Metric(NamedTuple):
    label: str
    unit: str  # ns, bytes, ops/s, count
    better: Optional[str]  # "lower", "higher", or None for a plain fact
    help: str


METRICS: Dict[str, Metric] = {
    "op_p50_ns": Metric("Operation p50", "ns", "lower", "Median time of one local edit (the call into the library or model)."),
    "op_p95_ns": Metric("Operation p95", "ns", "lower", "95th percentile of the time of one local edit."),
    "op_p99_ns": Metric("Operation p99", "ns", "lower", "99th percentile of the time of one local edit."),
    "op_max_ns": Metric("Operation max", "ns", "lower", "Slowest local edit."),
    "round_p50_ns": Metric("Delivery p50", "ns", "lower", "Median time for a round of edits to reach every replica."),
    "round_p95_ns": Metric("Delivery p95", "ns", "lower", "95th percentile of the time for a round of edits to reach every replica."),
    "round_p99_ns": Metric("Delivery p99", "ns", "lower", "99th percentile of the time for a round of edits to reach every replica."),
    "round_max_ns": Metric("Delivery max", "ns", "lower", "Slowest round."),
    "round_first_ns": Metric("Delivery, first tenth of the rounds", "ns", "lower", "Median time of a round over the first tenth of the rounds, when the history is short."),
    "round_last_ns": Metric("Delivery, last tenth of the rounds", "ns", "lower", "Median time of a round over the last tenth of the rounds, when the history is long."),
    "convergence_ns": Metric("Time to convergence", "ns", "lower", "Time for the last edits of the run to reach every replica."),
    "throughput_ops_s": Metric("Throughput", "ops/s", "higher", "Edits per second over the measured time (edits and deliveries)."),
    "measured_ns": Metric("Measured time", "ns", "lower", "Edits, deliveries, joins and reconnections, without the harness."),
    "elapsed_ns": Metric("Elapsed time", "ns", "lower", "Wall time of the run, harness included."),
    "cpu_ns": Metric("CPU time", "ns", "lower", "User and system CPU time of the process during the run, harness included."),
    "update_bytes": Metric("Update bytes", "bytes", "lower", "Bytes of the updates the clients sent."),
    "update_bytes_per_op": Metric("Update bytes per edit", "bytes", "lower", "Update bytes divided by the number of edits."),
    "update_messages": Metric("Update messages", "count", "lower", "Updates the clients sent."),
    "fanout_bytes": Metric("Fan-out bytes", "bytes", "lower", "Bytes of the updates the server sent to the clients."),
    "sync_bytes": Metric("Sync bytes", "bytes", "lower", "Bytes of initial syncs and catch-ups, both directions."),
    "wire_bytes": Metric("Bytes on the wire", "bytes", "lower", "Update, fan-out and sync bytes."),
    "join_ns": Metric("Join time", "ns", "lower", "Median time for a new client to connect and hold the document."),
    "join_bytes": Metric("Join bytes", "bytes", "lower", "Bytes exchanged per joining client."),
    "reconnect_ns": Metric("Catch-up time", "ns", "lower", "Median time for a returning client and the room to catch up."),
    "reconnect_bytes": Metric("Catch-up bytes", "bytes", "lower", "Bytes exchanged per catch-up."),
    "load_ns": Metric("Load time", "ns", "lower", "Time to write a whole notebook into the document."),
    "snapshot_bytes": Metric("Document size", "bytes", "lower", "Size of the document as the library persists it, at the end."),
    "snapshot_growth_bytes": Metric("Document growth", "bytes", "lower", "Document size at the end minus its size before the run."),
    "snapshot_encode_ns": Metric("Encode time", "ns", "lower", "Time to encode the whole document, at the end."),
    "snapshot_decode_ns": Metric("Decode time", "ns", "lower", "Time to read the encoded document into a new, empty document."),
    "content_bytes": Metric("Content size", "bytes", None, "Size of the content as compact JSON, at the end."),
    "rss_retained_bytes": Metric("Memory retained", "bytes", "lower", "Resident memory at the end of the run minus before the session opened."),
    "rss_peak_bytes": Metric("Peak memory", "bytes", "lower", "Peak resident memory of the worker process, interpreter and libraries included."),
    "gc_collections": Metric("GC collections", "count", None, "Garbage collector runs during the run."),
    "ops": Metric("Edits", "count", None, "Edits issued."),
    "rounds": Metric("Rounds", "count", None, "Deliveries waited for."),
}

# What a report shows when no metric is asked for.
HEADLINE = (
    "op_p50_ns",
    "op_p95_ns",
    "op_p99_ns",
    "round_p50_ns",
    "round_p95_ns",
    "convergence_ns",
    "throughput_ops_s",
    "update_bytes_per_op",
    "wire_bytes",
    "join_ns",
    "join_bytes",
    "reconnect_ns",
    "reconnect_bytes",
    "load_ns",
    "snapshot_bytes",
    "snapshot_growth_bytes",
    "snapshot_encode_ns",
    "snapshot_decode_ns",
    "cpu_ns",
    "rss_retained_bytes",
    "rss_peak_bytes",
)


def _three(value: float) -> str:
    """Three significant digits, without an exponent."""
    return f"{value:.0f}" if value >= 100 else f"{value:.3g}"


def format_value(value: float, unit: str) -> str:
    if unit == "ns":
        for scale, name in ((1e9, "s"), (1e6, "ms"), (1e3, "µs")):
            if value >= scale:
                return f"{_three(value / scale)} {name}"
        return f"{value:.0f} ns"
    if unit == "bytes":
        for scale, name in ((1 << 30, "GiB"), (1 << 20, "MiB"), (1 << 10, "KiB")):
            if value >= scale:
                return f"{_three(value / scale)} {name}"
        return f"{_three(value)} B"
    if unit == "ops/s":
        return f"{value:,.0f} ops/s"
    return f"{value:,.0f}"
