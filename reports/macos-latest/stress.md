# Stress, many concurrent consumers: macos-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-27, commit `9a0e4a3`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `9a0e4a3` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 3 min 44 s |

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
| 2 | Measured time | 6.68 ms | 7.95 ms | 5.24 ms | 9.16 ms | 1.28× |  |
| 2 | Throughput | 2,992 ops/s | 3,706 ops/s | 3,817 ops/s | 3,891 ops/s | 0.784× |  |
| 2 | Delivery p50 | 1.36 ms | 1.44 ms | 1 ms | 1.47 ms | 1.36× |  |
| 2 | Delivery p95 | 1.56 ms | 2.08 ms | 1.23 ms | 2.61 ms | 1.27× |  |
| 2 | Delivery p99 | 1.56 ms | 2.08 ms | 1.23 ms | 2.61 ms | 1.27× |  |
| 2 | Time to convergence | 1.02 ms | 1.56 ms | 1.23 ms | 1.47 ms | 0.824× |  |
| 2 | Operation p95 | 56.6 µs | 78.9 µs | 16.3 µs | 48.6 µs | 3.47× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 45.4 MiB | 45.4 MiB | 42.9 MiB | 42.9 MiB | 1.06× |  |
| 2 | Memory retained | 48 KiB | 112 KiB | 112 KiB | 144 KiB | 0.429× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 36.2 ms | 46.5 ms | 73.3 ms | 95.7 ms | 0.494× | Loro |
| 10 | Throughput | 2,763 ops/s | 2,878 ops/s | 1,365 ops/s | 1,528 ops/s | 2.02× | Loro |
| 10 | Delivery p50 | 7.07 ms | 7.96 ms | 11.9 ms | 15.1 ms | 0.596× | Loro |
| 10 | Delivery p95 | 7.97 ms | 12.5 ms | 18.8 ms | 40.2 ms | 0.424× | Loro |
| 10 | Delivery p99 | 7.97 ms | 12.5 ms | 18.8 ms | 40.2 ms | 0.424× | Loro |
| 10 | Time to convergence | 7.07 ms | 7.89 ms | 11.1 ms | 11.1 ms | 0.637× | Loro |
| 10 | Operation p95 | 29.6 µs | 36.9 µs | 36.2 µs | 51.9 µs | 0.817× |  |
| 10 | Bytes on the wire | 101 KiB | 102 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 50.1 MiB | 50.1 MiB | 45.7 MiB | 45.7 MiB | 1.1× |  |
| 10 | Memory retained | 1.47 MiB | 2.12 MiB | 944 KiB | 1.52 MiB | 1.59× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 771 ms | 780 ms | 1.12 s | 1.12 s | 0.691× | Loro |
| 50 | Throughput | 648 ops/s | 661 ops/s | 448 ops/s | 461 ops/s | 1.45× | Loro |
| 50 | Delivery p50 | 154 ms | 156 ms | 222 ms | 223 ms | 0.695× | Loro |
| 50 | Delivery p95 | 178 ms | 183 ms | 229 ms | 240 ms | 0.78× | Loro |
| 50 | Delivery p99 | 178 ms | 183 ms | 229 ms | 240 ms | 0.78× | Loro |
| 50 | Time to convergence | 173 ms | 183 ms | 223 ms | 240 ms | 0.776× | Loro |
| 50 | Operation p95 | 15.2 µs | 17 µs | 42.5 µs | 54 µs | 0.359× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 140 MiB | 140 MiB | 105 MiB | 105 MiB | 1.33× | Yjs |
| 50 | Memory retained | 29.7 MiB | 39.4 MiB | 19.1 MiB | 23.5 MiB | 1.55× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.11 ms | 6.97 ms | 6.44 ms | 10.6 ms | 0.948× |  |
| 2 | Throughput | 3,931 ops/s | 4,316 ops/s | 3,726 ops/s | 3,919 ops/s | 1.05× |  |
| 2 | Delivery p50 | 832 µs | 967 µs | 1.02 ms | 1.15 ms | 0.819× |  |
| 2 | Delivery p95 | 1.22 ms | 1.61 ms | 1.18 ms | 2.65 ms | 1.03× |  |
| 2 | Delivery p99 | 1.22 ms | 1.61 ms | 1.18 ms | 2.65 ms | 1.03× |  |
| 2 | Time to convergence | 1.22 ms | 1.61 ms | 1.13 ms | 2.65 ms | 1.09× |  |
| 2 | Operation p95 | 74.2 µs | 126 µs | 63.2 µs | 144 µs | 1.17× |  |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 47.1 MiB | 47.1 MiB | 43.8 MiB | 43.8 MiB | 1.07× |  |
| 2 | Memory retained | 288 KiB | 352 KiB | 272 KiB | 320 KiB | 1.06× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 71.3 ms | 81.8 ms | 54 ms | 66.5 ms | 1.32× |  |
| 10 | Throughput | 1,683 ops/s | 1,901 ops/s | 2,221 ops/s | 2,272 ops/s | 0.758× |  |
| 10 | Delivery p50 | 10.1 ms | 10.3 ms | 8.58 ms | 10.4 ms | 1.18× |  |
| 10 | Delivery p95 | 20.9 ms | 21.6 ms | 9.8 ms | 12.4 ms | 2.13× | Yjs |
| 10 | Delivery p99 | 20.9 ms | 21.6 ms | 9.8 ms | 12.4 ms | 2.13× | Yjs |
| 10 | Time to convergence | 20.9 ms | 21.6 ms | 9.8 ms | 11.9 ms | 2.13× | Yjs |
| 10 | Operation p95 | 55.2 µs | 71.4 µs | 27.3 µs | 29.2 µs | 2.02× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 58.8 MiB | 58.8 MiB | 51.3 MiB | 51.3 MiB | 1.15× | Yjs |
| 10 | Memory retained | 3.98 MiB | 4.48 MiB | 2.36 MiB | 3.08 MiB | 1.69× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.34 s | 1.36 s | 1.42 s | 1.86 s | 0.94× |  |
| 50 | Throughput | 449 ops/s | 450 ops/s | 422 ops/s | 426 ops/s | 1.06× |  |
| 50 | Delivery p50 | 186 ms | 194 ms | 231 ms | 273 ms | 0.805× | Loro |
| 50 | Delivery p95 | 430 ms | 462 ms | 267 ms | 374 ms | 1.61× | Yjs |
| 50 | Delivery p99 | 430 ms | 462 ms | 267 ms | 374 ms | 1.61× | Yjs |
| 50 | Time to convergence | 430 ms | 462 ms | 266 ms | 267 ms | 1.62× | Yjs |
| 50 | Operation p95 | 56.5 µs | 81 µs | 37.4 µs | 64.9 µs | 1.51× |  |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 270 MiB | 270 MiB | 188 MiB | 188 MiB | 1.44× | Yjs |
| 50 | Memory retained | 69.5 MiB | 82.3 MiB | 44.3 MiB | 51.7 MiB | 1.57× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.85 ms | 8.14 ms | 3.31 ms | 4.9 ms | 1.17× |  |
| 2 | Throughput | 2,077 ops/s | 2,458 ops/s | 2,419 ops/s | 3,371 ops/s | 0.858× |  |
| 2 | Delivery p50 | 1.37 ms | 2.69 ms | 1.11 ms | 1.84 ms | 1.23× |  |
| 2 | Delivery p95 | 1.73 ms | 3.65 ms | 1.55 ms | 2.51 ms | 1.11× |  |
| 2 | Delivery p99 | 1.73 ms | 3.65 ms | 1.55 ms | 2.51 ms | 1.11× |  |
| 2 | Time to convergence | 1.37 ms | 3.65 ms | 1.11 ms | 2.51 ms | 1.23× |  |
| 2 | Operation p95 | 355 µs | 473 µs | 155 µs | 190 µs | 2.29× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 49.5 MiB | 49.5 MiB | 45.3 MiB | 45.3 MiB | 1.09× |  |
| 2 | Memory retained | 656 KiB | 672 KiB | 432 KiB | 432 KiB | 1.52× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 39.4 ms | 40.7 ms | 28.9 ms | 46.4 ms | 1.36× |  |
| 10 | Throughput | 1,016 ops/s | 1,154 ops/s | 1,384 ops/s | 1,922 ops/s | 0.734× |  |
| 10 | Delivery p50 | 15.2 ms | 15.4 ms | 12.4 ms | 19.3 ms | 1.22× |  |
| 10 | Delivery p95 | 20.9 ms | 23.2 ms | 14.9 ms | 25.2 ms | 1.4× |  |
| 10 | Delivery p99 | 20.9 ms | 23.2 ms | 14.9 ms | 25.2 ms | 1.4× |  |
| 10 | Time to convergence | 16.6 ms | 23.2 ms | 12.4 ms | 19.3 ms | 1.34× |  |
| 10 | Operation p95 | 190 µs | 212 µs | 84.3 µs | 102 µs | 2.25× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 62.8 MiB | 62.8 MiB | 55.6 MiB | 55.6 MiB | 1.13× | Yjs |
| 10 | Memory retained | 4.5 MiB | 5.39 MiB | 3.39 MiB | 3.98 MiB | 1.33× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 885 ms | 906 ms | 821 ms | 828 ms | 1.08× |  |
| 50 | Throughput | 226 ops/s | 243 ops/s | 244 ops/s | 320 ops/s | 0.927× |  |
| 50 | Delivery p50 | 397 ms | 423 ms | 383 ms | 390 ms | 1.04× |  |
| 50 | Delivery p95 | 463 ms | 496 ms | 419 ms | 435 ms | 1.1× |  |
| 50 | Delivery p99 | 463 ms | 496 ms | 419 ms | 435 ms | 1.1× |  |
| 50 | Time to convergence | 463 ms | 496 ms | 383 ms | 419 ms | 1.21× | Yjs |
| 50 | Operation p95 | 178 µs | 193 µs | 127 µs | 191 µs | 1.4× |  |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 284 MiB | 284 MiB | 206 MiB | 206 MiB | 1.38× | Yjs |
| 50 | Memory retained | 73 MiB | 84.7 MiB | 49.3 MiB | 56.6 MiB | 1.48× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.28 ms | 9.95 ms | 3.34 ms | 4.23 ms | 1.88× | Yjs |
| 2 | Throughput | 1,274 ops/s | 1,542 ops/s | 2,394 ops/s | 3,285 ops/s | 0.532× | Yjs |
| 2 | Delivery p50 | 1.95 ms | 3.96 ms | 1.56 ms | 1.59 ms | 1.25× |  |
| 2 | Delivery p95 | 4.09 ms | 5.68 ms | 1.62 ms | 2.39 ms | 2.52× | Yjs |
| 2 | Delivery p99 | 4.09 ms | 5.68 ms | 1.62 ms | 2.39 ms | 2.52× | Yjs |
| 2 | Time to convergence | 1.95 ms | 3.96 ms | 1.56 ms | 2.39 ms | 1.25× |  |
| 2 | Operation p95 | 117 µs | 172 µs | 34.6 µs | 87 µs | 3.39× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 74.6 MiB | 74.6 MiB | 63.5 MiB | 63.5 MiB | 1.17× | Yjs |
| 2 | Memory retained | 4.7 MiB | 4.88 MiB | 3.05 MiB | 3.14 MiB | 1.54× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 41.5 ms | 60.9 ms | 31.8 ms | 41.7 ms | 1.3× |  |
| 10 | Throughput | 965 ops/s | 992 ops/s | 1,257 ops/s | 1,292 ops/s | 0.767× |  |
| 10 | Delivery p50 | 11.5 ms | 17.4 ms | 13.7 ms | 15.4 ms | 0.838× |  |
| 10 | Delivery p95 | 29.9 ms | 42.5 ms | 17.9 ms | 25.7 ms | 1.67× | Yjs |
| 10 | Delivery p99 | 29.9 ms | 42.5 ms | 17.9 ms | 25.7 ms | 1.67× | Yjs |
| 10 | Time to convergence | 11.5 ms | 17.4 ms | 15.4 ms | 17.9 ms | 0.744× |  |
| 10 | Operation p95 | 38.3 µs | 72.4 µs | 22 µs | 41.2 µs | 1.74× |  |
| 10 | Bytes on the wire | 50.7 KiB | 51.6 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 127 MiB | 127 MiB | 105 MiB | 105 MiB | 1.21× | Yjs |
| 10 | Memory retained | 20.2 MiB | 20.5 MiB | 15.5 MiB | 17.1 MiB | 1.31× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 337 ms | 355 ms | 627 ms | 631 ms | 0.537× | Loro |
| 50 | Throughput | 594 ops/s | 618 ops/s | 319 ops/s | 388 ops/s | 1.86× | Loro |
| 50 | Delivery p50 | 143 ms | 148 ms | 271 ms | 292 ms | 0.527× | Loro |
| 50 | Delivery p95 | 192 ms | 204 ms | 336 ms | 353 ms | 0.57× | Loro |
| 50 | Delivery p99 | 192 ms | 204 ms | 336 ms | 353 ms | 0.57× | Loro |
| 50 | Time to convergence | 143 ms | 148 ms | 271 ms | 292 ms | 0.527× | Loro |
| 50 | Operation p95 | 19.8 µs | 27.3 µs | 29.5 µs | 34 µs | 0.67× |  |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 402 MiB | 402 MiB | 315 MiB | 315 MiB | 1.27× | Yjs |
| 50 | Memory retained | 106 MiB | 110 MiB | 81.3 MiB | 94 MiB | 1.3× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.32 ms | 2.58 ms | 3.11 ms | 3.81 ms | 0.745× | Loro |
| 2 | Throughput | 3,450 ops/s | 3,926 ops/s | 2,571 ops/s | 2,958 ops/s | 1.34× | Loro |
| 2 | Delivery p50 | 670 µs | 1.08 ms | 1.18 ms | 1.24 ms | 0.566× |  |
| 2 | Delivery p95 | 1.18 ms | 1.51 ms | 1.29 ms | 1.68 ms | 0.914× |  |
| 2 | Delivery p99 | 1.18 ms | 1.51 ms | 1.29 ms | 1.68 ms | 0.914× |  |
| 2 | Time to convergence | 670 µs | 1.08 ms | 1.18 ms | 1.24 ms | 0.566× |  |
| 2 | Operation p95 | 112 µs | 226 µs | 107 µs | 334 µs | 1.05× |  |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 48.3 MiB | 48.3 MiB | 45.2 MiB | 45.2 MiB | 1.07× |  |
| 2 | Memory retained | 480 KiB | 480 KiB | 416 KiB | 432 KiB | 1.15× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 16.6 ms | 17.8 ms | – | – | – |  |
| 10 | Throughput | 2,413 ops/s | 2,813 ops/s | – | – | – |  |
| 10 | Delivery p50 | 7.71 ms | 7.91 ms | – | – | – |  |
| 10 | Delivery p95 | 8.11 ms | 9.34 ms | – | – | – |  |
| 10 | Delivery p99 | 8.11 ms | 9.34 ms | – | – | – |  |
| 10 | Time to convergence | 7.71 ms | 8.11 ms | – | – | – |  |
| 10 | Operation p95 | 27.3 µs | 67.9 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 55.5 MiB | 55.5 MiB | – | – | – |  |
| 10 | Memory retained | 2.61 MiB | 2.89 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 241 ms | 249 ms | – | – | – |  |
| 50 | Throughput | 831 ops/s | 834 ops/s | – | – | – |  |
| 50 | Delivery p50 | 107 ms | 110 ms | – | – | – |  |
| 50 | Delivery p95 | 132 ms | 137 ms | – | – | – |  |
| 50 | Delivery p99 | 132 ms | 137 ms | – | – | – |  |
| 50 | Time to convergence | 132 ms | 137 ms | – | – | – |  |
| 50 | Operation p95 | 14.5 µs | 14.5 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 114 MiB | 114 MiB | – | – | – |  |
| 50 | Memory retained | 20.7 MiB | 24.7 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 7.61 ms | 8.01 ms | 6.62 ms | 8.3 ms | 1.15× |  |
| 2 | Throughput | 3,153 ops/s | 3,159 ops/s | 3,625 ops/s | 3,810 ops/s | 0.87× |  |
| 2 | Delivery p50 | 591 µs | 694 µs | 552 µs | 742 µs | 1.07× |  |
| 2 | Delivery p95 | 798 µs | 798 µs | 817 µs | 873 µs | 0.977× |  |
| 2 | Delivery p99 | 798 µs | 798 µs | 817 µs | 873 µs | 0.977× |  |
| 2 | Time to convergence | 717 µs | 773 µs | 802 µs | 835 µs | 0.894× | Loro |
| 2 | Operation p95 | 75.8 µs | 77.9 µs | 41 µs | 49.4 µs | 1.85× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 47.7 MiB | 47.7 MiB | 44.1 MiB | 44.1 MiB | 1.08× |  |
| 2 | Memory retained | 416 KiB | 448 KiB | 272 KiB | 288 KiB | 1.53× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 72.1 ms | 87.3 ms | 55 ms | 57.3 ms | 1.31× | Yjs |
| 10 | Throughput | 1,665 ops/s | 1,768 ops/s | 2,180 ops/s | 2,315 ops/s | 0.764× | Yjs |
| 10 | Delivery p50 | 6.16 ms | 6.96 ms | 4.52 ms | 4.6 ms | 1.36× | Yjs |
| 10 | Delivery p95 | 8.29 ms | 11.4 ms | 7.97 ms | 8.06 ms | 1.04× |  |
| 10 | Delivery p99 | 8.29 ms | 11.4 ms | 7.97 ms | 8.06 ms | 1.04× |  |
| 10 | Time to convergence | 8.29 ms | 8.88 ms | 7.97 ms | 8.06 ms | 1.04× |  |
| 10 | Operation p95 | 98.5 µs | 99.9 µs | 53.7 µs | 53.8 µs | 1.83× | Yjs |
| 10 | Bytes on the wire | 210 KiB | 211 KiB | 76.6 KiB | 76.6 KiB | 2.74× | Yjs |
| 10 | Peak memory | 65.5 MiB | 65.5 MiB | 53.2 MiB | 53.2 MiB | 1.23× | Yjs |
| 10 | Memory retained | 5.88 MiB | 7.36 MiB | 2.7 MiB | 3.89 MiB | 2.17× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.17 s | 2.19 s | 1.55 s | 1.58 s | 1.4× | Yjs |
| 50 | Throughput | 277 ops/s | 278 ops/s | 387 ops/s | 399 ops/s | 0.716× | Yjs |
| 50 | Delivery p50 | 184 ms | 201 ms | 127 ms | 135 ms | 1.45× | Yjs |
| 50 | Delivery p95 | 286 ms | 290 ms | 267 ms | 283 ms | 1.07× |  |
| 50 | Delivery p99 | 286 ms | 290 ms | 267 ms | 283 ms | 1.07× |  |
| 50 | Time to convergence | 286 ms | 290 ms | 267 ms | 283 ms | 1.07× |  |
| 50 | Operation p95 | 84.5 µs | 88.6 µs | 63.2 µs | 84.7 µs | 1.34× |  |
| 50 | Bytes on the wire | 4.95 MiB | 4.96 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 420 MiB | 420 MiB | 209 MiB | 209 MiB | 2.01× | Yjs |
| 50 | Memory retained | 120 MiB | 132 MiB | 50.4 MiB | 59.2 MiB | 2.37× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 16 ms | 16.5 ms | – | – | – |  |
| 2 | Throughput | 2,251 ops/s | 2,600 ops/s | – | – | – |  |
| 2 | Delivery p50 | 786 µs | 894 µs | – | – | – |  |
| 2 | Delivery p95 | 1.09 ms | 1.73 ms | – | – | – |  |
| 2 | Delivery p99 | 1.09 ms | 1.73 ms | – | – | – |  |
| 2 | Time to convergence | 977 µs | 1.02 ms | – | – | – |  |
| 2 | Operation p95 | 88 µs | 95.3 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 47.7 MiB | 47.7 MiB | – | – | – |  |
| 2 | Memory retained | 416 KiB | 480 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 158 ms | 159 ms | – | – | – |  |
| 10 | Throughput | 1,141 ops/s | 1,236 ops/s | – | – | – |  |
| 10 | Delivery p50 | 7.93 ms | 8.61 ms | – | – | – |  |
| 10 | Delivery p95 | 13 ms | 14.8 ms | – | – | – |  |
| 10 | Delivery p99 | 13 ms | 14.8 ms | – | – | – |  |
| 10 | Time to convergence | 11.1 ms | 11.5 ms | – | – | – |  |
| 10 | Operation p95 | 119 µs | 119 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 266 KiB | – | – | – |  |
| 10 | Peak memory | 64.8 MiB | 64.8 MiB | – | – | – |  |
| 10 | Memory retained | 5.56 MiB | 6.77 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 3.09 s | 3.61 s | – | – | – |  |
| 50 | Throughput | 291 ops/s | 294 ops/s | – | – | – |  |
| 50 | Delivery p50 | 165 ms | 167 ms | – | – | – |  |
| 50 | Delivery p95 | 322 ms | 498 ms | – | – | – |  |
| 50 | Delivery p99 | 322 ms | 498 ms | – | – | – |  |
| 50 | Time to convergence | 322 ms | 498 ms | – | – | – |  |
| 50 | Operation p95 | 60.8 µs | 61.2 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 417 MiB | 417 MiB | – | – | – |  |
| 50 | Memory retained | 123 MiB | 140 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 29.5 ms | 31.1 ms | 33.6 ms | 37.5 ms | 0.88× |  |
| 2 | Throughput | 2,302 ops/s | 2,617 ops/s | 2,025 ops/s | 2,337 ops/s | 1.14× |  |
| 2 | Delivery p50 | 853 µs | 859 µs | 1.04 ms | 1.26 ms | 0.82× | Loro |
| 2 | Delivery p95 | 1.72 ms | 1.89 ms | 2.54 ms | 2.84 ms | 0.679× |  |
| 2 | Delivery p99 | 1.72 ms | 1.89 ms | 2.54 ms | 2.84 ms | 0.679× |  |
| 2 | Time to convergence | 954 µs | 1.4 ms | 1.26 ms | 2.16 ms | 0.755× |  |
| 2 | Operation p95 | 114 µs | 156 µs | 74.6 µs | 92.9 µs | 1.53× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 48 MiB | 48 MiB | 44.6 MiB | 44.6 MiB | 1.07× |  |
| 2 | Memory retained | 544 KiB | 592 KiB | 448 KiB | 512 KiB | 1.21× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 160 ms | 163 ms | 130 ms | 130 ms | 1.23× | Yjs |
| 10 | Throughput | 2,129 ops/s | 2,333 ops/s | 2,613 ops/s | 2,701 ops/s | 0.815× | Yjs |
| 10 | Delivery p50 | 4.94 ms | 5.16 ms | 5.24 ms | 5.38 ms | 0.943× |  |
| 10 | Delivery p95 | 9.92 ms | 10.1 ms | 9.82 ms | 10.9 ms | 1.01× |  |
| 10 | Delivery p99 | 9.92 ms | 10.1 ms | 9.82 ms | 10.9 ms | 1.01× |  |
| 10 | Time to convergence | 9.92 ms | 10.1 ms | 9.55 ms | 10.9 ms | 1.04× |  |
| 10 | Operation p95 | 45.9 µs | 52 µs | 32.5 µs | 38.4 µs | 1.41× | Yjs |
| 10 | Bytes on the wire | 343 KiB | 344 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 70.9 MiB | 70.9 MiB | 58.2 MiB | 58.2 MiB | 1.22× | Yjs |
| 10 | Memory retained | 7.84 MiB | 8.64 MiB | 4.61 MiB | 5.39 MiB | 1.7× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.47 s | 3.62 s | 2.76 s | 3.41 s | 1.26× |  |
| 50 | Throughput | 490 ops/s | 526 ops/s | 615 ops/s | 667 ops/s | 0.796× |  |
| 50 | Delivery p50 | 97.7 ms | 108 ms | 114 ms | 149 ms | 0.857× | Loro |
| 50 | Delivery p95 | 324 ms | 380 ms | 266 ms | 463 ms | 1.22× |  |
| 50 | Delivery p99 | 324 ms | 380 ms | 266 ms | 463 ms | 1.22× |  |
| 50 | Time to convergence | 320 ms | 380 ms | 252 ms | 266 ms | 1.27× | Yjs |
| 50 | Operation p95 | 45.1 µs | 46.8 µs | 49.9 µs | 58.7 µs | 0.903× |  |
| 50 | Bytes on the wire | 6.97 MiB | 6.99 MiB | 2.68 MiB | 2.68 MiB | 2.6× | Yjs |
| 50 | Peak memory | 608 MiB | 608 MiB | 319 MiB | 319 MiB | 1.9× | Yjs |
| 50 | Memory retained | 182 MiB | 211 MiB | 86.6 MiB | 97.9 MiB | 2.1× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 29.5 ms | 33 ms | 27.8 ms | 28.5 ms | 1.06× |  |
| 2 | Throughput | 475 ops/s | 481 ops/s | 504 ops/s | 511 ops/s | 0.942× |  |
| 2 | Delivery p50 | 923 µs | 962 µs | 868 µs | 1.41 ms | 1.06× |  |
| 2 | Delivery p95 | 23.2 ms | 29 ms | 21.3 ms | 24.3 ms | 1.09× |  |
| 2 | Delivery p99 | 23.2 ms | 29 ms | 21.3 ms | 24.3 ms | 1.09× |  |
| 2 | Time to convergence | 23.2 ms | 29 ms | 21.3 ms | 24.3 ms | 1.09× |  |
| 2 | Operation p95 | 66.7 µs | 76.3 µs | 75.2 µs | 132 µs | 0.886× |  |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.781× | Loro |
| 2 | Peak memory | 45.9 MiB | 45.9 MiB | 43 MiB | 43 MiB | 1.07× |  |
| 2 | Memory retained | 96 KiB | 160 KiB | 64 KiB | 112 KiB | 1.5× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 46.4 ms | 56.2 ms | 57.9 ms | 82.6 ms | 0.801× |  |
| 10 | Throughput | 1,510 ops/s | 1,651 ops/s | 1,209 ops/s | 1,640 ops/s | 1.25× |  |
| 10 | Delivery p50 | 6 ms | 7.39 ms | 7.66 ms | 8.4 ms | 0.784× |  |
| 10 | Delivery p95 | 11.1 ms | 12.5 ms | 14.3 ms | 22.9 ms | 0.775× |  |
| 10 | Delivery p99 | 11.1 ms | 12.5 ms | 14.3 ms | 22.9 ms | 0.775× |  |
| 10 | Time to convergence | 5.07 ms | 5.38 ms | 9.08 ms | 22.9 ms | 0.558× | Loro |
| 10 | Operation p95 | 47.3 µs | 51 µs | 21.4 µs | 46.8 µs | 2.21× |  |
| 10 | Bytes on the wire | 141 KiB | 142 KiB | 77.2 KiB | 77.2 KiB | 1.82× | Yjs |
| 10 | Peak memory | 51.6 MiB | 51.6 MiB | 46.1 MiB | 46.1 MiB | 1.12× | Yjs |
| 10 | Memory retained | 1.84 MiB | 2.44 MiB | 976 KiB | 1.48 MiB | 1.93× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.23 s | 2.48 s | 816 ms | 834 ms | 2.74× | Yjs |
| 50 | Throughput | 157 ops/s | 160 ops/s | 429 ops/s | 446 ops/s | 0.366× | Yjs |
| 50 | Delivery p50 | 264 ms | 403 ms | 113 ms | 115 ms | 2.33× | Yjs |
| 50 | Delivery p95 | 552 ms | 557 ms | 133 ms | 144 ms | 4.15× | Yjs |
| 50 | Delivery p99 | 552 ms | 557 ms | 133 ms | 144 ms | 4.15× | Yjs |
| 50 | Time to convergence | 552 ms | 557 ms | 133 ms | 144 ms | 4.15× | Yjs |
| 50 | Operation p95 | 42.7 µs | 48.9 µs | 30.8 µs | 57.5 µs | 1.39× |  |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 175 MiB | 175 MiB | 104 MiB | 104 MiB | 1.69× | Yjs |
| 50 | Memory retained | 40.8 MiB | 45.5 MiB | 17.8 MiB | 23.1 MiB | 2.29× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 9.71 ms | 10.2 ms | 8.9 ms | 9.71 ms | 1.09× |  |
| 2 | Throughput | 2,678 ops/s | 2,694 ops/s | 2,923 ops/s | 2,985 ops/s | 0.916× |  |
| 2 | Delivery p50 | 689 µs | 750 µs | 648 µs | 727 µs | 1.06× |  |
| 2 | Delivery p95 | 1.14 ms | 1.16 ms | 1.04 ms | 1.24 ms | 1.09× |  |
| 2 | Delivery p99 | 1.14 ms | 1.16 ms | 1.04 ms | 1.24 ms | 1.09× |  |
| 2 | Time to convergence | 1.02 ms | 1.05 ms | 1.04 ms | 1.24 ms | 0.98× |  |
| 2 | Operation p95 | 80.2 µs | 85.8 µs | 45.1 µs | 48.8 µs | 1.78× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 47 MiB | 47 MiB | 43.8 MiB | 43.8 MiB | 1.07× |  |
| 2 | Memory retained | 208 KiB | 272 KiB | 240 KiB | 240 KiB | 0.867× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 62 ms | 62.2 ms | 61.7 ms | 65.9 ms | 1× |  |
| 10 | Throughput | 2,097 ops/s | 2,150 ops/s | 2,108 ops/s | 2,125 ops/s | 0.995× |  |
| 10 | Delivery p50 | 4.48 ms | 4.51 ms | 4.63 ms | 4.82 ms | 0.969× |  |
| 10 | Delivery p95 | 7.77 ms | 8.6 ms | 9.03 ms | 9.19 ms | 0.86× | Loro |
| 10 | Delivery p99 | 7.77 ms | 8.6 ms | 9.03 ms | 9.19 ms | 0.86× | Loro |
| 10 | Time to convergence | 7.77 ms | 8.6 ms | 8.8 ms | 9.03 ms | 0.883× |  |
| 10 | Operation p95 | 88 µs | 91.6 µs | 54.8 µs | 60.4 µs | 1.61× | Yjs |
| 10 | Bytes on the wire | 189 KiB | 191 KiB | 58.9 KiB | 58.9 KiB | 3.21× | Yjs |
| 10 | Peak memory | 59.1 MiB | 59.1 MiB | 51.9 MiB | 51.9 MiB | 1.14× | Yjs |
| 10 | Memory retained | 4.05 MiB | 4.7 MiB | 2.38 MiB | 3.47 MiB | 1.7× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.64 s | 1.7 s | 1.54 s | 1.63 s | 1.06× |  |
| 50 | Throughput | 396 ops/s | 468 ops/s | 421 ops/s | 430 ops/s | 0.941× |  |
| 50 | Delivery p50 | 109 ms | 122 ms | 118 ms | 119 ms | 0.926× |  |
| 50 | Delivery p95 | 324 ms | 326 ms | 225 ms | 232 ms | 1.44× | Yjs |
| 50 | Delivery p99 | 324 ms | 326 ms | 225 ms | 232 ms | 1.44× | Yjs |
| 50 | Time to convergence | 324 ms | 326 ms | 225 ms | 232 ms | 1.44× | Yjs |
| 50 | Operation p95 | 84.7 µs | 91.2 µs | 50 µs | 51.7 µs | 1.69× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.48 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 319 MiB | 319 MiB | 193 MiB | 193 MiB | 1.65× | Yjs |
| 50 | Memory retained | 86.3 MiB | 97.5 MiB | 45.7 MiB | 53.6 MiB | 1.89× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 151 ms | 230 ms | 370 ms | 402 ms | 0.408× | Loro |
| 2 | Throughput | 3,966 ops/s | 4,561 ops/s | 1,620 ops/s | 1,662 ops/s | 2.45× | Loro |
| 2 | Delivery p50 | 889 µs | 1.22 ms | 1.84 ms | 2.33 ms | 0.483× | Loro |
| 2 | Delivery p95 | 1.5 ms | 2.71 ms | 5.03 ms | 5.78 ms | 0.298× | Loro |
| 2 | Delivery p99 | 1.68 ms | 2.94 ms | 8.02 ms | 8.13 ms | 0.209× | Loro |
| 2 | Delivery, first tenth of the rounds | 784 µs | 1.21 ms | 2.04 ms | 3.53 ms | 0.385× | Loro |
| 2 | Delivery, last tenth of the rounds | 998 µs | 1.46 ms | 2.48 ms | 3.02 ms | 0.403× |  |
| 2 | Time to convergence | 998 µs | 2.94 ms | 5.27 ms | 8.02 ms | 0.189× |  |
| 2 | Operation p95 | 23.3 µs | 53 µs | 51.2 µs | 53.4 µs | 0.456× |  |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 49.5 MiB | 49.5 MiB | 49 MiB | 49 MiB | 1.01× |  |
| 2 | Memory retained | 816 KiB | 880 KiB | 1.25 MiB | 1.3 MiB | 0.637× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 2.45 s | 2.92 s | 3.35 s | 4.02 s | 0.731× | Loro |
| 10 | Throughput | 1,224 ops/s | 1,280 ops/s | 894 ops/s | 951 ops/s | 1.37× | Loro |
| 10 | Delivery p50 | 16.6 ms | 18.9 ms | 21.4 ms | 22.6 ms | 0.778× | Loro |
| 10 | Delivery p95 | 23.6 ms | 28.4 ms | 33.1 ms | 51.3 ms | 0.712× | Loro |
| 10 | Delivery p99 | 29.3 ms | 30.4 ms | 40.8 ms | 74.6 ms | 0.717× | Loro |
| 10 | Delivery, first tenth of the rounds | 8.62 ms | 10.5 ms | 14.9 ms | 16.4 ms | 0.58× | Loro |
| 10 | Delivery, last tenth of the rounds | 23.6 ms | 26.7 ms | 22.6 ms | 31.5 ms | 1.04× |  |
| 10 | Time to convergence | 28.8 ms | 29.3 ms | 29.4 ms | 38.1 ms | 0.977× |  |
| 10 | Operation p95 | 15.2 µs | 33.3 µs | 71.2 µs | 89.8 µs | 0.214× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 159 MiB | 159 MiB | 153 MiB | 153 MiB | 1.04× |  |
| 10 | Memory retained | 37.8 MiB | 42.8 MiB | 32.2 MiB | 41.6 MiB | 1.17× |  |
