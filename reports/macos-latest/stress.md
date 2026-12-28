# Stress, many concurrent consumers: macos-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `7b5f0f2`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `7b5f0f2` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 3 min 17 s |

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
| 2 | Measured time | 3.02 ms | 3.13 ms | 4.11 ms | 4.15 ms | 0.734× | Loro |
| 2 | Throughput | 6,632 ops/s | 6,887 ops/s | 4,869 ops/s | 5,288 ops/s | 1.36× | Loro |
| 2 | Delivery p50 | 538 µs | 592 µs | 717 µs | 798 µs | 0.75× | Loro |
| 2 | Delivery p95 | 641 µs | 668 µs | 843 µs | 950 µs | 0.761× | Loro |
| 2 | Delivery p99 | 641 µs | 668 µs | 843 µs | 950 µs | 0.761× | Loro |
| 2 | Time to convergence | 530 µs | 533 µs | 843 µs | 950 µs | 0.629× | Loro |
| 2 | Operation p95 | 24.5 µs | 25.7 µs | 12.9 µs | 15.5 µs | 1.9× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 45.5 MiB | 45.5 MiB | 42.9 MiB | 42.9 MiB | 1.06× |  |
| 2 | Memory retained | 48 KiB | 64 KiB | 128 KiB | 128 KiB | 0.375× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 31.1 ms | 62.4 ms | 37.1 ms | 38.2 ms | 0.838× |  |
| 10 | Throughput | 3,212 ops/s | 3,251 ops/s | 2,692 ops/s | 2,700 ops/s | 1.19× |  |
| 10 | Delivery p50 | 6.19 ms | 9.63 ms | 7.21 ms | 7.44 ms | 0.858× |  |
| 10 | Delivery p95 | 6.81 ms | 22.6 ms | 7.79 ms | 7.81 ms | 0.874× |  |
| 10 | Delivery p99 | 6.81 ms | 22.6 ms | 7.79 ms | 7.81 ms | 0.874× |  |
| 10 | Time to convergence | 6.24 ms | 7.78 ms | 7.06 ms | 7.21 ms | 0.883× |  |
| 10 | Operation p95 | 32.7 µs | 43.9 µs | 13.8 µs | 14.6 µs | 2.37× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 102 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 50.1 MiB | 50.1 MiB | 46.1 MiB | 46.1 MiB | 1.09× |  |
| 10 | Memory retained | 1.47 MiB | 2.06 MiB | 992 KiB | 1.5 MiB | 1.52× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 697 ms | 899 ms | 1.02 s | 1.05 s | 0.683× | Loro |
| 50 | Throughput | 717 ops/s | 719 ops/s | 490 ops/s | 493 ops/s | 1.46× | Loro |
| 50 | Delivery p50 | 150 ms | 180 ms | 202 ms | 209 ms | 0.743× | Loro |
| 50 | Delivery p95 | 158 ms | 203 ms | 217 ms | 223 ms | 0.727× | Loro |
| 50 | Delivery p99 | 158 ms | 203 ms | 217 ms | 223 ms | 0.727× | Loro |
| 50 | Time to convergence | 158 ms | 180 ms | 207 ms | 210 ms | 0.764× | Loro |
| 50 | Operation p95 | 13 µs | 26.4 µs | 38.3 µs | 39.1 µs | 0.338× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 139 MiB | 139 MiB | 105 MiB | 105 MiB | 1.33× | Yjs |
| 50 | Memory retained | 29.5 MiB | 34.9 MiB | 19.1 MiB | 23.9 MiB | 1.55× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.66 ms | 9.14 ms | 7.95 ms | 12.4 ms | 0.586× |  |
| 2 | Throughput | 5,148 ops/s | 5,489 ops/s | 3,017 ops/s | 4,322 ops/s | 1.71× |  |
| 2 | Delivery p50 | 609 µs | 1.19 ms | 1.04 ms | 2.02 ms | 0.588× |  |
| 2 | Delivery p95 | 1.03 ms | 2.07 ms | 2.17 ms | 2.38 ms | 0.474× |  |
| 2 | Delivery p99 | 1.03 ms | 2.07 ms | 2.17 ms | 2.38 ms | 0.474× |  |
| 2 | Time to convergence | 1.03 ms | 1.47 ms | 1.13 ms | 1.7 ms | 0.915× |  |
| 2 | Operation p95 | 67 µs | 152 µs | 41.3 µs | 70.5 µs | 1.62× |  |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 47.2 MiB | 47.2 MiB | 44 MiB | 44 MiB | 1.07× |  |
| 2 | Memory retained | 336 KiB | 352 KiB | 256 KiB | 272 KiB | 1.31× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 44 ms | 48.4 ms | 51.4 ms | 51.4 ms | 0.856× |  |
| 10 | Throughput | 2,727 ops/s | 2,883 ops/s | 2,336 ops/s | 2,683 ops/s | 1.17× |  |
| 10 | Delivery p50 | 6.17 ms | 6.95 ms | 7.78 ms | 8.08 ms | 0.794× | Loro |
| 10 | Delivery p95 | 10.3 ms | 11.5 ms | 9.15 ms | 11.2 ms | 1.13× |  |
| 10 | Delivery p99 | 10.3 ms | 11.5 ms | 9.15 ms | 11.2 ms | 1.13× |  |
| 10 | Time to convergence | 10.3 ms | 11.5 ms | 8.07 ms | 8.34 ms | 1.28× | Yjs |
| 10 | Operation p95 | 32.8 µs | 38.8 µs | 25.5 µs | 25.8 µs | 1.29× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 58.6 MiB | 58.6 MiB | 51.5 MiB | 51.5 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.72 MiB | 4.52 MiB | 2.33 MiB | 2.95 MiB | 1.6× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.17 s | 1.22 s | 1.26 s | 1.26 s | 0.932× |  |
| 50 | Throughput | 511 ops/s | 559 ops/s | 476 ops/s | 480 ops/s | 1.07× |  |
| 50 | Delivery p50 | 158 ms | 159 ms | 203 ms | 204 ms | 0.775× | Loro |
| 50 | Delivery p95 | 361 ms | 415 ms | 242 ms | 244 ms | 1.49× | Yjs |
| 50 | Delivery p99 | 361 ms | 415 ms | 242 ms | 244 ms | 1.49× | Yjs |
| 50 | Time to convergence | 361 ms | 415 ms | 242 ms | 244 ms | 1.49× | Yjs |
| 50 | Operation p95 | 34.5 µs | 39.2 µs | 26.9 µs | 28.3 µs | 1.28× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.88 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 278 MiB | 278 MiB | 186 MiB | 186 MiB | 1.49× | Yjs |
| 50 | Memory retained | 76.6 MiB | 88.9 MiB | 44.3 MiB | 50.3 MiB | 1.73× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.53 ms | 2.83 ms | 1.93 ms | 1.93 ms | 1.31× | Yjs |
| 2 | Throughput | 3,162 ops/s | 3,221 ops/s | 4,154 ops/s | 4,453 ops/s | 0.761× | Yjs |
| 2 | Delivery p50 | 833 µs | 854 µs | 730 µs | 831 µs | 1.14× |  |
| 2 | Delivery p95 | 1.21 ms | 1.49 ms | 857 µs | 943 µs | 1.42× | Yjs |
| 2 | Delivery p99 | 1.21 ms | 1.49 ms | 857 µs | 943 µs | 1.42× | Yjs |
| 2 | Time to convergence | 833 µs | 854 µs | 730 µs | 831 µs | 1.14× |  |
| 2 | Operation p95 | 180 µs | 189 µs | 53.3 µs | 63.1 µs | 3.38× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 49.2 MiB | 49.2 MiB | 45.3 MiB | 45.3 MiB | 1.09× |  |
| 2 | Memory retained | 608 KiB | 656 KiB | 416 KiB | 464 KiB | 1.46× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 26.8 ms | 30.1 ms | 18.4 ms | 20.6 ms | 1.46× | Yjs |
| 10 | Throughput | 1,492 ops/s | 1,591 ops/s | 2,178 ops/s | 2,224 ops/s | 0.685× | Yjs |
| 10 | Delivery p50 | 11.7 ms | 13.3 ms | 8.38 ms | 8.54 ms | 1.4× | Yjs |
| 10 | Delivery p95 | 12.8 ms | 14.7 ms | 8.96 ms | 11.1 ms | 1.43× | Yjs |
| 10 | Delivery p99 | 12.8 ms | 14.7 ms | 8.96 ms | 11.1 ms | 1.43× | Yjs |
| 10 | Time to convergence | 11.7 ms | 13.3 ms | 8.38 ms | 11.1 ms | 1.4× | Yjs |
| 10 | Operation p95 | 103 µs | 139 µs | 39.8 µs | 56.1 µs | 2.58× |  |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 62.8 MiB | 62.8 MiB | 55.6 MiB | 55.6 MiB | 1.13× | Yjs |
| 10 | Memory retained | 4.55 MiB | 5.31 MiB | 3.38 MiB | 3.98 MiB | 1.35× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 587 ms | 637 ms | 478 ms | 485 ms | 1.23× | Yjs |
| 50 | Throughput | 341 ops/s | 364 ops/s | 419 ops/s | 427 ops/s | 0.813× | Yjs |
| 50 | Delivery p50 | 255 ms | 271 ms | 227 ms | 229 ms | 1.12× |  |
| 50 | Delivery p95 | 325 ms | 357 ms | 243 ms | 249 ms | 1.34× | Yjs |
| 50 | Delivery p99 | 325 ms | 357 ms | 243 ms | 249 ms | 1.34× | Yjs |
| 50 | Time to convergence | 325 ms | 357 ms | 243 ms | 249 ms | 1.34× | Yjs |
| 50 | Operation p95 | 51 µs | 105 µs | 45.8 µs | 115 µs | 1.11× |  |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 284 MiB | 284 MiB | 206 MiB | 206 MiB | 1.38× | Yjs |
| 50 | Memory retained | 73.4 MiB | 84.7 MiB | 49.2 MiB | 56.1 MiB | 1.49× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.48 ms | 5.17 ms | 2.01 ms | 2.07 ms | 2.22× | Yjs |
| 2 | Throughput | 1,788 ops/s | 1,979 ops/s | 3,972 ops/s | 4,242 ops/s | 0.45× | Yjs |
| 2 | Delivery p50 | 956 µs | 1.16 ms | 959 µs | 975 µs | 0.997× |  |
| 2 | Delivery p95 | 3.29 ms | 3.77 ms | 986 µs | 1.01 ms | 3.33× | Yjs |
| 2 | Delivery p99 | 3.29 ms | 3.77 ms | 986 µs | 1.01 ms | 3.33× | Yjs |
| 2 | Time to convergence | 956 µs | 1.16 ms | 975 µs | 986 µs | 0.981× |  |
| 2 | Operation p95 | 138 µs | 142 µs | 20.8 µs | 22.3 µs | 6.63× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 73.9 MiB | 73.9 MiB | 63.7 MiB | 63.7 MiB | 1.16× | Yjs |
| 2 | Memory retained | 4.56 MiB | 4.88 MiB | 3.08 MiB | 3.14 MiB | 1.48× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 30.6 ms | 34 ms | 29.8 ms | 47.1 ms | 1.03× |  |
| 10 | Throughput | 1,307 ops/s | 1,336 ops/s | 1,344 ops/s | 1,736 ops/s | 0.972× |  |
| 10 | Delivery p50 | 8.47 ms | 10.3 ms | 10.8 ms | 19.4 ms | 0.788× | Loro |
| 10 | Delivery p95 | 21.5 ms | 23 ms | 18.9 ms | 26.4 ms | 1.14× |  |
| 10 | Delivery p99 | 21.5 ms | 23 ms | 18.9 ms | 26.4 ms | 1.14× |  |
| 10 | Time to convergence | 8.47 ms | 10.3 ms | 18.9 ms | 19.4 ms | 0.447× | Loro |
| 10 | Operation p95 | 22.6 µs | 30.6 µs | 16.5 µs | 46 µs | 1.37× |  |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 126 MiB | 126 MiB | 105 MiB | 105 MiB | 1.2× | Yjs |
| 10 | Memory retained | 20.4 MiB | 20.4 MiB | 15.5 MiB | 17.2 MiB | 1.31× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 410 ms | 430 ms | 417 ms | 470 ms | 0.984× |  |
| 50 | Throughput | 488 ops/s | 597 ops/s | 480 ops/s | 490 ops/s | 1.02× |  |
| 50 | Delivery p50 | 172 ms | 185 ms | 205 ms | 230 ms | 0.839× | Loro |
| 50 | Delivery p95 | 223 ms | 256 ms | 215 ms | 239 ms | 1.03× |  |
| 50 | Delivery p99 | 223 ms | 256 ms | 215 ms | 239 ms | 1.03× |  |
| 50 | Time to convergence | 172 ms | 223 ms | 205 ms | 239 ms | 0.839× |  |
| 50 | Operation p95 | 20 µs | 27.3 µs | 16.2 µs | 32.8 µs | 1.23× |  |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 404 MiB | 404 MiB | 315 MiB | 315 MiB | 1.28× | Yjs |
| 50 | Memory retained | 107 MiB | 111 MiB | 81.2 MiB | 94.2 MiB | 1.32× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.97 ms | 5.71 ms | 2.15 ms | 2.46 ms | 0.914× |  |
| 2 | Throughput | 4,065 ops/s | 4,585 ops/s | 3,716 ops/s | 3,816 ops/s | 1.09× |  |
| 2 | Delivery p50 | 694 µs | 1.94 ms | 790 µs | 797 µs | 0.879× |  |
| 2 | Delivery p95 | 1.07 ms | 3.13 ms | 845 µs | 1.01 ms | 1.26× |  |
| 2 | Delivery p99 | 1.07 ms | 3.13 ms | 845 µs | 1.01 ms | 1.26× |  |
| 2 | Time to convergence | 694 µs | 1.94 ms | 790 µs | 797 µs | 0.879× |  |
| 2 | Operation p95 | 125 µs | 339 µs | 98.2 µs | 180 µs | 1.27× |  |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 48.2 MiB | 48.2 MiB | 45.3 MiB | 45.3 MiB | 1.06× |  |
| 2 | Memory retained | 416 KiB | 432 KiB | 432 KiB | 432 KiB | 0.963× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 14.5 ms | 14.8 ms | – | – | – |  |
| 10 | Throughput | 2,758 ops/s | 2,881 ops/s | – | – | – |  |
| 10 | Delivery p50 | 6.28 ms | 6.52 ms | – | – | – |  |
| 10 | Delivery p95 | 7.49 ms | 7.97 ms | – | – | – |  |
| 10 | Delivery p99 | 7.49 ms | 7.97 ms | – | – | – |  |
| 10 | Time to convergence | 6.28 ms | 6.52 ms | – | – | – |  |
| 10 | Operation p95 | 18.2 µs | 18.8 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 55.3 MiB | 55.3 MiB | – | – | – |  |
| 10 | Memory retained | 2.64 MiB | 2.89 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 258 ms | 261 ms | – | – | – |  |
| 50 | Throughput | 775 ops/s | 780 ops/s | – | – | – |  |
| 50 | Delivery p50 | 118 ms | 119 ms | – | – | – |  |
| 50 | Delivery p95 | 140 ms | 143 ms | – | – | – |  |
| 50 | Delivery p99 | 140 ms | 143 ms | – | – | – |  |
| 50 | Time to convergence | 140 ms | 143 ms | – | – | – |  |
| 50 | Operation p95 | 15.9 µs | 18.2 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 113 MiB | 113 MiB | – | – | – |  |
| 50 | Memory retained | 20.8 MiB | 25.4 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 13.5 ms | 13.6 ms | 12 ms | 12.1 ms | 1.13× | Yjs |
| 2 | Throughput | 1,772 ops/s | 1,906 ops/s | 1,998 ops/s | 2,239 ops/s | 0.887× | Yjs |
| 2 | Delivery p50 | 1.1 ms | 1.1 ms | 909 µs | 1.01 ms | 1.21× |  |
| 2 | Delivery p95 | 1.45 ms | 1.69 ms | 2.01 ms | 2.07 ms | 0.721× |  |
| 2 | Delivery p99 | 1.45 ms | 1.69 ms | 2.01 ms | 2.07 ms | 0.721× |  |
| 2 | Time to convergence | 1.23 ms | 1.31 ms | 1.68 ms | 2.07 ms | 0.733× | Loro |
| 2 | Operation p95 | 159 µs | 163 µs | 54.2 µs | 58.4 µs | 2.93× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 47.6 MiB | 47.6 MiB | 44.2 MiB | 44.2 MiB | 1.08× |  |
| 2 | Memory retained | 416 KiB | 416 KiB | 288 KiB | 304 KiB | 1.44× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 80 ms | 84.2 ms | 63.1 ms | 67.4 ms | 1.27× | Yjs |
| 10 | Throughput | 1,499 ops/s | 1,574 ops/s | 1,900 ops/s | 1,904 ops/s | 0.789× | Yjs |
| 10 | Delivery p50 | 6.51 ms | 7.62 ms | 5.11 ms | 5.32 ms | 1.27× | Yjs |
| 10 | Delivery p95 | 9.55 ms | 13 ms | 10.9 ms | 15.8 ms | 0.879× |  |
| 10 | Delivery p99 | 9.55 ms | 13 ms | 10.9 ms | 15.8 ms | 0.879× |  |
| 10 | Time to convergence | 8.43 ms | 9.05 ms | 10.9 ms | 15.8 ms | 0.776× |  |
| 10 | Operation p95 | 96.4 µs | 106 µs | 57.9 µs | 58.5 µs | 1.66× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 211 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 65.3 MiB | 65.3 MiB | 53.1 MiB | 53.1 MiB | 1.23× | Yjs |
| 10 | Memory retained | 5.62 MiB | 7.36 MiB | 2.72 MiB | 3.86 MiB | 2.07× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.12 s | 2.31 s | 1.6 s | 1.61 s | 1.32× | Yjs |
| 50 | Throughput | 283 ops/s | 310 ops/s | 374 ops/s | 426 ops/s | 0.757× | Yjs |
| 50 | Delivery p50 | 183 ms | 196 ms | 127 ms | 132 ms | 1.44× | Yjs |
| 50 | Delivery p95 | 278 ms | 323 ms | 276 ms | 281 ms | 1.01× |  |
| 50 | Delivery p99 | 278 ms | 323 ms | 276 ms | 281 ms | 1.01× |  |
| 50 | Time to convergence | 277 ms | 285 ms | 276 ms | 281 ms | 1.01× |  |
| 50 | Operation p95 | 68 µs | 79.2 µs | 60.2 µs | 65.2 µs | 1.13× | Yjs |
| 50 | Bytes on the wire | 4.97 MiB | 5.12 MiB | 1.74 MiB | 1.74 MiB | 2.86× | Yjs |
| 50 | Peak memory | 432 MiB | 432 MiB | 208 MiB | 208 MiB | 2.08× | Yjs |
| 50 | Memory retained | 134 MiB | 140 MiB | 50.6 MiB | 58.3 MiB | 2.64× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 10.5 ms | 17.7 ms | – | – | – |  |
| 2 | Throughput | 3,418 ops/s | 3,418 ops/s | – | – | – |  |
| 2 | Delivery p50 | 539 µs | 939 µs | – | – | – |  |
| 2 | Delivery p95 | 791 µs | 1.65 ms | – | – | – |  |
| 2 | Delivery p99 | 791 µs | 1.65 ms | – | – | – |  |
| 2 | Time to convergence | 677 µs | 705 µs | – | – | – |  |
| 2 | Operation p95 | 86.7 µs | 129 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 47.7 MiB | 47.7 MiB | – | – | – |  |
| 2 | Memory retained | 448 KiB | 464 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 99.7 ms | 108 ms | – | – | – |  |
| 10 | Throughput | 1,805 ops/s | 1,972 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.32 ms | 5.43 ms | – | – | – |  |
| 10 | Delivery p95 | 8.75 ms | 14.5 ms | – | – | – |  |
| 10 | Delivery p99 | 8.75 ms | 14.5 ms | – | – | – |  |
| 10 | Time to convergence | 8.39 ms | 8.75 ms | – | – | – |  |
| 10 | Operation p95 | 76.8 µs | 81 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 267 KiB | – | – | – |  |
| 10 | Peak memory | 65.9 MiB | 65.9 MiB | – | – | – |  |
| 10 | Memory retained | 6.47 MiB | 6.94 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 3.05 s | 3.07 s | – | – | – |  |
| 50 | Throughput | 295 ops/s | 333 ops/s | – | – | – |  |
| 50 | Delivery p50 | 167 ms | 167 ms | – | – | – |  |
| 50 | Delivery p95 | 286 ms | 313 ms | – | – | – |  |
| 50 | Delivery p99 | 286 ms | 313 ms | – | – | – |  |
| 50 | Time to convergence | 286 ms | 313 ms | – | – | – |  |
| 50 | Operation p95 | 51.7 µs | 62.9 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.26 MiB | – | – | – |  |
| 50 | Peak memory | 452 MiB | 452 MiB | – | – | – |  |
| 50 | Memory retained | 139 MiB | 158 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 17.4 ms | 19.8 ms | 17.9 ms | 18.1 ms | 0.969× |  |
| 2 | Throughput | 3,913 ops/s | 4,179 ops/s | 3,790 ops/s | 4,140 ops/s | 1.03× |  |
| 2 | Delivery p50 | 603 µs | 654 µs | 664 µs | 724 µs | 0.909× |  |
| 2 | Delivery p95 | 964 µs | 1.02 ms | 977 µs | 1.01 ms | 0.987× |  |
| 2 | Delivery p99 | 964 µs | 1.02 ms | 977 µs | 1.01 ms | 0.987× |  |
| 2 | Time to convergence | 802 µs | 964 µs | 863 µs | 870 µs | 0.93× |  |
| 2 | Operation p95 | 50.2 µs | 56.5 µs | 34.8 µs | 40.3 µs | 1.44× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 48 MiB | 48 MiB | 44.8 MiB | 44.8 MiB | 1.07× |  |
| 2 | Memory retained | 576 KiB | 640 KiB | 496 KiB | 496 KiB | 1.16× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 142 ms | 185 ms | 130 ms | 143 ms | 1.09× |  |
| 10 | Throughput | 2,398 ops/s | 2,603 ops/s | 2,618 ops/s | 3,142 ops/s | 0.916× |  |
| 10 | Delivery p50 | 4.23 ms | 5.89 ms | 4.41 ms | 4.53 ms | 0.959× |  |
| 10 | Delivery p95 | 8.83 ms | 11.8 ms | 10.9 ms | 14.5 ms | 0.811× |  |
| 10 | Delivery p99 | 8.83 ms | 11.8 ms | 10.9 ms | 14.5 ms | 0.811× |  |
| 10 | Time to convergence | 8.83 ms | 8.96 ms | 9.61 ms | 14.5 ms | 0.919× |  |
| 10 | Operation p95 | 42.9 µs | 47 µs | 32.7 µs | 38.7 µs | 1.31× | Yjs |
| 10 | Bytes on the wire | 344 KiB | 344 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 70.2 MiB | 70.2 MiB | 58.3 MiB | 58.3 MiB | 1.2× | Yjs |
| 10 | Memory retained | 7.09 MiB | 8.72 MiB | 4.52 MiB | 5.38 MiB | 1.57× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3 s | 3.06 s | 2.52 s | 2.55 s | 1.19× | Yjs |
| 50 | Throughput | 566 ops/s | 577 ops/s | 676 ops/s | 705 ops/s | 0.838× | Yjs |
| 50 | Delivery p50 | 95.9 ms | 98.6 ms | 108 ms | 114 ms | 0.886× | Loro |
| 50 | Delivery p95 | 289 ms | 307 ms | 284 ms | 311 ms | 1.02× |  |
| 50 | Delivery p99 | 289 ms | 307 ms | 284 ms | 311 ms | 1.02× |  |
| 50 | Time to convergence | 289 ms | 307 ms | 263 ms | 284 ms | 1.1× |  |
| 50 | Operation p95 | 40.6 µs | 45.8 µs | 37.2 µs | 40.7 µs | 1.09× |  |
| 50 | Bytes on the wire | 6.92 MiB | 6.96 MiB | 2.68 MiB | 2.68 MiB | 2.58× | Yjs |
| 50 | Peak memory | 572 MiB | 572 MiB | 320 MiB | 320 MiB | 1.79× | Yjs |
| 50 | Memory retained | 176 MiB | 184 MiB | 86.3 MiB | 98.1 MiB | 2.04× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 26.2 ms | 32.3 ms | 25.1 ms | 26.8 ms | 1.04× |  |
| 2 | Throughput | 534 ops/s | 543 ops/s | 558 ops/s | 590 ops/s | 0.958× |  |
| 2 | Delivery p50 | 1.42 ms | 1.63 ms | 1.57 ms | 1.73 ms | 0.908× |  |
| 2 | Delivery p95 | 16.3 ms | 23.1 ms | 17 ms | 17.4 ms | 0.957× |  |
| 2 | Delivery p99 | 16.3 ms | 23.1 ms | 17 ms | 17.4 ms | 0.957× |  |
| 2 | Time to convergence | 16.3 ms | 23.1 ms | 17 ms | 17.4 ms | 0.957× |  |
| 2 | Operation p95 | 184 µs | 198 µs | 78.2 µs | 80 µs | 2.36× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 46 MiB | 46 MiB | 43.2 MiB | 43.2 MiB | 1.07× |  |
| 2 | Memory retained | 144 KiB | 160 KiB | 96 KiB | 160 KiB | 1.5× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 41.3 ms | 43.7 ms | 36.8 ms | 63.5 ms | 1.12× |  |
| 10 | Throughput | 1,694 ops/s | 1,740 ops/s | 1,904 ops/s | 2,335 ops/s | 0.89× |  |
| 10 | Delivery p50 | 5.44 ms | 5.92 ms | 4.39 ms | 8.19 ms | 1.24× |  |
| 10 | Delivery p95 | 8.79 ms | 8.94 ms | 7.22 ms | 11.3 ms | 1.22× |  |
| 10 | Delivery p99 | 8.79 ms | 8.94 ms | 7.22 ms | 11.3 ms | 1.22× |  |
| 10 | Time to convergence | 8.79 ms | 8.94 ms | 5.62 ms | 10.4 ms | 1.56× |  |
| 10 | Operation p95 | 34.7 µs | 34.7 µs | 39.2 µs | 52 µs | 0.884× |  |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 51.6 MiB | 51.6 MiB | 46 MiB | 46 MiB | 1.12× | Yjs |
| 10 | Memory retained | 1.73 MiB | 2.41 MiB | 896 KiB | 1.45 MiB | 1.98× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.98 s | 2.27 s | 744 ms | 748 ms | 2.66× | Yjs |
| 50 | Throughput | 177 ops/s | 180 ops/s | 471 ops/s | 492 ops/s | 0.376× | Yjs |
| 50 | Delivery p50 | 246 ms | 256 ms | 106 ms | 108 ms | 2.31× | Yjs |
| 50 | Delivery p95 | 529 ms | 563 ms | 118 ms | 124 ms | 4.48× | Yjs |
| 50 | Delivery p99 | 529 ms | 563 ms | 118 ms | 124 ms | 4.48× | Yjs |
| 50 | Time to convergence | 529 ms | 563 ms | 106 ms | 118 ms | 4.98× | Yjs |
| 50 | Operation p95 | 29.7 µs | 35.8 µs | 27.8 µs | 33.5 µs | 1.07× |  |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 175 MiB | 175 MiB | 104 MiB | 104 MiB | 1.69× | Yjs |
| 50 | Memory retained | 41.1 MiB | 52 MiB | 17.7 MiB | 23 MiB | 2.32× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 15.3 ms | 17.1 ms | 13.3 ms | 14.6 ms | 1.15× |  |
| 2 | Throughput | 1,701 ops/s | 1,961 ops/s | 1,961 ops/s | 3,054 ops/s | 0.867× |  |
| 2 | Delivery p50 | 978 µs | 1.22 ms | 765 µs | 813 µs | 1.28× | Yjs |
| 2 | Delivery p95 | 1.88 ms | 2.82 ms | 2.23 ms | 2.93 ms | 0.84× |  |
| 2 | Delivery p99 | 1.88 ms | 2.82 ms | 2.23 ms | 2.93 ms | 0.84× |  |
| 2 | Time to convergence | 1.38 ms | 1.88 ms | 945 µs | 1.79 ms | 1.46× |  |
| 2 | Operation p95 | 160 µs | 179 µs | 60.9 µs | 70.4 µs | 2.63× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 47 MiB | 47 MiB | 43.9 MiB | 43.9 MiB | 1.07× |  |
| 2 | Memory retained | 288 KiB | 304 KiB | 240 KiB | 288 KiB | 1.2× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 54.2 ms | 61.4 ms | 78.2 ms | 82.6 ms | 0.693× |  |
| 10 | Throughput | 2,397 ops/s | 2,426 ops/s | 1,662 ops/s | 2,327 ops/s | 1.44× |  |
| 10 | Delivery p50 | 3.85 ms | 4.23 ms | 4.85 ms | 4.93 ms | 0.794× |  |
| 10 | Delivery p95 | 7.28 ms | 8.07 ms | 13 ms | 15.1 ms | 0.561× |  |
| 10 | Delivery p99 | 7.28 ms | 8.07 ms | 13 ms | 15.1 ms | 0.561× |  |
| 10 | Time to convergence | 7.28 ms | 8.07 ms | 10.9 ms | 15.1 ms | 0.67× |  |
| 10 | Operation p95 | 74.2 µs | 80.2 µs | 75.1 µs | 79.3 µs | 0.987× |  |
| 10 | Bytes on the wire | 188 KiB | 189 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 59.8 MiB | 59.8 MiB | 52.1 MiB | 52.1 MiB | 1.15× | Yjs |
| 10 | Memory retained | 3.89 MiB | 5.52 MiB | 2.36 MiB | 3.69 MiB | 1.65× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.37 s | 1.42 s | 1.63 s | 1.76 s | 0.843× | Loro |
| 50 | Throughput | 474 ops/s | 496 ops/s | 400 ops/s | 447 ops/s | 1.19× | Loro |
| 50 | Delivery p50 | 93 ms | 96.3 ms | 114 ms | 122 ms | 0.818× | Loro |
| 50 | Delivery p95 | 271 ms | 273 ms | 237 ms | 282 ms | 1.15× |  |
| 50 | Delivery p99 | 271 ms | 273 ms | 237 ms | 282 ms | 1.15× |  |
| 50 | Time to convergence | 271 ms | 273 ms | 237 ms | 282 ms | 1.15× |  |
| 50 | Operation p95 | 63.5 µs | 115 µs | 42.8 µs | 48.5 µs | 1.48× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 308 MiB | 308 MiB | 193 MiB | 193 MiB | 1.59× | Yjs |
| 50 | Memory retained | 86.3 MiB | 98 MiB | 45.6 MiB | 54 MiB | 1.89× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 127 ms | 190 ms | 195 ms | 211 ms | 0.652× |  |
| 2 | Throughput | 4,721 ops/s | 4,790 ops/s | 3,076 ops/s | 3,190 ops/s | 1.53× |  |
| 2 | Delivery p50 | 795 µs | 893 µs | 1.19 ms | 1.21 ms | 0.666× | Loro |
| 2 | Delivery p95 | 1.01 ms | 2.02 ms | 1.55 ms | 2.45 ms | 0.647× |  |
| 2 | Delivery p99 | 1.22 ms | 3.31 ms | 2.01 ms | 4.19 ms | 0.61× |  |
| 2 | Delivery, first tenth of the rounds | 744 µs | 1.72 ms | 1.15 ms | 1.17 ms | 0.649× |  |
| 2 | Delivery, last tenth of the rounds | 788 µs | 798 µs | 1.18 ms | 1.24 ms | 0.669× | Loro |
| 2 | Time to convergence | 873 µs | 1.22 ms | 1.24 ms | 1.32 ms | 0.705× |  |
| 2 | Operation p95 | 14.2 µs | 35.7 µs | 15.5 µs | 24.1 µs | 0.919× |  |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 49.6 MiB | 49.6 MiB | 49.1 MiB | 49.1 MiB | 1.01× |  |
| 2 | Memory retained | 768 KiB | 848 KiB | 1.31 MiB | 1.36 MiB | 0.571× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 2.48 s | 2.52 s | 2.84 s | 2.86 s | 0.876× | Loro |
| 10 | Throughput | 1,208 ops/s | 1,218 ops/s | 1,058 ops/s | 1,069 ops/s | 1.14× | Loro |
| 10 | Delivery p50 | 16.1 ms | 16.3 ms | 18.5 ms | 18.5 ms | 0.875× | Loro |
| 10 | Delivery p95 | 25 ms | 25.2 ms | 23.9 ms | 25.3 ms | 1.04× |  |
| 10 | Delivery p99 | 30.3 ms | 33.9 ms | 29.6 ms | 30.4 ms | 1.02× |  |
| 10 | Delivery, first tenth of the rounds | 8 ms | 8.59 ms | 12.1 ms | 19.3 ms | 0.663× | Loro |
| 10 | Delivery, last tenth of the rounds | 22.6 ms | 23.2 ms | 20.4 ms | 22.3 ms | 1.11× | Yjs |
| 10 | Time to convergence | 23.8 ms | 30.6 ms | 19.7 ms | 24.4 ms | 1.21× |  |
| 10 | Operation p95 | 15.3 µs | 15.9 µs | 60.2 µs | 61.2 µs | 0.254× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 159 MiB | 159 MiB | 154 MiB | 154 MiB | 1.04× |  |
| 10 | Memory retained | 29.8 MiB | 50.6 MiB | 32.6 MiB | 41 MiB | 0.915× |  |
