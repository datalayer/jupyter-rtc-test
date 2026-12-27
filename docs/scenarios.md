# Scenarios

## The two suites

Both are JSON files: [`suites/speed.json`](../jupyter_rtc_test/suites/speed.json) and [`suites/stress.json`](../jupyter_rtc_test/suites/stress.json). An entry names a scenario, its parameters (`params`, and `quick` for the quick mode; `"quick": false` leaves the entry out of it), the metrics its table shows and the ones the summary shows (`headline`).

### Speed, single consumer

`jupyter rtc-test suite --suite speed`: each entry at the `crdt`, `notebook` and `wire` levels, on Yjs and on Loro, with seed 1, one warm-up and 5 repetitions. One client edits; a second, passive one receives.

| Entry | Scenario | What it measures |
|---|---|---|
| `cold-open-100`, `cold-open-1000` | `large-notebook-load` | Writing a notebook of 100 or 1,000 cells (load), a second client opening it (join), saving it (encode), reading it back (decode), its size. |
| `typing` | `sequential-typing` | 1,000 keystrokes, each its own update: time of one, bytes of one, time to reach the other client, bytes on the wire. |
| `typing-coalesced` | `sequential-typing` | The same keystrokes written 20 per update. |
| `bulk-paste` | `bulk-paste` | 20 pastes of 5,000 characters. |
| `cell-insert`, `cell-delete`, `cell-move` | `cell-operations` | 300 inserts, 300 deletes, 300 moves, each alone. |
| `stream-1000`, `stream-10000` | `output-streaming` | 1,000 or 10,000 output chunks, one update per chunk: updates, bytes, time. |
| `stream-1000-batched`, `stream-10000-batched` | `output-streaming` | The same chunks written 500 at a time. |
| `catch-up` | `offline-reconnect` | A client back after an offline period: time and bytes to catch up. |

### Stress, many concurrent consumers

`jupyter rtc-test suite --suite stress`: each entry at the `wire` level with 2, 10, 50 and 100 clients (up to `--max-clients`), on Yjs and on Loro, with seed 1 and 3 repetitions. The warm-up runs the scenario with 2 clients: it takes the first use of the code out of the figures without doubling the load.

| Entry | Scenario | What every client does |
|---|---|---|
| `same-cell` | `concurrent-typing` | Types 10 characters at random positions of the same cell, 2 per round. |
| `whole-notebook` | `concurrent-notebook` | Types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. |
| `cell-insert` | `concurrent-cells` | Inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. |
| `cell-delete` | `concurrent-cells` | Deletes 4 cells at random positions of a notebook of 450 cells, 2 per round. |
| `cell-move` | `concurrent-cells` | Moves 4 cells between random positions of a notebook of 50 cells, 2 per round. |
| `structure` | `structure-conflict` | In groups, aims at the same cell: one types in it while another deletes it and a third inserts a cell after it; two delete the same cell at once. |
| `moves` | `move-conflict` | In groups, aims at the same cell: one moves it while another types in it; two move it at once; one deletes it while another moves it; a kernel streams output into it while it is moved. |
| `churn` | `offline-churn` | A third of the clients go offline and keep typing and inserting cells as the others do; a client joins late, one leaves for good; the offline ones reconnect all at once. Twice. Up to 50 clients. |
| `skew` | `burst-skew` | One client in ten pastes 1,000 characters per round while the others type one, in the same 4 cells; the last client reads 30 ms late and the rounds do not wait for it. |
| `mixed` | `mixed-content` | In groups, aims at the same cell: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two set the same field at once. Up to 50 clients. |
| `history` | `long-history` | 150 rounds of typing in 8 cells, half of the keystrokes corrected (a character just typed is deleted): the time of a round at the start and at the end. Up to 10 clients. |

After every round the run waits until every client and the server hold the same operations. At the end every replica must be equal to the server's, and that notebook must be the one the operations define: every cell that nobody deleted once, every deleted cell gone, every character typed and every output chunk written there once, each execution count and metadata key with the last value written. [Method](./method.md) has the exact rules. A level that does not pass is reported, and the levels above it are not run for that backend. An entry may name its own levels (`clients`), among those of the suite.

