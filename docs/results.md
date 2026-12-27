# Results

## The published reports

Everything published is written by a program from the JSON result of a run:

| File | Written by | What it holds |
|---|---|---|
| The table at the top of the [README](../README.md) | `readme` | Both solutions at a glance, one column per platform: the better side per operation at the room server level, the stress limits, links to the reports. |
| [`reports/SUMMARY.md`](../reports/SUMMARY.md) | `summary` | Both solutions across platforms: the better side per operation and by how much at each of the three levels, the stress limits reached, the time for all clients to agree. |
| `reports/<platform>/speed.md` | `bench`, `summary` | The speed suite on one platform: environment, then one table per operation. |
| `reports/<platform>/stress.md` | `bench`, `summary` | The stress suite on one platform: environment, the result of every level, then one table per scenario. |

The [Benchmark workflow](../.github/workflows/benchmark.yaml) runs on every push to `main`, on pull requests, every week and on demand:

1. One job per platform (`ubuntu-latest`, `macos-latest`, `windows-latest`) runs `bench`, shows its two reports on the run's summary page and keeps them with their JSON as the artifact `reports-<platform>`.
2. A last job downloads the three artifacts, writes the summary, shows it on the run's summary page and keeps it as the artifact `summary`. On `main`, when every platform ran both suites, it commits `reports/` and the README table.

A platform job fails when a speed measurement did not run or ended with a wrong notebook, or when a backend could not be measured at all: its reports are still written and kept, and nothing is committed. A stress level that does not converge is a result, shown in the report, and does not fail the job.

Every report says where it was measured: `CI (GitHub Actions ...)` or `local run`, with the date, the commit, the machine and the versions. A platform named `local` is a developer machine. The reports in the repository come from a local run until CI has published its first complete one.

## How to read a detailed report

One table per scenario, one row per metric:

| Column | |
|---|---|
| Level (speed) | `crdt`: the library alone; `notebook`: the notebook model; `wire`: a room server over websockets (see [method](./method.md)). A difference at one level that is not there at the next one was absorbed by something larger, usually the round trip. |
| Clients (stress) | How many clients edited at once. |
| Yjs median, Loro median | The median over the repetitions of that cell, the warm-up left out. |
| Yjs p95, Loro p95 | The nearest-rank 95th percentile over the repetitions. With fewer than 20 repetitions (the suites run 5 and 3) that is the slowest one: read it as "the worst repetition". |
| Loro / Yjs | The ratio of the two medians. Under 1: the Loro figure is the lower one. |
| Better | The side with the better figure, only when the difference is larger than 10% and the spreads of the repetitions do not overlap. Empty: this run cannot tell them apart, or the row is a plain fact. |

Rows named p50, p95 or p99 (operation, delivery) are percentiles over the operations or the rounds inside one repetition; the columns then give the median and p95 of that percentile over the repetitions.

In the stress report the first row of each level is the **Result**: `correct` (every client and the server ended with the same notebook, and it is the expected one), `did not converge: ...` (the replicas ended different from each other, or never agreed in the time a round may take), `converged to another value: ...` (they all agree, on a notebook that is not the expected one; what is missing or in excess follows), `timed out after N s`, `error: ...` (it broke), or `not run: N clients did not pass`. The expected notebook is computed from the operations the clients issued, without any CRDT: the cells loaded and inserted, each once, without the deleted ones, those nobody moved in their order; in each cell the characters that were there and those typed into it, each once, the initial ones in their order; the output text streamed into it; the last value written to its execution count and to each metadata key. Where the libraries are free to choose, either choice is correct (where concurrent characters land, a cell deleted by one client and moved by another at the same time, two values written at the same time). A deleted character or a replaced source ends the check of the text for the run (its effect depends on what it meets), and the scenario's own expectations remain. Each of these outcomes but `correct` is logged as an error when it happens, and a record's `status` is `ok`, `diverged`, `wrong-value`, `timeout` or `error`, with `difference` holding what differs for a `wrong-value`.

## How to read the summary

A cell names the better side and by how much: `**Loro** 2×` on a time means Loro took half the time, on a size half the bytes. `≈` means the difference is under 10% or within the spread of the repetitions. `–` means not measured there. `**Yjs** only` means the other side gave no figure at that level. The row **Better in** counts the rows of the table each side is better in, per platform.

Do not compare absolute times across platforms: the machines differ. Compare the ratios.

## The result file

`bench` writes `<output-dir>/<platform>/speed.json` and `stress.json`; `suite` writes one of them.

