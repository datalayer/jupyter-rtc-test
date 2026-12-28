# Stress, many concurrent consumers: macos-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `bdffdad`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `bdffdad` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.10.3, loro-sync 2.2.1 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 3 min 2 s |

## How to read

- **Median** and **p95** are taken over the 3 repetitions of a cell, the warm-up left out. With 3 repetitions the p95 is the slowest one.
- Rows named p50, p95 or p99 are percentiles over the operations (or the rounds) inside one repetition; the columns then give the median and the p95 of that percentile over the repetitions.
- **Loro / Yjs** is the ratio of the two medians: under 1 means the Loro figure is the lower one.
- **Better** names a side only when the difference is larger than 10% and the spreads of the repetitions do not overlap. Empty means this run cannot tell them apart, or the row is a plain fact.
- **Result**: `correct` means every client and the server ended with the same notebook, and that notebook is the expected one. The expected one is computed from the operations the clients issued, without any CRDT: the cells that were loaded and inserted, each once, without the deleted ones, those nobody moved in their order; in each cell the characters that were there and those typed into it, each once, the initial ones in their order; the output text a kernel streamed into it; and for its execution count and each metadata key, the last value written. Where the libraries are free to choose, either choice is correct: where concurrent characters land between the others, whether a cell deleted by one client and moved by another at the same time is kept, which of two values written at once stays.
- **`did not converge`**: the replicas ended different from each other, or never agreed in the time a round may take. **`converged to another value`**: they all agree, but on a notebook that is not the expected one; what is missing or in excess follows. A timeout and an error are reported as such. Any of these is a failure, logged when it happens; the levels above a failed one are not run.
- **Measured time** is all rounds of one repetition: the edits and the wait until every replica agrees, without the time the harness itself takes to compare the replicas. **Time to convergence** is that wait for the last round. **Delivery** percentiles are over the rounds.
- **Peak memory** is of the one process that holds the server and all the clients, interpreter included: the server's share is not measured apart.

## Outcome

Levels run here: 2, 10, 50 clients. A scenario with fewer rows runs up to its own top level. Not run on this platform: 100 clients (the top level is set per platform).

