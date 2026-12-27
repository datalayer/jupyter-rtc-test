# Stress, many concurrent consumers: ubuntu-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `6d9b86d`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `6d9b86d` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 1.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 9 min 12 s |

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
| Every client types in the same cell | 50 | correct | error: timed out after 240 s |
| Every client types in the same cell | 100 | correct | not run: 50 clients did not pass |
| Every client edits across the notebook | 2 | correct | correct |
| Every client edits across the notebook | 10 | correct | correct |
| Every client edits across the notebook | 50 | correct | error: timed out after 240 s |
| Every client edits across the notebook | 100 | correct | not run: 50 clients did not pass |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.14 ms | 4.21 ms | 3.22 ms | 3.22 ms | 0.778× | Loro |
| 2 | Throughput | 4,837 ops/s | 4,926 ops/s | 6,219 ops/s | 6,250 ops/s | 1.29× | Loro |
| 2 | Delivery p50 | 762 µs | 766 µs | 567 µs | 575 µs | 0.745× | Loro |
| 2 | Delivery p95 | 816 µs | 830 µs | 742 µs | 760 µs | 0.909× |  |
| 2 | Delivery p99 | 816 µs | 830 µs | 742 µs | 760 µs | 0.909× |  |
| 2 | Time to convergence | 735 µs | 762 µs | 562 µs | 567 µs | 0.765× | Loro |
| 2 | Operation p95 | 18.9 µs | 37 µs | 30.3 µs | 31.3 µs | 1.6× |  |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 39 MiB | 39 MiB | 42.3 MiB | 42.3 MiB | 1.08× |  |
| 2 | Memory retained | 96 KiB | 100 KiB | 68 KiB | 72 KiB | 0.708× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 54.8 ms | 55.6 ms | 128 ms | 130 ms | 2.34× | Yjs |
| 10 | Throughput | 1,825 ops/s | 1,833 ops/s | 780 ops/s | 783 ops/s | 0.427× | Yjs |
| 10 | Delivery p50 | 10.6 ms | 10.8 ms | 29.3 ms | 29.6 ms | 2.76× | Yjs |
| 10 | Delivery p95 | 11 ms | 11 ms | 29.9 ms | 30.1 ms | 2.72× | Yjs |
| 10 | Delivery p99 | 11 ms | 11 ms | 29.9 ms | 30.1 ms | 2.72× | Yjs |
| 10 | Time to convergence | 10.7 ms | 11 ms | 29.8 ms | 30.1 ms | 2.79× | Yjs |
| 10 | Operation p95 | 22.2 µs | 22.6 µs | 35.9 µs | 36.3 µs | 1.61× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 42.2 MiB | 42.2 MiB | 46.6 MiB | 46.6 MiB | 1.1× |  |
| 10 | Memory retained | 1020 KiB | 1.39 MiB | 1.36 MiB | 1.85 MiB | 1.37× |  |
| 50 | Result | correct | | error: timed out after 240 s | | | |
| 50 | Measured time | 1.34 s | 1.41 s | – | – | – |  |
| 50 | Throughput | 372 ops/s | 376 ops/s | – | – | – |  |
| 50 | Delivery p50 | 269 ms | 290 ms | – | – | – |  |
| 50 | Delivery p95 | 294 ms | 295 ms | – | – | – |  |
| 50 | Delivery p99 | 294 ms | 295 ms | – | – | – |  |
| 50 | Time to convergence | 279 ms | 290 ms | – | – | – |  |
| 50 | Operation p95 | 59.9 µs | 60 µs | – | – | – |  |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | – | – | – |  |
| 50 | Peak memory | 97.6 MiB | 97.6 MiB | – | – | – |  |
| 50 | Memory retained | 18.6 MiB | 21.3 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 50 clients did not pass | | | |
| 100 | Measured time | 8.12 s | 8.32 s | – | – | – |  |
| 100 | Throughput | 123 ops/s | 124 ops/s | – | – | – |  |
| 100 | Delivery p50 | 1.73 s | 1.8 s | – | – | – |  |
| 100 | Delivery p95 | 1.83 s | 1.88 s | – | – | – |  |
| 100 | Delivery p99 | 1.83 s | 1.88 s | – | – | – |  |
| 100 | Time to convergence | 1.78 s | 1.83 s | – | – | – |  |
| 100 | Operation p95 | 105 µs | 106 µs | – | – | – |  |
| 100 | Bytes on the wire | 1.48 MiB | 1.48 MiB | – | – | – |  |
| 100 | Peak memory | 257 MiB | 257 MiB | – | – | – |  |
| 100 | Memory retained | 70.4 MiB | 77.1 MiB | – | – | – |  |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.13 ms | 5.19 ms | 4.07 ms | 4.08 ms | 0.794× | Loro |
| 2 | Throughput | 4,676 ops/s | 4,795 ops/s | 5,890 ops/s | 5,985 ops/s | 1.26× | Loro |
| 2 | Delivery p50 | 744 µs | 745 µs | 448 µs | 449 µs | 0.602× | Loro |
| 2 | Delivery p95 | 858 µs | 874 µs | 978 µs | 978 µs | 1.14× | Yjs |
| 2 | Delivery p99 | 858 µs | 874 µs | 978 µs | 978 µs | 1.14× | Yjs |
| 2 | Time to convergence | 844 µs | 858 µs | 978 µs | 978 µs | 1.16× | Yjs |
| 2 | Operation p95 | 39.5 µs | 57.3 µs | 67.7 µs | 88.1 µs | 1.71× | Yjs |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 40 MiB | 40 MiB | 43.9 MiB | 43.9 MiB | 1.1× |  |
| 2 | Memory retained | 248 KiB | 252 KiB | 232 KiB | 268 KiB | 0.935× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 66.3 ms | 66.4 ms | 108 ms | 108 ms | 1.63× | Yjs |
| 10 | Throughput | 1,809 ops/s | 1,822 ops/s | 1,110 ops/s | 1,111 ops/s | 0.614× | Yjs |
| 10 | Delivery p50 | 10.5 ms | 10.5 ms | 14 ms | 14.3 ms | 1.34× | Yjs |
| 10 | Delivery p95 | 11.7 ms | 11.9 ms | 34.8 ms | 34.9 ms | 2.97× | Yjs |
| 10 | Delivery p99 | 11.7 ms | 11.9 ms | 34.8 ms | 34.9 ms | 2.97× | Yjs |
| 10 | Time to convergence | 11.7 ms | 11.9 ms | 34.8 ms | 34.9 ms | 2.97× | Yjs |
| 10 | Operation p95 | 34.8 µs | 34.8 µs | 47.7 µs | 53.4 µs | 1.37× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 47.7 MiB | 47.7 MiB | 55.2 MiB | 55.2 MiB | 1.16× | Yjs |
| 10 | Memory retained | 2.5 MiB | 2.95 MiB | 3.73 MiB | 4.14 MiB | 1.49× | Yjs |
| 50 | Result | correct | | error: timed out after 240 s | | | |
| 50 | Measured time | 1.67 s | 1.78 s | – | – | – |  |
| 50 | Throughput | 360 ops/s | 371 ops/s | – | – | – |  |
| 50 | Delivery p50 | 257 ms | 284 ms | – | – | – |  |
| 50 | Delivery p95 | 351 ms | 368 ms | – | – | – |  |
| 50 | Delivery p99 | 351 ms | 368 ms | – | – | – |  |
| 50 | Time to convergence | 351 ms | 368 ms | – | – | – |  |
| 50 | Operation p95 | 34.5 µs | 34.9 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | – | – | – |  |
| 50 | Peak memory | 182 MiB | 182 MiB | – | – | – |  |
| 50 | Memory retained | 45.2 MiB | 48.1 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 50 clients did not pass | | | |
| 100 | Measured time | 10 s | 10.1 s | – | – | – |  |
| 100 | Throughput | 120 ops/s | 125 ops/s | – | – | – |  |
| 100 | Delivery p50 | 1.65 s | 1.69 s | – | – | – |  |
| 100 | Delivery p95 | 2.06 s | 2.13 s | – | – | – |  |
| 100 | Delivery p99 | 2.06 s | 2.13 s | – | – | – |  |
| 100 | Time to convergence | 2.06 s | 2.13 s | – | – | – |  |
| 100 | Operation p95 | 38.1 µs | 38.7 µs | – | – | – |  |
| 100 | Bytes on the wire | 4.87 MiB | 4.87 MiB | – | – | – |  |
| 100 | Peak memory | 561 MiB | 561 MiB | – | – | – |  |
| 100 | Memory retained | 169 MiB | 175 MiB | – | – | – |  |