```json
{
  "schema": 3, "kind": "suite", "suite": "speed", "mode": "full", "platform": "ubuntu-latest",
  "generated_at": "...", "commit": "abc1234", "runner": "GitHub Actions ubuntu24 X64",
  "seed": 1, "repetitions": 5, "warmups": 1, "duration_seconds": 0,
  "levels": ["crdt", "notebook", "wire"], "clients": null, "backends": ["yjs", "loro"],
  "environment": {
    "python": "3.13", "node": "22", "platform": "...", "cpu": "...", "cpu_count": 4,
    "memory_bytes": 0, "memory_limit_bytes": null,
    "versions": { "pycrdt": "...", "pycrdt-websocket": "...", "jupyter-ydoc": "...", "loro": "...", "loro-sync": "..." }
  },
  "entries": [
    {
      "id": "typing", "title": "...", "scenario": "sequential-typing", "params": { "ops": 1000 },
      "metrics": ["op_p50_ns", "..."], "headline": ["op_p50_ns"],
      "cells": [
        {
          "level": "crdt", "backend": "yjs", "status": "ok", "converged": true,
          "expected": { "exact": true, "operations": true }, "anomalies": [], "difference": null, "error": null,
          "metrics": { "op_p50_ns": { "median": 9000, "p95": 9400, "min": 8800, "max": 9400, "values": [9000, 8800, 9400, 9100, 8900] } }
        }
      ]
    }
  ]
}
```

In the stress file `clients` is the list of levels run, `clients_defined` the levels of the suite, and each cell has its number of clients in `params.clients`.

`status` is `ok`, `diverged` (the replicas did not end equal, or never agreed in time), `wrong-value` (they ended equal, on another notebook than expected: `difference` says how, `anomalies` and `expected` say which checks), `timeout` (the cell took longer than it may), `error` (it broke: `error` says how), `skipped` (a level above a failed one, or the time budget was used up), `unsupported` (the scenario has no meaning at that level) or `unavailable` (the backend is missing). Every cell holds every metric, not only the ones the reports show. `headline` lists the metrics the summary shows for an entry.

## Metrics

| Metric | What it is |
|---|---|
| Operation p50, p95, p99 | Time of one local edit: the call into the library or model. With batched streaming, of one batch. |
| Delivery p50, p95, p99; time to convergence | Time for a round of edits to reach every replica; for the last round. |
| Throughput | Edits per second over the measured time. |
| Measured time | Edits, deliveries, joins and catch-ups added up, without the harness. |
| Update messages, update bytes, update bytes per edit | What the clients sent. |
| Bytes on the wire | Updates, the server's fan-out, initial syncs and catch-ups. |
| Load time | Writing a whole notebook into the document. |
| Join time, join bytes | A new client connecting until it holds the document. |
| Catch-up time, catch-up bytes | A returning client and the room exchanging what each missed. |
| Document size, growth | The document as the library persists it, at the end; minus its size before the run. |
| Encode time, decode time | Encoding that document; reading it into a new, empty document. |
| CPU time, memory retained, peak memory | Of the process, harness included. At the `wire` level and in the stress suite that process holds the server and every client. |

`jupyter_rtc_test/bench/metrics.py` has the full table with units.

## Your own runs

Any part of the matrix, at any size, into a result set (JSON lines under `results/`, git-ignored):

```bash
jupyter rtc-test run --scenario concurrent-typing,late-joiner --level crdt,wire --clients 2,8 --name mine
jupyter rtc-test report mine
```

`report` prints, for each scenario, the verdict of each backend and one line per metric: median and spread of both, the ratio, and `loro lower`, `loro higher` or `within noise`.

Before and after a change (another version of a library, a fix in a model):

```bash
jupyter rtc-test run --level crdt,notebook --name before
# ... change something ...
jupyter rtc-test run --level crdt,notebook --name after
jupyter rtc-test compare before after --fail-on-regression
```

A metric that got worse beyond the threshold and the spread is flagged `REGRESSION`; so is a run that was ok and is not anymore.

## Dashboard

```bash
jupyter rtc-test
# http://localhost:8888/jupyter_rtc_test
```

The dashboard shows a result set from the `results` directory of the server, or a `.jsonl` file opened in the page: for each scenario at the chosen level, the verdict of each backend, a bar chart of the headline metrics (each pair of bars scaled to the larger of the two, since the metrics have different units), and the table of the same metrics with median, spread, ratio and whether the difference is larger than the noise. The same dashboard opens in JupyterLab from the launcher.
