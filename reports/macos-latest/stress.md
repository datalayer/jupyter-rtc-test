# Stress, many concurrent consumers: macos-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-27, commit `fe0a5f1`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `fe0a5f1` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 3 min 33 s |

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
| 2 | Measured time | 6.44 ms | 7.14 ms | 9.46 ms | 9.8 ms | 0.68× | Loro |
| 2 | Throughput | 3,107 ops/s | 3,391 ops/s | 2,114 ops/s | 2,131 ops/s | 1.47× | Loro |
| 2 | Delivery p50 | 1.23 ms | 1.41 ms | 1.92 ms | 1.98 ms | 0.639× | Loro |
| 2 | Delivery p95 | 1.38 ms | 1.6 ms | 2.32 ms | 2.5 ms | 0.594× | Loro |
| 2 | Delivery p99 | 1.38 ms | 1.6 ms | 2.32 ms | 2.5 ms | 0.594× | Loro |
| 2 | Time to convergence | 1.38 ms | 1.6 ms | 1.74 ms | 2.05 ms | 0.794× |  |
| 2 | Operation p95 | 54 µs | 54.4 µs | 41.4 µs | 44.3 µs | 1.3× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 45.3 MiB | 45.3 MiB | 42.7 MiB | 42.7 MiB | 1.06× |  |
| 2 | Memory retained | 64 KiB | 80 KiB | 128 KiB | 144 KiB | 0.5× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 32.5 ms | 33 ms | 51.3 ms | 57.6 ms | 0.634× | Loro |
| 10 | Throughput | 3,074 ops/s | 3,113 ops/s | 1,948 ops/s | 2,157 ops/s | 1.58× | Loro |
| 10 | Delivery p50 | 6.2 ms | 6.41 ms | 8.77 ms | 10.9 ms | 0.707× | Loro |
| 10 | Delivery p95 | 6.6 ms | 7.01 ms | 13.2 ms | 16.1 ms | 0.501× | Loro |
| 10 | Delivery p99 | 6.6 ms | 7.01 ms | 13.2 ms | 16.1 ms | 0.501× | Loro |
| 10 | Time to convergence | 6.2 ms | 6.52 ms | 10.8 ms | 16.1 ms | 0.573× | Loro |
| 10 | Operation p95 | 28 µs | 28.5 µs | 20.2 µs | 28.9 µs | 1.39× |  |
| 10 | Bytes on the wire | 101 KiB | 102 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 50 MiB | 50 MiB | 45.9 MiB | 45.9 MiB | 1.09× |  |
| 10 | Memory retained | 1.31 MiB | 2.25 MiB | 1008 KiB | 1.55 MiB | 1.33× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 881 ms | 892 ms | 1.09 s | 1.52 s | 0.807× | Loro |
| 50 | Throughput | 567 ops/s | 607 ops/s | 458 ops/s | 461 ops/s | 1.24× | Loro |
| 50 | Delivery p50 | 182 ms | 183 ms | 222 ms | 311 ms | 0.817× | Loro |
| 50 | Delivery p95 | 195 ms | 202 ms | 258 ms | 366 ms | 0.757× | Loro |
| 50 | Delivery p99 | 195 ms | 202 ms | 258 ms | 366 ms | 0.757× | Loro |
| 50 | Time to convergence | 195 ms | 202 ms | 222 ms | 262 ms | 0.878× | Loro |
| 50 | Operation p95 | 21.5 µs | 25.6 µs | 36.4 µs | 51.2 µs | 0.59× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 144 MiB | 144 MiB | 104 MiB | 104 MiB | 1.38× | Yjs |
| 50 | Memory retained | 29.6 MiB | 39.5 MiB | 19 MiB | 23.5 MiB | 1.56× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.65 ms | 11.4 ms | 9.75 ms | 9.77 ms | 0.888× |  |
| 2 | Throughput | 2,773 ops/s | 3,022 ops/s | 2,462 ops/s | 2,582 ops/s | 1.13× |  |
| 2 | Delivery p50 | 1.21 ms | 1.63 ms | 1.35 ms | 1.42 ms | 0.897× |  |
| 2 | Delivery p95 | 1.6 ms | 2.45 ms | 2.24 ms | 2.67 ms | 0.715× |  |
| 2 | Delivery p99 | 1.6 ms | 2.45 ms | 2.24 ms | 2.67 ms | 0.715× |  |
| 2 | Time to convergence | 1.45 ms | 1.52 ms | 1.45 ms | 1.6 ms | 0.998× |  |
| 2 | Operation p95 | 74.8 µs | 132 µs | 56.6 µs | 84.6 µs | 1.32× |  |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 47.3 MiB | 47.3 MiB | 43.9 MiB | 43.9 MiB | 1.08× |  |
| 2 | Memory retained | 320 KiB | 432 KiB | 288 KiB | 288 KiB | 1.11× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 59.9 ms | 66.8 ms | 74.4 ms | 89.6 ms | 0.805× | Loro |
| 10 | Throughput | 2,003 ops/s | 2,095 ops/s | 1,613 ops/s | 1,649 ops/s | 1.24× | Loro |
| 10 | Delivery p50 | 9.04 ms | 9.11 ms | 11.9 ms | 13.2 ms | 0.761× | Loro |
| 10 | Delivery p95 | 15.2 ms | 18 ms | 17 ms | 21.3 ms | 0.892× |  |
| 10 | Delivery p99 | 15.2 ms | 18 ms | 17 ms | 21.3 ms | 0.892× |  |
| 10 | Time to convergence | 10.2 ms | 14.1 ms | 14 ms | 15.7 ms | 0.729× |  |
| 10 | Operation p95 | 44.2 µs | 45 µs | 41.4 µs | 61.4 µs | 1.07× |  |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 59 MiB | 59 MiB | 51.6 MiB | 51.6 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.92 MiB | 4.67 MiB | 2.44 MiB | 3.19 MiB | 1.61× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.27 s | 1.38 s | 1.69 s | 1.79 s | 0.753× | Loro |
| 50 | Throughput | 471 ops/s | 499 ops/s | 354 ops/s | 372 ops/s | 1.33× | Loro |
| 50 | Delivery p50 | 176 ms | 188 ms | 266 ms | 279 ms | 0.661× | Loro |
| 50 | Delivery p95 | 410 ms | 427 ms | 335 ms | 337 ms | 1.22× | Yjs |
| 50 | Delivery p99 | 410 ms | 427 ms | 335 ms | 337 ms | 1.22× | Yjs |
| 50 | Time to convergence | 410 ms | 427 ms | 305 ms | 315 ms | 1.34× | Yjs |
| 50 | Operation p95 | 38.5 µs | 49.2 µs | 50.6 µs | 58.8 µs | 0.76× |  |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 265 MiB | 265 MiB | 187 MiB | 187 MiB | 1.41× | Yjs |
| 50 | Memory retained | 69.5 MiB | 82 MiB | 44.4 MiB | 51.6 MiB | 1.57× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.28 ms | 2.62 ms | 1.64 ms | 1.68 ms | 1.39× | Yjs |
| 2 | Throughput | 3,514 ops/s | 3,536 ops/s | 4,887 ops/s | 4,891 ops/s | 0.719× | Yjs |
| 2 | Delivery p50 | 784 µs | 922 µs | 700 µs | 716 µs | 1.12× |  |
| 2 | Delivery p95 | 1.12 ms | 1.21 ms | 740 µs | 776 µs | 1.52× | Yjs |
| 2 | Delivery p99 | 1.12 ms | 1.21 ms | 740 µs | 776 µs | 1.52× | Yjs |
| 2 | Time to convergence | 784 µs | 922 µs | 700 µs | 776 µs | 1.12× |  |
| 2 | Operation p95 | 175 µs | 188 µs | 37.5 µs | 38.7 µs | 4.66× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 49.5 MiB | 49.5 MiB | 45.2 MiB | 45.2 MiB | 1.09× |  |
| 2 | Memory retained | 688 KiB | 688 KiB | 432 KiB | 448 KiB | 1.59× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 27.5 ms | 33.2 ms | 19.2 ms | 27.2 ms | 1.43× |  |
| 10 | Throughput | 1,457 ops/s | 1,656 ops/s | 2,078 ops/s | 2,110 ops/s | 0.701× |  |
| 10 | Delivery p50 | 11 ms | 13.9 ms | 8.99 ms | 11.8 ms | 1.22× |  |
| 10 | Delivery p95 | 14.5 ms | 15 ms | 9.15 ms | 13.8 ms | 1.59× |  |
| 10 | Delivery p99 | 14.5 ms | 15 ms | 9.15 ms | 13.8 ms | 1.59× |  |
| 10 | Time to convergence | 11 ms | 15 ms | 9.06 ms | 13.8 ms | 1.21× |  |
| 10 | Operation p95 | 99.8 µs | 324 µs | 56.1 µs | 123 µs | 1.78× |  |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 62.9 MiB | 62.9 MiB | 55.4 MiB | 55.4 MiB | 1.13× | Yjs |
| 10 | Memory retained | 4.58 MiB | 5.38 MiB | 3.39 MiB | 4.06 MiB | 1.35× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 776 ms | 779 ms | 697 ms | 714 ms | 1.11× |  |
| 50 | Throughput | 258 ops/s | 301 ops/s | 287 ops/s | 387 ops/s | 0.898× |  |
| 50 | Delivery p50 | 329 ms | 336 ms | 302 ms | 314 ms | 1.09× |  |
| 50 | Delivery p95 | 433 ms | 436 ms | 376 ms | 405 ms | 1.15× |  |
| 50 | Delivery p99 | 433 ms | 436 ms | 376 ms | 405 ms | 1.15× |  |
| 50 | Time to convergence | 433 ms | 436 ms | 376 ms | 405 ms | 1.15× |  |
| 50 | Operation p95 | 131 µs | 132 µs | 57.6 µs | 63.1 µs | 2.28× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 284 MiB | 284 MiB | 206 MiB | 206 MiB | 1.38× | Yjs |
| 50 | Memory retained | 73.1 MiB | 85.1 MiB | 49.4 MiB | 56.7 MiB | 1.48× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.24 ms | 4.25 ms | 2.98 ms | 3.89 ms | 1.42× | Yjs |
| 2 | Throughput | 1,889 ops/s | 1,967 ops/s | 2,689 ops/s | 4,769 ops/s | 0.702× | Yjs |
| 2 | Delivery p50 | 924 µs | 1.04 ms | 1.33 ms | 1.35 ms | 0.693× |  |
| 2 | Delivery p95 | 3.07 ms | 3.14 ms | 1.53 ms | 2.44 ms | 2.01× | Yjs |
| 2 | Delivery p99 | 3.07 ms | 3.14 ms | 1.53 ms | 2.44 ms | 2.01× | Yjs |
| 2 | Time to convergence | 924 µs | 1.04 ms | 1.35 ms | 2.44 ms | 0.684× |  |
| 2 | Operation p95 | 93.7 µs | 118 µs | 21.1 µs | 43.5 µs | 4.44× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 73.7 MiB | 73.7 MiB | 63.6 MiB | 63.6 MiB | 1.16× | Yjs |
| 2 | Memory retained | 4.62 MiB | 4.92 MiB | 3.06 MiB | 3.16 MiB | 1.51× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 29.6 ms | 30.1 ms | 22.6 ms | 24.2 ms | 1.31× | Yjs |
| 10 | Throughput | 1,350 ops/s | 1,465 ops/s | 1,773 ops/s | 1,854 ops/s | 0.761× | Yjs |
| 10 | Delivery p50 | 7.91 ms | 7.93 ms | 10.2 ms | 10.5 ms | 0.772× | Loro |
| 10 | Delivery p95 | 21.2 ms | 21.8 ms | 12.1 ms | 13 ms | 1.76× | Yjs |
| 10 | Delivery p99 | 21.2 ms | 21.8 ms | 12.1 ms | 13 ms | 1.76× | Yjs |
| 10 | Time to convergence | 7.91 ms | 7.93 ms | 10.2 ms | 10.5 ms | 0.772× | Loro |
| 10 | Operation p95 | 19 µs | 25.3 µs | 19.5 µs | 34.1 µs | 0.972× |  |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 126 MiB | 126 MiB | 105 MiB | 105 MiB | 1.21× | Yjs |
| 10 | Memory retained | 20.4 MiB | 20.4 MiB | 15.5 MiB | 17.2 MiB | 1.31× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 344 ms | 346 ms | 427 ms | 430 ms | 0.806× | Loro |
| 50 | Throughput | 581 ops/s | 597 ops/s | 468 ops/s | 514 ops/s | 1.24× | Loro |
| 50 | Delivery p50 | 156 ms | 160 ms | 199 ms | 212 ms | 0.788× | Loro |
| 50 | Delivery p95 | 186 ms | 189 ms | 216 ms | 227 ms | 0.861× | Loro |
| 50 | Delivery p99 | 186 ms | 189 ms | 216 ms | 227 ms | 0.861× | Loro |
| 50 | Time to convergence | 156 ms | 160 ms | 199 ms | 212 ms | 0.788× | Loro |
| 50 | Operation p95 | 19.2 µs | 21.5 µs | 12 µs | 16 µs | 1.6× |  |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 402 MiB | 402 MiB | 315 MiB | 315 MiB | 1.27× | Yjs |
| 50 | Memory retained | 107 MiB | 111 MiB | 81.4 MiB | 94.2 MiB | 1.31× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.41 ms | 2.45 ms | 1.92 ms | 1.95 ms | 1.26× | Yjs |
| 2 | Throughput | 3,315 ops/s | 3,696 ops/s | 4,161 ops/s | 4,198 ops/s | 0.797× | Yjs |
| 2 | Delivery p50 | 838 µs | 882 µs | 713 µs | 717 µs | 1.18× |  |
| 2 | Delivery p95 | 1.3 ms | 1.37 ms | 736 µs | 782 µs | 1.76× | Yjs |
| 2 | Delivery p99 | 1.3 ms | 1.37 ms | 736 µs | 782 µs | 1.76× | Yjs |
| 2 | Time to convergence | 838 µs | 882 µs | 713 µs | 717 µs | 1.18× |  |
| 2 | Operation p95 | 108 µs | 127 µs | 77 µs | 89.4 µs | 1.41× | Yjs |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 48.2 MiB | 48.2 MiB | 45 MiB | 45 MiB | 1.07× |  |
| 2 | Memory retained | 496 KiB | 496 KiB | 432 KiB | 448 KiB | 1.15× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 15.6 ms | 15.7 ms | – | – | – |  |
| 10 | Throughput | 2,564 ops/s | 2,813 ops/s | – | – | – |  |
| 10 | Delivery p50 | 6.9 ms | 7.15 ms | – | – | – |  |
| 10 | Delivery p95 | 7.74 ms | 8.21 ms | – | – | – |  |
| 10 | Delivery p99 | 7.74 ms | 8.21 ms | – | – | – |  |
| 10 | Time to convergence | 6.9 ms | 7.15 ms | – | – | – |  |
| 10 | Operation p95 | 24 µs | 57.6 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 55.2 MiB | 55.2 MiB | – | – | – |  |
| 10 | Memory retained | 2.61 MiB | 2.72 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 257 ms | 299 ms | – | – | – |  |
| 50 | Throughput | 779 ops/s | 793 ops/s | – | – | – |  |
| 50 | Delivery p50 | 113 ms | 116 ms | – | – | – |  |
| 50 | Delivery p95 | 139 ms | 189 ms | – | – | – |  |
| 50 | Delivery p99 | 139 ms | 189 ms | – | – | – |  |
| 50 | Time to convergence | 139 ms | 189 ms | – | – | – |  |
| 50 | Operation p95 | 13.1 µs | 15.3 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.23 MiB | – | – | – |  |
| 50 | Peak memory | 118 MiB | 118 MiB | – | – | – |  |
| 50 | Memory retained | 21.2 MiB | 28.3 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 7.93 ms | 8.25 ms | 7.16 ms | 8.09 ms | 1.11× |  |
| 2 | Throughput | 3,026 ops/s | 3,169 ops/s | 3,352 ops/s | 3,727 ops/s | 0.903× |  |
| 2 | Delivery p50 | 616 µs | 692 µs | 609 µs | 674 µs | 1.01× |  |
| 2 | Delivery p95 | 1.02 ms | 1.17 ms | 949 µs | 949 µs | 1.08× |  |
| 2 | Delivery p99 | 1.02 ms | 1.17 ms | 949 µs | 949 µs | 1.08× |  |
| 2 | Time to convergence | 757 µs | 1.02 ms | 881 µs | 949 µs | 0.859× |  |
| 2 | Operation p95 | 72.3 µs | 76.2 µs | 47 µs | 52.6 µs | 1.54× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 47.8 MiB | 47.8 MiB | 44 MiB | 44 MiB | 1.09× |  |
| 2 | Memory retained | 464 KiB | 464 KiB | 256 KiB | 304 KiB | 1.81× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 72.8 ms | 93.9 ms | 55.2 ms | 58.1 ms | 1.32× | Yjs |
| 10 | Throughput | 1,648 ops/s | 1,653 ops/s | 2,173 ops/s | 2,228 ops/s | 0.758× | Yjs |
| 10 | Delivery p50 | 6.35 ms | 7.13 ms | 4.66 ms | 4.68 ms | 1.36× | Yjs |
| 10 | Delivery p95 | 7.96 ms | 14.6 ms | 8.71 ms | 9.16 ms | 0.914× |  |
| 10 | Delivery p99 | 7.96 ms | 14.6 ms | 8.71 ms | 9.16 ms | 0.914× |  |
| 10 | Time to convergence | 7.96 ms | 8.55 ms | 8.71 ms | 9.16 ms | 0.914× |  |
| 10 | Operation p95 | 97.8 µs | 98.9 µs | 53 µs | 56.2 µs | 1.84× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 211 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 64.8 MiB | 64.8 MiB | 53.2 MiB | 53.2 MiB | 1.22× | Yjs |
| 10 | Memory retained | 5.5 MiB | 6.77 MiB | 2.73 MiB | 3.91 MiB | 2.01× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.78 s | 3.08 s | 1.61 s | 1.68 s | 1.73× | Yjs |
| 50 | Throughput | 216 ops/s | 229 ops/s | 373 ops/s | 409 ops/s | 0.578× | Yjs |
| 50 | Delivery p50 | 246 ms | 261 ms | 126 ms | 133 ms | 1.96× | Yjs |
| 50 | Delivery p95 | 339 ms | 405 ms | 315 ms | 416 ms | 1.08× |  |
| 50 | Delivery p99 | 339 ms | 405 ms | 315 ms | 416 ms | 1.08× |  |
| 50 | Time to convergence | 339 ms | 405 ms | 315 ms | 416 ms | 1.08× |  |
| 50 | Operation p95 | 122 µs | 136 µs | 67.8 µs | 68 µs | 1.79× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.96 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 400 MiB | 400 MiB | 209 MiB | 209 MiB | 1.91× | Yjs |
| 50 | Memory retained | 109 MiB | 134 MiB | 50.6 MiB | 59.8 MiB | 2.15× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 33.4 ms | 35.6 ms | – | – | – |  |
| 2 | Throughput | 1,077 ops/s | 1,540 ops/s | – | – | – |  |
| 2 | Delivery p50 | 1.36 ms | 1.48 ms | – | – | – |  |
| 2 | Delivery p95 | 4.11 ms | 4.41 ms | – | – | – |  |
| 2 | Delivery p99 | 4.11 ms | 4.41 ms | – | – | – |  |
| 2 | Time to convergence | 1.58 ms | 1.77 ms | – | – | – |  |
| 2 | Operation p95 | 174 µs | 223 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 47.7 MiB | 47.7 MiB | – | – | – |  |
| 2 | Memory retained | 448 KiB | 544 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 137 ms | 172 ms | – | – | – |  |
| 10 | Throughput | 1,313 ops/s | 1,389 ops/s | – | – | – |  |
| 10 | Delivery p50 | 7.08 ms | 7.32 ms | – | – | – |  |
| 10 | Delivery p95 | 12.9 ms | 26.7 ms | – | – | – |  |
| 10 | Delivery p99 | 12.9 ms | 26.7 ms | – | – | – |  |
| 10 | Time to convergence | 12.2 ms | 26.7 ms | – | – | – |  |
| 10 | Operation p95 | 99.2 µs | 105 µs | – | – | – |  |
| 10 | Bytes on the wire | 268 KiB | 270 KiB | – | – | – |  |
| 10 | Peak memory | 66.5 MiB | 66.5 MiB | – | – | – |  |
| 10 | Memory retained | 6.38 MiB | 7.58 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 2.98 s | 3.28 s | – | – | – |  |
| 50 | Throughput | 302 ops/s | 337 ops/s | – | – | – |  |
| 50 | Delivery p50 | 148 ms | 199 ms | – | – | – |  |
| 50 | Delivery p95 | 305 ms | 322 ms | – | – | – |  |
| 50 | Delivery p99 | 305 ms | 322 ms | – | – | – |  |
| 50 | Time to convergence | 303 ms | 322 ms | – | – | – |  |
| 50 | Operation p95 | 57.2 µs | 57.6 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.15 MiB | 6.19 MiB | – | – | – |  |
| 50 | Peak memory | 458 MiB | 458 MiB | – | – | – |  |
| 50 | Memory retained | 142 MiB | 142 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 19.4 ms | 19.8 ms | 15.6 ms | 16.1 ms | 1.24× | Yjs |
| 2 | Throughput | 3,499 ops/s | 3,867 ops/s | 4,355 ops/s | 4,427 ops/s | 0.804× | Yjs |
| 2 | Delivery p50 | 602 µs | 659 µs | 559 µs | 577 µs | 1.08× |  |
| 2 | Delivery p95 | 1.09 ms | 1.09 ms | 913 µs | 983 µs | 1.19× |  |
| 2 | Delivery p99 | 1.09 ms | 1.09 ms | 913 µs | 983 µs | 1.19× |  |
| 2 | Time to convergence | 805 µs | 1.09 ms | 810 µs | 826 µs | 0.994× |  |
| 2 | Operation p95 | 70.8 µs | 92 µs | 35.1 µs | 41.5 µs | 2.01× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 48.1 MiB | 48.1 MiB | 44.6 MiB | 44.6 MiB | 1.08× |  |
| 2 | Memory retained | 512 KiB | 576 KiB | 432 KiB | 464 KiB | 1.19× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 129 ms | 152 ms | 117 ms | 123 ms | 1.1× |  |
| 10 | Throughput | 2,639 ops/s | 2,698 ops/s | 2,901 ops/s | 3,286 ops/s | 0.91× |  |
| 10 | Delivery p50 | 3.94 ms | 4.37 ms | 4.99 ms | 5.17 ms | 0.789× |  |
| 10 | Delivery p95 | 10.8 ms | 12.6 ms | 9.15 ms | 10.1 ms | 1.18× |  |
| 10 | Delivery p99 | 10.8 ms | 12.6 ms | 9.15 ms | 10.1 ms | 1.18× |  |
| 10 | Time to convergence | 9.93 ms | 12.6 ms | 8.02 ms | 8.11 ms | 1.24× |  |
| 10 | Operation p95 | 41.9 µs | 48.5 µs | 29.1 µs | 30 µs | 1.44× | Yjs |
| 10 | Bytes on the wire | 343 KiB | 344 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 70 MiB | 70 MiB | 58.1 MiB | 58.1 MiB | 1.2× | Yjs |
| 10 | Memory retained | 7.08 MiB | 8.61 MiB | 4.52 MiB | 5.42 MiB | 1.57× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.03 s | 3.55 s | 2.71 s | 2.95 s | 1.12× | Yjs |
| 50 | Throughput | 561 ops/s | 564 ops/s | 627 ops/s | 645 ops/s | 0.894× | Yjs |
| 50 | Delivery p50 | 93.8 ms | 109 ms | 127 ms | 131 ms | 0.737× | Loro |
| 50 | Delivery p95 | 305 ms | 356 ms | 299 ms | 349 ms | 1.02× |  |
| 50 | Delivery p99 | 305 ms | 356 ms | 299 ms | 349 ms | 1.02× |  |
| 50 | Time to convergence | 305 ms | 356 ms | 258 ms | 299 ms | 1.18× |  |
| 50 | Operation p95 | 44.2 µs | 48.9 µs | 50.6 µs | 57.7 µs | 0.873× |  |
| 50 | Bytes on the wire | 6.89 MiB | 7.04 MiB | 2.68 MiB | 2.68 MiB | 2.57× | Yjs |
| 50 | Peak memory | 548 MiB | 548 MiB | 318 MiB | 318 MiB | 1.72× | Yjs |
| 50 | Memory retained | 160 MiB | 181 MiB | 86.4 MiB | 97 MiB | 1.85× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.7 ms | 28.8 ms | 27.5 ms | 29 ms | 1.04× |  |
| 2 | Throughput | 487 ops/s | 487 ops/s | 509 ops/s | 510 ops/s | 0.958× |  |
| 2 | Delivery p50 | 504 µs | 527 µs | 542 µs | 616 µs | 0.93× |  |
| 2 | Delivery p95 | 25.6 ms | 25.6 ms | 24.2 ms | 26.3 ms | 1.05× |  |
| 2 | Delivery p99 | 25.6 ms | 25.6 ms | 24.2 ms | 26.3 ms | 1.05× |  |
| 2 | Time to convergence | 25.6 ms | 25.6 ms | 24.2 ms | 26.3 ms | 1.05× |  |
| 2 | Operation p95 | 36.7 µs | 43.3 µs | 18.1 µs | 25.3 µs | 2.03× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 45.9 MiB | 45.9 MiB | 42.8 MiB | 42.8 MiB | 1.07× |  |
| 2 | Memory retained | 128 KiB | 128 KiB | 112 KiB | 128 KiB | 1.14× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 39.1 ms | 39.6 ms | 28.8 ms | 32.1 ms | 1.36× | Yjs |
| 10 | Throughput | 1,789 ops/s | 1,837 ops/s | 2,428 ops/s | 2,600 ops/s | 0.737× | Yjs |
| 10 | Delivery p50 | 4.91 ms | 5.16 ms | 3.9 ms | 4.51 ms | 1.26× | Yjs |
| 10 | Delivery p95 | 9.38 ms | 9.72 ms | 4.6 ms | 4.83 ms | 2.04× | Yjs |
| 10 | Delivery p99 | 9.38 ms | 9.72 ms | 4.6 ms | 4.83 ms | 2.04× | Yjs |
| 10 | Time to convergence | 9.38 ms | 9.72 ms | 4.12 ms | 4.6 ms | 2.28× | Yjs |
| 10 | Operation p95 | 24.1 µs | 34 µs | 18.9 µs | 22.6 µs | 1.28× |  |
| 10 | Bytes on the wire | 141 KiB | 141 KiB | 77.2 KiB | 77.2 KiB | 1.82× | Yjs |
| 10 | Peak memory | 52.1 MiB | 52.1 MiB | 46 MiB | 46 MiB | 1.13× | Yjs |
| 10 | Memory retained | 1.84 MiB | 2.81 MiB | 944 KiB | 1.53 MiB | 2× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.66 s | 1.75 s | 681 ms | 704 ms | 2.44× | Yjs |
| 50 | Throughput | 210 ops/s | 292 ops/s | 514 ops/s | 537 ops/s | 0.409× | Yjs |
| 50 | Delivery p50 | 209 ms | 222 ms | 91.1 ms | 95.4 ms | 2.29× | Yjs |
| 50 | Delivery p95 | 455 ms | 459 ms | 108 ms | 123 ms | 4.2× | Yjs |
| 50 | Delivery p99 | 455 ms | 459 ms | 108 ms | 123 ms | 4.2× | Yjs |
| 50 | Time to convergence | 455 ms | 459 ms | 92.3 ms | 123 ms | 4.93× | Yjs |
| 50 | Operation p95 | 18.6 µs | 21.2 µs | 21.9 µs | 28.8 µs | 0.848× | Loro |
| 50 | Bytes on the wire | 3.31 MiB | 3.33 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 174 MiB | 174 MiB | 104 MiB | 104 MiB | 1.68× | Yjs |
| 50 | Memory retained | 40.7 MiB | 50.7 MiB | 17.9 MiB | 23.1 MiB | 2.28× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.26 ms | 9.49 ms | 8.48 ms | 10.2 ms | 0.975× |  |
| 2 | Throughput | 3,147 ops/s | 3,207 ops/s | 3,067 ops/s | 3,362 ops/s | 1.03× |  |
| 2 | Delivery p50 | 586 µs | 670 µs | 642 µs | 728 µs | 0.913× |  |
| 2 | Delivery p95 | 1.03 ms | 1.04 ms | 957 µs | 1.56 ms | 1.08× |  |
| 2 | Delivery p99 | 1.03 ms | 1.04 ms | 957 µs | 1.56 ms | 1.08× |  |
| 2 | Time to convergence | 974 µs | 1.04 ms | 957 µs | 1.56 ms | 1.02× |  |
| 2 | Operation p95 | 61.5 µs | 77.6 µs | 44.2 µs | 48.8 µs | 1.39× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 46.9 MiB | 46.9 MiB | 43.7 MiB | 43.7 MiB | 1.07× |  |
| 2 | Memory retained | 288 KiB | 304 KiB | 224 KiB | 272 KiB | 1.29× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 62.4 ms | 66.5 ms | 63.3 ms | 79.1 ms | 0.986× |  |
| 10 | Throughput | 2,083 ops/s | 2,185 ops/s | 2,053 ops/s | 2,096 ops/s | 1.01× |  |
| 10 | Delivery p50 | 4.44 ms | 4.59 ms | 4.71 ms | 5.25 ms | 0.944× |  |
| 10 | Delivery p95 | 7.64 ms | 8.16 ms | 8.93 ms | 10.1 ms | 0.856× |  |
| 10 | Delivery p99 | 7.64 ms | 8.16 ms | 8.93 ms | 10.1 ms | 0.856× |  |
| 10 | Time to convergence | 7.64 ms | 8.16 ms | 8.93 ms | 10.1 ms | 0.856× |  |
| 10 | Operation p95 | 79.8 µs | 98.8 µs | 46.5 µs | 63.5 µs | 1.72× | Yjs |
| 10 | Bytes on the wire | 190 KiB | 191 KiB | 58.9 KiB | 58.9 KiB | 3.23× | Yjs |
| 10 | Peak memory | 60.3 MiB | 60.3 MiB | 51.9 MiB | 51.9 MiB | 1.16× | Yjs |
| 10 | Memory retained | 4.45 MiB | 5.39 MiB | 2.36 MiB | 3.62 MiB | 1.89× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.54 s | 2.56 s | 1.96 s | 2.16 s | 1.3× | Yjs |
| 50 | Throughput | 256 ops/s | 298 ops/s | 331 ops/s | 391 ops/s | 0.772× | Yjs |
| 50 | Delivery p50 | 179 ms | 190 ms | 139 ms | 144 ms | 1.29× |  |
| 50 | Delivery p95 | 412 ms | 421 ms | 389 ms | 399 ms | 1.06× |  |
| 50 | Delivery p99 | 412 ms | 421 ms | 389 ms | 399 ms | 1.06× |  |
| 50 | Time to convergence | 378 ms | 421 ms | 389 ms | 399 ms | 0.971× |  |
| 50 | Operation p95 | 123 µs | 188 µs | 68.1 µs | 72.1 µs | 1.8× | Yjs |
| 50 | Bytes on the wire | 4.48 MiB | 4.63 MiB | 1.38 MiB | 1.38 MiB | 3.24× | Yjs |
| 50 | Peak memory | 318 MiB | 318 MiB | 193 MiB | 193 MiB | 1.65× | Yjs |
| 50 | Memory retained | 87.3 MiB | 108 MiB | 45.8 MiB | 53.8 MiB | 1.91× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 180 ms | 185 ms | 301 ms | 310 ms | 0.597× | Loro |
| 2 | Throughput | 3,342 ops/s | 3,397 ops/s | 1,996 ops/s | 2,263 ops/s | 1.67× | Loro |
| 2 | Delivery p50 | 935 µs | 946 µs | 1.67 ms | 1.69 ms | 0.56× | Loro |
| 2 | Delivery p95 | 2.15 ms | 2.28 ms | 3.52 ms | 3.53 ms | 0.612× | Loro |
| 2 | Delivery p99 | 2.44 ms | 2.96 ms | 4.03 ms | 4.45 ms | 0.605× | Loro |
| 2 | Delivery, first tenth of the rounds | 931 µs | 963 µs | 1.75 ms | 2.52 ms | 0.533× | Loro |
| 2 | Delivery, last tenth of the rounds | 809 µs | 898 µs | 1.8 ms | 2.59 ms | 0.449× | Loro |
| 2 | Time to convergence | 744 µs | 750 µs | 3.3 ms | 4.03 ms | 0.226× | Loro |
| 2 | Operation p95 | 30.8 µs | 33.2 µs | 39.8 µs | 41.1 µs | 0.774× | Loro |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 49.6 MiB | 49.6 MiB | 49.2 MiB | 49.2 MiB | 1.01× |  |
| 2 | Memory retained | 768 KiB | 816 KiB | 1.28 MiB | 1.33 MiB | 0.585× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 2.37 s | 2.76 s | 2.69 s | 3.18 s | 0.882× |  |
| 10 | Throughput | 1,264 ops/s | 1,354 ops/s | 1,115 ops/s | 1,133 ops/s | 1.13× |  |
| 10 | Delivery p50 | 15.1 ms | 17.6 ms | 17.3 ms | 19.3 ms | 0.87× |  |
| 10 | Delivery p95 | 23.1 ms | 28.7 ms | 27.4 ms | 29.3 ms | 0.84× |  |
| 10 | Delivery p99 | 28.1 ms | 35.8 ms | 31.3 ms | 37.6 ms | 0.898× |  |
| 10 | Delivery, first tenth of the rounds | 8.29 ms | 10.7 ms | 13.4 ms | 19 ms | 0.616× | Loro |
| 10 | Delivery, last tenth of the rounds | 22.2 ms | 26.8 ms | 19.3 ms | 19.5 ms | 1.15× | Yjs |
| 10 | Time to convergence | 24.6 ms | 25.3 ms | 21.8 ms | 25.7 ms | 1.13× |  |
| 10 | Operation p95 | 14.5 µs | 25.8 µs | 61.2 µs | 62.3 µs | 0.237× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 159 MiB | 159 MiB | 153 MiB | 153 MiB | 1.04× |  |
| 10 | Memory retained | 37.6 MiB | 42.7 MiB | 32 MiB | 41.5 MiB | 1.18× |  |
