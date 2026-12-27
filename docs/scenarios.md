# Scenarios

## The suite

`jupyter rtc-test suite` runs the entries of [`jupyter_rtc_test/suite.json`](../jupyter_rtc_test/suite.json), each at the `crdt`, `notebook` and `wire` levels, on Yjs and on Loro, with seed 1, one warm-up and 5 repetitions.

| Entry | Scenario | What it measures |
|---|---|---|
| `cold-open-100`, `cold-open-1000` | `large-notebook-load` | Writing a notebook of 100 or 1,000 cells, a second client opening it, the document's size, encode and decode time. |
| `typing` | `sequential-typing` | 1,000 keystrokes: time of one, bytes of one, time to reach the other client. |
| `bulk-paste` | `bulk-paste` | 20 pastes of 5,000 characters. |
| `cell-operations` | `cell-operations` | 300 cell inserts, deletes and moves by one client. |
| `stream-1000`, `stream-10000` | `output-streaming` | 1,000 or 10,000 output chunks, one update per chunk: updates, bytes, time. |
| `stream-1000-batched`, `stream-10000-batched` | `output-streaming` | The same chunks written 500 at a time. |
| `convergence` | `concurrent-typing` | Two clients typing in one cell: time until both agree, through the room server at the `wire` level. |
| `catch-up` | `offline-reconnect` | A client back after an offline period: time and bytes to catch up. |

## All scenarios

`jupyter rtc-test list` shows them. Besides the ones above: `concurrent-cells` (clients insert, delete and move cells at random), `late-joiner`, `client-churn`, `real-session` (a mix), and the trouble spots (`trouble-concurrent-move`, `trouble-offline-move`, `trouble-reseed`, `trouble-set-source`) described in [correctness](./correctness.md).

## Format

A scenario is a JSON file in `jupyter_rtc_test/scenarios`, read by the Python and the Node runtimes:

```json
{
  "name": "concurrent-typing",
  "title": "Concurrent typing in one cell",
  "description": "...",
  "levels": ["crdt", "notebook", "wire", "jupyter"],
  "params": { "clients": 4, "ops": 100, "round": 5, "cells": 1, "cell_size": 200 },
  "sizes": { "medium": { "ops": 1000, "clients": 8 }, "large": { "ops": 5000, "clients": 16 } },
  "setup": { "cells": "$cells", "cell_size": "$cell_size" },
  "phases": [
    { "do": "type", "who": "all", "ops": "$ops", "cell": 0, "at": "random", "round": "$round" }
  ],
  "expect": ["text-length", "unique-cell-ids"]
}
```

- `params` are the defaults (small), `sizes` the named overrides. `"$name"` is replaced by the parameter.
- `setup` is what every replica holds before anything is measured.
- `phases` are played in order. `who` picks clients: `all`, `online`, `offline`, `writer` (the first), `last`, `others`, or indexes. `round` is how many operations each client makes before the session waits for every replica to agree: what clients do within a round is concurrent.

| Step | What it does | Options |
|---|---|---|
| `type` | Insert (or delete) text in a cell. | `ops`, `chunk` (characters per insert), `delete` (share of deletions), `cell` (index, `own`, `random`), `at` (`end`, `start`, `random`), `round` |
| `cells` | Insert, delete and move cells. | `ops`, `mix` (`insert`, `delete`, `move` weights), `cell_size`, `round` |
| `stream` | Append chunks to a stream output. | `ops`, `chunk`, `cell`, `round`, `batch` (chunks per update) |
| `load` | Write a whole notebook. | `cells`, `cell_size`, `outputs`, `output_size` |
| `offline`, `online` | Disconnect clients; reconnect them and catch up. | `who` |
| `join`, `leave`, `churn` | A new client; a client gone; both, repeatedly. | `count`, `who`, `cycles`, `ops` |
| `set-source`, `move-same` | Several clients replace the same source, or move the same cell, at once. | `cell`, `length`, `from`, `to` |
| `reseed` | The server rebuilds the room from its content; clients reconnect with what they had. | |

- `expect` is what must hold at the end, besides every replica being equal: `exact` (the content equals a plain reference model that received the same edits in the order they were issued; only meaningful without concurrency), `text-length` (nothing typed was lost or doubled), `unique-cell-ids`, `cell-count`.

## Add a scenario

1. Write `jupyter_rtc_test/scenarios/<name>.json`. Start from the closest one; keep the default parameters small enough to run in a second.
2. Run it: `jupyter rtc-test run --scenario <name> --level crdt,notebook,wire`. A run that ends `failed` tells which expectation did not hold; a scenario whose point is to show such a failure goes into the table of known verdicts in `jupyter_rtc_test/tests/harness/test_scenarios.py` (and `src/__tests__/harness/harness.spec.ts`).
3. `npm run test:py:harness` plays every scenario on every in-process backend: the new one is covered.
4. To publish it in the comparison, add an entry to `jupyter_rtc_test/suite.json`: an `id`, a `title`, the `scenario`, its `params`, a `note` and the `metrics` to show (names from `jupyter_rtc_test/bench/metrics.py`).

A new kind of step is a method `step_<name>` of `Run` in `jupyter_rtc_test/bench/runner.py` (and `src/bench/runner.ts`), listed in `STEPS` in `scenarios.py`. A new kind of edit is a method of every replica: `jupyter_rtc_test/bench/model.py` has the interface.
