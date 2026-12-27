# Stress, many concurrent consumers: ubuntu-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `6710fe9`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `6710fe9` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 1 min 38 s |

## How to read

- **Median** and **p95** are taken over the 3 repetitions of a cell, the warm-up left out. With 3 repetitions the p95 is the slowest one.
- Rows named p50, p95 or p99 are percentiles over the operations (or the rounds) inside one repetition; the columns then give the median and the p95 of that percentile over the repetitions.
- **Loro / Yjs** is the ratio of the two medians: under 1 means the Loro figure is the lower one.
- **Better** names a side only when the difference is larger than 10% and the spreads of the repetitions do not overlap. Empty means this run cannot tell them apart, or the row is a plain fact.
- **Result**: `correct` means every client and the server ended with the same notebook, and that notebook is the expected one. The expected one is computed from the operations the clients issued, without any CRDT: the cells that were loaded and inserted, each once, and in each cell the characters that were there and those typed into it, each once, the initial ones in their order. Where concurrent characters land between the others is each library's choice and is not judged.
- **`did not converge`**: the replicas ended different from each other, or never agreed in the time a round may take. **`converged to another value`**: they all agree, but on a notebook that is not the expected one; what is missing or in excess follows. A timeout and an error are reported as such. Any of these is a failure, logged when it happens; the levels above a failed one are not run.
- **Measured time** is all rounds of one repetition: the edits and the wait until every replica agrees. **Time to convergence** is that wait for the last round. **Delivery** percentiles are over the rounds.
- **Peak memory** is of the one process that holds the server and all the clients, interpreter included: the server's share is not measured apart.

## Outcome

Levels run here: 2, 10, 50, 100 clients.

