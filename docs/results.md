# Results

## The published results

The results section of the [README](../README.md) is written by a program from the JSON file of a suite run:

```bash
jupyter rtc-test suite --output benchmark.json
jupyter rtc-test readme benchmark.json
```

The [Benchmark workflow](../.github/workflows/benchmark.yaml) does that on every push to `main`, every week, and on demand. It keeps `benchmark.json` as an artifact of the run and commits the README when the figures changed. The suite exits 1, and the workflow fails, when one cell of the matrix did not run or ended with a wrong result: a comparison with a side missing is not published.

How to read a table:

- A cell reads **Yjs / Loro**, each the median of the repetitions.
- The better one is in bold when the difference is larger than 10% and the two spreads do not overlap. No bold: this run cannot tell them apart.
- The columns are the levels (see [method](./method.md)): the library alone, the notebook model, a room server over websockets. A difference at one level that is not there at the next one was absorbed by something larger, usually the network round trip.

## The suite file

```json
{
  "schema": 1, "kind": "suite",
  "generated_at": "...", "commit": "abc1234", "runner": "GitHub Actions ubuntu24 X64",
  "seed": 1, "repetitions": 5, "warmups": 1,
  "levels": ["crdt", "notebook", "wire"], "backends": ["yjs", "loro"],
  "environment": {
    "python": "3.13", "platform": "...", "cpu": "...", "cpu_count": 4,
    "memory_bytes": 0, "memory_limit_bytes": null,
    "versions": { "pycrdt": "...", "pycrdt-websocket": "...", "jupyter-ydoc": "...", "loro": "...", "loro-sync": "..." }
  },
  "entries": [
    {
      "id": "typing", "title": "...", "scenario": "sequential-typing", "params": { "ops": 1000 },
      "metrics": ["op_p50_ns", "..."],
      "cells": [
        {
          "level": "crdt", "backend": "yjs", "status": "ok", "converged": true,
          "expected": { "exact": true }, "anomalies": [],
          "metrics": { "op_p50_ns": { "median": 9000, "min": 8800, "max": 9400, "values": [9000, 8800, 9400, 9100, 8900] } }
        }
      ]
    }
  ]
}
```

`status` is `ok`, `failed` (it ran and a check did not hold: `anomalies` says which), `error`, `unsupported` (the scenario has no meaning at that level) or `unavailable` (the backend is missing). Every cell holds every metric, not only the ones the README shows.

## Metrics

| Metric | What it is |
|---|---|
| Operation p50, p95, p99 | Time of one local edit: the call into the library or model. With batched streaming, of one batch. |
| Delivery p50, p95; time to convergence | Time for a round of edits to reach every replica; for the last round. |
| Measured time | Edits, deliveries, joins and catch-ups added up, without the harness. |
| Update messages, update bytes, update bytes per edit | What the clients sent. |
| Bytes on the wire | Updates, the server's fan-out, initial syncs and catch-ups. |
| Load time | Writing a whole notebook into the document. |
| Join time, join bytes | A new client connecting until it holds the document. |
| Catch-up time, catch-up bytes | A returning client and the room exchanging what each missed. |
| Document size, growth | The document as the library persists it, at the end; minus its size before the run. |
| Encode time, decode time | Encoding that document; reading it into a new, empty document. |
| CPU time, memory retained, peak memory | Of the process, harness included. |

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