The first two entries are plain load. `cell-insert`, `cell-delete` and `cell-move` are the entries of the same names of the speed suite, done by every client at once. The six others are there to find where a stack stops being correct: they are defined from the `notebook` level up (the plain CRDT cells of the `crdt` level hold no execution count or metadata) and run in the Python harness only.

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
- `phases` are played in order. `who` picks clients: `all`, `online`, `offline`, `writer` (the first), `last`, `others`, indexes, or `{"every": 3, "from": 1}` (one client in three, from the second; Python runtime only). `round` is how many operations each client makes before the session waits for every replica to agree: what clients do within a round is concurrent.

| Step | What it does | Options |
|---|---|---|
| `type` | Insert (or delete) text in a cell. | `ops`, `chunk` (characters per insert), `delete` (share of deletions), `cell` (index, `own`, `random`), `at` (`end`, `start`, `random`), `round`, `batch` (keystrokes per update; Python runtime only), `burst` (`{"who", "chunk"}`: those clients paste that many characters where the others type; Python only), `correct` (the chance that a client deletes a character it has just typed; Python only) |
| `cells` | Insert, delete and move cells. | `ops`, `mix` (`insert`, `delete`, `move` weights), `cell_size`, `round` |
| `stream` | Append chunks to a stream output. | `ops`, `chunk`, `cell`, `round`, `batch` (chunks per update) |
| `load` | Write a whole notebook. | `cells`, `cell_size`, `outputs`, `output_size` |
| `offline`, `online` | Disconnect clients; reconnect them and catch up. | `who`, `together` (all reconnect at once; Python only) |
| `conflict` | Rounds in which groups of clients aim at the same cell, each client with one role that turns from round to round (Python only). | `roles` (`type`, `stream`, `count`, `meta`, `move`, `delete`, `insert`), `rounds`, `chunk`, `stream_chunk`, `cell_size` |
| `slow` | Clients become slow consumers: they read late and the rounds do not wait for them; a delay of 0 ends it (Python only). | `who`, `delay_ms` |
| `join`, `leave`, `churn` | A new client; a client gone; both, repeatedly. | `count`, `who`, `cycles`, `ops` |
| `set-source`, `move-same` | Several clients replace the same source, or move the same cell, at once. | `cell`, `length`, `from`, `to` |
| `reseed` | The server rebuilds the room from its content; clients reconnect with what they had. | |

- `expect` is what must hold at the end, besides every replica being equal: `exact` (the content equals a plain reference model that received the same edits in the order they were issued; only meaningful without concurrency), `text-length` (nothing typed was lost or doubled), `unique-cell-ids`, `cell-count`.

## Add a scenario

1. Write `jupyter_rtc_test/scenarios/<name>.json`. Start from the closest one; keep the default parameters small enough to run in a second.
2. Run it: `jupyter rtc-test run --scenario <name> --level crdt,notebook,wire`. A run that ends `failed` tells which expectation did not hold; a scenario whose point is to show such a failure goes into the table of known verdicts in `jupyter_rtc_test/tests/harness/test_scenarios.py` (and `src/__tests__/harness/harness.spec.ts`).
3. `npm run test:py:harness` plays every scenario on every in-process backend: the new one is covered.
4. To publish it in the reports, add an entry to `jupyter_rtc_test/suites/speed.json` or `stress.json`: an `id`, a `title`, the `scenario`, its `params`, its `quick` parameters (or `false` to leave it out of the quick mode), a `note`, the `metrics` of its table and the `headline` ones the summary shows (names from `jupyter_rtc_test/bench/metrics.py`).

A new kind of step is a method `step_<name>` of `Run` in `jupyter_rtc_test/bench/runner.py` (and `src/bench/runner.ts`), listed in `STEPS` in `scenarios.py`. A new kind of edit is a method of every replica: `jupyter_rtc_test/bench/model.py` has the interface.