| Scenario | Clients | Yjs | Loro |
|---|---|---|---|
| Every client types in the same cell | 2 | correct | correct |
| Every client types in the same cell | 10 | correct | correct |
| Every client types in the same cell | 50 | correct | correct |
| Every client types in the same cell | 100 | correct | correct |
| Every client edits across the notebook | 2 | correct | correct |
| Every client edits across the notebook | 10 | correct | correct |
| Every client edits across the notebook | 50 | correct | correct |
| Every client edits across the notebook | 100 | correct | correct |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.41 ms | 3.47 ms | 2.39 ms | 2.42 ms | 0.701× | Loro |
| 2 | Throughput | 5,862 ops/s | 6,011 ops/s | 8,368 ops/s | 8,494 ops/s | 1.43× | Loro |
| 2 | Delivery p50 | 616 µs | 631 µs | 406 µs | 419 µs | 0.66× | Loro |
| 2 | Delivery p95 | 686 µs | 762 µs | 593 µs | 597 µs | 0.864× | Loro |
| 2 | Delivery p99 | 686 µs | 762 µs | 593 µs | 597 µs | 0.864× | Loro |
| 2 | Time to convergence | 606 µs | 633 µs | 426 µs | 427 µs | 0.703× | Loro |
| 2 | Operation p95 | 17.4 µs | 18.2 µs | 25.6 µs | 27.5 µs | 1.47× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 39.1 MiB | 39.1 MiB | 42.4 MiB | 42.4 MiB | 1.08× |  |
| 2 | Memory retained | 96 KiB | 116 KiB | 64 KiB | 80 KiB | 0.667× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 41.7 ms | 41.8 ms | 27.5 ms | 27.6 ms | 0.66× | Loro |
| 10 | Throughput | 2,398 ops/s | 2,400 ops/s | 3,632 ops/s | 3,686 ops/s | 1.51× | Loro |
| 10 | Delivery p50 | 8.11 ms | 8.16 ms | 5.39 ms | 5.44 ms | 0.665× | Loro |
| 10 | Delivery p95 | 8.24 ms | 8.28 ms | 5.47 ms | 5.49 ms | 0.664× | Loro |
| 10 | Delivery p99 | 8.24 ms | 8.28 ms | 5.47 ms | 5.49 ms | 0.664× | Loro |
| 10 | Time to convergence | 8.12 ms | 8.17 ms | 5.47 ms | 5.49 ms | 0.674× | Loro |
| 10 | Operation p95 | 15 µs | 16.9 µs | 18.9 µs | 19 µs | 1.26× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 101 KiB | 101 KiB | 5.89× | Yjs |
| 10 | Peak memory | 42.3 MiB | 42.3 MiB | 46.7 MiB | 46.7 MiB | 1.1× |  |
| 10 | Memory retained | 1012 KiB | 1.37 MiB | 1.39 MiB | 1.62 MiB | 1.41× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.15 s | 1.17 s | 666 ms | 672 ms | 0.578× | Loro |
| 50 | Throughput | 434 ops/s | 442 ops/s | 751 ops/s | 752 ops/s | 1.73× | Loro |
| 50 | Delivery p50 | 224 ms | 240 ms | 137 ms | 145 ms | 0.613× | Loro |
| 50 | Delivery p95 | 268 ms | 269 ms | 158 ms | 158 ms | 0.589× | Loro |
| 50 | Delivery p99 | 268 ms | 269 ms | 158 ms | 158 ms | 0.589× | Loro |
| 50 | Time to convergence | 268 ms | 269 ms | 158 ms | 158 ms | 0.589× | Loro |
| 50 | Operation p95 | 55.6 µs | 56.3 µs | 12.1 µs | 12.2 µs | 0.217× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 2.4 MiB | 2.4 MiB | 6.37× | Yjs |
| 50 | Peak memory | 97.6 MiB | 97.6 MiB | 124 MiB | 124 MiB | 1.26× | Yjs |
| 50 | Memory retained | 18.6 MiB | 21.3 MiB | 28.1 MiB | 28.4 MiB | 1.51× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 8.11 s | 8.13 s | 3.19 s | 3.19 s | 0.393× | Loro |
| 100 | Throughput | 123 ops/s | 132 ops/s | 314 ops/s | 321 ops/s | 2.55× | Loro |
| 100 | Delivery p50 | 1.7 s | 1.76 s | 681 ms | 684 ms | 0.401× | Loro |
| 100 | Delivery p95 | 1.83 s | 1.85 s | 777 ms | 783 ms | 0.424× | Loro |
| 100 | Delivery p99 | 1.83 s | 1.85 s | 777 ms | 783 ms | 0.424× | Loro |
| 100 | Time to convergence | 1.7 s | 1.83 s | 777 ms | 783 ms | 0.458× | Loro |
| 100 | Operation p95 | 101 µs | 102 µs | 12.3 µs | 12.9 µs | 0.122× | Loro |
| 100 | Bytes on the wire | 1.48 MiB | 1.48 MiB | 9.55 MiB | 9.55 MiB | 6.44× | Yjs |
| 100 | Peak memory | 257 MiB | 257 MiB | 388 MiB | 388 MiB | 1.51× | Yjs |
| 100 | Memory retained | 70.4 MiB | 77.2 MiB | 115 MiB | 123 MiB | 1.63× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.1 ms | 4.13 ms | 3.59 ms | 3.62 ms | 0.876× | Loro |
| 2 | Throughput | 5,850 ops/s | 5,893 ops/s | 6,678 ops/s | 6,769 ops/s | 1.14× | Loro |
| 2 | Delivery p50 | 588 µs | 608 µs | 403 µs | 428 µs | 0.685× | Loro |
| 2 | Delivery p95 | 685 µs | 717 µs | 810 µs | 814 µs | 1.18× | Yjs |
| 2 | Delivery p99 | 685 µs | 717 µs | 810 µs | 814 µs | 1.18× | Yjs |
| 2 | Time to convergence | 685 µs | 717 µs | 810 µs | 814 µs | 1.18× | Yjs |
| 2 | Operation p95 | 31.9 µs | 34.4 µs | 74.6 µs | 76.6 µs | 2.34× | Yjs |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 40.3 MiB | 40.3 MiB | 44.2 MiB | 44.2 MiB | 1.1× |  |
| 2 | Memory retained | 244 KiB | 248 KiB | 244 KiB | 288 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 53.4 ms | 54.1 ms | 40.5 ms | 41.7 ms | 0.758× | Loro |
| 10 | Throughput | 2,245 ops/s | 2,265 ops/s | 2,964 ops/s | 2,986 ops/s | 1.32× | Loro |
| 10 | Delivery p50 | 8.45 ms | 8.49 ms | 5.74 ms | 5.93 ms | 0.68× | Loro |
| 10 | Delivery p95 | 9.39 ms | 9.61 ms | 10 ms | 10.2 ms | 1.07× |  |
| 10 | Delivery p99 | 9.39 ms | 9.61 ms | 10 ms | 10.2 ms | 1.07× |  |
| 10 | Time to convergence | 9.39 ms | 9.61 ms | 10 ms | 10.2 ms | 1.07× |  |
| 10 | Operation p95 | 28 µs | 28.6 µs | 30.7 µs | 33.6 µs | 1.1× |  |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 158 KiB | 158 KiB | 2.89× | Yjs |
| 10 | Peak memory | 47.9 MiB | 47.9 MiB | 55.2 MiB | 55.2 MiB | 1.15× | Yjs |
| 10 | Memory retained | 2.5 MiB | 2.94 MiB | 3.71 MiB | 4.48 MiB | 1.49× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.34 s | 1.39 s | 979 ms | 989 ms | 0.728× | Loro |
| 50 | Throughput | 447 ops/s | 455 ops/s | 613 ops/s | 619 ops/s | 1.37× | Loro |
| 50 | Delivery p50 | 221 ms | 222 ms | 140 ms | 143 ms | 0.634× | Loro |
| 50 | Delivery p95 | 262 ms | 275 ms | 280 ms | 281 ms | 1.07× |  |
| 50 | Delivery p99 | 262 ms | 275 ms | 280 ms | 281 ms | 1.07× |  |
| 50 | Time to convergence | 262 ms | 275 ms | 280 ms | 281 ms | 1.07× |  |
| 50 | Operation p95 | 29.1 µs | 29.9 µs | 38.5 µs | 39.5 µs | 1.32× | Yjs |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | 3.75 MiB | 3.75 MiB | 3.05× | Yjs |
| 50 | Peak memory | 182 MiB | 182 MiB | 241 MiB | 241 MiB | 1.32× | Yjs |
| 50 | Memory retained | 45.2 MiB | 48.2 MiB | 67.7 MiB | 68.1 MiB | 1.5× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 9.67 s | 9.86 s | 4.77 s | 4.79 s | 0.493× | Loro |
| 100 | Throughput | 124 ops/s | 130 ops/s | 252 ops/s | 258 ops/s | 2.03× | Loro |
| 100 | Delivery p50 | 1.67 s | 1.67 s | 700 ms | 713 ms | 0.42× | Loro |
| 100 | Delivery p95 | 1.95 s | 2.06 s | 1.39 s | 1.46 s | 0.71× | Loro |
| 100 | Delivery p99 | 1.95 s | 2.06 s | 1.39 s | 1.46 s | 0.71× | Loro |
| 100 | Time to convergence | 1.95 s | 2.06 s | 1.39 s | 1.46 s | 0.71× | Loro |
| 100 | Operation p95 | 32.5 µs | 32.7 µs | 38.7 µs | 40.4 µs | 1.19× | Yjs |
| 100 | Bytes on the wire | 4.87 MiB | 4.87 MiB | 15 MiB | 15 MiB | 3.07× | Yjs |
| 100 | Peak memory | 561 MiB | 561 MiB | 798 MiB | 798 MiB | 1.42× | Yjs |
| 100 | Memory retained | 168 MiB | 176 MiB | 247 MiB | 263 MiB | 1.46× | Yjs |
