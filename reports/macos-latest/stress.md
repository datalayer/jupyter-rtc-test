# Stress, many concurrent consumers: macos-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `c66762b`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `c66762b` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 3 min 42 s |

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
| 2 | Measured time | 3.08 ms | 3.19 ms | 4.15 ms | 4.47 ms | 0.742× | Loro |
| 2 | Throughput | 6,495 ops/s | 6,522 ops/s | 4,821 ops/s | 4,844 ops/s | 1.35× | Loro |
| 2 | Delivery p50 | 584 µs | 594 µs | 794 µs | 835 µs | 0.735× | Loro |
| 2 | Delivery p95 | 646 µs | 656 µs | 833 µs | 998 µs | 0.775× | Loro |
| 2 | Delivery p99 | 646 µs | 656 µs | 833 µs | 998 µs | 0.775× | Loro |
| 2 | Time to convergence | 584 µs | 594 µs | 794 µs | 794 µs | 0.736× | Loro |
| 2 | Operation p95 | 20.8 µs | 21.9 µs | 14.6 µs | 16.1 µs | 1.42× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 45.3 MiB | 45.3 MiB | 42.5 MiB | 42.5 MiB | 1.07× |  |
| 2 | Memory retained | 64 KiB | 64 KiB | 80 KiB | 128 KiB | 0.8× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 45.2 ms | 45.6 ms | 50.7 ms | 55.2 ms | 0.892× |  |
| 10 | Throughput | 2,211 ops/s | 2,554 ops/s | 1,973 ops/s | 2,290 ops/s | 1.12× |  |
| 10 | Delivery p50 | 6.84 ms | 8.53 ms | 9.04 ms | 10.8 ms | 0.757× | Loro |
| 10 | Delivery p95 | 11.5 ms | 17.6 ms | 12 ms | 12.7 ms | 0.962× |  |
| 10 | Delivery p99 | 11.5 ms | 17.6 ms | 12 ms | 12.7 ms | 0.962× |  |
| 10 | Time to convergence | 6.81 ms | 9.81 ms | 9.77 ms | 10.1 ms | 0.697× |  |
| 10 | Operation p95 | 33.5 µs | 51.5 µs | 31.1 µs | 42.1 µs | 1.07× |  |
| 10 | Bytes on the wire | 101 KiB | 102 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 49.8 MiB | 49.8 MiB | 45.8 MiB | 45.8 MiB | 1.09× |  |
| 10 | Memory retained | 1.41 MiB | 2.05 MiB | 1.06 MiB | 1.52 MiB | 1.32× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 687 ms | 732 ms | 1.01 s | 1.37 s | 0.677× | Loro |
| 50 | Throughput | 728 ops/s | 737 ops/s | 493 ops/s | 541 ops/s | 1.48× | Loro |
| 50 | Delivery p50 | 144 ms | 150 ms | 194 ms | 267 ms | 0.741× | Loro |
| 50 | Delivery p95 | 160 ms | 180 ms | 246 ms | 291 ms | 0.652× | Loro |
| 50 | Delivery p99 | 160 ms | 180 ms | 246 ms | 291 ms | 0.652× | Loro |
| 50 | Time to convergence | 160 ms | 180 ms | 194 ms | 290 ms | 0.826× | Loro |
| 50 | Operation p95 | 14.5 µs | 16.5 µs | 35.8 µs | 48 µs | 0.405× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 139 MiB | 139 MiB | 105 MiB | 105 MiB | 1.33× | Yjs |
| 50 | Memory retained | 29.5 MiB | 39.1 MiB | 19.2 MiB | 23.8 MiB | 1.54× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.1 ms | 4.23 ms | 5.55 ms | 6.11 ms | 0.739× | Loro |
| 2 | Throughput | 5,851 ops/s | 6,448 ops/s | 4,324 ops/s | 4,338 ops/s | 1.35× | Loro |
| 2 | Delivery p50 | 552 µs | 582 µs | 892 µs | 941 µs | 0.618× | Loro |
| 2 | Delivery p95 | 801 µs | 846 µs | 907 µs | 1.09 ms | 0.882× | Loro |
| 2 | Delivery p99 | 801 µs | 846 µs | 907 µs | 1.09 ms | 0.882× | Loro |
| 2 | Time to convergence | 801 µs | 846 µs | 907 µs | 941 µs | 0.882× | Loro |
| 2 | Operation p95 | 41.9 µs | 46.7 µs | 27.3 µs | 31.9 µs | 1.54× | Yjs |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 47.1 MiB | 47.1 MiB | 43.8 MiB | 43.8 MiB | 1.08× |  |
| 2 | Memory retained | 336 KiB | 368 KiB | 208 KiB | 320 KiB | 1.62× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 44.1 ms | 44.6 ms | 53.3 ms | 53.5 ms | 0.828× | Loro |
| 10 | Throughput | 2,722 ops/s | 2,753 ops/s | 2,253 ops/s | 2,281 ops/s | 1.21× | Loro |
| 10 | Delivery p50 | 6.14 ms | 6.3 ms | 8.35 ms | 8.44 ms | 0.735× | Loro |
| 10 | Delivery p95 | 10.6 ms | 11.6 ms | 9.19 ms | 10.3 ms | 1.15× | Yjs |
| 10 | Delivery p99 | 10.6 ms | 11.6 ms | 9.19 ms | 10.3 ms | 1.15× | Yjs |
| 10 | Time to convergence | 10.6 ms | 11.6 ms | 9.19 ms | 9.25 ms | 1.15× | Yjs |
| 10 | Operation p95 | 37.4 µs | 41.1 µs | 27.4 µs | 27.8 µs | 1.37× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 58.5 MiB | 58.5 MiB | 51.6 MiB | 51.6 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.73 MiB | 4.62 MiB | 2.42 MiB | 3.14 MiB | 1.54× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.34 s | 1.36 s | 1.75 s | 1.88 s | 0.766× | Loro |
| 50 | Throughput | 447 ops/s | 514 ops/s | 343 ops/s | 426 ops/s | 1.31× | Loro |
| 50 | Delivery p50 | 200 ms | 207 ms | 265 ms | 312 ms | 0.755× |  |
| 50 | Delivery p95 | 374 ms | 392 ms | 358 ms | 370 ms | 1.04× |  |
| 50 | Delivery p99 | 374 ms | 392 ms | 358 ms | 370 ms | 1.04× |  |
| 50 | Time to convergence | 374 ms | 392 ms | 305 ms | 370 ms | 1.22× |  |
| 50 | Operation p95 | 53.1 µs | 65.7 µs | 47.9 µs | 51.5 µs | 1.11× |  |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 269 MiB | 269 MiB | 187 MiB | 187 MiB | 1.44× | Yjs |
| 50 | Memory retained | 69.5 MiB | 80.8 MiB | 44.6 MiB | 50.9 MiB | 1.56× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.05 ms | 3.45 ms | 4.03 ms | 7.11 ms | 0.757× |  |
| 2 | Throughput | 2,622 ops/s | 2,726 ops/s | 1,985 ops/s | 2,620 ops/s | 1.32× |  |
| 2 | Delivery p50 | 950 µs | 971 µs | 1.67 ms | 2.65 ms | 0.568× | Loro |
| 2 | Delivery p95 | 1.56 ms | 1.78 ms | 1.83 ms | 3.81 ms | 0.853× |  |
| 2 | Delivery p99 | 1.56 ms | 1.78 ms | 1.83 ms | 3.81 ms | 0.853× |  |
| 2 | Time to convergence | 950 µs | 971 µs | 1.69 ms | 2.65 ms | 0.564× | Loro |
| 2 | Operation p95 | 210 µs | 243 µs | 140 µs | 162 µs | 1.5× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 49.3 MiB | 49.3 MiB | 45.1 MiB | 45.1 MiB | 1.09× |  |
| 2 | Memory retained | 640 KiB | 720 KiB | 448 KiB | 464 KiB | 1.43× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 29 ms | 33.4 ms | 33.8 ms | 39.7 ms | 0.859× |  |
| 10 | Throughput | 1,377 ops/s | 1,516 ops/s | 1,183 ops/s | 1,718 ops/s | 1.16× |  |
| 10 | Delivery p50 | 11.3 ms | 15.3 ms | 10.8 ms | 13.1 ms | 1.05× |  |
| 10 | Delivery p95 | 15.7 ms | 16.3 ms | 21.6 ms | 23.1 ms | 0.727× |  |
| 10 | Delivery p99 | 15.7 ms | 16.3 ms | 21.6 ms | 23.1 ms | 0.727× |  |
| 10 | Time to convergence | 11.3 ms | 16.3 ms | 13.1 ms | 21.6 ms | 0.863× |  |
| 10 | Operation p95 | 98.2 µs | 174 µs | 71.9 µs | 169 µs | 1.37× |  |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 62.8 MiB | 62.8 MiB | 55.5 MiB | 55.5 MiB | 1.13× | Yjs |
| 10 | Memory retained | 4.59 MiB | 5.39 MiB | 3.41 MiB | 3.98 MiB | 1.35× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 801 ms | 876 ms | 663 ms | 968 ms | 1.21× |  |
| 50 | Throughput | 250 ops/s | 287 ops/s | 302 ops/s | 354 ops/s | 0.828× |  |
| 50 | Delivery p50 | 369 ms | 383 ms | 320 ms | 471 ms | 1.15× |  |
| 50 | Delivery p95 | 416 ms | 485 ms | 335 ms | 489 ms | 1.24× |  |
| 50 | Delivery p99 | 416 ms | 485 ms | 335 ms | 489 ms | 1.24× |  |
| 50 | Time to convergence | 416 ms | 485 ms | 320 ms | 471 ms | 1.3× |  |
| 50 | Operation p95 | 78.1 µs | 206 µs | 79 µs | 110 µs | 0.989× |  |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 285 MiB | 285 MiB | 206 MiB | 206 MiB | 1.38× | Yjs |
| 50 | Memory retained | 73.5 MiB | 84.7 MiB | 49.4 MiB | 56.6 MiB | 1.49× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.11 ms | 5.69 ms | 3.07 ms | 4.31 ms | 1.66× |  |
| 2 | Throughput | 1,567 ops/s | 2,124 ops/s | 2,606 ops/s | 3,730 ops/s | 0.601× |  |
| 2 | Delivery p50 | 1.24 ms | 1.3 ms | 1.45 ms | 1.84 ms | 0.856× |  |
| 2 | Delivery p95 | 3.61 ms | 4.11 ms | 1.53 ms | 2.32 ms | 2.37× | Yjs |
| 2 | Delivery p99 | 3.61 ms | 4.11 ms | 1.53 ms | 2.32 ms | 2.37× | Yjs |
| 2 | Time to convergence | 1.24 ms | 1.3 ms | 1.45 ms | 1.84 ms | 0.856× |  |
| 2 | Operation p95 | 120 µs | 139 µs | 29 µs | 35 µs | 4.13× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 74.1 MiB | 74.1 MiB | 63.5 MiB | 63.5 MiB | 1.17× | Yjs |
| 2 | Memory retained | 4.61 MiB | 4.66 MiB | 3.06 MiB | 3.08 MiB | 1.51× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 34.5 ms | 36.6 ms | 27.1 ms | 27.4 ms | 1.27× | Yjs |
| 10 | Throughput | 1,159 ops/s | 1,207 ops/s | 1,476 ops/s | 1,787 ops/s | 0.785× | Yjs |
| 10 | Delivery p50 | 9.15 ms | 9.38 ms | 12.8 ms | 13.2 ms | 0.715× | Loro |
| 10 | Delivery p95 | 24.5 ms | 26.3 ms | 13.8 ms | 13.9 ms | 1.77× | Yjs |
| 10 | Delivery p99 | 24.5 ms | 26.3 ms | 13.8 ms | 13.9 ms | 1.77× | Yjs |
| 10 | Time to convergence | 9.15 ms | 9.38 ms | 13.8 ms | 13.9 ms | 0.662× | Loro |
| 10 | Operation p95 | 39.4 µs | 76.1 µs | 21.2 µs | 24.4 µs | 1.86× |  |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 127 MiB | 127 MiB | 104 MiB | 104 MiB | 1.22× | Yjs |
| 10 | Memory retained | 20.4 MiB | 20.4 MiB | 15.5 MiB | 17.2 MiB | 1.31× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 399 ms | 399 ms | 481 ms | 507 ms | 0.829× | Loro |
| 50 | Throughput | 502 ops/s | 572 ops/s | 416 ops/s | 433 ops/s | 1.21× | Loro |
| 50 | Delivery p50 | 158 ms | 170 ms | 209 ms | 222 ms | 0.755× | Loro |
| 50 | Delivery p95 | 226 ms | 237 ms | 257 ms | 294 ms | 0.879× | Loro |
| 50 | Delivery p99 | 226 ms | 237 ms | 257 ms | 294 ms | 0.879× | Loro |
| 50 | Time to convergence | 158 ms | 170 ms | 209 ms | 257 ms | 0.755× | Loro |
| 50 | Operation p95 | 37.9 µs | 45.5 µs | 19.3 µs | 37.8 µs | 1.96× |  |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 402 MiB | 402 MiB | 315 MiB | 315 MiB | 1.27× | Yjs |
| 50 | Memory retained | 106 MiB | 110 MiB | 81.3 MiB | 94.2 MiB | 1.3× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.61 ms | 2.85 ms | 2.59 ms | 3.3 ms | 1.01× |  |
| 2 | Throughput | 3,063 ops/s | 3,567 ops/s | 3,090 ops/s | 3,403 ops/s | 0.991× |  |
| 2 | Delivery p50 | 910 µs | 1.03 ms | 962 µs | 1.1 ms | 0.946× |  |
| 2 | Delivery p95 | 1.51 ms | 1.6 ms | 1.01 ms | 1.38 ms | 1.5× |  |
| 2 | Delivery p99 | 1.51 ms | 1.6 ms | 1.01 ms | 1.38 ms | 1.5× |  |
| 2 | Time to convergence | 910 µs | 1.03 ms | 962 µs | 1.1 ms | 0.946× |  |
| 2 | Operation p95 | 111 µs | 118 µs | 129 µs | 239 µs | 0.858× |  |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 48.2 MiB | 48.2 MiB | 45 MiB | 45 MiB | 1.07× |  |
| 2 | Memory retained | 432 KiB | 464 KiB | 432 KiB | 448 KiB | 1× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 16.6 ms | 22.7 ms | – | – | – |  |
| 10 | Throughput | 2,410 ops/s | 2,483 ops/s | – | – | – |  |
| 10 | Delivery p50 | 7.54 ms | 8.15 ms | – | – | – |  |
| 10 | Delivery p95 | 9.77 ms | 13.8 ms | – | – | – |  |
| 10 | Delivery p99 | 9.77 ms | 13.8 ms | – | – | – |  |
| 10 | Time to convergence | 7.54 ms | 8.15 ms | – | – | – |  |
| 10 | Operation p95 | 24.8 µs | 80.7 µs | – | – | – |  |
| 10 | Bytes on the wire | 49.5 KiB | 49.5 KiB | – | – | – |  |
| 10 | Peak memory | 55.2 MiB | 55.2 MiB | – | – | – |  |
| 10 | Memory retained | 2.72 MiB | 2.77 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 282 ms | 304 ms | – | – | – |  |
| 50 | Throughput | 709 ops/s | 778 ops/s | – | – | – |  |
| 50 | Delivery p50 | 131 ms | 137 ms | – | – | – |  |
| 50 | Delivery p95 | 143 ms | 171 ms | – | – | – |  |
| 50 | Delivery p99 | 143 ms | 171 ms | – | – | – |  |
| 50 | Time to convergence | 143 ms | 171 ms | – | – | – |  |
| 50 | Operation p95 | 17.3 µs | 19.5 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 113 MiB | 113 MiB | – | – | – |  |
| 50 | Memory retained | 20.9 MiB | 24.8 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 9.33 ms | 9.91 ms | 7.76 ms | 7.84 ms | 1.2× |  |
| 2 | Throughput | 2,573 ops/s | 3,945 ops/s | 3,094 ops/s | 3,211 ops/s | 0.831× |  |
| 2 | Delivery p50 | 539 µs | 681 µs | 634 µs | 643 µs | 0.85× |  |
| 2 | Delivery p95 | 1.38 ms | 1.86 ms | 950 µs | 983 µs | 1.45× |  |
| 2 | Delivery p99 | 1.38 ms | 1.86 ms | 950 µs | 983 µs | 1.45× |  |
| 2 | Time to convergence | 539 µs | 967 µs | 813 µs | 882 µs | 0.663× |  |
| 2 | Operation p95 | 106 µs | 113 µs | 47.2 µs | 47.6 µs | 2.24× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 47.5 MiB | 47.5 MiB | 43.9 MiB | 43.9 MiB | 1.08× |  |
| 2 | Memory retained | 400 KiB | 448 KiB | 304 KiB | 304 KiB | 1.32× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 82.3 ms | 84.5 ms | 65.8 ms | 71.4 ms | 1.25× | Yjs |
| 10 | Throughput | 1,459 ops/s | 1,613 ops/s | 1,822 ops/s | 1,888 ops/s | 0.801× | Yjs |
| 10 | Delivery p50 | 6.64 ms | 7.38 ms | 5.49 ms | 5.79 ms | 1.21× | Yjs |
| 10 | Delivery p95 | 9.48 ms | 10.2 ms | 9.86 ms | 10 ms | 0.961× |  |
| 10 | Delivery p99 | 9.48 ms | 10.2 ms | 9.86 ms | 10 ms | 0.961× |  |
| 10 | Time to convergence | 8.62 ms | 10.2 ms | 9.86 ms | 10 ms | 0.875× |  |
| 10 | Operation p95 | 101 µs | 121 µs | 58.8 µs | 77.2 µs | 1.72× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 64.9 MiB | 64.9 MiB | 53 MiB | 53 MiB | 1.22× | Yjs |
| 10 | Memory retained | 5.89 MiB | 6.62 MiB | 2.73 MiB | 3.8 MiB | 2.15× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.27 s | 2.27 s | 1.46 s | 1.58 s | 1.56× | Yjs |
| 50 | Throughput | 265 ops/s | 295 ops/s | 412 ops/s | 432 ops/s | 0.643× | Yjs |
| 50 | Delivery p50 | 182 ms | 213 ms | 123 ms | 133 ms | 1.47× | Yjs |
| 50 | Delivery p95 | 273 ms | 343 ms | 244 ms | 272 ms | 1.12× |  |
| 50 | Delivery p99 | 273 ms | 343 ms | 244 ms | 272 ms | 1.12× |  |
| 50 | Time to convergence | 273 ms | 306 ms | 244 ms | 272 ms | 1.12× |  |
| 50 | Operation p95 | 89.5 µs | 130 µs | 66.5 µs | 70.9 µs | 1.35× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.96 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 409 MiB | 409 MiB | 208 MiB | 208 MiB | 1.97× | Yjs |
| 50 | Memory retained | 119 MiB | 132 MiB | 50.6 MiB | 58.8 MiB | 2.36× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 12.4 ms | 13.1 ms | – | – | – |  |
| 2 | Throughput | 2,900 ops/s | 3,287 ops/s | – | – | – |  |
| 2 | Delivery p50 | 522 µs | 656 µs | – | – | – |  |
| 2 | Delivery p95 | 1.36 ms | 1.57 ms | – | – | – |  |
| 2 | Delivery p99 | 1.36 ms | 1.57 ms | – | – | – |  |
| 2 | Time to convergence | 662 µs | 943 µs | – | – | – |  |
| 2 | Operation p95 | 92.2 µs | 107 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 47.4 MiB | 47.4 MiB | – | – | – |  |
| 2 | Memory retained | 352 KiB | 384 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 98 ms | 99.8 ms | – | – | – |  |
| 10 | Throughput | 1,837 ops/s | 2,013 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.09 ms | 5.79 ms | – | – | – |  |
| 10 | Delivery p95 | 8.36 ms | 8.48 ms | – | – | – |  |
| 10 | Delivery p99 | 8.36 ms | 8.48 ms | – | – | – |  |
| 10 | Time to convergence | 8.04 ms | 8.36 ms | – | – | – |  |
| 10 | Operation p95 | 65 µs | 73.3 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 66.4 MiB | 66.4 MiB | – | – | – |  |
| 10 | Memory retained | 6.47 MiB | 6.77 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 2.83 s | 2.92 s | – | – | – |  |
| 50 | Throughput | 318 ops/s | 323 ops/s | – | – | – |  |
| 50 | Delivery p50 | 144 ms | 161 ms | – | – | – |  |
| 50 | Delivery p95 | 286 ms | 364 ms | – | – | – |  |
| 50 | Delivery p99 | 286 ms | 364 ms | – | – | – |  |
| 50 | Time to convergence | 286 ms | 364 ms | – | – | – |  |
| 50 | Operation p95 | 62.4 µs | 70 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 400 MiB | 400 MiB | – | – | – |  |
| 50 | Memory retained | 106 MiB | 140 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 22.7 ms | 25.9 ms | 20.6 ms | 23.7 ms | 1.1× |  |
| 2 | Throughput | 2,991 ops/s | 3,416 ops/s | 3,301 ops/s | 3,609 ops/s | 0.906× |  |
| 2 | Delivery p50 | 731 µs | 738 µs | 656 µs | 762 µs | 1.11× |  |
| 2 | Delivery p95 | 1.58 ms | 1.63 ms | 1.6 ms | 2.06 ms | 0.99× |  |
| 2 | Delivery p99 | 1.58 ms | 1.63 ms | 1.6 ms | 2.06 ms | 0.99× |  |
| 2 | Time to convergence | 970 µs | 1.15 ms | 1.6 ms | 2.06 ms | 0.608× |  |
| 2 | Operation p95 | 71.3 µs | 72.2 µs | 56 µs | 63 µs | 1.27× |  |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 48 MiB | 48 MiB | 44.5 MiB | 44.5 MiB | 1.08× |  |
| 2 | Memory retained | 528 KiB | 544 KiB | 448 KiB | 464 KiB | 1.18× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 199 ms | 208 ms | 132 ms | 136 ms | 1.5× | Yjs |
| 10 | Throughput | 1,709 ops/s | 2,302 ops/s | 2,568 ops/s | 2,582 ops/s | 0.666× | Yjs |
| 10 | Delivery p50 | 5.91 ms | 6.09 ms | 5.09 ms | 5.23 ms | 1.16× |  |
| 10 | Delivery p95 | 11.8 ms | 12.8 ms | 11.2 ms | 15.6 ms | 1.05× |  |
| 10 | Delivery p99 | 11.8 ms | 12.8 ms | 11.2 ms | 15.6 ms | 1.05× |  |
| 10 | Time to convergence | 11.2 ms | 12.8 ms | 9.61 ms | 11.2 ms | 1.17× |  |
| 10 | Operation p95 | 61.3 µs | 73.2 µs | 36.5 µs | 37.9 µs | 1.68× | Yjs |
| 10 | Bytes on the wire | 344 KiB | 344 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 70.5 MiB | 70.5 MiB | 58.1 MiB | 58.1 MiB | 1.21× | Yjs |
| 10 | Memory retained | 7.23 MiB | 9.2 MiB | 4.59 MiB | 5.36 MiB | 1.57× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.27 s | 3.91 s | 2.7 s | 3.15 s | 1.21× |  |
| 50 | Throughput | 520 ops/s | 618 ops/s | 629 ops/s | 637 ops/s | 0.828× |  |
| 50 | Delivery p50 | 110 ms | 116 ms | 123 ms | 132 ms | 0.892× |  |
| 50 | Delivery p95 | 276 ms | 459 ms | 303 ms | 340 ms | 0.912× |  |
| 50 | Delivery p99 | 276 ms | 459 ms | 303 ms | 340 ms | 0.912× |  |
| 50 | Time to convergence | 259 ms | 459 ms | 262 ms | 340 ms | 0.992× |  |
| 50 | Operation p95 | 43.9 µs | 63.3 µs | 43 µs | 57.5 µs | 1.02× |  |
| 50 | Bytes on the wire | 6.89 MiB | 6.9 MiB | 2.68 MiB | 2.68 MiB | 2.57× | Yjs |
| 50 | Peak memory | 544 MiB | 544 MiB | 319 MiB | 319 MiB | 1.71× | Yjs |
| 50 | Memory retained | 163 MiB | 183 MiB | 86.2 MiB | 97.8 MiB | 1.89× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.7 ms | 29.5 ms | 28.2 ms | 29.2 ms | 1.02× |  |
| 2 | Throughput | 488 ops/s | 498 ops/s | 496 ops/s | 502 ops/s | 0.983× |  |
| 2 | Delivery p50 | 455 µs | 466 µs | 520 µs | 522 µs | 0.875× |  |
| 2 | Delivery p95 | 25.7 ms | 26.7 ms | 25 ms | 26.4 ms | 1.03× |  |
| 2 | Delivery p99 | 25.7 ms | 26.7 ms | 25 ms | 26.4 ms | 1.03× |  |
| 2 | Time to convergence | 25.7 ms | 26.7 ms | 25 ms | 26.4 ms | 1.03× |  |
| 2 | Operation p95 | 32.8 µs | 55 µs | 19.2 µs | 25.1 µs | 1.71× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 45.8 MiB | 45.8 MiB | 43 MiB | 43 MiB | 1.07× |  |
| 2 | Memory retained | 112 KiB | 144 KiB | 128 KiB | 128 KiB | 0.875× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 38.4 ms | 38.7 ms | 28 ms | 28.3 ms | 1.37× | Yjs |
| 10 | Throughput | 1,821 ops/s | 1,966 ops/s | 2,497 ops/s | 2,530 ops/s | 0.729× | Yjs |
| 10 | Delivery p50 | 5.22 ms | 5.23 ms | 3.83 ms | 3.87 ms | 1.37× | Yjs |
| 10 | Delivery p95 | 8.28 ms | 8.3 ms | 4.26 ms | 4.66 ms | 1.94× | Yjs |
| 10 | Delivery p99 | 8.28 ms | 8.3 ms | 4.26 ms | 4.66 ms | 1.94× | Yjs |
| 10 | Time to convergence | 8.28 ms | 8.3 ms | 4.26 ms | 4.66 ms | 1.94× | Yjs |
| 10 | Operation p95 | 20 µs | 22.8 µs | 14.4 µs | 20 µs | 1.38× |  |
| 10 | Bytes on the wire | 141 KiB | 141 KiB | 77.2 KiB | 77.2 KiB | 1.82× | Yjs |
| 10 | Peak memory | 51.8 MiB | 51.8 MiB | 45.9 MiB | 45.9 MiB | 1.13× | Yjs |
| 10 | Memory retained | 1.72 MiB | 2.72 MiB | 880 KiB | 1.48 MiB | 2× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.07 s | 2.79 s | 691 ms | 794 ms | 3× | Yjs |
| 50 | Throughput | 169 ops/s | 185 ops/s | 506 ops/s | 534 ops/s | 0.333× | Yjs |
| 50 | Delivery p50 | 255 ms | 428 ms | 92.7 ms | 116 ms | 2.75× | Yjs |
| 50 | Delivery p95 | 518 ms | 635 ms | 111 ms | 125 ms | 4.67× | Yjs |
| 50 | Delivery p99 | 518 ms | 635 ms | 111 ms | 125 ms | 4.67× | Yjs |
| 50 | Time to convergence | 518 ms | 635 ms | 99.9 ms | 125 ms | 5.19× | Yjs |
| 50 | Operation p95 | 22.3 µs | 38.7 µs | 24.7 µs | 36.3 µs | 0.904× |  |
| 50 | Bytes on the wire | 3.31 MiB | 3.4 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 189 MiB | 189 MiB | 104 MiB | 104 MiB | 1.81× | Yjs |
| 50 | Memory retained | 45.5 MiB | 53.5 MiB | 17.9 MiB | 23.3 MiB | 2.54× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 11.5 ms | 11.5 ms | 10.6 ms | 11.9 ms | 1.08× |  |
| 2 | Throughput | 2,263 ops/s | 2,419 ops/s | 2,449 ops/s | 2,545 ops/s | 0.924× |  |
| 2 | Delivery p50 | 829 µs | 897 µs | 818 µs | 825 µs | 1.01× |  |
| 2 | Delivery p95 | 1.23 ms | 1.38 ms | 1.4 ms | 1.74 ms | 0.876× |  |
| 2 | Delivery p99 | 1.23 ms | 1.38 ms | 1.4 ms | 1.74 ms | 0.876× |  |
| 2 | Time to convergence | 912 µs | 1.38 ms | 1.4 ms | 1.74 ms | 0.651× |  |
| 2 | Operation p95 | 90.7 µs | 91.7 µs | 52 µs | 64.5 µs | 1.74× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 46.8 MiB | 46.8 MiB | 43.6 MiB | 43.6 MiB | 1.07× |  |
| 2 | Memory retained | 240 KiB | 256 KiB | 224 KiB | 240 KiB | 1.07× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 82.6 ms | 89 ms | 73 ms | 82.2 ms | 1.13× |  |
| 10 | Throughput | 1,574 ops/s | 1,736 ops/s | 1,782 ops/s | 2,051 ops/s | 0.884× |  |
| 10 | Delivery p50 | 5.77 ms | 5.89 ms | 5.52 ms | 6.3 ms | 1.05× |  |
| 10 | Delivery p95 | 10.3 ms | 12.1 ms | 8.94 ms | 10.3 ms | 1.15× |  |
| 10 | Delivery p99 | 10.3 ms | 12.1 ms | 8.94 ms | 10.3 ms | 1.15× |  |
| 10 | Time to convergence | 10.2 ms | 10.3 ms | 8.94 ms | 10.3 ms | 1.14× |  |
| 10 | Operation p95 | 119 µs | 124 µs | 50.9 µs | 54.8 µs | 2.34× | Yjs |
| 10 | Bytes on the wire | 189 KiB | 190 KiB | 58.9 KiB | 58.9 KiB | 3.21× | Yjs |
| 10 | Peak memory | 59.1 MiB | 59.1 MiB | 51.9 MiB | 51.9 MiB | 1.14× | Yjs |
| 10 | Memory retained | 4.06 MiB | 4.67 MiB | 2.42 MiB | 3.52 MiB | 1.68× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.11 s | 2.32 s | 2.21 s | 2.23 s | 0.954× |  |
| 50 | Throughput | 308 ops/s | 322 ops/s | 294 ops/s | 327 ops/s | 1.05× |  |
| 50 | Delivery p50 | 143 ms | 162 ms | 161 ms | 165 ms | 0.886× |  |
| 50 | Delivery p95 | 397 ms | 455 ms | 308 ms | 361 ms | 1.29× | Yjs |
| 50 | Delivery p99 | 397 ms | 455 ms | 308 ms | 361 ms | 1.29× | Yjs |
| 50 | Time to convergence | 397 ms | 455 ms | 308 ms | 361 ms | 1.29× | Yjs |
| 50 | Operation p95 | 136 µs | 146 µs | 72.9 µs | 87.1 µs | 1.87× | Yjs |
| 50 | Bytes on the wire | 4.6 MiB | 4.6 MiB | 1.38 MiB | 1.38 MiB | 3.32× | Yjs |
| 50 | Peak memory | 333 MiB | 333 MiB | 193 MiB | 193 MiB | 1.73× | Yjs |
| 50 | Memory retained | 105 MiB | 105 MiB | 46 MiB | 53.9 MiB | 2.28× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 175 ms | 185 ms | 311 ms | 333 ms | 0.563× | Loro |
| 2 | Throughput | 3,433 ops/s | 3,985 ops/s | 1,932 ops/s | 2,229 ops/s | 1.78× | Loro |
| 2 | Delivery p50 | 959 µs | 973 µs | 1.74 ms | 1.87 ms | 0.551× | Loro |
| 2 | Delivery p95 | 1.83 ms | 2.05 ms | 3.5 ms | 3.9 ms | 0.522× | Loro |
| 2 | Delivery p99 | 2.33 ms | 2.8 ms | 3.94 ms | 4.79 ms | 0.592× | Loro |
| 2 | Delivery, first tenth of the rounds | 1.06 ms | 1.51 ms | 1.68 ms | 1.92 ms | 0.63× | Loro |
| 2 | Delivery, last tenth of the rounds | 861 µs | 1.2 ms | 1.62 ms | 1.72 ms | 0.533× | Loro |
| 2 | Time to convergence | 812 µs | 1.2 ms | 2.07 ms | 2.13 ms | 0.392× | Loro |
| 2 | Operation p95 | 30.4 µs | 30.5 µs | 42.2 µs | 43.5 µs | 0.72× | Loro |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 49.4 MiB | 49.4 MiB | 49 MiB | 49 MiB | 1.01× |  |
| 2 | Memory retained | 784 KiB | 832 KiB | 1.28 MiB | 1.33 MiB | 0.598× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 3.11 s | 3.12 s | 3.47 s | 3.8 s | 0.896× | Loro |
| 10 | Throughput | 965 ops/s | 999 ops/s | 864 ops/s | 894 ops/s | 1.12× | Loro |
| 10 | Delivery p50 | 19 ms | 20.6 ms | 21.7 ms | 23.4 ms | 0.874× | Loro |
| 10 | Delivery p95 | 34.2 ms | 37.5 ms | 35.4 ms | 37.6 ms | 0.964× |  |
| 10 | Delivery p99 | 37.1 ms | 42.6 ms | 37.5 ms | 43.6 ms | 0.99× |  |
| 10 | Delivery, first tenth of the rounds | 9.26 ms | 9.81 ms | 15.9 ms | 18.4 ms | 0.584× | Loro |
| 10 | Delivery, last tenth of the rounds | 29.6 ms | 31 ms | 23.2 ms | 26.1 ms | 1.28× |  |
| 10 | Time to convergence | 28.9 ms | 34.7 ms | 25.1 ms | 37 ms | 1.15× |  |
| 10 | Operation p95 | 31.6 µs | 31.8 µs | 72.6 µs | 74.6 µs | 0.435× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 166 MiB | 166 MiB | 154 MiB | 154 MiB | 1.08× |  |
| 10 | Memory retained | 36.9 MiB | 50.7 MiB | 32.5 MiB | 41.3 MiB | 1.14× |  |
