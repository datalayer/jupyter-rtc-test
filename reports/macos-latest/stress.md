# Stress, many concurrent consumers: macos-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `dda4c8d`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `dda4c8d` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 3 min 26 s |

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
| 2 | Measured time | 2.98 ms | 2.98 ms | 4.5 ms | 4.65 ms | 0.662× | Loro |
| 2 | Throughput | 6,722 ops/s | 7,605 ops/s | 4,447 ops/s | 4,494 ops/s | 1.51× | Loro |
| 2 | Delivery p50 | 559 µs | 561 µs | 861 µs | 934 µs | 0.65× | Loro |
| 2 | Delivery p95 | 615 µs | 636 µs | 1.03 ms | 1.04 ms | 0.599× | Loro |
| 2 | Delivery p99 | 615 µs | 636 µs | 1.03 ms | 1.04 ms | 0.599× | Loro |
| 2 | Time to convergence | 475 µs | 531 µs | 861 µs | 1.03 ms | 0.552× | Loro |
| 2 | Operation p95 | 21 µs | 24.5 µs | 15.3 µs | 30.8 µs | 1.37× |  |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 45.4 MiB | 45.4 MiB | 42.9 MiB | 42.9 MiB | 1.06× |  |
| 2 | Memory retained | 80 KiB | 96 KiB | 80 KiB | 96 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 28.9 ms | 38.6 ms | 37.9 ms | 38.1 ms | 0.763× |  |
| 10 | Throughput | 3,458 ops/s | 3,486 ops/s | 2,638 ops/s | 2,654 ops/s | 1.31× |  |
| 10 | Delivery p50 | 5.66 ms | 7.62 ms | 7.34 ms | 7.51 ms | 0.77× |  |
| 10 | Delivery p95 | 6.04 ms | 9.58 ms | 7.66 ms | 7.88 ms | 0.789× |  |
| 10 | Delivery p99 | 6.04 ms | 9.58 ms | 7.66 ms | 7.88 ms | 0.789× |  |
| 10 | Time to convergence | 5.57 ms | 6.54 ms | 7.28 ms | 7.32 ms | 0.764× | Loro |
| 10 | Operation p95 | 24.7 µs | 28.2 µs | 13.6 µs | 13.6 µs | 1.81× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 50.1 MiB | 50.1 MiB | 46.1 MiB | 46.1 MiB | 1.09× |  |
| 10 | Memory retained | 1.53 MiB | 2.09 MiB | 1008 KiB | 1.52 MiB | 1.56× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 817 ms | 822 ms | 922 ms | 1.18 s | 0.886× | Loro |
| 50 | Throughput | 612 ops/s | 654 ops/s | 542 ops/s | 549 ops/s | 1.13× | Loro |
| 50 | Delivery p50 | 164 ms | 166 ms | 185 ms | 235 ms | 0.888× | Loro |
| 50 | Delivery p95 | 190 ms | 191 ms | 194 ms | 282 ms | 0.982× |  |
| 50 | Delivery p99 | 190 ms | 191 ms | 194 ms | 282 ms | 0.982× |  |
| 50 | Time to convergence | 166 ms | 183 ms | 192 ms | 273 ms | 0.863× |  |
| 50 | Operation p95 | 20.8 µs | 24.1 µs | 36.7 µs | 54.5 µs | 0.567× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 139 MiB | 139 MiB | 105 MiB | 105 MiB | 1.33× | Yjs |
| 50 | Memory retained | 29.9 MiB | 34.4 MiB | 19.2 MiB | 24 MiB | 1.56× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.1 ms | 5.72 ms | 9.12 ms | 12.9 ms | 0.449× | Loro |
| 2 | Throughput | 5,858 ops/s | 6,514 ops/s | 2,632 ops/s | 2,889 ops/s | 2.23× | Loro |
| 2 | Delivery p50 | 532 µs | 729 µs | 1.28 ms | 1.52 ms | 0.417× | Loro |
| 2 | Delivery p95 | 886 µs | 1.03 ms | 3.47 ms | 3.55 ms | 0.256× | Loro |
| 2 | Delivery p99 | 886 µs | 1.03 ms | 3.47 ms | 3.55 ms | 0.256× | Loro |
| 2 | Time to convergence | 886 µs | 1.03 ms | 2.15 ms | 3.55 ms | 0.413× | Loro |
| 2 | Operation p95 | 60.5 µs | 78 µs | 81.5 µs | 157 µs | 0.743× |  |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 47.3 MiB | 47.3 MiB | 44 MiB | 44 MiB | 1.07× |  |
| 2 | Memory retained | 336 KiB | 384 KiB | 288 KiB | 320 KiB | 1.17× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 47 ms | 48.2 ms | 58.9 ms | 67.6 ms | 0.799× | Loro |
| 10 | Throughput | 2,553 ops/s | 2,630 ops/s | 2,039 ops/s | 2,183 ops/s | 1.25× | Loro |
| 10 | Delivery p50 | 6.91 ms | 7.09 ms | 9.39 ms | 9.44 ms | 0.736× | Loro |
| 10 | Delivery p95 | 11.1 ms | 11.3 ms | 10.4 ms | 14 ms | 1.06× |  |
| 10 | Delivery p99 | 11.1 ms | 11.3 ms | 10.4 ms | 14 ms | 1.06× |  |
| 10 | Time to convergence | 11.1 ms | 11.3 ms | 10.4 ms | 13 ms | 1.06× |  |
| 10 | Operation p95 | 40 µs | 40.1 µs | 29.5 µs | 75.5 µs | 1.36× |  |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 58.6 MiB | 58.6 MiB | 51.8 MiB | 51.8 MiB | 1.13× | Yjs |
| 10 | Memory retained | 3.66 MiB | 4.92 MiB | 2.41 MiB | 3.19 MiB | 1.52× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.13 s | 1.14 s | 1.47 s | 1.49 s | 0.768× | Loro |
| 50 | Throughput | 532 ops/s | 549 ops/s | 409 ops/s | 514 ops/s | 1.3× | Loro |
| 50 | Delivery p50 | 163 ms | 165 ms | 250 ms | 251 ms | 0.655× | Loro |
| 50 | Delivery p95 | 345 ms | 379 ms | 271 ms | 298 ms | 1.27× | Yjs |
| 50 | Delivery p99 | 345 ms | 379 ms | 271 ms | 298 ms | 1.27× | Yjs |
| 50 | Time to convergence | 345 ms | 379 ms | 250 ms | 251 ms | 1.38× | Yjs |
| 50 | Operation p95 | 36.9 µs | 37.1 µs | 36.6 µs | 40.8 µs | 1.01× |  |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 270 MiB | 270 MiB | 187 MiB | 187 MiB | 1.44× | Yjs |
| 50 | Memory retained | 69.7 MiB | 81.5 MiB | 44.4 MiB | 51.5 MiB | 1.57× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.88 ms | 2.96 ms | 2.17 ms | 2.18 ms | 1.33× | Yjs |
| 2 | Throughput | 2,780 ops/s | 3,449 ops/s | 3,691 ops/s | 3,833 ops/s | 0.753× | Yjs |
| 2 | Delivery p50 | 1 ms | 1.15 ms | 891 µs | 945 µs | 1.12× |  |
| 2 | Delivery p95 | 1.25 ms | 1.33 ms | 953 µs | 1.04 ms | 1.31× | Yjs |
| 2 | Delivery p99 | 1.25 ms | 1.33 ms | 953 µs | 1.04 ms | 1.31× | Yjs |
| 2 | Time to convergence | 1 ms | 1.15 ms | 891 µs | 945 µs | 1.12× |  |
| 2 | Operation p95 | 193 µs | 202 µs | 55.8 µs | 69.3 µs | 3.47× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 49.3 MiB | 49.3 MiB | 45.2 MiB | 45.2 MiB | 1.09× |  |
| 2 | Memory retained | 656 KiB | 720 KiB | 432 KiB | 480 KiB | 1.52× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 23.5 ms | 23.6 ms | 19.2 ms | 19.5 ms | 1.22× | Yjs |
| 10 | Throughput | 1,705 ops/s | 2,014 ops/s | 2,081 ops/s | 2,179 ops/s | 0.82× | Yjs |
| 10 | Delivery p50 | 9.56 ms | 10.7 ms | 8.85 ms | 9.01 ms | 1.08× |  |
| 10 | Delivery p95 | 11.5 ms | 11.9 ms | 9.21 ms | 9.69 ms | 1.24× | Yjs |
| 10 | Delivery p99 | 11.5 ms | 11.9 ms | 9.21 ms | 9.69 ms | 1.24× | Yjs |
| 10 | Time to convergence | 9.56 ms | 11.5 ms | 9.21 ms | 9.69 ms | 1.04× |  |
| 10 | Operation p95 | 70.5 µs | 100 µs | 34.7 µs | 36 µs | 2.03× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 62.7 MiB | 62.7 MiB | 55.6 MiB | 55.6 MiB | 1.13× | Yjs |
| 10 | Memory retained | 4.61 MiB | 5.36 MiB | 3.42 MiB | 4.03 MiB | 1.35× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 763 ms | 796 ms | 482 ms | 514 ms | 1.58× | Yjs |
| 50 | Throughput | 262 ops/s | 264 ops/s | 415 ops/s | 463 ops/s | 0.632× | Yjs |
| 50 | Delivery p50 | 312 ms | 331 ms | 231 ms | 250 ms | 1.35× | Yjs |
| 50 | Delivery p95 | 468 ms | 470 ms | 245 ms | 257 ms | 1.91× | Yjs |
| 50 | Delivery p99 | 468 ms | 470 ms | 245 ms | 257 ms | 1.91× | Yjs |
| 50 | Time to convergence | 468 ms | 470 ms | 245 ms | 257 ms | 1.91× | Yjs |
| 50 | Operation p95 | 147 µs | 191 µs | 59.8 µs | 60.5 µs | 2.46× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 285 MiB | 285 MiB | 206 MiB | 206 MiB | 1.38× | Yjs |
| 50 | Memory retained | 73.5 MiB | 84.8 MiB | 49.3 MiB | 56.8 MiB | 1.49× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.39 ms | 23.6 ms | 4.32 ms | 4.68 ms | 1.94× | Yjs |
| 2 | Throughput | 953 ops/s | 1,292 ops/s | 1,853 ops/s | 3,323 ops/s | 0.515× | Yjs |
| 2 | Delivery p50 | 2.12 ms | 4.1 ms | 1.98 ms | 2.16 ms | 1.07× |  |
| 2 | Delivery p95 | 5.78 ms | 18.9 ms | 2.21 ms | 2.33 ms | 2.61× | Yjs |
| 2 | Delivery p99 | 5.78 ms | 18.9 ms | 2.21 ms | 2.33 ms | 2.61× | Yjs |
| 2 | Time to convergence | 2.12 ms | 4.1 ms | 1.98 ms | 2.16 ms | 1.07× |  |
| 2 | Operation p95 | 216 µs | 322 µs | 36.9 µs | 50.3 µs | 5.86× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 74.4 MiB | 74.4 MiB | 63.5 MiB | 63.5 MiB | 1.17× | Yjs |
| 2 | Memory retained | 4.7 MiB | 4.95 MiB | 3.11 MiB | 3.11 MiB | 1.51× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 28.7 ms | 28.7 ms | 24.6 ms | 28.9 ms | 1.17× |  |
| 10 | Throughput | 1,395 ops/s | 1,408 ops/s | 1,626 ops/s | 2,249 ops/s | 0.858× |  |
| 10 | Delivery p50 | 8.32 ms | 8.89 ms | 11.3 ms | 12 ms | 0.738× |  |
| 10 | Delivery p95 | 19.6 ms | 20.5 ms | 12.3 ms | 17.3 ms | 1.6× | Yjs |
| 10 | Delivery p99 | 19.6 ms | 20.5 ms | 12.3 ms | 17.3 ms | 1.6× | Yjs |
| 10 | Time to convergence | 8.32 ms | 8.89 ms | 11.3 ms | 12.3 ms | 0.738× |  |
| 10 | Operation p95 | 31.4 µs | 33 µs | 17.5 µs | 26.5 µs | 1.79× |  |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 127 MiB | 127 MiB | 104 MiB | 104 MiB | 1.21× | Yjs |
| 10 | Memory retained | 20.2 MiB | 20.4 MiB | 15.5 MiB | 17.2 MiB | 1.3× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 301 ms | 306 ms | 443 ms | 516 ms | 0.679× | Loro |
| 50 | Throughput | 664 ops/s | 683 ops/s | 451 ops/s | 512 ops/s | 1.47× | Loro |
| 50 | Delivery p50 | 138 ms | 140 ms | 220 ms | 238 ms | 0.625× | Loro |
| 50 | Delivery p95 | 159 ms | 172 ms | 221 ms | 275 ms | 0.719× | Loro |
| 50 | Delivery p99 | 159 ms | 172 ms | 221 ms | 275 ms | 0.719× | Loro |
| 50 | Time to convergence | 138 ms | 140 ms | 220 ms | 238 ms | 0.625× | Loro |
| 50 | Operation p95 | 16.7 µs | 18.4 µs | 18.6 µs | 25.8 µs | 0.895× |  |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 401 MiB | 401 MiB | 315 MiB | 315 MiB | 1.27× | Yjs |
| 50 | Memory retained | 105 MiB | 110 MiB | 81.3 MiB | 94.1 MiB | 1.3× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.52 ms | 1.55 ms | 2.12 ms | 2.23 ms | 0.717× | Loro |
| 2 | Throughput | 5,253 ops/s | 5,302 ops/s | 3,765 ops/s | 3,844 ops/s | 1.39× | Loro |
| 2 | Delivery p50 | 520 µs | 550 µs | 764 µs | 804 µs | 0.681× | Loro |
| 2 | Delivery p95 | 837 µs | 844 µs | 904 µs | 913 µs | 0.926× |  |
| 2 | Delivery p99 | 837 µs | 844 µs | 904 µs | 913 µs | 0.926× |  |
| 2 | Time to convergence | 520 µs | 550 µs | 764 µs | 804 µs | 0.681× | Loro |
| 2 | Operation p95 | 83.8 µs | 104 µs | 83.6 µs | 96.4 µs | 1× |  |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 48.3 MiB | 48.3 MiB | 45.2 MiB | 45.2 MiB | 1.07× |  |
| 2 | Memory retained | 448 KiB | 464 KiB | 432 KiB | 448 KiB | 1.04× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 11.6 ms | 12.5 ms | – | – | – |  |
| 10 | Throughput | 3,440 ops/s | 3,473 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.32 ms | 5.36 ms | – | – | – |  |
| 10 | Delivery p95 | 5.96 ms | 6.69 ms | – | – | – |  |
| 10 | Delivery p99 | 5.96 ms | 6.69 ms | – | – | – |  |
| 10 | Time to convergence | 5.32 ms | 5.36 ms | – | – | – |  |
| 10 | Operation p95 | 12.2 µs | 14.5 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 55.4 MiB | 55.4 MiB | – | – | – |  |
| 10 | Memory retained | 2.7 MiB | 2.84 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 225 ms | 241 ms | – | – | – |  |
| 50 | Throughput | 891 ops/s | 910 ops/s | – | – | – |  |
| 50 | Delivery p50 | 100 ms | 106 ms | – | – | – |  |
| 50 | Delivery p95 | 124 ms | 133 ms | – | – | – |  |
| 50 | Delivery p99 | 124 ms | 133 ms | – | – | – |  |
| 50 | Time to convergence | 124 ms | 133 ms | – | – | – |  |
| 50 | Operation p95 | 11.3 µs | 11.5 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 113 MiB | 113 MiB | – | – | – |  |
| 50 | Memory retained | 20.6 MiB | 25.6 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.99 ms | 7.21 ms | 6.5 ms | 6.57 ms | 1.07× |  |
| 2 | Throughput | 3,433 ops/s | 3,535 ops/s | 3,690 ops/s | 3,725 ops/s | 0.93× |  |
| 2 | Delivery p50 | 575 µs | 592 µs | 554 µs | 566 µs | 1.04× |  |
| 2 | Delivery p95 | 681 µs | 695 µs | 833 µs | 838 µs | 0.818× | Loro |
| 2 | Delivery p99 | 681 µs | 695 µs | 833 µs | 838 µs | 0.818× | Loro |
| 2 | Time to convergence | 586 µs | 628 µs | 833 µs | 838 µs | 0.704× | Loro |
| 2 | Operation p95 | 68.3 µs | 69.8 µs | 41.6 µs | 42.7 µs | 1.64× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 47.5 MiB | 47.5 MiB | 44.1 MiB | 44.1 MiB | 1.08× |  |
| 2 | Memory retained | 384 KiB | 448 KiB | 256 KiB | 304 KiB | 1.5× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 63.2 ms | 64.2 ms | 51.1 ms | 52.3 ms | 1.24× | Yjs |
| 10 | Throughput | 1,898 ops/s | 1,976 ops/s | 2,347 ops/s | 2,362 ops/s | 0.809× | Yjs |
| 10 | Delivery p50 | 5.4 ms | 5.41 ms | 4.34 ms | 4.34 ms | 1.25× | Yjs |
| 10 | Delivery p95 | 7.27 ms | 7.45 ms | 8.09 ms | 8.17 ms | 0.899× | Loro |
| 10 | Delivery p99 | 7.27 ms | 7.45 ms | 8.09 ms | 8.17 ms | 0.899× | Loro |
| 10 | Time to convergence | 7.27 ms | 7.45 ms | 8.09 ms | 8.17 ms | 0.899× | Loro |
| 10 | Operation p95 | 63.8 µs | 65.5 µs | 42.6 µs | 44.8 µs | 1.5× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 211 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 65.1 MiB | 65.1 MiB | 53.2 MiB | 53.2 MiB | 1.23× | Yjs |
| 10 | Memory retained | 5.47 MiB | 7.39 MiB | 2.72 MiB | 3.95 MiB | 2.01× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.11 s | 3.54 s | 1.55 s | 2 s | 2.01× | Yjs |
| 50 | Throughput | 193 ops/s | 228 ops/s | 387 ops/s | 458 ops/s | 0.499× | Yjs |
| 50 | Delivery p50 | 284 ms | 322 ms | 119 ms | 149 ms | 2.38× | Yjs |
| 50 | Delivery p95 | 460 ms | 485 ms | 293 ms | 351 ms | 1.57× | Yjs |
| 50 | Delivery p99 | 460 ms | 485 ms | 293 ms | 351 ms | 1.57× | Yjs |
| 50 | Time to convergence | 395 ms | 485 ms | 293 ms | 351 ms | 1.35× |  |
| 50 | Operation p95 | 173 µs | 179 µs | 81.1 µs | 120 µs | 2.13× | Yjs |
| 50 | Bytes on the wire | 4.96 MiB | 5.1 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 419 MiB | 419 MiB | 209 MiB | 209 MiB | 2× | Yjs |
| 50 | Memory retained | 120 MiB | 130 MiB | 50.5 MiB | 59.9 MiB | 2.38× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 29 ms | 31.3 ms | – | – | – |  |
| 2 | Throughput | 1,242 ops/s | 1,472 ops/s | – | – | – |  |
| 2 | Delivery p50 | 1.43 ms | 1.48 ms | – | – | – |  |
| 2 | Delivery p95 | 2.68 ms | 3.67 ms | – | – | – |  |
| 2 | Delivery p99 | 2.68 ms | 3.67 ms | – | – | – |  |
| 2 | Time to convergence | 1.47 ms | 2.68 ms | – | – | – |  |
| 2 | Operation p95 | 204 µs | 211 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 47.5 MiB | 47.5 MiB | – | – | – |  |
| 2 | Memory retained | 384 KiB | 448 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 169 ms | 188 ms | – | – | – |  |
| 10 | Throughput | 1,064 ops/s | 1,086 ops/s | – | – | – |  |
| 10 | Delivery p50 | 8.81 ms | 9.93 ms | – | – | – |  |
| 10 | Delivery p95 | 14.5 ms | 23.2 ms | – | – | – |  |
| 10 | Delivery p99 | 14.5 ms | 23.2 ms | – | – | – |  |
| 10 | Time to convergence | 10.4 ms | 13.2 ms | – | – | – |  |
| 10 | Operation p95 | 116 µs | 188 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 64.8 MiB | 64.8 MiB | – | – | – |  |
| 10 | Memory retained | 5.62 MiB | 6.83 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 4.14 s | 4.47 s | – | – | – |  |
| 50 | Throughput | 217 ops/s | 229 ops/s | – | – | – |  |
| 50 | Delivery p50 | 241 ms | 285 ms | – | – | – |  |
| 50 | Delivery p95 | 392 ms | 445 ms | – | – | – |  |
| 50 | Delivery p99 | 392 ms | 445 ms | – | – | – |  |
| 50 | Time to convergence | 345 ms | 354 ms | – | – | – |  |
| 50 | Operation p95 | 109 µs | 119 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.2 MiB | 6.2 MiB | – | – | – |  |
| 50 | Peak memory | 469 MiB | 469 MiB | – | – | – |  |
| 50 | Memory retained | 140 MiB | 158 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 18 ms | 23.2 ms | 26.4 ms | 29.3 ms | 0.681× |  |
| 2 | Throughput | 3,782 ops/s | 4,358 ops/s | 2,577 ops/s | 3,127 ops/s | 1.47× |  |
| 2 | Delivery p50 | 564 µs | 591 µs | 839 µs | 1.11 ms | 0.672× | Loro |
| 2 | Delivery p95 | 1.21 ms | 3.11 ms | 2.48 ms | 2.55 ms | 0.489× |  |
| 2 | Delivery p99 | 1.21 ms | 3.11 ms | 2.48 ms | 2.55 ms | 0.489× |  |
| 2 | Time to convergence | 591 µs | 1.33 ms | 906 µs | 2.24 ms | 0.653× |  |
| 2 | Operation p95 | 48.7 µs | 72.8 µs | 57.8 µs | 79.4 µs | 0.842× |  |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 48.1 MiB | 48.1 MiB | 44.6 MiB | 44.6 MiB | 1.08× |  |
| 2 | Memory retained | 560 KiB | 576 KiB | 464 KiB | 480 KiB | 1.21× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 145 ms | 184 ms | 111 ms | 124 ms | 1.3× |  |
| 10 | Throughput | 2,351 ops/s | 2,862 ops/s | 3,067 ops/s | 3,408 ops/s | 0.767× |  |
| 10 | Delivery p50 | 4.52 ms | 6.1 ms | 4.48 ms | 4.97 ms | 1.01× |  |
| 10 | Delivery p95 | 9.79 ms | 11.1 ms | 9.35 ms | 11 ms | 1.05× |  |
| 10 | Delivery p99 | 9.79 ms | 11.1 ms | 9.35 ms | 11 ms | 1.05× |  |
| 10 | Time to convergence | 7.68 ms | 11.1 ms | 8.96 ms | 9.35 ms | 0.858× |  |
| 10 | Operation p95 | 51 µs | 62.6 µs | 25.5 µs | 31.5 µs | 2× | Yjs |
| 10 | Bytes on the wire | 344 KiB | 344 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 71.4 MiB | 71.4 MiB | 58.4 MiB | 58.4 MiB | 1.22× | Yjs |
| 10 | Memory retained | 7.94 MiB | 9.27 MiB | 4.56 MiB | 5.47 MiB | 1.74× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.33 s | 3.39 s | 2.71 s | 3.05 s | 1.23× | Yjs |
| 50 | Throughput | 511 ops/s | 519 ops/s | 627 ops/s | 677 ops/s | 0.816× | Yjs |
| 50 | Delivery p50 | 97.1 ms | 99.5 ms | 118 ms | 137 ms | 0.824× | Loro |
| 50 | Delivery p95 | 338 ms | 344 ms | 249 ms | 320 ms | 1.36× |  |
| 50 | Delivery p99 | 338 ms | 344 ms | 249 ms | 320 ms | 1.36× |  |
| 50 | Time to convergence | 338 ms | 344 ms | 239 ms | 302 ms | 1.42× |  |
| 50 | Operation p95 | 41.6 µs | 45.8 µs | 36.8 µs | 48 µs | 1.13× |  |
| 50 | Bytes on the wire | 6.94 MiB | 6.99 MiB | 2.68 MiB | 2.68 MiB | 2.59× | Yjs |
| 50 | Peak memory | 566 MiB | 566 MiB | 319 MiB | 319 MiB | 1.77× | Yjs |
| 50 | Memory retained | 163 MiB | 191 MiB | 86.3 MiB | 98 MiB | 1.89× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 29 ms | 30.5 ms | 29.3 ms | 29.4 ms | 0.99× |  |
| 2 | Throughput | 482 ops/s | 495 ops/s | 477 ops/s | 486 ops/s | 1.01× |  |
| 2 | Delivery p50 | 518 µs | 593 µs | 501 µs | 518 µs | 1.03× |  |
| 2 | Delivery p95 | 25.8 ms | 27.4 ms | 26.3 ms | 26.4 ms | 0.984× |  |
| 2 | Delivery p99 | 25.8 ms | 27.4 ms | 26.3 ms | 26.4 ms | 0.984× |  |
| 2 | Time to convergence | 25.8 ms | 27.4 ms | 26.3 ms | 26.4 ms | 0.984× |  |
| 2 | Operation p95 | 28.4 µs | 29.2 µs | 15.7 µs | 30.2 µs | 1.81× |  |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 45.9 MiB | 45.9 MiB | 42.9 MiB | 42.9 MiB | 1.07× |  |
| 2 | Memory retained | 112 KiB | 160 KiB | 96 KiB | 144 KiB | 1.17× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 38 ms | 48.6 ms | 28.4 ms | 28.9 ms | 1.34× | Yjs |
| 10 | Throughput | 1,844 ops/s | 1,928 ops/s | 2,463 ops/s | 2,528 ops/s | 0.749× | Yjs |
| 10 | Delivery p50 | 5.31 ms | 7.15 ms | 3.88 ms | 4.06 ms | 1.37× | Yjs |
| 10 | Delivery p95 | 8.46 ms | 11.5 ms | 4.33 ms | 4.39 ms | 1.95× | Yjs |
| 10 | Delivery p99 | 8.46 ms | 11.5 ms | 4.33 ms | 4.39 ms | 1.95× | Yjs |
| 10 | Time to convergence | 8.46 ms | 11.5 ms | 4.33 ms | 4.39 ms | 1.95× | Yjs |
| 10 | Operation p95 | 25.8 µs | 30.7 µs | 17.2 µs | 17.7 µs | 1.5× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 141 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 51.7 MiB | 51.7 MiB | 46.2 MiB | 46.2 MiB | 1.12× | Yjs |
| 10 | Memory retained | 2.09 MiB | 2.36 MiB | 976 KiB | 1.64 MiB | 2.2× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.92 s | 2.15 s | 656 ms | 775 ms | 2.93× | Yjs |
| 50 | Throughput | 182 ops/s | 185 ops/s | 534 ops/s | 579 ops/s | 0.341× | Yjs |
| 50 | Delivery p50 | 234 ms | 248 ms | 93.4 ms | 111 ms | 2.5× | Yjs |
| 50 | Delivery p95 | 573 ms | 612 ms | 104 ms | 125 ms | 5.48× | Yjs |
| 50 | Delivery p99 | 573 ms | 612 ms | 104 ms | 125 ms | 5.48× | Yjs |
| 50 | Time to convergence | 573 ms | 612 ms | 93.4 ms | 125 ms | 6.13× | Yjs |
| 50 | Operation p95 | 19.9 µs | 24.8 µs | 25.4 µs | 56.9 µs | 0.785× |  |
| 50 | Bytes on the wire | 3.32 MiB | 3.46 MiB | 1.75 MiB | 1.75 MiB | 1.9× | Yjs |
| 50 | Peak memory | 195 MiB | 195 MiB | 104 MiB | 104 MiB | 1.87× | Yjs |
| 50 | Memory retained | 41.3 MiB | 70.7 MiB | 17.9 MiB | 23.3 MiB | 2.3× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 7.38 ms | 7.77 ms | 7.15 ms | 7.82 ms | 1.03× |  |
| 2 | Throughput | 3,521 ops/s | 3,634 ops/s | 3,636 ops/s | 3,772 ops/s | 0.968× |  |
| 2 | Delivery p50 | 525 µs | 539 µs | 527 µs | 557 µs | 0.998× |  |
| 2 | Delivery p95 | 788 µs | 878 µs | 865 µs | 981 µs | 0.91× |  |
| 2 | Delivery p99 | 788 µs | 878 µs | 865 µs | 981 µs | 0.91× |  |
| 2 | Time to convergence | 750 µs | 780 µs | 865 µs | 981 µs | 0.867× | Loro |
| 2 | Operation p95 | 70.8 µs | 72 µs | 32.4 µs | 41.6 µs | 2.19× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 47.1 MiB | 47.1 MiB | 43.9 MiB | 43.9 MiB | 1.07× |  |
| 2 | Memory retained | 272 KiB | 320 KiB | 256 KiB | 272 KiB | 1.06× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 57 ms | 58.1 ms | 59.2 ms | 61.4 ms | 0.963× |  |
| 10 | Throughput | 2,280 ops/s | 2,292 ops/s | 2,194 ops/s | 2,229 ops/s | 1.04× |  |
| 10 | Delivery p50 | 4.15 ms | 4.15 ms | 4.35 ms | 4.54 ms | 0.954× |  |
| 10 | Delivery p95 | 7.38 ms | 7.4 ms | 8.26 ms | 8.78 ms | 0.893× | Loro |
| 10 | Delivery p99 | 7.38 ms | 7.4 ms | 8.26 ms | 8.78 ms | 0.893× | Loro |
| 10 | Time to convergence | 7.38 ms | 7.4 ms | 8.26 ms | 8.78 ms | 0.893× | Loro |
| 10 | Operation p95 | 76.5 µs | 77.4 µs | 45.4 µs | 47.9 µs | 1.69× | Yjs |
| 10 | Bytes on the wire | 189 KiB | 189 KiB | 58.9 KiB | 58.9 KiB | 3.21× | Yjs |
| 10 | Peak memory | 59.7 MiB | 59.7 MiB | 52.1 MiB | 52.1 MiB | 1.15× | Yjs |
| 10 | Memory retained | 3.98 MiB | 5.42 MiB | 2.34 MiB | 3.73 MiB | 1.7× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.64 s | 1.74 s | 1.71 s | 1.78 s | 0.96× |  |
| 50 | Throughput | 397 ops/s | 451 ops/s | 381 ops/s | 436 ops/s | 1.04× |  |
| 50 | Delivery p50 | 112 ms | 115 ms | 122 ms | 128 ms | 0.924× |  |
| 50 | Delivery p95 | 270 ms | 364 ms | 249 ms | 281 ms | 1.08× |  |
| 50 | Delivery p99 | 270 ms | 364 ms | 249 ms | 281 ms | 1.08× |  |
| 50 | Time to convergence | 270 ms | 364 ms | 249 ms | 281 ms | 1.08× |  |
| 50 | Operation p95 | 87.5 µs | 92.2 µs | 47.5 µs | 56.8 µs | 1.84× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 320 MiB | 320 MiB | 193 MiB | 193 MiB | 1.65× | Yjs |
| 50 | Memory retained | 86.5 MiB | 98.4 MiB | 45.7 MiB | 54 MiB | 1.89× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 121 ms | 122 ms | 173 ms | 174 ms | 0.7× | Loro |
| 2 | Throughput | 4,954 ops/s | 5,324 ops/s | 3,466 ops/s | 3,569 ops/s | 1.43× | Loro |
| 2 | Delivery p50 | 713 µs | 734 µs | 1.05 ms | 1.07 ms | 0.68× | Loro |
| 2 | Delivery p95 | 933 µs | 1.12 ms | 1.42 ms | 1.55 ms | 0.656× | Loro |
| 2 | Delivery p99 | 1.29 ms | 1.53 ms | 1.79 ms | 1.86 ms | 0.722× | Loro |
| 2 | Delivery, first tenth of the rounds | 744 µs | 842 µs | 1.1 ms | 1.1 ms | 0.679× | Loro |
| 2 | Delivery, last tenth of the rounds | 740 µs | 957 µs | 1.04 ms | 1.13 ms | 0.71× | Loro |
| 2 | Time to convergence | 747 µs | 939 µs | 1.14 ms | 1.35 ms | 0.658× | Loro |
| 2 | Operation p95 | 14.4 µs | 15.3 µs | 15 µs | 16.5 µs | 0.958× |  |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 49.5 MiB | 49.5 MiB | 49.1 MiB | 49.1 MiB | 1.01× |  |
| 2 | Memory retained | 768 KiB | 832 KiB | 1.31 MiB | 1.31 MiB | 0.571× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 2.67 s | 2.88 s | 2.63 s | 2.86 s | 1.01× |  |
| 10 | Throughput | 1,124 ops/s | 1,190 ops/s | 1,140 ops/s | 1,178 ops/s | 0.986× |  |
| 10 | Delivery p50 | 17.6 ms | 18.6 ms | 16.7 ms | 18.3 ms | 1.05× |  |
| 10 | Delivery p95 | 29.5 ms | 30.3 ms | 24.1 ms | 27.7 ms | 1.22× |  |
| 10 | Delivery p99 | 36.9 ms | 37.3 ms | 28.7 ms | 34.7 ms | 1.28× |  |
| 10 | Delivery, first tenth of the rounds | 8.61 ms | 8.83 ms | 13.2 ms | 13.5 ms | 0.65× | Loro |
| 10 | Delivery, last tenth of the rounds | 24.8 ms | 27.3 ms | 18.8 ms | 19.6 ms | 1.32× | Yjs |
| 10 | Time to convergence | 24.7 ms | 26.1 ms | 19.1 ms | 19.5 ms | 1.29× | Yjs |
| 10 | Operation p95 | 22.7 µs | 26.1 µs | 58.3 µs | 59.4 µs | 0.389× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 159 MiB | 159 MiB | 153 MiB | 153 MiB | 1.04× |  |
| 10 | Memory retained | 37.6 MiB | 42.6 MiB | 32 MiB | 41.8 MiB | 1.18× |  |
