# Stress, many concurrent consumers: macos-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `262a0ea`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `262a0ea` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 3 min 47 s |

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
| 2 | Measured time | 4.63 ms | 6.54 ms | 4.59 ms | 6.18 ms | 1.01× |  |
| 2 | Throughput | 4,318 ops/s | 4,811 ops/s | 4,356 ops/s | 5,195 ops/s | 0.991× |  |
| 2 | Delivery p50 | 823 µs | 1.18 ms | 857 µs | 869 µs | 0.961× |  |
| 2 | Delivery p95 | 1.3 ms | 1.45 ms | 1.13 ms | 1.68 ms | 1.15× |  |
| 2 | Delivery p99 | 1.3 ms | 1.45 ms | 1.13 ms | 1.68 ms | 1.15× |  |
| 2 | Time to convergence | 1.3 ms | 1.45 ms | 855 µs | 869 µs | 1.52× | Yjs |
| 2 | Operation p95 | 33 µs | 45.6 µs | 13.7 µs | 31.8 µs | 2.41× |  |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 45.5 MiB | 45.5 MiB | 42.7 MiB | 42.7 MiB | 1.07× |  |
| 2 | Memory retained | 96 KiB | 96 KiB | 96 KiB | 112 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 45.2 ms | 54.2 ms | 47.5 ms | 54.1 ms | 0.951× |  |
| 10 | Throughput | 2,215 ops/s | 3,608 ops/s | 2,107 ops/s | 2,116 ops/s | 1.05× |  |
| 10 | Delivery p50 | 8.54 ms | 8.68 ms | 8.74 ms | 9.35 ms | 0.977× |  |
| 10 | Delivery p95 | 9.83 ms | 15.5 ms | 14.1 ms | 15.2 ms | 0.696× |  |
| 10 | Delivery p99 | 9.83 ms | 15.5 ms | 14.1 ms | 15.2 ms | 0.696× |  |
| 10 | Time to convergence | 8.17 ms | 8.54 ms | 8.74 ms | 14.1 ms | 0.934× |  |
| 10 | Operation p95 | 36 µs | 42.7 µs | 31.5 µs | 31.9 µs | 1.14× |  |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 50.1 MiB | 50.1 MiB | 46.2 MiB | 46.2 MiB | 1.08× |  |
| 10 | Memory retained | 1.45 MiB | 2.11 MiB | 1 MiB | 1.41 MiB | 1.45× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 851 ms | 999 ms | 1.07 s | 1.1 s | 0.798× |  |
| 50 | Throughput | 587 ops/s | 656 ops/s | 469 ops/s | 526 ops/s | 1.25× |  |
| 50 | Delivery p50 | 174 ms | 206 ms | 201 ms | 208 ms | 0.865× |  |
| 50 | Delivery p95 | 218 ms | 236 ms | 233 ms | 269 ms | 0.932× |  |
| 50 | Delivery p99 | 218 ms | 236 ms | 233 ms | 269 ms | 0.932× |  |
| 50 | Time to convergence | 218 ms | 220 ms | 201 ms | 233 ms | 1.09× |  |
| 50 | Operation p95 | 17 µs | 25.7 µs | 30.1 µs | 33.9 µs | 0.565× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 136 MiB | 136 MiB | 105 MiB | 105 MiB | 1.3× | Yjs |
| 50 | Memory retained | 25.1 MiB | 40 MiB | 19.1 MiB | 23.7 MiB | 1.32× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 10.2 ms | 10.8 ms | 6.11 ms | 13.8 ms | 1.67× |  |
| 2 | Throughput | 2,355 ops/s | 5,451 ops/s | 3,930 ops/s | 4,135 ops/s | 0.599× |  |
| 2 | Delivery p50 | 1.39 ms | 1.5 ms | 859 µs | 2.05 ms | 1.62× |  |
| 2 | Delivery p95 | 1.86 ms | 2.3 ms | 1.41 ms | 2.56 ms | 1.31× |  |
| 2 | Delivery p99 | 1.86 ms | 2.3 ms | 1.41 ms | 2.56 ms | 1.31× |  |
| 2 | Time to convergence | 1.86 ms | 2.3 ms | 1.41 ms | 2.15 ms | 1.31× |  |
| 2 | Operation p95 | 143 µs | 144 µs | 42.7 µs | 71 µs | 3.34× |  |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 47.3 MiB | 47.3 MiB | 43.7 MiB | 43.7 MiB | 1.08× |  |
| 2 | Memory retained | 320 KiB | 368 KiB | 240 KiB | 320 KiB | 1.33× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 65.1 ms | 85.1 ms | 78.3 ms | 91 ms | 0.831× |  |
| 10 | Throughput | 1,844 ops/s | 2,575 ops/s | 1,533 ops/s | 2,223 ops/s | 1.2× |  |
| 10 | Delivery p50 | 8.92 ms | 12.6 ms | 8.37 ms | 12.6 ms | 1.07× |  |
| 10 | Delivery p95 | 15.9 ms | 17.7 ms | 24.1 ms | 24.2 ms | 0.66× |  |
| 10 | Delivery p99 | 15.9 ms | 17.7 ms | 24.1 ms | 24.2 ms | 0.66× |  |
| 10 | Time to convergence | 15.9 ms | 16.6 ms | 11 ms | 19.4 ms | 1.45× |  |
| 10 | Operation p95 | 51.8 µs | 117 µs | 59.3 µs | 79.1 µs | 0.874× |  |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 59 MiB | 59 MiB | 51.8 MiB | 51.8 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.92 MiB | 4.67 MiB | 2.41 MiB | 3.23 MiB | 1.63× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.33 s | 1.59 s | 1.66 s | 1.99 s | 0.806× |  |
| 50 | Throughput | 449 ops/s | 467 ops/s | 362 ops/s | 400 ops/s | 1.24× |  |
| 50 | Delivery p50 | 172 ms | 196 ms | 264 ms | 289 ms | 0.654× | Loro |
| 50 | Delivery p95 | 419 ms | 551 ms | 316 ms | 450 ms | 1.33× |  |
| 50 | Delivery p99 | 419 ms | 551 ms | 316 ms | 450 ms | 1.33× |  |
| 50 | Time to convergence | 419 ms | 551 ms | 304 ms | 311 ms | 1.38× | Yjs |
| 50 | Operation p95 | 38 µs | 50 µs | 54 µs | 82.4 µs | 0.704× |  |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 266 MiB | 266 MiB | 187 MiB | 187 MiB | 1.42× | Yjs |
| 50 | Memory retained | 70.7 MiB | 76.7 MiB | 44.3 MiB | 51 MiB | 1.6× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.61 ms | 6.69 ms | 1.89 ms | 4.38 ms | 1.91× |  |
| 2 | Throughput | 2,216 ops/s | 2,430 ops/s | 4,233 ops/s | 4,345 ops/s | 0.523× |  |
| 2 | Delivery p50 | 1.44 ms | 2.49 ms | 792 µs | 1.67 ms | 1.82× |  |
| 2 | Delivery p95 | 1.81 ms | 2.99 ms | 853 µs | 2.17 ms | 2.12× |  |
| 2 | Delivery p99 | 1.81 ms | 2.99 ms | 853 µs | 2.17 ms | 2.12× |  |
| 2 | Time to convergence | 1.44 ms | 2.49 ms | 792 µs | 1.67 ms | 1.82× |  |
| 2 | Operation p95 | 204 µs | 415 µs | 58.4 µs | 138 µs | 3.5× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 49.3 MiB | 49.3 MiB | 45.1 MiB | 45.1 MiB | 1.09× |  |
| 2 | Memory retained | 656 KiB | 736 KiB | 448 KiB | 448 KiB | 1.46× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 38.2 ms | 40.6 ms | 23.5 ms | 38.1 ms | 1.63× |  |
| 10 | Throughput | 1,048 ops/s | 1,067 ops/s | 1,704 ops/s | 2,260 ops/s | 0.615× |  |
| 10 | Delivery p50 | 17 ms | 18.2 ms | 9.81 ms | 17.8 ms | 1.73× |  |
| 10 | Delivery p95 | 18.9 ms | 20.7 ms | 12.7 ms | 18.6 ms | 1.49× |  |
| 10 | Delivery p99 | 18.9 ms | 20.7 ms | 12.7 ms | 18.6 ms | 1.49× |  |
| 10 | Time to convergence | 17 ms | 18.2 ms | 12.7 ms | 18.6 ms | 1.34× |  |
| 10 | Operation p95 | 116 µs | 213 µs | 35.9 µs | 112 µs | 3.22× |  |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 63 MiB | 63 MiB | 55.5 MiB | 55.5 MiB | 1.14× | Yjs |
| 10 | Memory retained | 4.53 MiB | 5.34 MiB | 3.38 MiB | 3.97 MiB | 1.34× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 677 ms | 695 ms | 609 ms | 755 ms | 1.11× |  |
| 50 | Throughput | 296 ops/s | 310 ops/s | 328 ops/s | 346 ops/s | 0.9× |  |
| 50 | Delivery p50 | 272 ms | 289 ms | 296 ms | 372 ms | 0.921× |  |
| 50 | Delivery p95 | 394 ms | 394 ms | 307 ms | 374 ms | 1.28× | Yjs |
| 50 | Delivery p99 | 394 ms | 394 ms | 307 ms | 374 ms | 1.28× | Yjs |
| 50 | Time to convergence | 394 ms | 394 ms | 296 ms | 374 ms | 1.33× | Yjs |
| 50 | Operation p95 | 121 µs | 123 µs | 59.1 µs | 105 µs | 2.05× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 284 MiB | 284 MiB | 206 MiB | 206 MiB | 1.38× | Yjs |
| 50 | Memory retained | 73.2 MiB | 84.1 MiB | 49.3 MiB | 56.7 MiB | 1.49× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.1 ms | 5.61 ms | 3.53 ms | 7.75 ms | 1.16× |  |
| 2 | Throughput | 1,951 ops/s | 2,204 ops/s | 2,266 ops/s | 5,198 ops/s | 0.861× |  |
| 2 | Delivery p50 | 849 µs | 1.49 ms | 996 µs | 2.75 ms | 0.852× |  |
| 2 | Delivery p95 | 3.04 ms | 3.88 ms | 2.45 ms | 4.81 ms | 1.24× |  |
| 2 | Delivery p99 | 3.04 ms | 3.88 ms | 2.45 ms | 4.81 ms | 1.24× |  |
| 2 | Time to convergence | 849 µs | 1.49 ms | 996 µs | 2.75 ms | 0.852× |  |
| 2 | Operation p95 | 128 µs | 128 µs | 22.8 µs | 49.8 µs | 5.61× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 73.9 MiB | 73.9 MiB | 63.5 MiB | 63.5 MiB | 1.16× | Yjs |
| 2 | Memory retained | 4.61 MiB | 4.72 MiB | 3.06 MiB | 3.06 MiB | 1.51× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 37.9 ms | 41.9 ms | 26.8 ms | 33.7 ms | 1.42× |  |
| 10 | Throughput | 1,056 ops/s | 1,409 ops/s | 1,495 ops/s | 1,882 ops/s | 0.706× |  |
| 10 | Delivery p50 | 11.5 ms | 14.9 ms | 11.5 ms | 14.2 ms | 1.01× |  |
| 10 | Delivery p95 | 22.2 ms | 29.6 ms | 14.7 ms | 19.1 ms | 1.51× | Yjs |
| 10 | Delivery p99 | 22.2 ms | 29.6 ms | 14.7 ms | 19.1 ms | 1.51× | Yjs |
| 10 | Time to convergence | 11.5 ms | 14.9 ms | 11.5 ms | 19.1 ms | 1.01× |  |
| 10 | Operation p95 | 67.2 µs | 67.2 µs | 22.1 µs | 24 µs | 3.04× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 126 MiB | 126 MiB | 105 MiB | 105 MiB | 1.21× | Yjs |
| 10 | Memory retained | 20.3 MiB | 20.5 MiB | 15.5 MiB | 17.2 MiB | 1.31× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 499 ms | 541 ms | 625 ms | 695 ms | 0.798× | Loro |
| 50 | Throughput | 401 ops/s | 415 ops/s | 320 ops/s | 352 ops/s | 1.25× | Loro |
| 50 | Delivery p50 | 229 ms | 249 ms | 283 ms | 302 ms | 0.809× | Loro |
| 50 | Delivery p95 | 266 ms | 289 ms | 338 ms | 391 ms | 0.788× | Loro |
| 50 | Delivery p99 | 266 ms | 289 ms | 338 ms | 391 ms | 0.788× | Loro |
| 50 | Time to convergence | 229 ms | 249 ms | 283 ms | 302 ms | 0.809× | Loro |
| 50 | Operation p95 | 60.7 µs | 64 µs | 33.2 µs | 60.5 µs | 1.82× |  |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 405 MiB | 405 MiB | 315 MiB | 315 MiB | 1.29× | Yjs |
| 50 | Memory retained | 109 MiB | 110 MiB | 81.3 MiB | 94.3 MiB | 1.34× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.6 ms | 4.41 ms | 3.59 ms | 5.09 ms | 1× |  |
| 2 | Throughput | 2,225 ops/s | 2,659 ops/s | 2,227 ops/s | 3,402 ops/s | 0.999× |  |
| 2 | Delivery p50 | 1.51 ms | 1.71 ms | 1.26 ms | 1.93 ms | 1.2× |  |
| 2 | Delivery p95 | 1.81 ms | 2.29 ms | 1.48 ms | 2.17 ms | 1.22× |  |
| 2 | Delivery p99 | 1.81 ms | 2.29 ms | 1.48 ms | 2.17 ms | 1.22× |  |
| 2 | Time to convergence | 1.79 ms | 2.29 ms | 1.48 ms | 2.17 ms | 1.21× |  |
| 2 | Operation p95 | 168 µs | 243 µs | 244 µs | 291 µs | 0.691× |  |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 48.2 MiB | 48.2 MiB | 45.2 MiB | 45.2 MiB | 1.07× |  |
| 2 | Memory retained | 464 KiB | 480 KiB | 416 KiB | 480 KiB | 1.12× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 16.4 ms | 25.9 ms | – | – | – |  |
| 10 | Throughput | 2,438 ops/s | 2,525 ops/s | – | – | – |  |
| 10 | Delivery p50 | 6.57 ms | 10 ms | – | – | – |  |
| 10 | Delivery p95 | 9.09 ms | 14.6 ms | – | – | – |  |
| 10 | Delivery p99 | 9.09 ms | 14.6 ms | – | – | – |  |
| 10 | Time to convergence | 6.57 ms | 10 ms | – | – | – |  |
| 10 | Operation p95 | 48 µs | 57.9 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 55.3 MiB | 55.3 MiB | – | – | – |  |
| 10 | Memory retained | 2.58 MiB | 2.8 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 320 ms | 365 ms | – | – | – |  |
| 50 | Throughput | 626 ops/s | 675 ops/s | – | – | – |  |
| 50 | Delivery p50 | 141 ms | 170 ms | – | – | – |  |
| 50 | Delivery p95 | 176 ms | 192 ms | – | – | – |  |
| 50 | Delivery p99 | 176 ms | 192 ms | – | – | – |  |
| 50 | Time to convergence | 170 ms | 176 ms | – | – | – |  |
| 50 | Operation p95 | 34.3 µs | 49.5 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 112 MiB | 112 MiB | – | – | – |  |
| 50 | Memory retained | 20.5 MiB | 23.9 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 18.1 ms | 23.3 ms | 13.8 ms | 16.9 ms | 1.31× |  |
| 2 | Throughput | 1,329 ops/s | 1,805 ops/s | 1,738 ops/s | 1,949 ops/s | 0.765× |  |
| 2 | Delivery p50 | 1.51 ms | 1.77 ms | 1.07 ms | 1.48 ms | 1.41× |  |
| 2 | Delivery p95 | 2 ms | 2.42 ms | 2.06 ms | 2.21 ms | 0.973× |  |
| 2 | Delivery p99 | 2 ms | 2.42 ms | 2.06 ms | 2.21 ms | 0.973× |  |
| 2 | Time to convergence | 1.63 ms | 1.66 ms | 2.06 ms | 2.21 ms | 0.794× |  |
| 2 | Operation p95 | 237 µs | 237 µs | 84.5 µs | 112 µs | 2.8× |  |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 47.6 MiB | 47.6 MiB | 44 MiB | 44 MiB | 1.08× |  |
| 2 | Memory retained | 400 KiB | 400 KiB | 272 KiB | 288 KiB | 1.47× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 96.2 ms | 103 ms | 93.8 ms | 133 ms | 1.03× |  |
| 10 | Throughput | 1,247 ops/s | 1,276 ops/s | 1,279 ops/s | 1,758 ops/s | 0.975× |  |
| 10 | Delivery p50 | 8.11 ms | 8.37 ms | 7.44 ms | 10.3 ms | 1.09× |  |
| 10 | Delivery p95 | 14.4 ms | 15.8 ms | 15.8 ms | 26.6 ms | 0.912× |  |
| 10 | Delivery p99 | 14.4 ms | 15.8 ms | 15.8 ms | 26.6 ms | 0.912× |  |
| 10 | Time to convergence | 9.1 ms | 11.3 ms | 15.8 ms | 26.6 ms | 0.575× | Loro |
| 10 | Operation p95 | 111 µs | 129 µs | 98.5 µs | 125 µs | 1.13× |  |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 64.5 MiB | 64.5 MiB | 53.3 MiB | 53.3 MiB | 1.21× | Yjs |
| 10 | Memory retained | 5.53 MiB | 6.56 MiB | 2.78 MiB | 3.88 MiB | 1.99× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.83 s | 3.17 s | 1.64 s | 1.81 s | 1.73× | Yjs |
| 50 | Throughput | 212 ops/s | 243 ops/s | 366 ops/s | 373 ops/s | 0.578× | Yjs |
| 50 | Delivery p50 | 223 ms | 296 ms | 129 ms | 154 ms | 1.72× | Yjs |
| 50 | Delivery p95 | 457 ms | 482 ms | 282 ms | 333 ms | 1.62× |  |
| 50 | Delivery p99 | 457 ms | 482 ms | 282 ms | 333 ms | 1.62× |  |
| 50 | Time to convergence | 359 ms | 457 ms | 282 ms | 333 ms | 1.28× |  |
| 50 | Operation p95 | 127 µs | 128 µs | 70.5 µs | 103 µs | 1.8× | Yjs |
| 50 | Bytes on the wire | 4.96 MiB | 5.21 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 447 MiB | 447 MiB | 209 MiB | 209 MiB | 2.14× | Yjs |
| 50 | Memory retained | 119 MiB | 171 MiB | 50.6 MiB | 59.8 MiB | 2.35× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 20.2 ms | 22.3 ms | – | – | – |  |
| 2 | Throughput | 1,782 ops/s | 2,594 ops/s | – | – | – |  |
| 2 | Delivery p50 | 1.01 ms | 1.21 ms | – | – | – |  |
| 2 | Delivery p95 | 1.84 ms | 1.97 ms | – | – | – |  |
| 2 | Delivery p99 | 1.84 ms | 1.97 ms | – | – | – |  |
| 2 | Time to convergence | 1.14 ms | 1.97 ms | – | – | – |  |
| 2 | Operation p95 | 113 µs | 186 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 47.6 MiB | 47.6 MiB | – | – | – |  |
| 2 | Memory retained | 400 KiB | 416 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 152 ms | 156 ms | – | – | – |  |
| 10 | Throughput | 1,186 ops/s | 1,600 ops/s | – | – | – |  |
| 10 | Delivery p50 | 8.03 ms | 8.23 ms | – | – | – |  |
| 10 | Delivery p95 | 13.1 ms | 13.2 ms | – | – | – |  |
| 10 | Delivery p99 | 13.1 ms | 13.2 ms | – | – | – |  |
| 10 | Time to convergence | 9.15 ms | 11.1 ms | – | – | – |  |
| 10 | Operation p95 | 105 µs | 159 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 66 MiB | 66 MiB | – | – | – |  |
| 10 | Memory retained | 6.41 MiB | 6.92 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 4.03 s | 4.54 s | – | – | – |  |
| 50 | Throughput | 223 ops/s | 273 ops/s | – | – | – |  |
| 50 | Delivery p50 | 209 ms | 268 ms | – | – | – |  |
| 50 | Delivery p95 | 388 ms | 395 ms | – | – | – |  |
| 50 | Delivery p99 | 388 ms | 395 ms | – | – | – |  |
| 50 | Time to convergence | 366 ms | 395 ms | – | – | – |  |
| 50 | Operation p95 | 96.4 µs | 127 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.11 MiB | 6.25 MiB | – | – | – |  |
| 50 | Peak memory | 439 MiB | 439 MiB | – | – | – |  |
| 50 | Memory retained | 127 MiB | 141 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 14.4 ms | 14.8 ms | 27 ms | 38 ms | 0.535× | Loro |
| 2 | Throughput | 4,710 ops/s | 4,800 ops/s | 2,522 ops/s | 2,943 ops/s | 1.87× | Loro |
| 2 | Delivery p50 | 478 µs | 493 µs | 860 µs | 1.31 ms | 0.555× | Loro |
| 2 | Delivery p95 | 854 µs | 905 µs | 2.29 ms | 3.69 ms | 0.374× | Loro |
| 2 | Delivery p99 | 854 µs | 905 µs | 2.29 ms | 3.69 ms | 0.374× | Loro |
| 2 | Time to convergence | 614 µs | 707 µs | 1.35 ms | 2.26 ms | 0.454× | Loro |
| 2 | Operation p95 | 53.6 µs | 57.5 µs | 56.9 µs | 60 µs | 0.943× |  |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 48.1 MiB | 48.1 MiB | 44.6 MiB | 44.6 MiB | 1.08× |  |
| 2 | Memory retained | 544 KiB | 544 KiB | 448 KiB | 480 KiB | 1.21× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 177 ms | 209 ms | 128 ms | 141 ms | 1.38× |  |
| 10 | Throughput | 1,918 ops/s | 2,551 ops/s | 2,652 ops/s | 3,167 ops/s | 0.723× |  |
| 10 | Delivery p50 | 5 ms | 6.45 ms | 4.36 ms | 4.4 ms | 1.15× |  |
| 10 | Delivery p95 | 10.6 ms | 14.4 ms | 13.7 ms | 16.3 ms | 0.772× |  |
| 10 | Delivery p99 | 10.6 ms | 14.4 ms | 13.7 ms | 16.3 ms | 0.772× |  |
| 10 | Time to convergence | 10.6 ms | 11.3 ms | 7.32 ms | 11 ms | 1.44× |  |
| 10 | Operation p95 | 57.7 µs | 85.9 µs | 31.6 µs | 32.4 µs | 1.83× | Yjs |
| 10 | Bytes on the wire | 343 KiB | 343 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 69.9 MiB | 69.9 MiB | 58.1 MiB | 58.1 MiB | 1.2× | Yjs |
| 10 | Memory retained | 7.16 MiB | 8.56 MiB | 4.58 MiB | 5.3 MiB | 1.56× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.15 s | 3.21 s | 2.78 s | 2.89 s | 1.13× | Yjs |
| 50 | Throughput | 540 ops/s | 544 ops/s | 612 ops/s | 650 ops/s | 0.883× | Yjs |
| 50 | Delivery p50 | 101 ms | 103 ms | 120 ms | 122 ms | 0.848× | Loro |
| 50 | Delivery p95 | 317 ms | 349 ms | 309 ms | 347 ms | 1.03× |  |
| 50 | Delivery p99 | 317 ms | 349 ms | 309 ms | 347 ms | 1.03× |  |
| 50 | Time to convergence | 317 ms | 349 ms | 273 ms | 309 ms | 1.16× | Yjs |
| 50 | Operation p95 | 42.9 µs | 52.4 µs | 44.1 µs | 48.8 µs | 0.972× |  |
| 50 | Bytes on the wire | 6.99 MiB | 7.15 MiB | 2.68 MiB | 2.68 MiB | 2.61× | Yjs |
| 50 | Peak memory | 580 MiB | 580 MiB | 319 MiB | 319 MiB | 1.82× | Yjs |
| 50 | Memory retained | 182 MiB | 183 MiB | 86.3 MiB | 98 MiB | 2.11× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 29.1 ms | 29.2 ms | 28.4 ms | 29 ms | 1.02× |  |
| 2 | Throughput | 482 ops/s | 490 ops/s | 493 ops/s | 498 ops/s | 0.977× |  |
| 2 | Delivery p50 | 474 µs | 485 µs | 431 µs | 492 µs | 1.1× |  |
| 2 | Delivery p95 | 26 ms | 26.4 ms | 25.6 ms | 26.4 ms | 1.01× |  |
| 2 | Delivery p99 | 26 ms | 26.4 ms | 25.6 ms | 26.4 ms | 1.01× |  |
| 2 | Time to convergence | 26 ms | 26.4 ms | 25.6 ms | 26.4 ms | 1.01× |  |
| 2 | Operation p95 | 31.9 µs | 32.8 µs | 14.8 µs | 27.9 µs | 2.16× |  |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 45.9 MiB | 45.9 MiB | 43.1 MiB | 43.1 MiB | 1.07× |  |
| 2 | Memory retained | 96 KiB | 160 KiB | 96 KiB | 112 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 39 ms | 42.1 ms | 30.3 ms | 30.3 ms | 1.29× | Yjs |
| 10 | Throughput | 1,796 ops/s | 2,002 ops/s | 2,313 ops/s | 2,351 ops/s | 0.776× | Yjs |
| 10 | Delivery p50 | 5.05 ms | 5.15 ms | 4.18 ms | 4.22 ms | 1.21× | Yjs |
| 10 | Delivery p95 | 8.36 ms | 10 ms | 4.69 ms | 4.8 ms | 1.78× | Yjs |
| 10 | Delivery p99 | 8.36 ms | 10 ms | 4.69 ms | 4.8 ms | 1.78× | Yjs |
| 10 | Time to convergence | 8.36 ms | 10 ms | 4.69 ms | 4.8 ms | 1.78× | Yjs |
| 10 | Operation p95 | 26.5 µs | 34.5 µs | 16.5 µs | 17.5 µs | 1.61× |  |
| 10 | Bytes on the wire | 140 KiB | 141 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 51.8 MiB | 51.8 MiB | 46.2 MiB | 46.2 MiB | 1.12× | Yjs |
| 10 | Memory retained | 1.97 MiB | 2.38 MiB | 944 KiB | 1.5 MiB | 2.14× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.71 s | 2.27 s | 771 ms | 1.08 s | 2.22× | Yjs |
| 50 | Throughput | 204 ops/s | 216 ops/s | 454 ops/s | 531 ops/s | 0.45× | Yjs |
| 50 | Delivery p50 | 233 ms | 237 ms | 117 ms | 155 ms | 1.99× | Yjs |
| 50 | Delivery p95 | 484 ms | 727 ms | 125 ms | 243 ms | 3.86× | Yjs |
| 50 | Delivery p99 | 484 ms | 727 ms | 125 ms | 243 ms | 3.86× | Yjs |
| 50 | Time to convergence | 484 ms | 727 ms | 92.2 ms | 243 ms | 5.25× | Yjs |
| 50 | Operation p95 | 27.9 µs | 36.3 µs | 24.5 µs | 70.2 µs | 1.14× |  |
| 50 | Bytes on the wire | 3.31 MiB | 3.33 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 175 MiB | 175 MiB | 104 MiB | 104 MiB | 1.67× | Yjs |
| 50 | Memory retained | 40.2 MiB | 51.7 MiB | 17.9 MiB | 23.3 MiB | 2.24× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 9.58 ms | 16 ms | 13.6 ms | 20.3 ms | 0.704× |  |
| 2 | Throughput | 2,714 ops/s | 4,108 ops/s | 1,912 ops/s | 3,597 ops/s | 1.42× |  |
| 2 | Delivery p50 | 732 µs | 1.2 ms | 1.17 ms | 1.39 ms | 0.624× |  |
| 2 | Delivery p95 | 1.15 ms | 1.64 ms | 1.82 ms | 3.49 ms | 0.633× |  |
| 2 | Delivery p99 | 1.15 ms | 1.64 ms | 1.82 ms | 3.49 ms | 0.633× |  |
| 2 | Time to convergence | 1.15 ms | 1.39 ms | 1.23 ms | 1.94 ms | 0.933× |  |
| 2 | Operation p95 | 76.1 µs | 145 µs | 86.8 µs | 103 µs | 0.877× |  |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 47 MiB | 47 MiB | 43.6 MiB | 43.6 MiB | 1.08× |  |
| 2 | Memory retained | 272 KiB | 288 KiB | 240 KiB | 240 KiB | 1.13× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 114 ms | 128 ms | 124 ms | 172 ms | 0.917× |  |
| 10 | Throughput | 1,139 ops/s | 1,362 ops/s | 1,044 ops/s | 1,439 ops/s | 1.09× |  |
| 10 | Delivery p50 | 8.51 ms | 9.77 ms | 9.8 ms | 11.9 ms | 0.868× |  |
| 10 | Delivery p95 | 13.3 ms | 13.5 ms | 18.4 ms | 30 ms | 0.721× |  |
| 10 | Delivery p99 | 13.3 ms | 13.5 ms | 18.4 ms | 30 ms | 0.721× |  |
| 10 | Time to convergence | 12.4 ms | 13.3 ms | 18.4 ms | 30 ms | 0.676× |  |
| 10 | Operation p95 | 142 µs | 177 µs | 81.7 µs | 122 µs | 1.74× |  |
| 10 | Bytes on the wire | 188 KiB | 190 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 60.1 MiB | 60.1 MiB | 51.8 MiB | 51.8 MiB | 1.16× | Yjs |
| 10 | Memory retained | 4.36 MiB | 5.33 MiB | 2.39 MiB | 3.55 MiB | 1.82× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.82 s | 2 s | 1.59 s | 1.65 s | 1.14× |  |
| 50 | Throughput | 357 ops/s | 427 ops/s | 408 ops/s | 425 ops/s | 0.876× |  |
| 50 | Delivery p50 | 115 ms | 124 ms | 116 ms | 119 ms | 0.987× |  |
| 50 | Delivery p95 | 341 ms | 349 ms | 252 ms | 277 ms | 1.35× | Yjs |
| 50 | Delivery p99 | 341 ms | 349 ms | 252 ms | 277 ms | 1.35× | Yjs |
| 50 | Time to convergence | 341 ms | 349 ms | 252 ms | 277 ms | 1.35× | Yjs |
| 50 | Operation p95 | 82.8 µs | 86.5 µs | 44.1 µs | 52 µs | 1.88× | Yjs |
| 50 | Bytes on the wire | 4.57 MiB | 4.64 MiB | 1.38 MiB | 1.38 MiB | 3.31× | Yjs |
| 50 | Peak memory | 358 MiB | 358 MiB | 193 MiB | 193 MiB | 1.85× | Yjs |
| 50 | Memory retained | 105 MiB | 105 MiB | 45.7 MiB | 54.1 MiB | 2.29× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 226 ms | 238 ms | 292 ms | 292 ms | 0.774× | Loro |
| 2 | Throughput | 2,653 ops/s | 3,589 ops/s | 2,054 ops/s | 2,078 ops/s | 1.29× | Loro |
| 2 | Delivery p50 | 1.34 ms | 1.42 ms | 1.75 ms | 1.77 ms | 0.769× | Loro |
| 2 | Delivery p95 | 2.04 ms | 2.33 ms | 3.15 ms | 3.2 ms | 0.649× | Loro |
| 2 | Delivery p99 | 2.73 ms | 3.24 ms | 3.78 ms | 5.98 ms | 0.722× | Loro |
| 2 | Delivery, first tenth of the rounds | 1.44 ms | 1.57 ms | 1.72 ms | 1.76 ms | 0.836× | Loro |
| 2 | Delivery, last tenth of the rounds | 1.44 ms | 1.52 ms | 1.78 ms | 2.26 ms | 0.81× |  |
| 2 | Time to convergence | 933 µs | 1.52 ms | 2.34 ms | 2.86 ms | 0.399× | Loro |
| 2 | Operation p95 | 47.6 µs | 53.1 µs | 39 µs | 39.3 µs | 1.22× |  |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 49.4 MiB | 49.4 MiB | 49 MiB | 49 MiB | 1.01× |  |
| 2 | Memory retained | 720 KiB | 992 KiB | 1.28 MiB | 1.33 MiB | 0.549× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 2.7 s | 2.76 s | 3.7 s | 4.08 s | 0.732× |  |
| 10 | Throughput | 1,109 ops/s | 1,142 ops/s | 812 ops/s | 1,235 ops/s | 1.37× |  |
| 10 | Delivery p50 | 17.1 ms | 17.5 ms | 23.2 ms | 26.4 ms | 0.739× |  |
| 10 | Delivery p95 | 31 ms | 31.2 ms | 34.5 ms | 35.5 ms | 0.899× |  |
| 10 | Delivery p99 | 38.2 ms | 39.9 ms | 36.7 ms | 39.1 ms | 1.04× |  |
| 10 | Delivery, first tenth of the rounds | 8.58 ms | 9.4 ms | 13.9 ms | 26 ms | 0.616× | Loro |
| 10 | Delivery, last tenth of the rounds | 28.3 ms | 31 ms | 19.8 ms | 30.2 ms | 1.43× |  |
| 10 | Time to convergence | 31.1 ms | 39.9 ms | 22.4 ms | 33.9 ms | 1.39× |  |
| 10 | Operation p95 | 23.8 µs | 26.3 µs | 71.5 µs | 79.2 µs | 0.334× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 159 MiB | 159 MiB | 153 MiB | 153 MiB | 1.04× |  |
| 10 | Memory retained | 37.7 MiB | 42.8 MiB | 33.3 MiB | 41.3 MiB | 1.13× |  |
