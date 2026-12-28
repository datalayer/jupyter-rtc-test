# Stress, many concurrent consumers: macos-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `d38be46`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `d38be46` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.10.3, loro-sync 2.2.1 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 2 min 49 s |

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
| 2 | Measured time | 3.05 ms | 3.06 ms | 3.92 ms | 4.61 ms | 0.777× | Loro |
| 2 | Throughput | 6,565 ops/s | 6,640 ops/s | 5,099 ops/s | 5,212 ops/s | 1.29× | Loro |
| 2 | Delivery p50 | 532 µs | 544 µs | 723 µs | 729 µs | 0.735× | Loro |
| 2 | Delivery p95 | 646 µs | 677 µs | 827 µs | 1.38 ms | 0.781× | Loro |
| 2 | Delivery p99 | 646 µs | 677 µs | 827 µs | 1.38 ms | 0.781× | Loro |
| 2 | Time to convergence | 524 µs | 545 µs | 807 µs | 1.38 ms | 0.65× | Loro |
| 2 | Operation p95 | 19.1 µs | 19.5 µs | 14 µs | 15.3 µs | 1.36× | Yjs |
| 2 | Bytes on the wire | 3.43 KiB | 3.46 KiB | 963 B | 963 B | 3.65× | Yjs |
| 2 | Peak memory | 44.3 MiB | 44.3 MiB | 42.7 MiB | 42.7 MiB | 1.04× |  |
| 2 | Memory retained | 96 KiB | 96 KiB | 128 KiB | 144 KiB | 0.75× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 22.7 ms | 27.6 ms | 56.4 ms | 58.1 ms | 0.403× | Loro |
| 10 | Throughput | 4,398 ops/s | 4,612 ops/s | 1,773 ops/s | 1,807 ops/s | 2.48× | Loro |
| 10 | Delivery p50 | 3.89 ms | 5.3 ms | 10.6 ms | 11 ms | 0.367× | Loro |
| 10 | Delivery p95 | 6.99 ms | 7.39 ms | 13.7 ms | 15.4 ms | 0.51× | Loro |
| 10 | Delivery p99 | 6.99 ms | 7.39 ms | 13.7 ms | 15.4 ms | 0.51× | Loro |
| 10 | Time to convergence | 3.89 ms | 7.39 ms | 11.5 ms | 13.7 ms | 0.337× | Loro |
| 10 | Operation p95 | 37.7 µs | 40.9 µs | 32.9 µs | 35 µs | 1.15× |  |
| 10 | Bytes on the wire | 58.2 KiB | 58.5 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 49.5 MiB | 49.5 MiB | 45.7 MiB | 45.7 MiB | 1.08× |  |
| 10 | Memory retained | 1.41 MiB | 2.69 MiB | 992 KiB | 1.41 MiB | 1.45× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 240 ms | 297 ms | 1.23 s | 1.24 s | 0.195× | Loro |
| 50 | Throughput | 2,081 ops/s | 2,385 ops/s | 407 ops/s | 449 ops/s | 5.12× | Loro |
| 50 | Delivery p50 | 45.7 ms | 62.4 ms | 241 ms | 259 ms | 0.189× | Loro |
| 50 | Delivery p95 | 59.3 ms | 69.3 ms | 278 ms | 321 ms | 0.213× | Loro |
| 50 | Delivery p99 | 59.3 ms | 69.3 ms | 278 ms | 321 ms | 0.213× | Loro |
| 50 | Time to convergence | 45.7 ms | 69.3 ms | 255 ms | 259 ms | 0.179× | Loro |
| 50 | Operation p95 | 23.9 µs | 52.3 µs | 55.8 µs | 64 µs | 0.428× |  |
| 50 | Bytes on the wire | 1.14 MiB | 1.14 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 157 MiB | 157 MiB | 105 MiB | 105 MiB | 1.5× | Yjs |
| 50 | Memory retained | 37.3 MiB | 45.8 MiB | 19.1 MiB | 23.6 MiB | 1.96× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 10.6 ms | 11.2 ms | 12.3 ms | 12.4 ms | 0.865× |  |
| 2 | Throughput | 2,262 ops/s | 2,871 ops/s | 1,956 ops/s | 2,321 ops/s | 1.16× |  |
| 2 | Delivery p50 | 1.34 ms | 1.73 ms | 1.7 ms | 2.07 ms | 0.791× |  |
| 2 | Delivery p95 | 2.37 ms | 3.05 ms | 2.2 ms | 2.7 ms | 1.08× |  |
| 2 | Delivery p99 | 2.37 ms | 3.05 ms | 2.2 ms | 2.7 ms | 1.08× |  |
| 2 | Time to convergence | 1.37 ms | 1.65 ms | 2.07 ms | 2.47 ms | 0.663× | Loro |
| 2 | Operation p95 | 72.3 µs | 92 µs | 50.3 µs | 89.7 µs | 1.44× |  |
| 2 | Bytes on the wire | 6.04 KiB | 6.11 KiB | 3.04 KiB | 3.04 KiB | 1.99× | Yjs |
| 2 | Peak memory | 46.5 MiB | 46.5 MiB | 43.7 MiB | 43.7 MiB | 1.06× |  |
| 2 | Memory retained | 448 KiB | 480 KiB | 288 KiB | 320 KiB | 1.56× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 32.2 ms | 39.1 ms | 79.1 ms | 94.6 ms | 0.407× | Loro |
| 10 | Throughput | 3,725 ops/s | 5,137 ops/s | 1,518 ops/s | 1,936 ops/s | 2.45× | Loro |
| 10 | Delivery p50 | 4.54 ms | 4.81 ms | 12.4 ms | 12.5 ms | 0.368× | Loro |
| 10 | Delivery p95 | 7.02 ms | 11.9 ms | 19 ms | 28 ms | 0.369× | Loro |
| 10 | Delivery p99 | 7.02 ms | 11.9 ms | 19 ms | 28 ms | 0.369× | Loro |
| 10 | Time to convergence | 7.02 ms | 11.9 ms | 19 ms | 28 ms | 0.369× |  |
| 10 | Operation p95 | 47.5 µs | 114 µs | 42 µs | 78.8 µs | 1.13× |  |
| 10 | Bytes on the wire | 104 KiB | 104 KiB | 54.5 KiB | 54.5 KiB | 1.91× | Yjs |
| 10 | Peak memory | 60 MiB | 60 MiB | 51.6 MiB | 51.6 MiB | 1.16× | Yjs |
| 10 | Memory retained | 4.09 MiB | 5.39 MiB | 2.39 MiB | 3.23 MiB | 1.71× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 440 ms | 522 ms | 1.41 s | 1.48 s | 0.313× | Loro |
| 50 | Throughput | 1,363 ops/s | 1,656 ops/s | 427 ops/s | 435 ops/s | 3.19× | Loro |
| 50 | Delivery p50 | 46.1 ms | 63.5 ms | 226 ms | 230 ms | 0.204× | Loro |
| 50 | Delivery p95 | 200 ms | 208 ms | 284 ms | 294 ms | 0.703× | Loro |
| 50 | Delivery p99 | 200 ms | 208 ms | 284 ms | 294 ms | 0.703× | Loro |
| 50 | Time to convergence | 200 ms | 208 ms | 284 ms | 294 ms | 0.703× | Loro |
| 50 | Operation p95 | 36.1 µs | 49.3 µs | 29.6 µs | 30.5 µs | 1.22× | Yjs |
| 50 | Bytes on the wire | 2.13 MiB | 2.13 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 302 MiB | 302 MiB | 187 MiB | 187 MiB | 1.61× | Yjs |
| 50 | Memory retained | 83.2 MiB | 94.7 MiB | 44.5 MiB | 51.7 MiB | 1.87× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.43 ms | 3.13 ms | 2.29 ms | 4.94 ms | 1.06× |  |
| 2 | Throughput | 3,299 ops/s | 3,452 ops/s | 3,496 ops/s | 3,953 ops/s | 0.944× |  |
| 2 | Delivery p50 | 873 µs | 1.04 ms | 816 µs | 2.1 ms | 1.07× |  |
| 2 | Delivery p95 | 1.12 ms | 1.62 ms | 1.16 ms | 2.14 ms | 0.963× |  |
| 2 | Delivery p99 | 1.12 ms | 1.62 ms | 1.16 ms | 2.14 ms | 0.963× |  |
| 2 | Time to convergence | 873 µs | 1.04 ms | 980 µs | 2.14 ms | 0.891× |  |
| 2 | Operation p95 | 119 µs | 138 µs | 65.8 µs | 248 µs | 1.81× |  |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 48.7 MiB | 48.7 MiB | 45.2 MiB | 45.2 MiB | 1.08× |  |
| 2 | Memory retained | 672 KiB | 688 KiB | 432 KiB | 432 KiB | 1.56× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 16.7 ms | 16.9 ms | 20.6 ms | 32 ms | 0.813× | Loro |
| 10 | Throughput | 2,392 ops/s | 2,605 ops/s | 1,944 ops/s | 1,959 ops/s | 1.23× | Loro |
| 10 | Delivery p50 | 7.49 ms | 7.51 ms | 9.37 ms | 14.1 ms | 0.799× | Loro |
| 10 | Delivery p95 | 7.63 ms | 7.64 ms | 10.1 ms | 15.7 ms | 0.753× | Loro |
| 10 | Delivery p99 | 7.63 ms | 7.64 ms | 10.1 ms | 15.7 ms | 0.753× | Loro |
| 10 | Time to convergence | 7.63 ms | 7.64 ms | 9.37 ms | 14.1 ms | 0.814× | Loro |
| 10 | Operation p95 | 79.1 µs | 95.8 µs | 60 µs | 132 µs | 1.32× |  |
| 10 | Bytes on the wire | 84.2 KiB | 84.2 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 65.4 MiB | 65.4 MiB | 55.5 MiB | 55.5 MiB | 1.18× | Yjs |
| 10 | Memory retained | 4.77 MiB | 5.39 MiB | 3.42 MiB | 4.11 MiB | 1.39× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 279 ms | 282 ms | 469 ms | 577 ms | 0.594× | Loro |
| 50 | Throughput | 718 ops/s | 731 ops/s | 426 ops/s | 428 ops/s | 1.68× | Loro |
| 50 | Delivery p50 | 125 ms | 137 ms | 212 ms | 216 ms | 0.588× | Loro |
| 50 | Delivery p95 | 146 ms | 147 ms | 261 ms | 354 ms | 0.558× | Loro |
| 50 | Delivery p99 | 146 ms | 147 ms | 261 ms | 354 ms | 0.558× | Loro |
| 50 | Time to convergence | 146 ms | 147 ms | 261 ms | 354 ms | 0.558× | Loro |
| 50 | Operation p95 | 58.9 µs | 91.2 µs | 44.9 µs | 93 µs | 1.31× |  |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 338 MiB | 338 MiB | 206 MiB | 206 MiB | 1.64× | Yjs |
| 50 | Memory retained | 80.7 MiB | 91.9 MiB | 49.4 MiB | 56.4 MiB | 1.63× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4 ms | 4.03 ms | 2.74 ms | 3.15 ms | 1.46× | Yjs |
| 2 | Throughput | 1,998 ops/s | 2,264 ops/s | 2,923 ops/s | 3,280 ops/s | 0.684× | Yjs |
| 2 | Delivery p50 | 944 µs | 1.01 ms | 1.23 ms | 1.29 ms | 0.767× |  |
| 2 | Delivery p95 | 2.75 ms | 2.79 ms | 1.42 ms | 1.79 ms | 1.94× | Yjs |
| 2 | Delivery p99 | 2.75 ms | 2.79 ms | 1.42 ms | 1.79 ms | 1.94× | Yjs |
| 2 | Time to convergence | 944 µs | 1.01 ms | 1.29 ms | 1.42 ms | 0.734× |  |
| 2 | Operation p95 | 92.2 µs | 92.5 µs | 33.1 µs | 34.8 µs | 2.78× | Yjs |
| 2 | Bytes on the wire | 1.84 KiB | 1.84 KiB | 243 B | 243 B | 7.75× | Yjs |
| 2 | Peak memory | 80.7 MiB | 80.7 MiB | 63.5 MiB | 63.5 MiB | 1.27× | Yjs |
| 2 | Memory retained | 5.25 MiB | 5.3 MiB | 3.06 MiB | 3.12 MiB | 1.71× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 20 ms | 21 ms | 20.6 ms | 29.1 ms | 0.973× |  |
| 10 | Throughput | 1,995 ops/s | 2,231 ops/s | 1,941 ops/s | 2,131 ops/s | 1.03× |  |
| 10 | Delivery p50 | 3.74 ms | 4.53 ms | 10.1 ms | 11.6 ms | 0.37× | Loro |
| 10 | Delivery p95 | 15.7 ms | 15.7 ms | 10.1 ms | 17.1 ms | 1.55× |  |
| 10 | Delivery p99 | 15.7 ms | 15.7 ms | 10.1 ms | 17.1 ms | 1.55× |  |
| 10 | Time to convergence | 3.74 ms | 4.53 ms | 10.1 ms | 17.1 ms | 0.369× | Loro |
| 10 | Operation p95 | 22.2 µs | 48.1 µs | 16.6 µs | 17.4 µs | 1.34× | Yjs |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 144 MiB | 144 MiB | 105 MiB | 105 MiB | 1.38× | Yjs |
| 10 | Memory retained | 19.5 MiB | 19.9 MiB | 15.5 MiB | 17.2 MiB | 1.26× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 130 ms | 171 ms | 421 ms | 426 ms | 0.309× | Loro |
| 50 | Throughput | 1,537 ops/s | 1,540 ops/s | 476 ops/s | 495 ops/s | 3.23× | Loro |
| 50 | Delivery p50 | 37.7 ms | 48.4 ms | 198 ms | 204 ms | 0.191× | Loro |
| 50 | Delivery p95 | 89.3 ms | 118 ms | 221 ms | 225 ms | 0.404× | Loro |
| 50 | Delivery p99 | 89.3 ms | 118 ms | 221 ms | 225 ms | 0.404× | Loro |
| 50 | Time to convergence | 37.7 ms | 48.4 ms | 204 ms | 221 ms | 0.185× | Loro |
| 50 | Operation p95 | 36.4 µs | 47.1 µs | 13.3 µs | 15.7 µs | 2.73× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 468 MiB | 468 MiB | 315 MiB | 315 MiB | 1.49× | Yjs |
| 50 | Memory retained | 103 MiB | 104 MiB | 81.3 MiB | 94.2 MiB | 1.26× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.73 ms | 3.27 ms | 2.28 ms | 2.33 ms | 0.758× |  |
| 2 | Throughput | 4,637 ops/s | 5,390 ops/s | 3,513 ops/s | 3,680 ops/s | 1.32× |  |
| 2 | Delivery p50 | 712 µs | 1.23 ms | 820 µs | 869 µs | 0.869× |  |
| 2 | Delivery p95 | 834 µs | 1.71 ms | 879 µs | 971 µs | 0.949× |  |
| 2 | Delivery p99 | 834 µs | 1.71 ms | 879 µs | 971 µs | 0.949× |  |
| 2 | Time to convergence | 834 µs | 1.23 ms | 820 µs | 869 µs | 1.02× |  |
| 2 | Operation p95 | 60.6 µs | 79.2 µs | 101 µs | 103 µs | 0.601× | Loro |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 47.7 MiB | 47.7 MiB | 45.2 MiB | 45.2 MiB | 1.05× |  |
| 2 | Memory retained | 496 KiB | 576 KiB | 448 KiB | 480 KiB | 1.11× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 6.96 ms | 8.09 ms | – | – | – |  |
| 10 | Throughput | 5,750 ops/s | 6,561 ops/s | – | – | – |  |
| 10 | Delivery p50 | 2.65 ms | 3.65 ms | – | – | – |  |
| 10 | Delivery p95 | 3.69 ms | 3.81 ms | – | – | – |  |
| 10 | Delivery p99 | 3.69 ms | 3.81 ms | – | – | – |  |
| 10 | Time to convergence | 2.65 ms | 3.65 ms | – | – | – |  |
| 10 | Operation p95 | 20.5 µs | 21 µs | – | – | – |  |
| 10 | Bytes on the wire | 29.9 KiB | 29.9 KiB | – | – | – |  |
| 10 | Peak memory | 56.6 MiB | 56.6 MiB | – | – | – |  |
| 10 | Memory retained | 2.72 MiB | 2.83 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 74.1 ms | 78.5 ms | – | – | – |  |
| 50 | Throughput | 2,700 ops/s | 3,184 ops/s | – | – | – |  |
| 50 | Delivery p50 | 30.7 ms | 33.1 ms | – | – | – |  |
| 50 | Delivery p95 | 39.1 ms | 42.4 ms | – | – | – |  |
| 50 | Delivery p99 | 39.1 ms | 42.4 ms | – | – | – |  |
| 50 | Time to convergence | 39.1 ms | 42.4 ms | – | – | – |  |
| 50 | Operation p95 | 26 µs | 51.8 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 610 KiB | – | – | – |  |
| 50 | Peak memory | 136 MiB | 136 MiB | – | – | – |  |
| 50 | Memory retained | 24.1 MiB | 29.6 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 9.07 ms | 10.2 ms | 7.8 ms | 9.87 ms | 1.16× |  |
| 2 | Throughput | 2,645 ops/s | 2,766 ops/s | 3,078 ops/s | 3,520 ops/s | 0.859× |  |
| 2 | Delivery p50 | 717 µs | 755 µs | 625 µs | 773 µs | 1.15× |  |
| 2 | Delivery p95 | 1.02 ms | 1.18 ms | 1.15 ms | 1.71 ms | 0.89× |  |
| 2 | Delivery p99 | 1.02 ms | 1.18 ms | 1.15 ms | 1.71 ms | 0.89× |  |
| 2 | Time to convergence | 660 µs | 831 µs | 957 µs | 1.71 ms | 0.689× | Loro |
| 2 | Operation p95 | 95.7 µs | 99.5 µs | 51.2 µs | 64.8 µs | 1.87× | Yjs |
| 2 | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.4× | Yjs |
| 2 | Peak memory | 46.9 MiB | 46.9 MiB | 44.1 MiB | 44.1 MiB | 1.06× |  |
| 2 | Memory retained | 448 KiB | 480 KiB | 256 KiB | 272 KiB | 1.75× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 40.2 ms | 46.2 ms | 59.8 ms | 61.2 ms | 0.672× | Loro |
| 10 | Throughput | 2,984 ops/s | 3,280 ops/s | 2,006 ops/s | 2,346 ops/s | 1.49× | Loro |
| 10 | Delivery p50 | 3.15 ms | 3.28 ms | 4.41 ms | 4.97 ms | 0.715× | Loro |
| 10 | Delivery p95 | 4.74 ms | 6.35 ms | 9.96 ms | 10 ms | 0.476× | Loro |
| 10 | Delivery p99 | 4.74 ms | 6.35 ms | 9.96 ms | 10 ms | 0.476× | Loro |
| 10 | Time to convergence | 3.15 ms | 3.29 ms | 9.96 ms | 10 ms | 0.316× | Loro |
| 10 | Operation p95 | 88.2 µs | 107 µs | 61.9 µs | 75.2 µs | 1.43× | Yjs |
| 10 | Bytes on the wire | 199 KiB | 200 KiB | 76.6 KiB | 76.6 KiB | 2.6× | Yjs |
| 10 | Peak memory | 67.4 MiB | 67.4 MiB | 53.2 MiB | 53.2 MiB | 1.27× | Yjs |
| 10 | Memory retained | 6.25 MiB | 7.56 MiB | 2.77 MiB | 3.94 MiB | 2.26× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 673 ms | 728 ms | 1.25 s | 1.37 s | 0.538× | Loro |
| 50 | Throughput | 892 ops/s | 946 ops/s | 479 ops/s | 480 ops/s | 1.86× | Loro |
| 50 | Delivery p50 | 58.7 ms | 64.5 ms | 104 ms | 104 ms | 0.565× | Loro |
| 50 | Delivery p95 | 70.4 ms | 86.1 ms | 232 ms | 247 ms | 0.303× | Loro |
| 50 | Delivery p99 | 70.4 ms | 86.1 ms | 232 ms | 247 ms | 0.303× | Loro |
| 50 | Time to convergence | 58.1 ms | 66.3 ms | 232 ms | 247 ms | 0.25× | Loro |
| 50 | Operation p95 | 75.9 µs | 122 µs | 46.1 µs | 74.6 µs | 1.65× |  |
| 50 | Bytes on the wire | 4.28 MiB | 4.28 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 416 MiB | 416 MiB | 208 MiB | 208 MiB | 1.99× | Yjs |
| 50 | Memory retained | 109 MiB | 149 MiB | 50.5 MiB | 59.1 MiB | 2.15× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 22.7 ms | 24.7 ms | – | – | – |  |
| 2 | Throughput | 1,585 ops/s | 2,446 ops/s | – | – | – |  |
| 2 | Delivery p50 | 1.01 ms | 1.13 ms | – | – | – |  |
| 2 | Delivery p95 | 2.31 ms | 3.7 ms | – | – | – |  |
| 2 | Delivery p99 | 2.31 ms | 3.7 ms | – | – | – |  |
| 2 | Time to convergence | 1.36 ms | 2.06 ms | – | – | – |  |
| 2 | Operation p95 | 143 µs | 175 µs | – | – | – |  |
| 2 | Bytes on the wire | 11.8 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 47 MiB | 47 MiB | – | – | – |  |
| 2 | Memory retained | 448 KiB | 512 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 113 ms | 125 ms | – | – | – |  |
| 10 | Throughput | 1,593 ops/s | 1,763 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.16 ms | 6.1 ms | – | – | – |  |
| 10 | Delivery p95 | 13.8 ms | 14.4 ms | – | – | – |  |
| 10 | Delivery p99 | 13.8 ms | 14.4 ms | – | – | – |  |
| 10 | Time to convergence | 5.16 ms | 13.3 ms | – | – | – |  |
| 10 | Operation p95 | 160 µs | 191 µs | – | – | – |  |
| 10 | Bytes on the wire | 247 KiB | 248 KiB | – | – | – |  |
| 10 | Peak memory | 69.3 MiB | 69.3 MiB | – | – | – |  |
| 10 | Memory retained | 7.44 MiB | 7.48 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 1.16 s | 1.46 s | – | – | – |  |
| 50 | Throughput | 779 ops/s | 875 ops/s | – | – | – |  |
| 50 | Delivery p50 | 67 ms | 88.2 ms | – | – | – |  |
| 50 | Delivery p95 | 126 ms | 150 ms | – | – | – |  |
| 50 | Delivery p99 | 126 ms | 150 ms | – | – | – |  |
| 50 | Time to convergence | 88.2 ms | 126 ms | – | – | – |  |
| 50 | Operation p95 | 118 µs | 123 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.15 MiB | 5.29 MiB | – | – | – |  |
| 50 | Peak memory | 514 MiB | 514 MiB | – | – | – |  |
| 50 | Memory retained | 124 MiB | 218 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 48 ms | 48 ms | 43.2 ms | 47.4 ms | 1.11× |  |
| 2 | Throughput | 1,417 ops/s | 1,551 ops/s | 1,575 ops/s | 1,629 ops/s | 0.9× |  |
| 2 | Delivery p50 | 1.2 ms | 1.63 ms | 1.79 ms | 1.85 ms | 0.671× |  |
| 2 | Delivery p95 | 2.57 ms | 3.14 ms | 3.11 ms | 3.12 ms | 0.826× |  |
| 2 | Delivery p99 | 2.57 ms | 3.14 ms | 3.11 ms | 3.12 ms | 0.826× |  |
| 2 | Time to convergence | 1.92 ms | 2.26 ms | 3.06 ms | 3.11 ms | 0.628× | Loro |
| 2 | Operation p95 | 205 µs | 293 µs | 83.2 µs | 136 µs | 2.46× | Yjs |
| 2 | Bytes on the wire | 24.3 KiB | 24.4 KiB | 13.8 KiB | 13.8 KiB | 1.77× | Yjs |
| 2 | Peak memory | 47.4 MiB | 47.4 MiB | 44.6 MiB | 44.6 MiB | 1.06× |  |
| 2 | Memory retained | 688 KiB | 720 KiB | 432 KiB | 464 KiB | 1.59× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 110 ms | 144 ms | 133 ms | 277 ms | 0.83× |  |
| 10 | Throughput | 3,086 ops/s | 3,218 ops/s | 2,561 ops/s | 2,739 ops/s | 1.21× |  |
| 10 | Delivery p50 | 2.5 ms | 3.7 ms | 5.26 ms | 7.7 ms | 0.475× | Loro |
| 10 | Delivery p95 | 6.73 ms | 7.8 ms | 10.9 ms | 41.6 ms | 0.619× | Loro |
| 10 | Delivery p99 | 6.73 ms | 7.8 ms | 10.9 ms | 41.6 ms | 0.619× | Loro |
| 10 | Time to convergence | 3.46 ms | 4.02 ms | 10.9 ms | 15.9 ms | 0.318× | Loro |
| 10 | Operation p95 | 94 µs | 105 µs | 46.4 µs | 75.3 µs | 2.03× | Yjs |
| 10 | Bytes on the wire | 289 KiB | 290 KiB | 131 KiB | 131 KiB | 2.21× | Yjs |
| 10 | Peak memory | 71.6 MiB | 71.6 MiB | 58.2 MiB | 58.2 MiB | 1.23× | Yjs |
| 10 | Memory retained | 8.42 MiB | 9 MiB | 4.56 MiB | 5.5 MiB | 1.85× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.82 s | 1.86 s | 2.71 s | 2.72 s | 0.673× | Loro |
| 50 | Throughput | 932 ops/s | 969 ops/s | 628 ops/s | 677 ops/s | 1.49× | Loro |
| 50 | Delivery p50 | 31 ms | 32.1 ms | 113 ms | 117 ms | 0.275× | Loro |
| 50 | Delivery p95 | 105 ms | 129 ms | 284 ms | 316 ms | 0.369× | Loro |
| 50 | Delivery p99 | 105 ms | 129 ms | 284 ms | 316 ms | 0.369× | Loro |
| 50 | Time to convergence | 101 ms | 129 ms | 284 ms | 316 ms | 0.357× | Loro |
| 50 | Operation p95 | 48.3 µs | 54.5 µs | 43.2 µs | 79.5 µs | 1.12× |  |
| 50 | Bytes on the wire | 4.95 MiB | 4.97 MiB | 2.68 MiB | 2.68 MiB | 1.85× | Yjs |
| 50 | Peak memory | 739 MiB | 739 MiB | 318 MiB | 318 MiB | 2.33× | Yjs |
| 50 | Memory retained | 214 MiB | 276 MiB | 86.4 MiB | 96.5 MiB | 2.48× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.1 ms | 30.1 ms | 27.7 ms | 28.2 ms | 1.01× |  |
| 2 | Throughput | 499 ops/s | 504 ops/s | 506 ops/s | 508 ops/s | 0.986× |  |
| 2 | Delivery p50 | 570 µs | 589 µs | 579 µs | 585 µs | 0.984× |  |
| 2 | Delivery p95 | 24.4 ms | 26.7 ms | 24.1 ms | 24.2 ms | 1.01× |  |
| 2 | Delivery p99 | 24.4 ms | 26.7 ms | 24.1 ms | 24.2 ms | 1.01× |  |
| 2 | Time to convergence | 24.4 ms | 26.7 ms | 24.1 ms | 24.2 ms | 1.01× |  |
| 2 | Operation p95 | 56.1 µs | 104 µs | 27.2 µs | 34.8 µs | 2.06× | Yjs |
| 2 | Bytes on the wire | 20 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.09× |  |
| 2 | Peak memory | 45 MiB | 45 MiB | 43 MiB | 43 MiB | 1.05× |  |
| 2 | Memory retained | 144 KiB | 176 KiB | 112 KiB | 144 KiB | 1.29× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 29.1 ms | 29.7 ms | 30.6 ms | 33.6 ms | 0.95× |  |
| 10 | Throughput | 2,403 ops/s | 2,421 ops/s | 2,284 ops/s | 2,298 ops/s | 1.05× |  |
| 10 | Delivery p50 | 3.19 ms | 3.32 ms | 4.26 ms | 4.37 ms | 0.749× | Loro |
| 10 | Delivery p95 | 9.52 ms | 9.84 ms | 4.55 ms | 6.58 ms | 2.09× | Yjs |
| 10 | Delivery p99 | 9.52 ms | 9.84 ms | 4.55 ms | 6.58 ms | 2.09× | Yjs |
| 10 | Time to convergence | 9.52 ms | 9.84 ms | 4.55 ms | 4.68 ms | 2.09× | Yjs |
| 10 | Operation p95 | 56.7 µs | 56.9 µs | 19.8 µs | 30.4 µs | 2.87× | Yjs |
| 10 | Bytes on the wire | 138 KiB | 139 KiB | 77.2 KiB | 77.2 KiB | 1.79× | Yjs |
| 10 | Peak memory | 51.9 MiB | 51.9 MiB | 46 MiB | 46 MiB | 1.13× | Yjs |
| 10 | Memory retained | 2.52 MiB | 2.62 MiB | 880 KiB | 1.45 MiB | 2.93× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 467 ms | 490 ms | 738 ms | 850 ms | 0.633× | Loro |
| 50 | Throughput | 749 ops/s | 879 ops/s | 474 ops/s | 486 ops/s | 1.58× | Loro |
| 50 | Delivery p50 | 69.6 ms | 74.5 ms | 105 ms | 117 ms | 0.661× | Loro |
| 50 | Delivery p95 | 96.2 ms | 112 ms | 120 ms | 140 ms | 0.803× |  |
| 50 | Delivery p99 | 96.2 ms | 112 ms | 120 ms | 140 ms | 0.803× |  |
| 50 | Time to convergence | 96.2 ms | 112 ms | 108 ms | 110 ms | 0.89× |  |
| 50 | Operation p95 | 26.5 µs | 28.1 µs | 30.8 µs | 31.6 µs | 0.858× |  |
| 50 | Bytes on the wire | 3 MiB | 3.07 MiB | 1.75 MiB | 1.75 MiB | 1.71× | Yjs |
| 50 | Peak memory | 239 MiB | 239 MiB | 104 MiB | 104 MiB | 2.31× | Yjs |
| 50 | Memory retained | 51.3 MiB | 89 MiB | 17.6 MiB | 23.2 MiB | 2.91× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 13.6 ms | 15 ms | 7.06 ms | 7.3 ms | 1.93× |  |
| 2 | Throughput | 1,906 ops/s | 3,632 ops/s | 3,684 ops/s | 3,837 ops/s | 0.518× |  |
| 2 | Delivery p50 | 1.06 ms | 1.14 ms | 493 µs | 496 µs | 2.15× | Yjs |
| 2 | Delivery p95 | 1.38 ms | 1.43 ms | 879 µs | 880 µs | 1.57× |  |
| 2 | Delivery p99 | 1.38 ms | 1.43 ms | 879 µs | 880 µs | 1.57× |  |
| 2 | Time to convergence | 1.14 ms | 1.38 ms | 879 µs | 880 µs | 1.3× |  |
| 2 | Operation p95 | 115 µs | 163 µs | 31 µs | 42.8 µs | 3.7× | Yjs |
| 2 | Bytes on the wire | 8.39 KiB | 8.53 KiB | 3.12 KiB | 3.12 KiB | 2.69× | Yjs |
| 2 | Peak memory | 46.4 MiB | 46.4 MiB | 43.8 MiB | 43.8 MiB | 1.06× |  |
| 2 | Memory retained | 400 KiB | 400 KiB | 240 KiB | 256 KiB | 1.67× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 39 ms | 72.5 ms | 93.1 ms | 110 ms | 0.419× | Loro |
| 10 | Throughput | 3,330 ops/s | 3,607 ops/s | 1,396 ops/s | 1,495 ops/s | 2.38× | Loro |
| 10 | Delivery p50 | 2.88 ms | 4.38 ms | 7.37 ms | 8.34 ms | 0.392× | Loro |
| 10 | Delivery p95 | 3.88 ms | 9.44 ms | 12 ms | 12.5 ms | 0.323× | Loro |
| 10 | Delivery p99 | 3.88 ms | 9.44 ms | 12 ms | 12.5 ms | 0.323× | Loro |
| 10 | Time to convergence | 3.58 ms | 3.88 ms | 11.8 ms | 12.5 ms | 0.304× | Loro |
| 10 | Operation p95 | 73.1 µs | 132 µs | 74.2 µs | 127 µs | 0.985× |  |
| 10 | Bytes on the wire | 173 KiB | 173 KiB | 58.9 KiB | 58.9 KiB | 2.94× | Yjs |
| 10 | Peak memory | 61 MiB | 61 MiB | 52 MiB | 52 MiB | 1.17× | Yjs |
| 10 | Memory retained | 5.45 MiB | 5.69 MiB | 2.38 MiB | 3.61 MiB | 2.3× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 574 ms | 583 ms | 1.65 s | 1.73 s | 0.347× | Loro |
| 50 | Throughput | 1,132 ops/s | 1,138 ops/s | 393 ops/s | 430 ops/s | 2.88× | Loro |
| 50 | Delivery p50 | 46.9 ms | 47 ms | 118 ms | 140 ms | 0.398× | Loro |
| 50 | Delivery p95 | 53.4 ms | 55 ms | 242 ms | 298 ms | 0.221× | Loro |
| 50 | Delivery p99 | 53.4 ms | 55 ms | 242 ms | 298 ms | 0.221× | Loro |
| 50 | Time to convergence | 48.3 ms | 52.8 ms | 242 ms | 298 ms | 0.199× | Loro |
| 50 | Operation p95 | 63.2 µs | 65.2 µs | 58.2 µs | 72.5 µs | 1.08× |  |
| 50 | Bytes on the wire | 3.73 MiB | 3.73 MiB | 1.38 MiB | 1.38 MiB | 2.7× | Yjs |
| 50 | Peak memory | 407 MiB | 407 MiB | 193 MiB | 193 MiB | 2.1× | Yjs |
| 50 | Memory retained | 114 MiB | 129 MiB | 46.2 MiB | 53.8 MiB | 2.45× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 119 ms | 173 ms | 198 ms | 201 ms | 0.604× | Loro |
| 2 | Throughput | 5,021 ops/s | 5,954 ops/s | 3,033 ops/s | 3,100 ops/s | 1.66× | Loro |
| 2 | Delivery p50 | 666 µs | 778 µs | 1.21 ms | 1.26 ms | 0.552× | Loro |
| 2 | Delivery p95 | 982 µs | 1.84 ms | 1.58 ms | 1.63 ms | 0.621× |  |
| 2 | Delivery p99 | 1.54 ms | 2.61 ms | 2.12 ms | 2.79 ms | 0.728× |  |
| 2 | Delivery, first tenth of the rounds | 669 µs | 694 µs | 1.18 ms | 1.24 ms | 0.566× | Loro |
| 2 | Delivery, last tenth of the rounds | 613 µs | 729 µs | 1.3 ms | 1.43 ms | 0.47× | Loro |
| 2 | Time to convergence | 695 µs | 735 µs | 1.51 ms | 1.55 ms | 0.459× | Loro |
| 2 | Operation p95 | 23.3 µs | 46.5 µs | 16.5 µs | 16.8 µs | 1.41× | Yjs |
| 2 | Bytes on the wire | 150 KiB | 150 KiB | 41.3 KiB | 41.3 KiB | 3.63× | Yjs |
| 2 | Peak memory | 50.9 MiB | 50.9 MiB | 49 MiB | 49 MiB | 1.04× |  |
| 2 | Memory retained | 1.12 MiB | 1.2 MiB | 1.3 MiB | 1.36 MiB | 0.867× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 600 ms | 852 ms | 2.88 s | 2.89 s | 0.209× | Loro |
| 10 | Throughput | 5,000 ops/s | 5,322 ops/s | 1,043 ops/s | 1,082 ops/s | 4.79× | Loro |
| 10 | Delivery p50 | 3.65 ms | 4.53 ms | 17.6 ms | 18.4 ms | 0.207× | Loro |
| 10 | Delivery p95 | 4.52 ms | 9.71 ms | 26.9 ms | 27 ms | 0.168× | Loro |
| 10 | Delivery p99 | 5.35 ms | 10.2 ms | 33.1 ms | 33.2 ms | 0.162× | Loro |
| 10 | Delivery, first tenth of the rounds | 3.69 ms | 3.97 ms | 12.9 ms | 13.2 ms | 0.287× | Loro |
| 10 | Delivery, last tenth of the rounds | 2.97 ms | 3.63 ms | 19.7 ms | 20.3 ms | 0.151× | Loro |
| 10 | Time to convergence | 3.13 ms | 3.79 ms | 20.2 ms | 20.3 ms | 0.155× | Loro |
| 10 | Operation p95 | 20.4 µs | 46.7 µs | 60.8 µs | 65.2 µs | 0.336× | Loro |
| 10 | Bytes on the wire | 2.26 MiB | 2.26 MiB | 739 KiB | 739 KiB | 3.13× | Yjs |
| 10 | Peak memory | 163 MiB | 163 MiB | 152 MiB | 152 MiB | 1.07× |  |
| 10 | Memory retained | 28.7 MiB | 57.8 MiB | 32.3 MiB | 41.1 MiB | 0.887× |  |
