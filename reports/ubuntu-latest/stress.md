# Stress, many concurrent consumers: ubuntu-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `2c59516`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `2c59516` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.0.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 10 min 10 s |

## How to read

- **Median** and **p95** are taken over the 3 repetitions of a cell, the warm-up left out. With 3 repetitions the p95 is the slowest one.
- Rows named p50, p95 or p99 are percentiles over the operations (or the rounds) inside one repetition; the columns then give the median and the p95 of that percentile over the repetitions.
- **Loro / Yjs** is the ratio of the two medians: under 1 means the Loro figure is the lower one.
- **Better** names a side only when the difference is larger than 10% and the spreads of the repetitions do not overlap. Empty means this run cannot tell them apart, or the row is a plain fact.
- **Result**: `correct` means every client and the server ended with the same notebook and no edit was lost or doubled. Anything else is what went wrong; the levels above a failed one are not run.
- **Measured time** is all rounds of one repetition: the edits and the wait until every replica agrees. **Time to convergence** is that wait for the last round. **Delivery** percentiles are over the rounds.
- **Peak memory** is of the one process that holds the server and all the clients, interpreter included: the server's share is not measured apart.

## Outcome

Levels run here: 2, 10, 50, 100 clients.

| Scenario | Clients | Yjs | Loro |
|---|---|---|---|
| Every client types in the same cell | 2 | correct | correct |
| Every client types in the same cell | 10 | correct | correct |
| Every client types in the same cell | 50 | correct | correct |
| Every client types in the same cell | 100 | correct | error: timed out after 240 s |
| Every client edits across the notebook | 2 | correct | correct |
| Every client edits across the notebook | 10 | correct | correct |
| Every client edits across the notebook | 50 | correct | error: timed out after 126 s |
| Every client edits across the notebook | 100 | the time budget of the run was used up | not run: 50 clients did not pass |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.08 ms | 3.11 ms | 2.21 ms | 2.29 ms | 0.716× | Loro |
| 2 | Throughput | 6,489 ops/s | 6,528 ops/s | 9,059 ops/s | 9,224 ops/s | 1.4× | Loro |
| 2 | Delivery p50 | 568 µs | 574 µs | 390 µs | 405 µs | 0.687× | Loro |
| 2 | Delivery p95 | 597 µs | 612 µs | 516 µs | 535 µs | 0.865× | Loro |
| 2 | Delivery p99 | 597 µs | 612 µs | 516 µs | 535 µs | 0.865× | Loro |
| 2 | Time to convergence | 551 µs | 566 µs | 377 µs | 400 µs | 0.684× | Loro |
| 2 | Operation p95 | 15 µs | 15.1 µs | 19.1 µs | 20.3 µs | 1.28× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 39.1 MiB | 39.1 MiB | 42.3 MiB | 42.3 MiB | 1.08× |  |
| 2 | Memory retained | 100 KiB | 100 KiB | 72 KiB | 72 KiB | 0.72× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 38.8 ms | 39 ms | 88.9 ms | 90.2 ms | 2.29× | Yjs |
| 10 | Throughput | 2,575 ops/s | 2,583 ops/s | 1,125 ops/s | 1,131 ops/s | 0.437× | Yjs |
| 10 | Delivery p50 | 7.56 ms | 7.6 ms | 20.1 ms | 20.6 ms | 2.66× | Yjs |
| 10 | Delivery p95 | 7.69 ms | 7.7 ms | 21 ms | 21.1 ms | 2.73× | Yjs |
| 10 | Delivery p99 | 7.69 ms | 7.7 ms | 21 ms | 21.1 ms | 2.73× | Yjs |
| 10 | Time to convergence | 7.52 ms | 7.67 ms | 20.8 ms | 20.9 ms | 2.77× | Yjs |
| 10 | Operation p95 | 14.6 µs | 14.8 µs | 21.3 µs | 22.7 µs | 1.46× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 42.1 MiB | 42.1 MiB | 46.6 MiB | 46.6 MiB | 1.11× |  |
| 10 | Memory retained | 1016 KiB | 1.38 MiB | 1.36 MiB | 1.66 MiB | 1.37× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 900 ms | 919 ms | 72.1 s | 72.6 s | 80.1× | Yjs |
| 50 | Throughput | 556 ops/s | 559 ops/s | 7 ops/s | 7 ops/s | 0.0125× | Yjs |
| 50 | Delivery p50 | 180 ms | 183 ms | 19.8 s | 20.5 s | 110× | Yjs |
| 50 | Delivery p95 | 185 ms | 191 ms | 21.4 s | 21.6 s | 116× | Yjs |
| 50 | Delivery p99 | 185 ms | 191 ms | 21.4 s | 21.6 s | 116× | Yjs |
| 50 | Time to convergence | 185 ms | 189 ms | 21.4 s | 21.6 s | 115× | Yjs |
| 50 | Operation p95 | 46.2 µs | 46.9 µs | 21 µs | 21.2 µs | 0.456× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 6.44 MiB | 6.44 MiB | 17.1× | Yjs |
| 50 | Peak memory | 97.5 MiB | 97.5 MiB | 366 MiB | 366 MiB | 3.76× | Yjs |
| 50 | Memory retained | 18.6 MiB | 21.3 MiB | 106 MiB | 112 MiB | 5.71× | Yjs |
| 100 | Result | correct | | error: timed out after 240 s | | | |
| 100 | Measured time | 5.72 s | 6.37 s | – | – | – |  |
| 100 | Throughput | 175 ops/s | 181 ops/s | – | – | – |  |
| 100 | Delivery p50 | 1.14 s | 1.34 s | – | – | – |  |
| 100 | Delivery p95 | 1.32 s | 1.46 s | – | – | – |  |
| 100 | Delivery p99 | 1.32 s | 1.46 s | – | – | – |  |
| 100 | Time to convergence | 1.32 s | 1.43 s | – | – | – |  |
| 100 | Operation p95 | 92.6 µs | 97.8 µs | – | – | – |  |
| 100 | Bytes on the wire | 1.48 MiB | 1.48 MiB | – | – | – |  |
| 100 | Peak memory | 257 MiB | 257 MiB | – | – | – |  |
| 100 | Memory retained | 70.4 MiB | 77.2 MiB | – | – | – |  |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.03 ms | 4.1 ms | 3.11 ms | 3.22 ms | 0.772× | Loro |
| 2 | Throughput | 5,952 ops/s | 6,026 ops/s | 7,709 ops/s | 7,724 ops/s | 1.3× | Loro |
| 2 | Delivery p50 | 586 µs | 600 µs | 361 µs | 366 µs | 0.617× | Loro |
| 2 | Delivery p95 | 687 µs | 699 µs | 737 µs | 746 µs | 1.07× |  |
| 2 | Delivery p99 | 687 µs | 699 µs | 737 µs | 746 µs | 1.07× |  |
| 2 | Time to convergence | 687 µs | 699 µs | 737 µs | 746 µs | 1.07× |  |
| 2 | Operation p95 | 49.3 µs | 53.5 µs | 47.1 µs | 47.5 µs | 0.955× |  |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 40.2 MiB | 40.2 MiB | 44 MiB | 44 MiB | 1.09× |  |
| 2 | Memory retained | 248 KiB | 256 KiB | 236 KiB | 260 KiB | 0.952× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 51.8 ms | 51.9 ms | 82.8 ms | 83.4 ms | 1.6× | Yjs |
| 10 | Throughput | 2,315 ops/s | 2,315 ops/s | 1,449 ops/s | 1,456 ops/s | 0.626× | Yjs |
| 10 | Delivery p50 | 8.21 ms | 8.25 ms | 11.1 ms | 11.2 ms | 1.35× | Yjs |
| 10 | Delivery p95 | 9.21 ms | 9.22 ms | 26.9 ms | 27.2 ms | 2.92× | Yjs |
| 10 | Delivery p99 | 9.21 ms | 9.22 ms | 26.9 ms | 27.2 ms | 2.92× | Yjs |
| 10 | Time to convergence | 9.21 ms | 9.22 ms | 26.9 ms | 27.2 ms | 2.92× | Yjs |
| 10 | Operation p95 | 27.3 µs | 27.5 µs | 28.3 µs | 28.7 µs | 1.04× |  |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 47.8 MiB | 47.8 MiB | 55.1 MiB | 55.1 MiB | 1.15× | Yjs |
| 10 | Memory retained | 2.51 MiB | 2.95 MiB | 3.72 MiB | 4.13 MiB | 1.48× | Yjs |
| 50 | Result | correct | | error: timed out after 126 s | | | |
| 50 | Measured time | 1.29 s | 1.37 s | – | – | – |  |
| 50 | Throughput | 464 ops/s | 467 ops/s | – | – | – |  |
| 50 | Delivery p50 | 208 ms | 210 ms | – | – | – |  |
| 50 | Delivery p95 | 257 ms | 270 ms | – | – | – |  |
| 50 | Delivery p99 | 257 ms | 270 ms | – | – | – |  |
| 50 | Time to convergence | 257 ms | 270 ms | – | – | – |  |
| 50 | Operation p95 | 28 µs | 28.9 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | – | – | – |  |
| 50 | Peak memory | 181 MiB | 181 MiB | – | – | – |  |
| 50 | Memory retained | 45.1 MiB | 48.1 MiB | – | – | – |  |
| 100 | Result | the time budget of the run was used up | | not run: 50 clients did not pass | | | |