| Scenario | Clients | Loro | Yjs |
|---|---|---|---|
| Every client types in the same cell | 2 | correct | correct |
| Every client types in the same cell | 10 | correct | correct |
| Every client types in the same cell | 50 | correct | correct |
| Every client edits across the notebook | 2 | correct | correct |
| Every client edits across the notebook | 10 | correct | correct |
| Every client edits across the notebook | 50 | correct | correct |
| Every client inserts cells | 2 | correct | correct |
| Every client inserts cells | 10 | correct | correct |
| Every client inserts cells | 50 | correct | correct |
| Every client deletes cells | 2 | correct | correct |
| Every client deletes cells | 10 | correct | correct |
| Every client deletes cells | 50 | correct | correct |
| Every client moves cells | 2 | correct | correct |
| Every client moves cells | 10 | correct | converged to another value: 5 duplicated cell ids |
| Every client moves cells | 50 | correct | not run: 10 clients did not pass |
| Cells are inserted and deleted while others type in them | 2 | correct | correct |
| Cells are inserted and deleted while others type in them | 10 | correct | correct |
| Cells are inserted and deleted while others type in them | 50 | correct | correct |
| Cells are moved while others edit them | 2 | correct | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 |
| Cells are moved while others edit them | 10 | correct | not run: 2 clients did not pass |
| Cells are moved while others edit them | 50 | correct | not run: 2 clients did not pass |
| Clients go offline, edit and come back together | 2 | correct | correct |
| Clients go offline, edit and come back together | 10 | correct | correct |
| Clients go offline, edit and come back together | 50 | correct | correct |
| A few clients paste while the others type, one reads late | 2 | correct | correct |
| A few clients paste while the others type, one reads late | 10 | correct | correct |
| A few clients paste while the others type, one reads late | 50 | correct | correct |
| Outputs, metadata and execution counts change while the source is typed | 2 | correct | correct |
| Outputs, metadata and execution counts change while the source is typed | 10 | correct | correct |
| Outputs, metadata and execution counts change while the source is typed | 50 | correct | correct |
| A long session: 150 rounds on one notebook | 2 | correct | correct |
| A long session: 150 rounds on one notebook | 10 | correct | correct |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.35 ms | 4.79 ms | 4.08 ms | 4.13 ms | 1.07× |  |
| 2 | Throughput | 4,597 ops/s | 4,923 ops/s | 4,896 ops/s | 4,905 ops/s | 0.939× |  |
| 2 | Delivery p50 | 763 µs | 939 µs | 746 µs | 821 µs | 1.02× |  |
| 2 | Delivery p95 | 939 µs | 982 µs | 923 µs | 942 µs | 1.02× |  |
| 2 | Delivery p99 | 939 µs | 982 µs | 923 µs | 942 µs | 1.02× |  |
| 2 | Time to convergence | 777 µs | 982 µs | 833 µs | 923 µs | 0.932× |  |
| 2 | Operation p95 | 32.4 µs | 34 µs | 14.7 µs | 17.6 µs | 2.2× | Yjs |
| 2 | Bytes on the wire | 3.43 KiB | 3.45 KiB | 963 B | 963 B | 3.65× | Yjs |
| 2 | Peak memory | 44.3 MiB | 44.3 MiB | 42.8 MiB | 42.8 MiB | 1.04× |  |
| 2 | Memory retained | 80 KiB | 96 KiB | 96 KiB | 112 KiB | 0.833× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 26.8 ms | 28.8 ms | 62.1 ms | 63.5 ms | 0.432× | Loro |
| 10 | Throughput | 3,732 ops/s | 3,945 ops/s | 1,611 ops/s | 2,159 ops/s | 2.32× | Loro |
| 10 | Delivery p50 | 4.41 ms | 4.82 ms | 10.1 ms | 10.4 ms | 0.437× | Loro |
| 10 | Delivery p95 | 6.54 ms | 8.31 ms | 15.6 ms | 16.3 ms | 0.419× | Loro |
| 10 | Delivery p99 | 6.54 ms | 8.31 ms | 15.6 ms | 16.3 ms | 0.419× | Loro |
| 10 | Time to convergence | 3.98 ms | 5.24 ms | 15.6 ms | 16.3 ms | 0.255× | Loro |
| 10 | Operation p95 | 50.2 µs | 51.1 µs | 30.5 µs | 44 µs | 1.64× | Yjs |
| 10 | Bytes on the wire | 58.2 KiB | 58.7 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 49.3 MiB | 49.3 MiB | 46 MiB | 46 MiB | 1.07× |  |
| 10 | Memory retained | 1.8 MiB | 2.14 MiB | 1.05 MiB | 1.55 MiB | 1.72× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 214 ms | 221 ms | 1.13 s | 1.14 s | 0.189× | Loro |
| 50 | Throughput | 2,334 ops/s | 2,337 ops/s | 442 ops/s | 445 ops/s | 5.28× | Loro |
| 50 | Delivery p50 | 43.2 ms | 44.3 ms | 225 ms | 225 ms | 0.192× | Loro |
| 50 | Delivery p95 | 45.5 ms | 48.1 ms | 243 ms | 248 ms | 0.187× | Loro |
| 50 | Delivery p99 | 45.5 ms | 48.1 ms | 243 ms | 248 ms | 0.187× | Loro |
| 50 | Time to convergence | 43.6 ms | 48.1 ms | 236 ms | 243 ms | 0.185× | Loro |
| 50 | Operation p95 | 18.7 µs | 35.4 µs | 47.8 µs | 54.5 µs | 0.391× | Loro |
| 50 | Bytes on the wire | 1.14 MiB | 1.14 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 157 MiB | 157 MiB | 105 MiB | 105 MiB | 1.5× | Yjs |
| 50 | Memory retained | 37.3 MiB | 45.8 MiB | 19.1 MiB | 23.8 MiB | 1.95× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.35 ms | 5.42 ms | 6.96 ms | 7.04 ms | 0.768× | Loro |
| 2 | Throughput | 4,488 ops/s | 5,951 ops/s | 3,448 ops/s | 3,500 ops/s | 1.3× | Loro |
| 2 | Delivery p50 | 685 µs | 703 µs | 1.06 ms | 1.08 ms | 0.648× | Loro |
| 2 | Delivery p95 | 1.08 ms | 1.09 ms | 1.27 ms | 1.3 ms | 0.857× | Loro |
| 2 | Delivery p99 | 1.08 ms | 1.09 ms | 1.27 ms | 1.3 ms | 0.857× | Loro |
| 2 | Time to convergence | 1.08 ms | 1.09 ms | 1.15 ms | 1.19 ms | 0.94× |  |
| 2 | Operation p95 | 40.8 µs | 47.6 µs | 36.3 µs | 56.2 µs | 1.12× |  |
| 2 | Bytes on the wire | 6.04 KiB | 6.04 KiB | 3.04 KiB | 3.04 KiB | 1.98× | Yjs |
| 2 | Peak memory | 46.5 MiB | 46.5 MiB | 43.8 MiB | 43.8 MiB | 1.06× |  |
| 2 | Memory retained | 416 KiB | 432 KiB | 256 KiB | 272 KiB | 1.62× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 30.3 ms | 38.5 ms | 55.2 ms | 56.1 ms | 0.549× | Loro |
| 10 | Throughput | 3,956 ops/s | 4,057 ops/s | 2,172 ops/s | 2,194 ops/s | 1.82× | Loro |
| 10 | Delivery p50 | 3.61 ms | 4.33 ms | 8.78 ms | 8.87 ms | 0.411× | Loro |
| 10 | Delivery p95 | 9.95 ms | 14.4 ms | 10.3 ms | 10.3 ms | 0.969× |  |
| 10 | Delivery p99 | 9.95 ms | 14.4 ms | 10.3 ms | 10.3 ms | 0.969× |  |
| 10 | Time to convergence | 9.95 ms | 14.4 ms | 9.49 ms | 10.3 ms | 1.05× |  |
| 10 | Operation p95 | 48 µs | 56.2 µs | 29.5 µs | 30.4 µs | 1.62× | Yjs |
| 10 | Bytes on the wire | 105 KiB | 106 KiB | 54.5 KiB | 54.5 KiB | 1.93× | Yjs |
| 10 | Peak memory | 59 MiB | 59 MiB | 51.7 MiB | 51.7 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.84 MiB | 4.81 MiB | 2.42 MiB | 3.2 MiB | 1.59× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 488 ms | 554 ms | 1.86 s | 2.01 s | 0.262× | Loro |
| 50 | Throughput | 1,231 ops/s | 1,336 ops/s | 323 ops/s | 343 ops/s | 3.82× | Loro |
| 50 | Delivery p50 | 56.4 ms | 59.8 ms | 294 ms | 318 ms | 0.192× | Loro |
| 50 | Delivery p95 | 197 ms | 208 ms | 336 ms | 427 ms | 0.586× | Loro |
| 50 | Delivery p99 | 197 ms | 208 ms | 336 ms | 427 ms | 0.586× | Loro |
| 50 | Time to convergence | 197 ms | 208 ms | 319 ms | 395 ms | 0.618× | Loro |
| 50 | Operation p95 | 44.3 µs | 106 µs | 43.7 µs | 106 µs | 1.01× |  |
| 50 | Bytes on the wire | 2.13 MiB | 2.16 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 338 MiB | 338 MiB | 187 MiB | 187 MiB | 1.8× | Yjs |
| 50 | Memory retained | 83.8 MiB | 119 MiB | 44.4 MiB | 51.7 MiB | 1.89× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.8 ms | 6.41 ms | 3.36 ms | 5.15 ms | 1.13× |  |
| 2 | Throughput | 2,107 ops/s | 2,129 ops/s | 2,381 ops/s | 2,477 ops/s | 0.885× |  |
| 2 | Delivery p50 | 1.37 ms | 1.71 ms | 1.35 ms | 1.94 ms | 1.01× |  |
| 2 | Delivery p95 | 1.79 ms | 3.41 ms | 1.68 ms | 2.61 ms | 1.07× |  |
| 2 | Delivery p99 | 1.79 ms | 3.41 ms | 1.68 ms | 2.61 ms | 1.07× |  |
| 2 | Time to convergence | 1.71 ms | 1.75 ms | 1.4 ms | 1.94 ms | 1.22× |  |
| 2 | Operation p95 | 241 µs | 334 µs | 155 µs | 156 µs | 1.56× | Yjs |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 48.6 MiB | 48.6 MiB | 45.3 MiB | 45.3 MiB | 1.07× |  |
| 2 | Memory retained | 672 KiB | 720 KiB | 448 KiB | 464 KiB | 1.5× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 17.6 ms | 17.8 ms | 36.7 ms | 42.6 ms | 0.479× | Loro |
| 10 | Throughput | 2,275 ops/s | 2,295 ops/s | 1,090 ops/s | 1,796 ops/s | 2.09× | Loro |
| 10 | Delivery p50 | 7.62 ms | 7.93 ms | 13.3 ms | 15.3 ms | 0.573× | Loro |
| 10 | Delivery p95 | 8.07 ms | 8.55 ms | 22.2 ms | 24.2 ms | 0.363× | Loro |
| 10 | Delivery p99 | 8.07 ms | 8.55 ms | 22.2 ms | 24.2 ms | 0.363× | Loro |
| 10 | Time to convergence | 7.62 ms | 7.93 ms | 13.3 ms | 24.2 ms | 0.573× | Loro |
| 10 | Operation p95 | 117 µs | 118 µs | 75 µs | 171 µs | 1.55× |  |
| 10 | Bytes on the wire | 84.2 KiB | 84.4 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 65.8 MiB | 65.8 MiB | 55.5 MiB | 55.5 MiB | 1.18× | Yjs |
| 10 | Memory retained | 4.92 MiB | 5.66 MiB | 3.36 MiB | 4.08 MiB | 1.47× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 316 ms | 340 ms | 587 ms | 591 ms | 0.538× | Loro |
| 50 | Throughput | 633 ops/s | 634 ops/s | 340 ops/s | 389 ops/s | 1.86× | Loro |
| 50 | Delivery p50 | 145 ms | 154 ms | 264 ms | 286 ms | 0.547× | Loro |
| 50 | Delivery p95 | 172 ms | 174 ms | 295 ms | 317 ms | 0.582× | Loro |
| 50 | Delivery p99 | 172 ms | 174 ms | 295 ms | 317 ms | 0.582× | Loro |
| 50 | Time to convergence | 172 ms | 174 ms | 295 ms | 317 ms | 0.582× | Loro |
| 50 | Operation p95 | 130 µs | 144 µs | 62.8 µs | 120 µs | 2.06× |  |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 339 MiB | 339 MiB | 206 MiB | 206 MiB | 1.64× | Yjs |
| 50 | Memory retained | 80.5 MiB | 94.3 MiB | 49.3 MiB | 56.7 MiB | 1.63× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.19 ms | 6.28 ms | 2.76 ms | 3.91 ms | 1.88× | Yjs |
| 2 | Throughput | 1,541 ops/s | 1,804 ops/s | 2,898 ops/s | 3,076 ops/s | 0.532× | Yjs |
| 2 | Delivery p50 | 1.28 ms | 1.42 ms | 1.13 ms | 1.4 ms | 1.13× |  |
| 2 | Delivery p95 | 3.58 ms | 4.46 ms | 1.54 ms | 2.41 ms | 2.33× | Yjs |
| 2 | Delivery p99 | 3.58 ms | 4.46 ms | 1.54 ms | 2.41 ms | 2.33× | Yjs |
| 2 | Time to convergence | 1.28 ms | 1.42 ms | 1.54 ms | 2.41 ms | 0.835× |  |
| 2 | Operation p95 | 100 µs | 123 µs | 28.4 µs | 32.7 µs | 3.52× | Yjs |
| 2 | Bytes on the wire | 1.83 KiB | 1.84 KiB | 243 B | 243 B | 7.69× | Yjs |
| 2 | Peak memory | 80.5 MiB | 80.5 MiB | 63.5 MiB | 63.5 MiB | 1.27× | Yjs |
| 2 | Memory retained | 5.59 MiB | 5.61 MiB | 3.06 MiB | 3.14 MiB | 1.83× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 25.5 ms | 35.1 ms | 26.1 ms | 26.9 ms | 0.978× |  |
| 10 | Throughput | 1,567 ops/s | 1,603 ops/s | 1,533 ops/s | 1,821 ops/s | 1.02× |  |
| 10 | Delivery p50 | 5.66 ms | 7.6 ms | 12 ms | 12.1 ms | 0.47× | Loro |
| 10 | Delivery p95 | 19.1 ms | 25.8 ms | 13.6 ms | 14.4 ms | 1.4× | Yjs |
| 10 | Delivery p99 | 19.1 ms | 25.8 ms | 13.6 ms | 14.4 ms | 1.4× | Yjs |
| 10 | Time to convergence | 5.66 ms | 7.6 ms | 12.1 ms | 13.6 ms | 0.468× | Loro |
| 10 | Operation p95 | 81.4 µs | 111 µs | 15.4 µs | 19.4 µs | 5.29× | Yjs |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 144 MiB | 144 MiB | 105 MiB | 105 MiB | 1.38× | Yjs |
| 10 | Memory retained | 19.5 MiB | 19.7 MiB | 15.6 MiB | 17.2 MiB | 1.26× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 183 ms | 184 ms | 461 ms | 504 ms | 0.397× | Loro |
| 50 | Throughput | 1,094 ops/s | 1,140 ops/s | 434 ops/s | 437 ops/s | 2.52× | Loro |
| 50 | Delivery p50 | 47.7 ms | 73.9 ms | 212 ms | 224 ms | 0.225× | Loro |
| 50 | Delivery p95 | 123 ms | 133 ms | 249 ms | 289 ms | 0.497× | Loro |
| 50 | Delivery p99 | 123 ms | 133 ms | 249 ms | 289 ms | 0.497× | Loro |
| 50 | Time to convergence | 47.7 ms | 73.9 ms | 212 ms | 224 ms | 0.225× | Loro |
| 50 | Operation p95 | 41.2 µs | 74.9 µs | 15.8 µs | 22.4 µs | 2.6× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 473 MiB | 473 MiB | 315 MiB | 315 MiB | 1.5× | Yjs |
| 50 | Memory retained | 103 MiB | 104 MiB | 81.3 MiB | 94.2 MiB | 1.27× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.41 ms | 2.72 ms | 3.07 ms | 4.06 ms | 0.786× | Loro |
| 2 | Throughput | 3,317 ops/s | 3,458 ops/s | 2,608 ops/s | 2,860 ops/s | 1.27× | Loro |
| 2 | Delivery p50 | 1.11 ms | 1.15 ms | 945 µs | 1.14 ms | 1.18× |  |
| 2 | Delivery p95 | 1.12 ms | 1.35 ms | 1.34 ms | 2.26 ms | 0.837× |  |
| 2 | Delivery p99 | 1.12 ms | 1.35 ms | 1.34 ms | 2.26 ms | 0.837× |  |
| 2 | Time to convergence | 1.11 ms | 1.35 ms | 945 µs | 1.14 ms | 1.18× |  |
| 2 | Operation p95 | 68.5 µs | 246 µs | 154 µs | 208 µs | 0.444× |  |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 47.8 MiB | 47.8 MiB | 45.1 MiB | 45.1 MiB | 1.06× |  |
| 2 | Memory retained | 528 KiB | 608 KiB | 432 KiB | 432 KiB | 1.22× | Yjs |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 8.1 ms | 10.3 ms | – | – | – |  |
| 10 | Throughput | 4,937 ops/s | 5,184 ops/s | – | – | – |  |
| 10 | Delivery p50 | 3.35 ms | 3.96 ms | – | – | – |  |
| 10 | Delivery p95 | 4.19 ms | 5.61 ms | – | – | – |  |
| 10 | Delivery p99 | 4.19 ms | 5.61 ms | – | – | – |  |
| 10 | Time to convergence | 3.35 ms | 5.61 ms | – | – | – |  |
| 10 | Operation p95 | 43.1 µs | 47.9 µs | – | – | – |  |
| 10 | Bytes on the wire | 30.1 KiB | 32.3 KiB | – | – | – |  |
| 10 | Peak memory | 56.6 MiB | 56.6 MiB | – | – | – |  |
| 10 | Memory retained | 2.8 MiB | 2.84 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 110 ms | 110 ms | – | – | – |  |
| 50 | Throughput | 1,816 ops/s | 2,093 ops/s | – | – | – |  |
| 50 | Delivery p50 | 48.2 ms | 50.7 ms | – | – | – |  |
| 50 | Delivery p95 | 54.7 ms | 57.1 ms | – | – | – |  |
| 50 | Delivery p99 | 54.7 ms | 57.1 ms | – | – | – |  |
| 50 | Time to convergence | 50.7 ms | 57.1 ms | – | – | – |  |
| 50 | Operation p95 | 70.5 µs | 80.3 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 615 KiB | – | – | – |  |
| 50 | Peak memory | 137 MiB | 137 MiB | – | – | – |  |
| 50 | Memory retained | 24.3 MiB | 28.3 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 21.5 ms | 22.8 ms | 14.4 ms | 18.7 ms | 1.49× | Yjs |
| 2 | Throughput | 1,118 ops/s | 1,211 ops/s | 1,665 ops/s | 2,225 ops/s | 0.671× | Yjs |
| 2 | Delivery p50 | 1.67 ms | 1.89 ms | 1.15 ms | 1.9 ms | 1.45× |  |
| 2 | Delivery p95 | 2.07 ms | 2.4 ms | 2.65 ms | 2.66 ms | 0.78× | Loro |
| 2 | Delivery p99 | 2.07 ms | 2.4 ms | 2.65 ms | 2.66 ms | 0.78× | Loro |
| 2 | Time to convergence | 1.36 ms | 2.07 ms | 2.65 ms | 2.66 ms | 0.513× |  |
| 2 | Operation p95 | 250 µs | 275 µs | 140 µs | 158 µs | 1.79× | Yjs |
| 2 | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.4× | Yjs |
| 2 | Peak memory | 46.9 MiB | 46.9 MiB | 44 MiB | 44 MiB | 1.07× |  |
| 2 | Memory retained | 496 KiB | 528 KiB | 256 KiB | 336 KiB | 1.94× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 52 ms | 53 ms | 64.1 ms | 76.6 ms | 0.811× | Loro |
| 10 | Throughput | 2,309 ops/s | 2,971 ops/s | 1,873 ops/s | 1,944 ops/s | 1.23× | Loro |
| 10 | Delivery p50 | 4.3 ms | 4.51 ms | 5.22 ms | 6.75 ms | 0.824× | Loro |
| 10 | Delivery p95 | 5.13 ms | 5.58 ms | 10.9 ms | 12.4 ms | 0.468× | Loro |
| 10 | Delivery p99 | 5.13 ms | 5.58 ms | 10.9 ms | 12.4 ms | 0.468× | Loro |
| 10 | Time to convergence | 4.49 ms | 4.67 ms | 9.35 ms | 9.46 ms | 0.48× | Loro |
| 10 | Operation p95 | 98.9 µs | 104 µs | 66.9 µs | 70.3 µs | 1.48× | Yjs |
| 10 | Bytes on the wire | 202 KiB | 202 KiB | 76.6 KiB | 76.6 KiB | 2.63× | Yjs |
| 10 | Peak memory | 65.5 MiB | 65.5 MiB | 53.1 MiB | 53.1 MiB | 1.23× | Yjs |
| 10 | Memory retained | 6.42 MiB | 6.61 MiB | 2.73 MiB | 3.91 MiB | 2.35× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 761 ms | 767 ms | 1.46 s | 1.51 s | 0.522× | Loro |
| 50 | Throughput | 789 ops/s | 884 ops/s | 412 ops/s | 419 ops/s | 1.91× | Loro |
| 50 | Delivery p50 | 65.6 ms | 66.9 ms | 117 ms | 127 ms | 0.562× | Loro |
| 50 | Delivery p95 | 90.2 ms | 109 ms | 257 ms | 271 ms | 0.351× | Loro |
| 50 | Delivery p99 | 90.2 ms | 109 ms | 257 ms | 271 ms | 0.351× | Loro |
| 50 | Time to convergence | 58.9 ms | 60.9 ms | 257 ms | 271 ms | 0.229× | Loro |
| 50 | Operation p95 | 100 µs | 114 µs | 67.1 µs | 74 µs | 1.49× | Yjs |
| 50 | Bytes on the wire | 4.28 MiB | 4.28 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 460 MiB | 460 MiB | 209 MiB | 209 MiB | 2.2× | Yjs |
| 50 | Memory retained | 132 MiB | 147 MiB | 50.5 MiB | 59.8 MiB | 2.6× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 13.1 ms | 17.5 ms | – | – | – |  |
| 2 | Throughput | 2,738 ops/s | 3,444 ops/s | – | – | – |  |
| 2 | Delivery p50 | 567 µs | 930 µs | – | – | – |  |
| 2 | Delivery p95 | 1.23 ms | 2.02 ms | – | – | – |  |
| 2 | Delivery p99 | 1.23 ms | 2.02 ms | – | – | – |  |
| 2 | Time to convergence | 868 µs | 920 µs | – | – | – |  |
| 2 | Operation p95 | 73.2 µs | 141 µs | – | – | – |  |
| 2 | Bytes on the wire | 12 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 47 MiB | 47 MiB | – | – | – |  |
| 2 | Memory retained | 496 KiB | 512 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 93.3 ms | 100 ms | – | – | – |  |
| 10 | Throughput | 1,929 ops/s | 2,271 ops/s | – | – | – |  |
| 10 | Delivery p50 | 4.5 ms | 5.05 ms | – | – | – |  |
| 10 | Delivery p95 | 8.67 ms | 8.84 ms | – | – | – |  |
| 10 | Delivery p99 | 8.67 ms | 8.84 ms | – | – | – |  |
| 10 | Time to convergence | 7.29 ms | 7.38 ms | – | – | – |  |
| 10 | Operation p95 | 133 µs | 139 µs | – | – | – |  |
| 10 | Bytes on the wire | 248 KiB | 248 KiB | – | – | – |  |
| 10 | Peak memory | 66 MiB | 66 MiB | – | – | – |  |
| 10 | Memory retained | 5.84 MiB | 7.36 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 1 s | 1.08 s | – | – | – |  |
| 50 | Throughput | 898 ops/s | 978 ops/s | – | – | – |  |
| 50 | Delivery p50 | 59.6 ms | 63.1 ms | – | – | – |  |
| 50 | Delivery p95 | 86.1 ms | 119 ms | – | – | – |  |
| 50 | Delivery p99 | 86.1 ms | 119 ms | – | – | – |  |
| 50 | Time to convergence | 74.9 ms | 86.4 ms | – | – | – |  |
| 50 | Operation p95 | 87.5 µs | 128 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.14 MiB | 5.14 MiB | – | – | – |  |
| 50 | Peak memory | 508 MiB | 508 MiB | – | – | – |  |
| 50 | Memory retained | 156 MiB | 179 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 24.4 ms | 25.4 ms | 26.8 ms | 48.4 ms | 0.912× |  |
| 2 | Throughput | 2,784 ops/s | 3,042 ops/s | 2,538 ops/s | 2,781 ops/s | 1.1× |  |
| 2 | Delivery p50 | 758 µs | 822 µs | 1.05 ms | 1.56 ms | 0.722× |  |
| 2 | Delivery p95 | 1.3 ms | 1.44 ms | 2.54 ms | 3.63 ms | 0.513× | Loro |
| 2 | Delivery p99 | 1.3 ms | 1.44 ms | 2.54 ms | 3.63 ms | 0.513× | Loro |
| 2 | Time to convergence | 862 µs | 864 µs | 1.18 ms | 3.63 ms | 0.73× | Loro |
| 2 | Operation p95 | 70.4 µs | 81 µs | 67.5 µs | 92 µs | 1.04× |  |
| 2 | Bytes on the wire | 24.4 KiB | 24.4 KiB | 13.8 KiB | 13.8 KiB | 1.77× | Yjs |
| 2 | Peak memory | 47.4 MiB | 47.4 MiB | 44.6 MiB | 44.6 MiB | 1.06× |  |
| 2 | Memory retained | 640 KiB | 672 KiB | 448 KiB | 448 KiB | 1.43× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 133 ms | 162 ms | 125 ms | 145 ms | 1.06× |  |
| 10 | Throughput | 2,552 ops/s | 3,021 ops/s | 2,712 ops/s | 2,819 ops/s | 0.941× |  |
| 10 | Delivery p50 | 3.53 ms | 4.33 ms | 5.02 ms | 5.43 ms | 0.704× | Loro |
| 10 | Delivery p95 | 6.09 ms | 6.19 ms | 11 ms | 18.4 ms | 0.553× | Loro |
| 10 | Delivery p99 | 6.09 ms | 6.19 ms | 11 ms | 18.4 ms | 0.553× | Loro |
| 10 | Time to convergence | 4.05 ms | 6.19 ms | 9.24 ms | 10.7 ms | 0.439× | Loro |
| 10 | Operation p95 | 71.6 µs | 89.2 µs | 30.5 µs | 34.8 µs | 2.35× | Yjs |
| 10 | Bytes on the wire | 288 KiB | 289 KiB | 131 KiB | 131 KiB | 2.2× | Yjs |
| 10 | Peak memory | 71 MiB | 71 MiB | 58.2 MiB | 58.2 MiB | 1.22× | Yjs |
| 10 | Memory retained | 8.59 MiB | 8.72 MiB | 4.61 MiB | 5.41 MiB | 1.86× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.95 s | 2.18 s | 2.77 s | 3.05 s | 0.705× | Loro |
| 50 | Throughput | 870 ops/s | 973 ops/s | 614 ops/s | 651 ops/s | 1.42× | Loro |
| 50 | Delivery p50 | 35.7 ms | 40.7 ms | 123 ms | 124 ms | 0.291× | Loro |
| 50 | Delivery p95 | 113 ms | 121 ms | 273 ms | 326 ms | 0.414× | Loro |
| 50 | Delivery p99 | 113 ms | 121 ms | 273 ms | 326 ms | 0.414× | Loro |
| 50 | Time to convergence | 86.1 ms | 113 ms | 257 ms | 259 ms | 0.335× | Loro |
| 50 | Operation p95 | 55.9 µs | 72.9 µs | 42.2 µs | 59 µs | 1.33× |  |
| 50 | Bytes on the wire | 5 MiB | 5.05 MiB | 2.68 MiB | 2.68 MiB | 1.87× | Yjs |
| 50 | Peak memory | 813 MiB | 813 MiB | 319 MiB | 319 MiB | 2.55× | Yjs |
| 50 | Memory retained | 248 MiB | 275 MiB | 86.2 MiB | 97.7 MiB | 2.87× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.2 ms | 28.8 ms | 28.5 ms | 29.6 ms | 0.987× |  |
| 2 | Throughput | 497 ops/s | 501 ops/s | 491 ops/s | 499 ops/s | 1.01× |  |
| 2 | Delivery p50 | 752 µs | 821 µs | 713 µs | 738 µs | 1.06× |  |
| 2 | Delivery p95 | 23.4 ms | 25.7 ms | 23.8 ms | 25.3 ms | 0.986× |  |
| 2 | Delivery p99 | 23.4 ms | 25.7 ms | 23.8 ms | 25.3 ms | 0.986× |  |
| 2 | Time to convergence | 23.4 ms | 25.7 ms | 23.8 ms | 25.3 ms | 0.986× |  |
| 2 | Operation p95 | 58.2 µs | 60.4 µs | 54.6 µs | 62.5 µs | 1.07× |  |
| 2 | Bytes on the wire | 18.9 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.03× |  |
| 2 | Peak memory | 45 MiB | 45 MiB | 42.9 MiB | 42.9 MiB | 1.05× |  |
| 2 | Memory retained | 160 KiB | 192 KiB | 80 KiB | 112 KiB | 2× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 30.8 ms | 31.6 ms | 34.6 ms | 39.1 ms | 0.891× |  |
| 10 | Throughput | 2,270 ops/s | 2,321 ops/s | 2,023 ops/s | 2,237 ops/s | 1.12× |  |
| 10 | Delivery p50 | 3.85 ms | 4.1 ms | 4.7 ms | 5.43 ms | 0.819× |  |
| 10 | Delivery p95 | 6.43 ms | 6.49 ms | 5.69 ms | 6.52 ms | 1.13× |  |
| 10 | Delivery p99 | 6.43 ms | 6.49 ms | 5.69 ms | 6.52 ms | 1.13× |  |
| 10 | Time to convergence | 6.43 ms | 6.49 ms | 5.08 ms | 5.11 ms | 1.26× | Yjs |
| 10 | Operation p95 | 59 µs | 68.3 µs | 22.5 µs | 38.2 µs | 2.63× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 141 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 52 MiB | 52 MiB | 46.1 MiB | 46.1 MiB | 1.13× | Yjs |
| 10 | Memory retained | 2.45 MiB | 2.77 MiB | 960 KiB | 1.55 MiB | 2.62× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 480 ms | 490 ms | 886 ms | 1.23 s | 0.542× | Loro |
| 50 | Throughput | 729 ops/s | 789 ops/s | 395 ops/s | 397 ops/s | 1.85× | Loro |
| 50 | Delivery p50 | 62.9 ms | 78.9 ms | 127 ms | 174 ms | 0.494× | Loro |
| 50 | Delivery p95 | 89 ms | 89.4 ms | 141 ms | 202 ms | 0.63× | Loro |
| 50 | Delivery p99 | 89 ms | 89.4 ms | 141 ms | 202 ms | 0.63× | Loro |
| 50 | Time to convergence | 50.3 ms | 51.9 ms | 137 ms | 148 ms | 0.368× | Loro |
| 50 | Operation p95 | 30 µs | 67.1 µs | 52.8 µs | 77.8 µs | 0.568× |  |
| 50 | Bytes on the wire | 3.03 MiB | 3.11 MiB | 1.75 MiB | 1.75 MiB | 1.73× | Yjs |
| 50 | Peak memory | 244 MiB | 244 MiB | 104 MiB | 104 MiB | 2.34× | Yjs |
| 50 | Memory retained | 63.8 MiB | 78.8 MiB | 17.9 MiB | 23.4 MiB | 3.57× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 12.4 ms | 15.5 ms | 9.55 ms | 9.8 ms | 1.3× |  |
| 2 | Throughput | 2,099 ops/s | 3,552 ops/s | 2,723 ops/s | 2,872 ops/s | 0.771× |  |
| 2 | Delivery p50 | 944 µs | 1.16 ms | 727 µs | 733 µs | 1.3× |  |
| 2 | Delivery p95 | 1.16 ms | 1.76 ms | 1.04 ms | 1.09 ms | 1.12× |  |
| 2 | Delivery p99 | 1.16 ms | 1.76 ms | 1.04 ms | 1.09 ms | 1.12× |  |
| 2 | Time to convergence | 1 ms | 1.17 ms | 1.04 ms | 1.09 ms | 0.965× |  |
| 2 | Operation p95 | 112 µs | 188 µs | 54.7 µs | 65.2 µs | 2.05× | Yjs |
| 2 | Bytes on the wire | 8.32 KiB | 8.53 KiB | 3.12 KiB | 3.12 KiB | 2.66× | Yjs |
| 2 | Peak memory | 46.3 MiB | 46.3 MiB | 43.8 MiB | 43.8 MiB | 1.06× |  |
| 2 | Memory retained | 400 KiB | 416 KiB | 224 KiB | 272 KiB | 1.79× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 48.8 ms | 52.4 ms | 71.5 ms | 72.6 ms | 0.683× | Loro |
| 10 | Throughput | 2,663 ops/s | 2,884 ops/s | 1,818 ops/s | 2,253 ops/s | 1.46× | Loro |
| 10 | Delivery p50 | 3.45 ms | 3.61 ms | 5.05 ms | 5.28 ms | 0.684× | Loro |
| 10 | Delivery p95 | 5.44 ms | 7.56 ms | 9.39 ms | 10.1 ms | 0.579× | Loro |
| 10 | Delivery p99 | 5.44 ms | 7.56 ms | 9.39 ms | 10.1 ms | 0.579× | Loro |
| 10 | Time to convergence | 4.18 ms | 4.46 ms | 9.39 ms | 10.1 ms | 0.445× | Loro |
| 10 | Operation p95 | 91 µs | 109 µs | 50.9 µs | 53.5 µs | 1.79× | Yjs |
| 10 | Bytes on the wire | 175 KiB | 177 KiB | 58.9 KiB | 58.9 KiB | 2.97× | Yjs |
| 10 | Peak memory | 59.7 MiB | 59.7 MiB | 52 MiB | 52 MiB | 1.15× | Yjs |
| 10 | Memory retained | 4.39 MiB | 5.42 MiB | 2.44 MiB | 3.66 MiB | 1.8× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 648 ms | 730 ms | 1.79 s | 1.83 s | 0.362× | Loro |
| 50 | Throughput | 1,002 ops/s | 1,090 ops/s | 363 ops/s | 383 ops/s | 2.76× | Loro |
| 50 | Delivery p50 | 51.4 ms | 51.9 ms | 132 ms | 132 ms | 0.39× | Loro |
| 50 | Delivery p95 | 57.3 ms | 122 ms | 293 ms | 350 ms | 0.196× | Loro |
| 50 | Delivery p99 | 57.3 ms | 122 ms | 293 ms | 350 ms | 0.196× | Loro |
| 50 | Time to convergence | 53.9 ms | 79.3 ms | 293 ms | 350 ms | 0.184× | Loro |
| 50 | Operation p95 | 88.1 µs | 88.2 µs | 50.9 µs | 87 µs | 1.73× |  |
| 50 | Bytes on the wire | 3.73 MiB | 3.74 MiB | 1.38 MiB | 1.38 MiB | 2.7× | Yjs |
| 50 | Peak memory | 410 MiB | 410 MiB | 193 MiB | 193 MiB | 2.13× | Yjs |
| 50 | Memory retained | 116 MiB | 128 MiB | 45.7 MiB | 53.9 MiB | 2.53× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 155 ms | 160 ms | 234 ms | 259 ms | 0.661× | Loro |
| 2 | Throughput | 3,883 ops/s | 4,657 ops/s | 2,566 ops/s | 2,595 ops/s | 1.51× | Loro |
| 2 | Delivery p50 | 884 µs | 916 µs | 1.44 ms | 1.56 ms | 0.612× | Loro |
| 2 | Delivery p95 | 1.26 ms | 1.47 ms | 2.15 ms | 2.31 ms | 0.585× | Loro |
| 2 | Delivery p99 | 1.54 ms | 2.44 ms | 2.51 ms | 3.08 ms | 0.615× |  |
| 2 | Delivery, first tenth of the rounds | 822 µs | 924 µs | 1.59 ms | 1.72 ms | 0.517× | Loro |
| 2 | Delivery, last tenth of the rounds | 854 µs | 895 µs | 1.47 ms | 1.8 ms | 0.583× | Loro |
| 2 | Time to convergence | 983 µs | 1.05 ms | 1.52 ms | 2.67 ms | 0.646× | Loro |
| 2 | Operation p95 | 32.9 µs | 38.1 µs | 26.6 µs | 30.1 µs | 1.23× |  |
| 2 | Bytes on the wire | 151 KiB | 151 KiB | 41.3 KiB | 41.3 KiB | 3.66× | Yjs |
| 2 | Peak memory | 51.7 MiB | 51.7 MiB | 49.1 MiB | 49.1 MiB | 1.05× |  |
| 2 | Memory retained | 1.22 MiB | 1.94 MiB | 1.28 MiB | 1.31 MiB | 0.951× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 746 ms | 755 ms | 3.35 s | 3.35 s | 0.223× | Loro |
| 10 | Throughput | 4,024 ops/s | 4,164 ops/s | 896 ops/s | 955 ops/s | 4.49× | Loro |
| 10 | Delivery p50 | 4.23 ms | 4.41 ms | 20.2 ms | 20.2 ms | 0.209× | Loro |
| 10 | Delivery p95 | 6.23 ms | 7.05 ms | 33.7 ms | 35.1 ms | 0.185× | Loro |
| 10 | Delivery p99 | 8.03 ms | 9.32 ms | 41.6 ms | 41.6 ms | 0.193× | Loro |
| 10 | Delivery, first tenth of the rounds | 4.09 ms | 4.2 ms | 15.2 ms | 15.3 ms | 0.27× | Loro |
| 10 | Delivery, last tenth of the rounds | 4.57 ms | 4.64 ms | 22.6 ms | 29.5 ms | 0.203× | Loro |
| 10 | Time to convergence | 4.72 ms | 6.03 ms | 22.6 ms | 25.8 ms | 0.209× | Loro |
| 10 | Operation p95 | 39.6 µs | 45.5 µs | 69.7 µs | 70.3 µs | 0.568× | Loro |
| 10 | Bytes on the wire | 2.26 MiB | 2.26 MiB | 739 KiB | 739 KiB | 3.13× | Yjs |
| 10 | Peak memory | 191 MiB | 191 MiB | 154 MiB | 154 MiB | 1.24× | Yjs |
| 10 | Memory retained | 41.7 MiB | 73.4 MiB | 33.6 MiB | 41.4 MiB | 1.24× |  |
