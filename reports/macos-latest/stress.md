# Stress, many concurrent consumers: macos-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-27, commit `bf68664`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `bf68664` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.1.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 3 min 31 s |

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
| 2 | Measured time | 3.85 ms | 3.92 ms | 5.67 ms | 5.89 ms | 0.68× | Loro |
| 2 | Throughput | 5,191 ops/s | 5,370 ops/s | 3,529 ops/s | 3,760 ops/s | 1.47× | Loro |
| 2 | Delivery p50 | 691 µs | 704 µs | 998 µs | 1.06 ms | 0.692× | Loro |
| 2 | Delivery p95 | 824 µs | 923 µs | 1.42 ms | 1.67 ms | 0.579× | Loro |
| 2 | Delivery p99 | 824 µs | 923 µs | 1.42 ms | 1.67 ms | 0.579× | Loro |
| 2 | Time to convergence | 654 µs | 691 µs | 911 µs | 1.67 ms | 0.719× | Loro |
| 2 | Operation p95 | 25.5 µs | 42.9 µs | 16.7 µs | 19.2 µs | 1.53× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 45.4 MiB | 45.4 MiB | 42.7 MiB | 42.7 MiB | 1.06× |  |
| 2 | Memory retained | 80 KiB | 80 KiB | 96 KiB | 112 KiB | 0.833× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 31.5 ms | 33.2 ms | 53.1 ms | 53.8 ms | 0.594× | Loro |
| 10 | Throughput | 3,173 ops/s | 3,220 ops/s | 1,885 ops/s | 1,906 ops/s | 1.68× | Loro |
| 10 | Delivery p50 | 5.96 ms | 6.76 ms | 9.69 ms | 10.1 ms | 0.614× | Loro |
| 10 | Delivery p95 | 6.98 ms | 7.01 ms | 11.8 ms | 12.7 ms | 0.594× | Loro |
| 10 | Delivery p99 | 6.98 ms | 7.01 ms | 11.8 ms | 12.7 ms | 0.594× | Loro |
| 10 | Time to convergence | 5.96 ms | 6.8 ms | 9.47 ms | 11.4 ms | 0.629× | Loro |
| 10 | Operation p95 | 24.6 µs | 24.9 µs | 20.3 µs | 27.8 µs | 1.21× |  |
| 10 | Bytes on the wire | 101 KiB | 102 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 50.1 MiB | 50.1 MiB | 46 MiB | 46 MiB | 1.09× |  |
| 10 | Memory retained | 1.5 MiB | 2.14 MiB | 1.02 MiB | 1.53 MiB | 1.48× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 771 ms | 800 ms | 1.19 s | 1.27 s | 0.649× | Loro |
| 50 | Throughput | 648 ops/s | 751 ops/s | 421 ops/s | 491 ops/s | 1.54× | Loro |
| 50 | Delivery p50 | 146 ms | 170 ms | 233 ms | 258 ms | 0.627× | Loro |
| 50 | Delivery p95 | 185 ms | 201 ms | 249 ms | 271 ms | 0.745× | Loro |
| 50 | Delivery p99 | 185 ms | 201 ms | 249 ms | 271 ms | 0.745× | Loro |
| 50 | Time to convergence | 155 ms | 182 ms | 219 ms | 255 ms | 0.706× | Loro |
| 50 | Operation p95 | 14 µs | 16.3 µs | 40.4 µs | 55.5 µs | 0.346× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 140 MiB | 140 MiB | 105 MiB | 105 MiB | 1.33× | Yjs |
| 50 | Memory retained | 29.9 MiB | 34.8 MiB | 19.1 MiB | 23.6 MiB | 1.57× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.63 ms | 4.86 ms | 5.3 ms | 5.91 ms | 0.875× | Loro |
| 2 | Throughput | 5,179 ops/s | 5,608 ops/s | 4,532 ops/s | 4,532 ops/s | 1.14× | Loro |
| 2 | Delivery p50 | 620 µs | 635 µs | 814 µs | 814 µs | 0.763× | Loro |
| 2 | Delivery p95 | 951 µs | 990 µs | 944 µs | 1.28 ms | 1.01× |  |
| 2 | Delivery p99 | 951 µs | 990 µs | 944 µs | 1.28 ms | 1.01× |  |
| 2 | Time to convergence | 943 µs | 990 µs | 944 µs | 977 µs | 0.999× |  |
| 2 | Operation p95 | 55.4 µs | 65 µs | 27.6 µs | 33.2 µs | 2× | Yjs |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 47.2 MiB | 47.2 MiB | 43.8 MiB | 43.8 MiB | 1.08× |  |
| 2 | Memory retained | 288 KiB | 416 KiB | 256 KiB | 288 KiB | 1.12× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 41.4 ms | 43.5 ms | 49.9 ms | 49.9 ms | 0.83× | Loro |
| 10 | Throughput | 2,899 ops/s | 2,969 ops/s | 2,406 ops/s | 2,517 ops/s | 1.2× | Loro |
| 10 | Delivery p50 | 5.74 ms | 6.17 ms | 7.67 ms | 8.03 ms | 0.748× | Loro |
| 10 | Delivery p95 | 9.75 ms | 10.1 ms | 8.62 ms | 9.66 ms | 1.13× | Yjs |
| 10 | Delivery p99 | 9.75 ms | 10.1 ms | 8.62 ms | 9.66 ms | 1.13× | Yjs |
| 10 | Time to convergence | 9.75 ms | 10.1 ms | 8.62 ms | 9.66 ms | 1.13× | Yjs |
| 10 | Operation p95 | 33.4 µs | 33.5 µs | 23.3 µs | 25.5 µs | 1.43× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 58.3 MiB | 58.3 MiB | 51.5 MiB | 51.5 MiB | 1.13× | Yjs |
| 10 | Memory retained | 3.72 MiB | 4.52 MiB | 2.44 MiB | 3.08 MiB | 1.53× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.35 s | 1.48 s | 1.24 s | 1.65 s | 1.09× |  |
| 50 | Throughput | 444 ops/s | 447 ops/s | 483 ops/s | 508 ops/s | 0.921× |  |
| 50 | Delivery p50 | 182 ms | 203 ms | 194 ms | 268 ms | 0.939× |  |
| 50 | Delivery p95 | 412 ms | 428 ms | 275 ms | 327 ms | 1.5× | Yjs |
| 50 | Delivery p99 | 412 ms | 428 ms | 275 ms | 327 ms | 1.5× | Yjs |
| 50 | Time to convergence | 412 ms | 428 ms | 275 ms | 310 ms | 1.5× | Yjs |
| 50 | Operation p95 | 48.3 µs | 60.4 µs | 27.1 µs | 31 µs | 1.78× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.84 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 284 MiB | 284 MiB | 187 MiB | 187 MiB | 1.52× | Yjs |
| 50 | Memory retained | 82.1 MiB | 83.9 MiB | 44.4 MiB | 51.2 MiB | 1.85× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.85 ms | 7.27 ms | 2.6 ms | 4.81 ms | 1.86× |  |
| 2 | Throughput | 1,651 ops/s | 2,436 ops/s | 3,078 ops/s | 3,252 ops/s | 0.536× |  |
| 2 | Delivery p50 | 1.37 ms | 1.53 ms | 1.1 ms | 1.98 ms | 1.25× |  |
| 2 | Delivery p95 | 2.75 ms | 5.28 ms | 1.2 ms | 2.31 ms | 2.29× |  |
| 2 | Delivery p99 | 2.75 ms | 5.28 ms | 1.2 ms | 2.31 ms | 2.29× |  |
| 2 | Time to convergence | 1.41 ms | 1.53 ms | 1.1 ms | 1.98 ms | 1.29× |  |
| 2 | Operation p95 | 220 µs | 336 µs | 104 µs | 170 µs | 2.12× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 49.2 MiB | 49.2 MiB | 45.2 MiB | 45.2 MiB | 1.09× |  |
| 2 | Memory retained | 640 KiB | 672 KiB | 432 KiB | 464 KiB | 1.48× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 29.6 ms | 35.5 ms | 26.7 ms | 31.1 ms | 1.11× |  |
| 10 | Throughput | 1,351 ops/s | 1,358 ops/s | 1,497 ops/s | 1,795 ops/s | 0.902× |  |
| 10 | Delivery p50 | 13.6 ms | 14.4 ms | 10.5 ms | 12.2 ms | 1.3× | Yjs |
| 10 | Delivery p95 | 14 ms | 17.5 ms | 13.4 ms | 19.8 ms | 1.05× |  |
| 10 | Delivery p99 | 14 ms | 17.5 ms | 13.4 ms | 19.8 ms | 1.05× |  |
| 10 | Time to convergence | 14 ms | 14.4 ms | 10.6 ms | 12.2 ms | 1.33× | Yjs |
| 10 | Operation p95 | 170 µs | 252 µs | 66.9 µs | 79.8 µs | 2.53× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 111 KiB | 72.7 KiB | 72.7 KiB | 1.52× | Yjs |
| 10 | Peak memory | 62.6 MiB | 62.6 MiB | 55.6 MiB | 55.6 MiB | 1.13× | Yjs |
| 10 | Memory retained | 4.64 MiB | 5.2 MiB | 3.39 MiB | 4.03 MiB | 1.37× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 711 ms | 1.08 s | 629 ms | 825 ms | 1.13× |  |
| 50 | Throughput | 281 ops/s | 285 ops/s | 318 ops/s | 330 ops/s | 0.884× |  |
| 50 | Delivery p50 | 294 ms | 435 ms | 310 ms | 369 ms | 0.95× |  |
| 50 | Delivery p95 | 408 ms | 623 ms | 312 ms | 447 ms | 1.31× |  |
| 50 | Delivery p99 | 408 ms | 623 ms | 312 ms | 447 ms | 1.31× |  |
| 50 | Time to convergence | 408 ms | 623 ms | 310 ms | 447 ms | 1.32× |  |
| 50 | Operation p95 | 95.8 µs | 206 µs | 75.5 µs | 115 µs | 1.27× |  |
| 50 | Bytes on the wire | 2.72 MiB | 2.72 MiB | 1.65 MiB | 1.65 MiB | 1.65× | Yjs |
| 50 | Peak memory | 287 MiB | 287 MiB | 206 MiB | 206 MiB | 1.39× | Yjs |
| 50 | Memory retained | 74 MiB | 85.3 MiB | 49.2 MiB | 56.6 MiB | 1.5× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.21 ms | 6.24 ms | 3.62 ms | 5.34 ms | 1.71× | Yjs |
| 2 | Throughput | 1,289 ops/s | 1,313 ops/s | 2,208 ops/s | 3,192 ops/s | 0.584× | Yjs |
| 2 | Delivery p50 | 1.35 ms | 1.55 ms | 1.37 ms | 2.07 ms | 0.983× |  |
| 2 | Delivery p95 | 4.41 ms | 4.72 ms | 2.14 ms | 2.92 ms | 2.06× | Yjs |
| 2 | Delivery p99 | 4.41 ms | 4.72 ms | 2.14 ms | 2.92 ms | 2.06× | Yjs |
| 2 | Time to convergence | 1.35 ms | 1.55 ms | 1.37 ms | 2.07 ms | 0.983× |  |
| 2 | Operation p95 | 165 µs | 176 µs | 29.1 µs | 189 µs | 5.66× |  |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 73.3 MiB | 73.3 MiB | 63.4 MiB | 63.4 MiB | 1.16× | Yjs |
| 2 | Memory retained | 4.64 MiB | 4.7 MiB | 3.11 MiB | 3.12 MiB | 1.49× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 46.2 ms | 51.4 ms | 34.1 ms | 36.5 ms | 1.36× | Yjs |
| 10 | Throughput | 866 ops/s | 956 ops/s | 1,173 ops/s | 1,174 ops/s | 0.738× | Yjs |
| 10 | Delivery p50 | 10.8 ms | 10.9 ms | 15.1 ms | 17.3 ms | 0.714× | Loro |
| 10 | Delivery p95 | 34.7 ms | 39.4 ms | 18.7 ms | 20.6 ms | 1.85× | Yjs |
| 10 | Delivery p99 | 34.7 ms | 39.4 ms | 18.7 ms | 20.6 ms | 1.85× | Yjs |
| 10 | Time to convergence | 10.8 ms | 10.9 ms | 18.7 ms | 20.6 ms | 0.576× | Loro |
| 10 | Operation p95 | 48.9 µs | 91.5 µs | 27.4 µs | 69.3 µs | 1.78× |  |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 126 MiB | 126 MiB | 104 MiB | 104 MiB | 1.21× | Yjs |
| 10 | Memory retained | 20.4 MiB | 20.5 MiB | 15.5 MiB | 17.3 MiB | 1.32× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 548 ms | 596 ms | 640 ms | 641 ms | 0.855× |  |
| 50 | Throughput | 365 ops/s | 495 ops/s | 312 ops/s | 336 ops/s | 1.17× |  |
| 50 | Delivery p50 | 259 ms | 273 ms | 296 ms | 296 ms | 0.875× | Loro |
| 50 | Delivery p95 | 283 ms | 318 ms | 341 ms | 342 ms | 0.828× |  |
| 50 | Delivery p99 | 283 ms | 318 ms | 341 ms | 342 ms | 0.828× |  |
| 50 | Time to convergence | 259 ms | 273 ms | 341 ms | 342 ms | 0.759× | Loro |
| 50 | Operation p95 | 96.2 µs | 103 µs | 38.1 µs | 45.4 µs | 2.52× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 405 MiB | 405 MiB | 315 MiB | 315 MiB | 1.28× | Yjs |
| 50 | Memory retained | 109 MiB | 114 MiB | 81.3 MiB | 94.2 MiB | 1.34× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.73 ms | 6.17 ms | 6.03 ms | 7.58 ms | 0.951× |  |
| 2 | Throughput | 1,395 ops/s | 2,230 ops/s | 1,327 ops/s | 1,572 ops/s | 1.05× |  |
| 2 | Delivery p50 | 2.37 ms | 2.54 ms | 1.95 ms | 2.6 ms | 1.21× |  |
| 2 | Delivery p95 | 2.85 ms | 2.9 ms | 3.13 ms | 3.41 ms | 0.91× |  |
| 2 | Delivery p99 | 2.85 ms | 2.9 ms | 3.13 ms | 3.41 ms | 0.91× |  |
| 2 | Time to convergence | 2.37 ms | 2.54 ms | 3.13 ms | 3.41 ms | 0.757× |  |
| 2 | Operation p95 | 295 µs | 543 µs | 291 µs | 292 µs | 1.01× |  |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 48.2 MiB | 48.2 MiB | 45.2 MiB | 45.2 MiB | 1.07× |  |
| 2 | Memory retained | 480 KiB | 512 KiB | 448 KiB | 480 KiB | 1.07× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 27.1 ms | 28.6 ms | – | – | – |  |
| 10 | Throughput | 1,476 ops/s | 2,142 ops/s | – | – | – |  |
| 10 | Delivery p50 | 10.7 ms | 11.4 ms | – | – | – |  |
| 10 | Delivery p95 | 15.8 ms | 15.9 ms | – | – | – |  |
| 10 | Delivery p99 | 15.8 ms | 15.9 ms | – | – | – |  |
| 10 | Time to convergence | 10.7 ms | 15.9 ms | – | – | – |  |
| 10 | Operation p95 | 39.4 µs | 101 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.8 KiB | 48.8 KiB | – | – | – |  |
| 10 | Peak memory | 55.2 MiB | 55.2 MiB | – | – | – |  |
| 10 | Memory retained | 2.64 MiB | 2.83 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 350 ms | 367 ms | – | – | – |  |
| 50 | Throughput | 571 ops/s | 594 ops/s | – | – | – |  |
| 50 | Delivery p50 | 159 ms | 166 ms | – | – | – |  |
| 50 | Delivery p95 | 191 ms | 205 ms | – | – | – |  |
| 50 | Delivery p99 | 191 ms | 205 ms | – | – | – |  |
| 50 | Time to convergence | 191 ms | 205 ms | – | – | – |  |
| 50 | Operation p95 | 44.7 µs | 55.2 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.16 MiB | 1.16 MiB | – | – | – |  |
| 50 | Peak memory | 113 MiB | 113 MiB | – | – | – |  |
| 50 | Memory retained | 21 MiB | 24.2 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 14.1 ms | 15.6 ms | 22.2 ms | 25.2 ms | 0.634× |  |
| 2 | Throughput | 1,708 ops/s | 1,768 ops/s | 1,083 ops/s | 1,598 ops/s | 1.58× |  |
| 2 | Delivery p50 | 943 µs | 957 µs | 1.48 ms | 1.71 ms | 0.639× | Loro |
| 2 | Delivery p95 | 2 ms | 2.32 ms | 3.96 ms | 6.3 ms | 0.504× | Loro |
| 2 | Delivery p99 | 2 ms | 2.32 ms | 3.96 ms | 6.3 ms | 0.504× | Loro |
| 2 | Time to convergence | 825 µs | 903 µs | 2.8 ms | 3.18 ms | 0.294× | Loro |
| 2 | Operation p95 | 188 µs | 229 µs | 178 µs | 182 µs | 1.06× |  |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 47.5 MiB | 47.5 MiB | 44 MiB | 44 MiB | 1.08× |  |
| 2 | Memory retained | 448 KiB | 448 KiB | 272 KiB | 288 KiB | 1.65× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 97.2 ms | 106 ms | 94.4 ms | 111 ms | 1.03× |  |
| 10 | Throughput | 1,235 ops/s | 1,380 ops/s | 1,272 ops/s | 1,462 ops/s | 0.971× |  |
| 10 | Delivery p50 | 7.84 ms | 8.41 ms | 7.96 ms | 8.71 ms | 0.985× |  |
| 10 | Delivery p95 | 11.8 ms | 14.1 ms | 15.8 ms | 18.5 ms | 0.747× |  |
| 10 | Delivery p99 | 11.8 ms | 14.1 ms | 15.8 ms | 18.5 ms | 0.747× |  |
| 10 | Time to convergence | 11.8 ms | 12.3 ms | 15.2 ms | 15.8 ms | 0.779× | Loro |
| 10 | Operation p95 | 144 µs | 188 µs | 71.5 µs | 153 µs | 2.02× |  |
| 10 | Bytes on the wire | 211 KiB | 212 KiB | 76.6 KiB | 76.6 KiB | 2.75× | Yjs |
| 10 | Peak memory | 65.2 MiB | 65.2 MiB | 52.8 MiB | 52.8 MiB | 1.23× | Yjs |
| 10 | Memory retained | 5.56 MiB | 7.38 MiB | 2.67 MiB | 3.73 MiB | 2.08× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.21 s | 2.25 s | 1.38 s | 1.58 s | 1.6× | Yjs |
| 50 | Throughput | 271 ops/s | 275 ops/s | 434 ops/s | 458 ops/s | 0.626× | Yjs |
| 50 | Delivery p50 | 196 ms | 212 ms | 114 ms | 138 ms | 1.73× | Yjs |
| 50 | Delivery p95 | 280 ms | 354 ms | 248 ms | 250 ms | 1.13× | Yjs |
| 50 | Delivery p99 | 280 ms | 354 ms | 248 ms | 250 ms | 1.13× | Yjs |
| 50 | Time to convergence | 280 ms | 354 ms | 248 ms | 250 ms | 1.13× |  |
| 50 | Operation p95 | 103 µs | 109 µs | 48.3 µs | 51.5 µs | 2.14× | Yjs |
| 50 | Bytes on the wire | 4.97 MiB | 4.97 MiB | 1.74 MiB | 1.74 MiB | 2.86× | Yjs |
| 50 | Peak memory | 409 MiB | 409 MiB | 208 MiB | 208 MiB | 1.97× | Yjs |
| 50 | Memory retained | 120 MiB | 132 MiB | 50.6 MiB | 58.4 MiB | 2.37× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 13.5 ms | 25.8 ms | – | – | – |  |
| 2 | Throughput | 2,665 ops/s | 3,303 ops/s | – | – | – |  |
| 2 | Delivery p50 | 735 µs | 1.41 ms | – | – | – |  |
| 2 | Delivery p95 | 949 µs | 2.57 ms | – | – | – |  |
| 2 | Delivery p99 | 949 µs | 2.57 ms | – | – | – |  |
| 2 | Time to convergence | 850 µs | 1.19 ms | – | – | – |  |
| 2 | Operation p95 | 81.1 µs | 109 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 47.5 MiB | 47.5 MiB | – | – | – |  |
| 2 | Memory retained | 384 KiB | 464 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 119 ms | 134 ms | – | – | – |  |
| 10 | Throughput | 1,508 ops/s | 1,624 ops/s | – | – | – |  |
| 10 | Delivery p50 | 6.06 ms | 6.39 ms | – | – | – |  |
| 10 | Delivery p95 | 12.4 ms | 13 ms | – | – | – |  |
| 10 | Delivery p99 | 12.4 ms | 13 ms | – | – | – |  |
| 10 | Time to convergence | 10.5 ms | 13 ms | – | – | – |  |
| 10 | Operation p95 | 85.5 µs | 105 µs | – | – | – |  |
| 10 | Bytes on the wire | 267 KiB | 267 KiB | – | – | – |  |
| 10 | Peak memory | 65.9 MiB | 65.9 MiB | – | – | – |  |
| 10 | Memory retained | 5.69 MiB | 7.67 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 3.25 s | 4.08 s | – | – | – |  |
| 50 | Throughput | 277 ops/s | 315 ops/s | – | – | – |  |
| 50 | Delivery p50 | 189 ms | 256 ms | – | – | – |  |
| 50 | Delivery p95 | 361 ms | 386 ms | – | – | – |  |
| 50 | Delivery p99 | 361 ms | 386 ms | – | – | – |  |
| 50 | Time to convergence | 300 ms | 361 ms | – | – | – |  |
| 50 | Operation p95 | 68.1 µs | 85.5 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.14 MiB | 6.26 MiB | – | – | – |  |
| 50 | Peak memory | 456 MiB | 456 MiB | – | – | – |  |
| 50 | Memory retained | 140 MiB | 141 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 22.1 ms | 40 ms | 18.7 ms | 21.3 ms | 1.18× | Yjs |
| 2 | Throughput | 3,078 ops/s | 3,097 ops/s | 3,628 ops/s | 3,698 ops/s | 0.848× | Yjs |
| 2 | Delivery p50 | 634 µs | 1.04 ms | 647 µs | 707 µs | 0.98× |  |
| 2 | Delivery p95 | 1.23 ms | 2.42 ms | 1.02 ms | 1.09 ms | 1.2× |  |
| 2 | Delivery p99 | 1.23 ms | 2.42 ms | 1.02 ms | 1.09 ms | 1.2× |  |
| 2 | Time to convergence | 823 µs | 1.32 ms | 841 µs | 875 µs | 0.978× |  |
| 2 | Operation p95 | 91.9 µs | 163 µs | 39.7 µs | 43.7 µs | 2.32× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 47.8 MiB | 47.8 MiB | 44.6 MiB | 44.6 MiB | 1.07× |  |
| 2 | Memory retained | 512 KiB | 624 KiB | 464 KiB | 480 KiB | 1.1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 155 ms | 198 ms | 120 ms | 124 ms | 1.29× | Yjs |
| 10 | Throughput | 2,192 ops/s | 2,309 ops/s | 2,836 ops/s | 2,907 ops/s | 0.773× | Yjs |
| 10 | Delivery p50 | 4.29 ms | 5.2 ms | 4.92 ms | 4.98 ms | 0.873× |  |
| 10 | Delivery p95 | 10 ms | 16.1 ms | 9.32 ms | 9.49 ms | 1.07× |  |
| 10 | Delivery p99 | 10 ms | 16.1 ms | 9.32 ms | 9.49 ms | 1.07× |  |
| 10 | Time to convergence | 9.75 ms | 12.5 ms | 9.32 ms | 9.49 ms | 1.05× |  |
| 10 | Operation p95 | 48 µs | 96.4 µs | 27.2 µs | 31.6 µs | 1.76× | Yjs |
| 10 | Bytes on the wire | 345 KiB | 345 KiB | 131 KiB | 131 KiB | 2.63× | Yjs |
| 10 | Peak memory | 70.5 MiB | 70.5 MiB | 58.1 MiB | 58.1 MiB | 1.21× | Yjs |
| 10 | Memory retained | 7.22 MiB | 9.2 MiB | 4.56 MiB | 5.25 MiB | 1.58× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.01 s | 3.68 s | 2.64 s | 2.66 s | 1.14× | Yjs |
| 50 | Throughput | 565 ops/s | 573 ops/s | 644 ops/s | 753 ops/s | 0.877× | Yjs |
| 50 | Delivery p50 | 87.7 ms | 102 ms | 114 ms | 117 ms | 0.766× |  |
| 50 | Delivery p95 | 296 ms | 328 ms | 253 ms | 270 ms | 1.17× |  |
| 50 | Delivery p99 | 296 ms | 328 ms | 253 ms | 270 ms | 1.17× |  |
| 50 | Time to convergence | 296 ms | 321 ms | 237 ms | 241 ms | 1.25× | Yjs |
| 50 | Operation p95 | 36.3 µs | 38.6 µs | 40.1 µs | 55.9 µs | 0.906× |  |
| 50 | Bytes on the wire | 6.98 MiB | 7.03 MiB | 2.68 MiB | 2.68 MiB | 2.61× | Yjs |
| 50 | Peak memory | 511 MiB | 511 MiB | 319 MiB | 319 MiB | 1.6× | Yjs |
| 50 | Memory retained | 150 MiB | 165 MiB | 86.4 MiB | 97.5 MiB | 1.73× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.9 ms | 29.6 ms | 28.5 ms | 28.7 ms | 1.01× |  |
| 2 | Throughput | 485 ops/s | 497 ops/s | 492 ops/s | 496 ops/s | 0.987× |  |
| 2 | Delivery p50 | 715 µs | 830 µs | 579 µs | 587 µs | 1.23× | Yjs |
| 2 | Delivery p95 | 24.5 ms | 24.7 ms | 24.9 ms | 25.4 ms | 0.982× |  |
| 2 | Delivery p99 | 24.5 ms | 24.7 ms | 24.9 ms | 25.4 ms | 0.982× |  |
| 2 | Time to convergence | 24.5 ms | 24.7 ms | 24.9 ms | 25.4 ms | 0.982× |  |
| 2 | Operation p95 | 103 µs | 109 µs | 26.4 µs | 30.1 µs | 3.9× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.781× | Loro |
| 2 | Peak memory | 45.8 MiB | 45.8 MiB | 42.9 MiB | 42.9 MiB | 1.07× |  |
| 2 | Memory retained | 96 KiB | 112 KiB | 96 KiB | 192 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 52.3 ms | 54.1 ms | 32 ms | 32.7 ms | 1.63× | Yjs |
| 10 | Throughput | 1,340 ops/s | 1,629 ops/s | 2,188 ops/s | 2,351 ops/s | 0.612× | Yjs |
| 10 | Delivery p50 | 6.35 ms | 7.92 ms | 4.31 ms | 4.37 ms | 1.47× | Yjs |
| 10 | Delivery p95 | 9.71 ms | 11.9 ms | 5.01 ms | 5.89 ms | 1.94× | Yjs |
| 10 | Delivery p99 | 9.71 ms | 11.9 ms | 5.01 ms | 5.89 ms | 1.94× | Yjs |
| 10 | Time to convergence | 6.28 ms | 7.28 ms | 5.01 ms | 5.89 ms | 1.25× | Yjs |
| 10 | Operation p95 | 46.5 µs | 64.6 µs | 19.1 µs | 19.8 µs | 2.43× | Yjs |
| 10 | Bytes on the wire | 141 KiB | 141 KiB | 77.2 KiB | 77.2 KiB | 1.82× | Yjs |
| 10 | Peak memory | 52 MiB | 52 MiB | 45.8 MiB | 45.8 MiB | 1.14× | Yjs |
| 10 | Memory retained | 2.06 MiB | 2.72 MiB | 912 KiB | 1.39 MiB | 2.32× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.11 s | 2.29 s | 780 ms | 833 ms | 2.71× | Yjs |
| 50 | Throughput | 166 ops/s | 182 ops/s | 449 ops/s | 454 ops/s | 0.369× | Yjs |
| 50 | Delivery p50 | 243 ms | 265 ms | 110 ms | 115 ms | 2.22× | Yjs |
| 50 | Delivery p95 | 598 ms | 607 ms | 135 ms | 144 ms | 4.44× | Yjs |
| 50 | Delivery p99 | 598 ms | 607 ms | 135 ms | 144 ms | 4.44× | Yjs |
| 50 | Time to convergence | 598 ms | 607 ms | 113 ms | 113 ms | 5.31× | Yjs |
| 50 | Operation p95 | 27.9 µs | 30.7 µs | 29.5 µs | 32.2 µs | 0.946× |  |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 169 MiB | 169 MiB | 104 MiB | 104 MiB | 1.63× | Yjs |
| 50 | Memory retained | 34.9 MiB | 51.9 MiB | 17.8 MiB | 23.3 MiB | 1.96× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.82 ms | 6.97 ms | 7.29 ms | 7.32 ms | 0.934× |  |
| 2 | Throughput | 3,815 ops/s | 3,836 ops/s | 3,565 ops/s | 3,755 ops/s | 1.07× |  |
| 2 | Delivery p50 | 494 µs | 514 µs | 540 µs | 555 µs | 0.915× |  |
| 2 | Delivery p95 | 677 µs | 733 µs | 839 µs | 865 µs | 0.807× | Loro |
| 2 | Delivery p99 | 677 µs | 733 µs | 839 µs | 865 µs | 0.807× | Loro |
| 2 | Time to convergence | 670 µs | 733 µs | 839 µs | 865 µs | 0.799× | Loro |
| 2 | Operation p95 | 61 µs | 66.1 µs | 38.2 µs | 46 µs | 1.6× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 46.8 MiB | 46.8 MiB | 43.7 MiB | 43.7 MiB | 1.07× |  |
| 2 | Memory retained | 256 KiB | 272 KiB | 224 KiB | 288 KiB | 1.14× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 54.6 ms | 55.1 ms | 58.3 ms | 59.2 ms | 0.935× |  |
| 10 | Throughput | 2,383 ops/s | 2,443 ops/s | 2,229 ops/s | 2,268 ops/s | 1.07× |  |
| 10 | Delivery p50 | 3.8 ms | 3.95 ms | 4.41 ms | 4.51 ms | 0.86× | Loro |
| 10 | Delivery p95 | 7.25 ms | 7.72 ms | 7.88 ms | 7.92 ms | 0.92× |  |
| 10 | Delivery p99 | 7.25 ms | 7.72 ms | 7.88 ms | 7.92 ms | 0.92× |  |
| 10 | Time to convergence | 7.25 ms | 7.72 ms | 7.88 ms | 7.92 ms | 0.92× |  |
| 10 | Operation p95 | 62.8 µs | 68.8 µs | 40.5 µs | 41.2 µs | 1.55× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 189 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 59.9 MiB | 59.9 MiB | 51.8 MiB | 51.8 MiB | 1.16× | Yjs |
| 10 | Memory retained | 4.52 MiB | 4.94 MiB | 2.39 MiB | 3.47 MiB | 1.89× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.49 s | 1.63 s | 1.61 s | 1.72 s | 0.928× |  |
| 50 | Throughput | 435 ops/s | 450 ops/s | 404 ops/s | 440 ops/s | 1.08× |  |
| 50 | Delivery p50 | 107 ms | 109 ms | 122 ms | 127 ms | 0.881× | Loro |
| 50 | Delivery p95 | 294 ms | 331 ms | 236 ms | 268 ms | 1.25× | Yjs |
| 50 | Delivery p99 | 294 ms | 331 ms | 236 ms | 268 ms | 1.25× | Yjs |
| 50 | Time to convergence | 294 ms | 331 ms | 236 ms | 268 ms | 1.25× | Yjs |
| 50 | Operation p95 | 78 µs | 83.8 µs | 44.3 µs | 50.8 µs | 1.76× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.48 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 283 MiB | 283 MiB | 192 MiB | 192 MiB | 1.47× | Yjs |
| 50 | Memory retained | 74.5 MiB | 84.6 MiB | 45.7 MiB | 53.1 MiB | 1.63× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 149 ms | 155 ms | 245 ms | 300 ms | 0.607× | Loro |
| 2 | Throughput | 4,037 ops/s | 4,105 ops/s | 2,449 ops/s | 2,505 ops/s | 1.65× | Loro |
| 2 | Delivery p50 | 922 µs | 939 µs | 1.53 ms | 1.75 ms | 0.601× | Loro |
| 2 | Delivery p95 | 1.41 ms | 1.41 ms | 2.16 ms | 3.19 ms | 0.65× | Loro |
| 2 | Delivery p99 | 1.8 ms | 2.05 ms | 2.59 ms | 4.1 ms | 0.697× | Loro |
| 2 | Delivery, first tenth of the rounds | 850 µs | 927 µs | 1.56 ms | 2.51 ms | 0.545× | Loro |
| 2 | Delivery, last tenth of the rounds | 944 µs | 955 µs | 1.41 ms | 1.43 ms | 0.669× | Loro |
| 2 | Time to convergence | 913 µs | 975 µs | 1.46 ms | 1.79 ms | 0.625× | Loro |
| 2 | Operation p95 | 19 µs | 20.3 µs | 25.7 µs | 38.5 µs | 0.741× | Loro |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 49.4 MiB | 49.4 MiB | 49 MiB | 49 MiB | 1.01× |  |
| 2 | Memory retained | 816 KiB | 832 KiB | 1.31 MiB | 1.33 MiB | 0.607× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 2.8 s | 2.92 s | 3.06 s | 3.26 s | 0.914× |  |
| 10 | Throughput | 1,073 ops/s | 1,115 ops/s | 981 ops/s | 1,006 ops/s | 1.09× |  |
| 10 | Delivery p50 | 18.6 ms | 19.3 ms | 19.1 ms | 20 ms | 0.974× |  |
| 10 | Delivery p95 | 26.8 ms | 27.3 ms | 29.2 ms | 29.3 ms | 0.918× |  |
| 10 | Delivery p99 | 28.3 ms | 29.7 ms | 33.9 ms | 35.7 ms | 0.836× | Loro |
| 10 | Delivery, first tenth of the rounds | 9.89 ms | 11 ms | 15.8 ms | 20.2 ms | 0.624× | Loro |
| 10 | Delivery, last tenth of the rounds | 25.6 ms | 27.3 ms | 21.1 ms | 22.7 ms | 1.22× | Yjs |
| 10 | Time to convergence | 29.5 ms | 32.7 ms | 21.1 ms | 33.9 ms | 1.4× |  |
| 10 | Operation p95 | 28.1 µs | 30.8 µs | 68.2 µs | 72.3 µs | 0.412× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 159 MiB | 159 MiB | 154 MiB | 154 MiB | 1.03× |  |
| 10 | Memory retained | 29.9 MiB | 50.6 MiB | 33.1 MiB | 41.3 MiB | 0.903× |  |
