# Stress, many concurrent consumers: macos-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-29, commit `13ff81f`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-29, commit `13ff81f` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 2 min 34 s |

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
| 2 | Measured time | 2.5 ms | 2.57 ms | 3.38 ms | 3.42 ms | 0.738× | Loro |
| 2 | Throughput | 8,010 ops/s | 8,128 ops/s | 5,909 ops/s | 5,941 ops/s | 1.36× | Loro |
| 2 | Delivery p50 | 459 µs | 477 µs | 617 µs | 619 µs | 0.744× | Loro |
| 2 | Delivery p95 | 511 µs | 516 µs | 699 µs | 717 µs | 0.732× | Loro |
| 2 | Delivery p99 | 511 µs | 516 µs | 699 µs | 717 µs | 0.732× | Loro |
| 2 | Time to convergence | 457 µs | 465 µs | 688 µs | 701 µs | 0.664× | Loro |
| 2 | Operation p95 | 15.9 µs | 19.9 µs | 11.8 µs | 11.9 µs | 1.35× | Yjs |
| 2 | Bytes on the wire | 3.43 KiB | 3.43 KiB | 963 B | 963 B | 3.65× | Yjs |
| 2 | Peak memory | 45.7 MiB | 45.7 MiB | 42.8 MiB | 42.8 MiB | 1.07× |  |
| 2 | Memory retained | 64 KiB | 96 KiB | 96 KiB | 96 KiB | 0.667× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 16.2 ms | 17.4 ms | 38.4 ms | 38.7 ms | 0.421× | Loro |
| 10 | Throughput | 6,181 ops/s | 6,210 ops/s | 2,601 ops/s | 2,610 ops/s | 2.38× | Loro |
| 10 | Delivery p50 | 3.07 ms | 3.24 ms | 7.45 ms | 7.57 ms | 0.412× | Loro |
| 10 | Delivery p95 | 3.63 ms | 4.03 ms | 7.79 ms | 7.95 ms | 0.466× | Loro |
| 10 | Delivery p99 | 3.63 ms | 4.03 ms | 7.79 ms | 7.95 ms | 0.466× | Loro |
| 10 | Time to convergence | 3.13 ms | 3.19 ms | 7.61 ms | 7.79 ms | 0.412× | Loro |
| 10 | Operation p95 | 30.3 µs | 30.3 µs | 14.1 µs | 14.8 µs | 2.15× | Yjs |
| 10 | Bytes on the wire | 58.2 KiB | 58.2 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 49.4 MiB | 49.4 MiB | 46 MiB | 46 MiB | 1.08× |  |
| 10 | Memory retained | 1.28 MiB | 1.55 MiB | 992 KiB | 1.47 MiB | 1.32× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 199 ms | 209 ms | 740 ms | 759 ms | 0.269× | Loro |
| 50 | Throughput | 2,511 ops/s | 2,527 ops/s | 676 ops/s | 684 ops/s | 3.72× | Loro |
| 50 | Delivery p50 | 43.2 ms | 43.5 ms | 142 ms | 148 ms | 0.304× | Loro |
| 50 | Delivery p95 | 45.3 ms | 46 ms | 165 ms | 171 ms | 0.275× | Loro |
| 50 | Delivery p99 | 45.3 ms | 46 ms | 165 ms | 171 ms | 0.275× | Loro |
| 50 | Time to convergence | 43.5 ms | 46 ms | 147 ms | 149 ms | 0.297× | Loro |
| 50 | Operation p95 | 10 µs | 10.8 µs | 21.2 µs | 26.2 µs | 0.473× | Loro |
| 50 | Bytes on the wire | 1.14 MiB | 1.14 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 120 MiB | 120 MiB | 105 MiB | 105 MiB | 1.14× | Yjs |
| 50 | Memory retained | 25.5 MiB | 27 MiB | 19.2 MiB | 23.9 MiB | 1.33× |  |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.49 ms | 5.68 ms | 5.9 ms | 7.94 ms | 0.932× |  |
| 2 | Throughput | 4,368 ops/s | 5,289 ops/s | 4,071 ops/s | 5,480 ops/s | 1.07× |  |
| 2 | Delivery p50 | 578 µs | 778 µs | 845 µs | 1.21 ms | 0.683× |  |
| 2 | Delivery p95 | 1.39 ms | 1.69 ms | 1.24 ms | 1.7 ms | 1.12× |  |
| 2 | Delivery p99 | 1.39 ms | 1.69 ms | 1.24 ms | 1.7 ms | 1.12× |  |
| 2 | Time to convergence | 1.39 ms | 1.69 ms | 1.23 ms | 1.24 ms | 1.13× |  |
| 2 | Operation p95 | 56.1 µs | 71.6 µs | 33.2 µs | 44.6 µs | 1.69× | Yjs |
| 2 | Bytes on the wire | 6.04 KiB | 6.04 KiB | 3.04 KiB | 3.04 KiB | 1.99× | Yjs |
| 2 | Peak memory | 47.6 MiB | 47.6 MiB | 43.9 MiB | 43.9 MiB | 1.08× |  |
| 2 | Memory retained | 336 KiB | 400 KiB | 240 KiB | 256 KiB | 1.4× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 23.2 ms | 24.7 ms | 48.9 ms | 55.6 ms | 0.475× | Loro |
| 10 | Throughput | 5,172 ops/s | 5,419 ops/s | 2,455 ops/s | 2,516 ops/s | 2.11× | Loro |
| 10 | Delivery p50 | 2.99 ms | 3.09 ms | 7.77 ms | 8.46 ms | 0.384× | Loro |
| 10 | Delivery p95 | 6.29 ms | 6.52 ms | 8.77 ms | 9.96 ms | 0.716× | Loro |
| 10 | Delivery p99 | 6.29 ms | 6.52 ms | 8.77 ms | 9.96 ms | 0.716× | Loro |
| 10 | Time to convergence | 6.29 ms | 6.52 ms | 8.77 ms | 9.96 ms | 0.716× | Loro |
| 10 | Operation p95 | 35.4 µs | 37.8 µs | 28.7 µs | 54.9 µs | 1.23× |  |
| 10 | Bytes on the wire | 104 KiB | 104 KiB | 54.5 KiB | 54.5 KiB | 1.91× | Yjs |
| 10 | Peak memory | 60.2 MiB | 60.2 MiB | 51.8 MiB | 51.8 MiB | 1.16× | Yjs |
| 10 | Memory retained | 4.56 MiB | 4.61 MiB | 2.44 MiB | 3.19 MiB | 1.87× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 339 ms | 350 ms | 1.24 s | 1.29 s | 0.274× | Loro |
| 50 | Throughput | 1,771 ops/s | 1,833 ops/s | 485 ops/s | 660 ops/s | 3.65× | Loro |
| 50 | Delivery p50 | 47.2 ms | 49.7 ms | 192 ms | 203 ms | 0.246× | Loro |
| 50 | Delivery p95 | 109 ms | 112 ms | 237 ms | 315 ms | 0.458× | Loro |
| 50 | Delivery p99 | 109 ms | 112 ms | 237 ms | 315 ms | 0.458× | Loro |
| 50 | Time to convergence | 109 ms | 112 ms | 192 ms | 193 ms | 0.565× | Loro |
| 50 | Operation p95 | 30.4 µs | 31.4 µs | 22.3 µs | 25.9 µs | 1.36× | Yjs |
| 50 | Bytes on the wire | 2.13 MiB | 2.13 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 273 MiB | 273 MiB | 187 MiB | 187 MiB | 1.46× | Yjs |
| 50 | Memory retained | 60.7 MiB | 100 MiB | 44.3 MiB | 51.1 MiB | 1.37× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.92 ms | 2.02 ms | 1.56 ms | 1.56 ms | 1.23× | Yjs |
| 2 | Throughput | 4,163 ops/s | 4,238 ops/s | 5,135 ops/s | 5,214 ops/s | 0.811× | Yjs |
| 2 | Delivery p50 | 617 µs | 624 µs | 662 µs | 674 µs | 0.932× |  |
| 2 | Delivery p95 | 920 µs | 995 µs | 699 µs | 701 µs | 1.32× | Yjs |
| 2 | Delivery p99 | 920 µs | 995 µs | 699 µs | 701 µs | 1.32× | Yjs |
| 2 | Time to convergence | 617 µs | 624 µs | 662 µs | 674 µs | 0.932× |  |
| 2 | Operation p95 | 118 µs | 133 µs | 36.3 µs | 38.1 µs | 3.26× | Yjs |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 49.7 MiB | 49.7 MiB | 45.2 MiB | 45.2 MiB | 1.1× |  |
| 2 | Memory retained | 640 KiB | 656 KiB | 448 KiB | 464 KiB | 1.43× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 13.7 ms | 15.4 ms | 15.6 ms | 15.7 ms | 0.881× |  |
| 10 | Throughput | 2,916 ops/s | 3,177 ops/s | 2,570 ops/s | 2,610 ops/s | 1.13× |  |
| 10 | Delivery p50 | 5.37 ms | 6.15 ms | 7.28 ms | 7.42 ms | 0.738× | Loro |
| 10 | Delivery p95 | 6.84 ms | 6.97 ms | 7.44 ms | 7.44 ms | 0.919× |  |
| 10 | Delivery p99 | 6.84 ms | 6.97 ms | 7.44 ms | 7.44 ms | 0.919× |  |
| 10 | Time to convergence | 5.37 ms | 6.15 ms | 7.28 ms | 7.42 ms | 0.738× | Loro |
| 10 | Operation p95 | 50.5 µs | 116 µs | 27.3 µs | 28.8 µs | 1.85× | Yjs |
| 10 | Bytes on the wire | 84.2 KiB | 84.2 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 63.8 MiB | 63.8 MiB | 55.6 MiB | 55.6 MiB | 1.15× | Yjs |
| 10 | Memory retained | 4.72 MiB | 5.44 MiB | 3.44 MiB | 4 MiB | 1.37× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 207 ms | 207 ms | 359 ms | 360 ms | 0.575× | Loro |
| 50 | Throughput | 968 ops/s | 976 ops/s | 557 ops/s | 557 ops/s | 1.74× | Loro |
| 50 | Delivery p50 | 89.3 ms | 90.8 ms | 163 ms | 163 ms | 0.548× | Loro |
| 50 | Delivery p95 | 111 ms | 111 ms | 192 ms | 192 ms | 0.576× | Loro |
| 50 | Delivery p99 | 111 ms | 111 ms | 192 ms | 192 ms | 0.576× | Loro |
| 50 | Time to convergence | 111 ms | 111 ms | 192 ms | 192 ms | 0.576× | Loro |
| 50 | Operation p95 | 39.6 µs | 40.2 µs | 26.5 µs | 26.8 µs | 1.49× | Yjs |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 295 MiB | 295 MiB | 206 MiB | 206 MiB | 1.43× | Yjs |
| 50 | Memory retained | 76 MiB | 85.9 MiB | 49.3 MiB | 56.4 MiB | 1.54× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.61 ms | 5.62 ms | 1.43 ms | 1.71 ms | 3.21× | Yjs |
| 2 | Throughput | 1,737 ops/s | 2,209 ops/s | 5,581 ops/s | 5,786 ops/s | 0.311× | Yjs |
| 2 | Delivery p50 | 985 µs | 1.06 ms | 651 µs | 809 µs | 1.51× | Yjs |
| 2 | Delivery p95 | 3.44 ms | 4.36 ms | 729 µs | 839 µs | 4.71× | Yjs |
| 2 | Delivery p99 | 3.44 ms | 4.36 ms | 729 µs | 839 µs | 4.71× | Yjs |
| 2 | Time to convergence | 985 µs | 1.06 ms | 651 µs | 839 µs | 1.51× | Yjs |
| 2 | Operation p95 | 102 µs | 109 µs | 13.1 µs | 13.8 µs | 7.8× | Yjs |
| 2 | Bytes on the wire | 1.84 KiB | 1.84 KiB | 243 B | 243 B | 7.75× | Yjs |
| 2 | Peak memory | 73.4 MiB | 73.4 MiB | 63.4 MiB | 63.4 MiB | 1.16× | Yjs |
| 2 | Memory retained | 4.5 MiB | 4.56 MiB | 3.08 MiB | 3.17 MiB | 1.46× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 17 ms | 17.4 ms | 15.5 ms | 18.3 ms | 1.1× |  |
| 10 | Throughput | 2,352 ops/s | 2,385 ops/s | 2,588 ops/s | 2,633 ops/s | 0.909× |  |
| 10 | Delivery p50 | 3.41 ms | 3.68 ms | 7.58 ms | 8.99 ms | 0.45× | Loro |
| 10 | Delivery p95 | 13.2 ms | 13.4 ms | 7.63 ms | 9 ms | 1.73× | Yjs |
| 10 | Delivery p99 | 13.2 ms | 13.4 ms | 7.63 ms | 9 ms | 1.73× | Yjs |
| 10 | Time to convergence | 3.41 ms | 3.68 ms | 7.63 ms | 9 ms | 0.446× | Loro |
| 10 | Operation p95 | 13.9 µs | 14.7 µs | 8.42 µs | 10.3 µs | 1.65× | Yjs |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 129 MiB | 129 MiB | 104 MiB | 104 MiB | 1.24× | Yjs |
| 10 | Memory retained | 21.1 MiB | 21.3 MiB | 15.5 MiB | 17.2 MiB | 1.36× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 140 ms | 148 ms | 328 ms | 360 ms | 0.428× | Loro |
| 50 | Throughput | 1,427 ops/s | 1,602 ops/s | 611 ops/s | 621 ops/s | 2.34× | Loro |
| 50 | Delivery p50 | 45.6 ms | 46.5 ms | 155 ms | 175 ms | 0.294× | Loro |
| 50 | Delivery p95 | 92.4 ms | 99 ms | 171 ms | 183 ms | 0.54× | Loro |
| 50 | Delivery p99 | 92.4 ms | 99 ms | 171 ms | 183 ms | 0.54× | Loro |
| 50 | Time to convergence | 45.6 ms | 46.5 ms | 155 ms | 175 ms | 0.294× | Loro |
| 50 | Operation p95 | 17.8 µs | 20.9 µs | 9 µs | 10 µs | 1.98× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 412 MiB | 412 MiB | 315 MiB | 315 MiB | 1.31× | Yjs |
| 50 | Memory retained | 108 MiB | 110 MiB | 81.3 MiB | 94.1 MiB | 1.33× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.86 ms | 2.6 ms | 1.85 ms | 1.89 ms | 1.01× |  |
| 2 | Throughput | 4,297 ops/s | 5,785 ops/s | 4,334 ops/s | 4,377 ops/s | 0.991× |  |
| 2 | Delivery p50 | 744 µs | 834 µs | 673 µs | 678 µs | 1.11× |  |
| 2 | Delivery p95 | 917 µs | 1.5 ms | 720 µs | 758 µs | 1.27× |  |
| 2 | Delivery p99 | 917 µs | 1.5 ms | 720 µs | 758 µs | 1.27× |  |
| 2 | Time to convergence | 744 µs | 834 µs | 673 µs | 678 µs | 1.11× |  |
| 2 | Operation p95 | 103 µs | 142 µs | 73.7 µs | 87.6 µs | 1.39× | Yjs |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 48.8 MiB | 48.8 MiB | 45.2 MiB | 45.2 MiB | 1.08× |  |
| 2 | Memory retained | 464 KiB | 576 KiB | 432 KiB | 432 KiB | 1.07× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 7.16 ms | 8.84 ms | – | – | – |  |
| 10 | Throughput | 5,584 ops/s | 5,648 ops/s | – | – | – |  |
| 10 | Delivery p50 | 2.65 ms | 2.73 ms | – | – | – |  |
| 10 | Delivery p95 | 4 ms | 5.71 ms | – | – | – |  |
| 10 | Delivery p99 | 4 ms | 5.71 ms | – | – | – |  |
| 10 | Time to convergence | 2.65 ms | 2.73 ms | – | – | – |  |
| 10 | Operation p95 | 13.4 µs | 15.8 µs | – | – | – |  |
| 10 | Bytes on the wire | 29.9 KiB | 31 KiB | – | – | – |  |
| 10 | Peak memory | 56.3 MiB | 56.3 MiB | – | – | – |  |
| 10 | Memory retained | 2.78 MiB | 2.95 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 91.3 ms | 91.6 ms | – | – | – |  |
| 50 | Throughput | 2,190 ops/s | 2,327 ops/s | – | – | – |  |
| 50 | Delivery p50 | 33.1 ms | 38.2 ms | – | – | – |  |
| 50 | Delivery p95 | 51.4 ms | 56.8 ms | – | – | – |  |
| 50 | Delivery p99 | 51.4 ms | 56.8 ms | – | – | – |  |
| 50 | Time to convergence | 51.4 ms | 56.8 ms | – | – | – |  |
| 50 | Operation p95 | 14.4 µs | 19.1 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 610 KiB | – | – | – |  |
| 50 | Peak memory | 115 MiB | 115 MiB | – | – | – |  |
| 50 | Memory retained | 21.1 MiB | 24.2 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.81 ms | 6.15 ms | 5.1 ms | 5.17 ms | 1.14× | Yjs |
| 2 | Throughput | 4,130 ops/s | 4,339 ops/s | 4,710 ops/s | 4,733 ops/s | 0.877× | Yjs |
| 2 | Delivery p50 | 445 µs | 473 µs | 435 µs | 437 µs | 1.02× |  |
| 2 | Delivery p95 | 601 µs | 707 µs | 711 µs | 758 µs | 0.845× |  |
| 2 | Delivery p99 | 601 µs | 707 µs | 711 µs | 758 µs | 0.845× |  |
| 2 | Time to convergence | 462 µs | 477 µs | 711 µs | 758 µs | 0.65× | Loro |
| 2 | Operation p95 | 57.6 µs | 67.5 µs | 29.8 µs | 35.1 µs | 1.93× | Yjs |
| 2 | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.4× | Yjs |
| 2 | Peak memory | 48.1 MiB | 48.1 MiB | 44.1 MiB | 44.1 MiB | 1.09× |  |
| 2 | Memory retained | 400 KiB | 496 KiB | 288 KiB | 288 KiB | 1.39× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 33.7 ms | 35.1 ms | 42.6 ms | 42.8 ms | 0.792× | Loro |
| 10 | Throughput | 3,558 ops/s | 3,786 ops/s | 2,820 ops/s | 2,847 ops/s | 1.26× | Loro |
| 10 | Delivery p50 | 2.68 ms | 2.72 ms | 3.6 ms | 3.6 ms | 0.745× | Loro |
| 10 | Delivery p95 | 3.59 ms | 4.72 ms | 6.69 ms | 6.8 ms | 0.537× | Loro |
| 10 | Delivery p99 | 3.59 ms | 4.72 ms | 6.69 ms | 6.8 ms | 0.537× | Loro |
| 10 | Time to convergence | 2.68 ms | 2.74 ms | 6.69 ms | 6.8 ms | 0.401× | Loro |
| 10 | Operation p95 | 52.8 µs | 65.2 µs | 29.9 µs | 30.6 µs | 1.77× | Yjs |
| 10 | Bytes on the wire | 200 KiB | 200 KiB | 76.6 KiB | 76.6 KiB | 2.61× | Yjs |
| 10 | Peak memory | 67.8 MiB | 67.8 MiB | 53.1 MiB | 53.1 MiB | 1.28× | Yjs |
| 10 | Memory retained | 6.42 MiB | 8.22 MiB | 2.7 MiB | 3.81 MiB | 2.38× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 579 ms | 655 ms | 938 ms | 1.12 s | 0.617× | Loro |
| 50 | Throughput | 1,037 ops/s | 1,043 ops/s | 639 ops/s | 639 ops/s | 1.62× | Loro |
| 50 | Delivery p50 | 52.1 ms | 60.8 ms | 76.4 ms | 88.6 ms | 0.682× | Loro |
| 50 | Delivery p95 | 56.1 ms | 72 ms | 184 ms | 215 ms | 0.305× | Loro |
| 50 | Delivery p99 | 56.1 ms | 72 ms | 184 ms | 215 ms | 0.305× | Loro |
| 50 | Time to convergence | 55.3 ms | 60.8 ms | 184 ms | 215 ms | 0.3× | Loro |
| 50 | Operation p95 | 60.2 µs | 60.3 µs | 33.4 µs | 43.5 µs | 1.8× | Yjs |
| 50 | Bytes on the wire | 4.28 MiB | 4.28 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 435 MiB | 435 MiB | 209 MiB | 209 MiB | 2.09× | Yjs |
| 50 | Memory retained | 126 MiB | 142 MiB | 50.5 MiB | 59.3 MiB | 2.5× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 7.94 ms | 8.62 ms | – | – | – |  |
| 2 | Throughput | 4,537 ops/s | 4,556 ops/s | – | – | – |  |
| 2 | Delivery p50 | 422 µs | 446 µs | – | – | – |  |
| 2 | Delivery p95 | 528 µs | 639 µs | – | – | – |  |
| 2 | Delivery p99 | 528 µs | 639 µs | – | – | – |  |
| 2 | Time to convergence | 466 µs | 639 µs | – | – | – |  |
| 2 | Operation p95 | 54.4 µs | 73.2 µs | – | – | – |  |
| 2 | Bytes on the wire | 12 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 47.9 MiB | 47.9 MiB | – | – | – |  |
| 2 | Memory retained | 400 KiB | 416 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 41.5 ms | 41.8 ms | – | – | – |  |
| 10 | Throughput | 4,335 ops/s | 4,483 ops/s | – | – | – |  |
| 10 | Delivery p50 | 2.33 ms | 2.35 ms | – | – | – |  |
| 10 | Delivery p95 | 2.78 ms | 2.82 ms | – | – | – |  |
| 10 | Delivery p99 | 2.78 ms | 2.82 ms | – | – | – |  |
| 10 | Time to convergence | 2.68 ms | 2.78 ms | – | – | – |  |
| 10 | Operation p95 | 41 µs | 42.9 µs | – | – | – |  |
| 10 | Bytes on the wire | 248 KiB | 249 KiB | – | – | – |  |
| 10 | Peak memory | 66.4 MiB | 66.4 MiB | – | – | – |  |
| 10 | Memory retained | 5.86 MiB | 7.42 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 800 ms | 861 ms | – | – | – |  |
| 50 | Throughput | 1,125 ops/s | 1,206 ops/s | – | – | – |  |
| 50 | Delivery p50 | 47.3 ms | 52.7 ms | – | – | – |  |
| 50 | Delivery p95 | 53.4 ms | 63.1 ms | – | – | – |  |
| 50 | Delivery p99 | 53.4 ms | 63.1 ms | – | – | – |  |
| 50 | Time to convergence | 53.4 ms | 61.3 ms | – | – | – |  |
| 50 | Operation p95 | 41.8 µs | 46.4 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.14 MiB | 5.14 MiB | – | – | – |  |
| 50 | Peak memory | 425 MiB | 425 MiB | – | – | – |  |
| 50 | Memory retained | 125 MiB | 142 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 11.7 ms | 12.4 ms | 13.7 ms | 14.6 ms | 0.855× | Loro |
| 2 | Throughput | 5,827 ops/s | 5,919 ops/s | 4,980 ops/s | 5,273 ops/s | 1.17× | Loro |
| 2 | Delivery p50 | 443 µs | 453 µs | 491 µs | 568 µs | 0.902× |  |
| 2 | Delivery p95 | 621 µs | 810 µs | 783 µs | 877 µs | 0.793× |  |
| 2 | Delivery p99 | 621 µs | 810 µs | 783 µs | 877 µs | 0.793× |  |
| 2 | Time to convergence | 461 µs | 502 µs | 704 µs | 763 µs | 0.655× | Loro |
| 2 | Operation p95 | 40.8 µs | 46.2 µs | 27.1 µs | 27.6 µs | 1.51× | Yjs |
| 2 | Bytes on the wire | 24.5 KiB | 24.6 KiB | 13.8 KiB | 13.8 KiB | 1.78× | Yjs |
| 2 | Peak memory | 48.4 MiB | 48.4 MiB | 44.5 MiB | 44.5 MiB | 1.09× |  |
| 2 | Memory retained | 560 KiB | 608 KiB | 464 KiB | 496 KiB | 1.21× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 64.1 ms | 64.2 ms | 85.7 ms | 85.7 ms | 0.748× | Loro |
| 10 | Throughput | 5,307 ops/s | 5,336 ops/s | 3,969 ops/s | 3,969 ops/s | 1.34× | Loro |
| 10 | Delivery p50 | 1.66 ms | 1.66 ms | 3.56 ms | 3.6 ms | 0.467× | Loro |
| 10 | Delivery p95 | 2.76 ms | 2.78 ms | 6.78 ms | 6.8 ms | 0.407× | Loro |
| 10 | Delivery p99 | 2.76 ms | 2.78 ms | 6.78 ms | 6.8 ms | 0.407× | Loro |
| 10 | Time to convergence | 2.63 ms | 2.72 ms | 6.74 ms | 6.8 ms | 0.39× | Loro |
| 10 | Operation p95 | 31.8 µs | 32.4 µs | 20.7 µs | 20.8 µs | 1.54× | Yjs |
| 10 | Bytes on the wire | 288 KiB | 289 KiB | 131 KiB | 131 KiB | 2.2× | Yjs |
| 10 | Peak memory | 71.8 MiB | 71.8 MiB | 58.1 MiB | 58.1 MiB | 1.24× | Yjs |
| 10 | Memory retained | 7.06 MiB | 10.2 MiB | 4.59 MiB | 5.5 MiB | 1.54× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.23 s | 1.35 s | 1.78 s | 1.8 s | 0.691× | Loro |
| 50 | Throughput | 1,380 ops/s | 1,449 ops/s | 953 ops/s | 1,003 ops/s | 1.45× | Loro |
| 50 | Delivery p50 | 27.4 ms | 35.5 ms | 72.8 ms | 85.2 ms | 0.377× | Loro |
| 50 | Delivery p95 | 74.1 ms | 82.9 ms | 188 ms | 189 ms | 0.393× | Loro |
| 50 | Delivery p99 | 74.1 ms | 82.9 ms | 188 ms | 189 ms | 0.393× | Loro |
| 50 | Time to convergence | 62.2 ms | 82.9 ms | 188 ms | 189 ms | 0.33× | Loro |
| 50 | Operation p95 | 32.9 µs | 42.9 µs | 23.3 µs | 24.4 µs | 1.41× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 5.02 MiB | 2.68 MiB | 2.68 MiB | 1.85× | Yjs |
| 50 | Peak memory | 573 MiB | 573 MiB | 319 MiB | 319 MiB | 1.8× | Yjs |
| 50 | Memory retained | 161 MiB | 210 MiB | 86.2 MiB | 97.7 MiB | 1.86× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 29.4 ms | 29.7 ms | 29.1 ms | 29.3 ms | 1.01× |  |
| 2 | Throughput | 477 ops/s | 481 ops/s | 481 ops/s | 483 ops/s | 0.991× |  |
| 2 | Delivery p50 | 397 µs | 399 µs | 409 µs | 418 µs | 0.973× |  |
| 2 | Delivery p95 | 27.1 ms | 27.2 ms | 26.2 ms | 26.7 ms | 1.04× |  |
| 2 | Delivery p99 | 27.1 ms | 27.2 ms | 26.2 ms | 26.7 ms | 1.04× |  |
| 2 | Time to convergence | 27.1 ms | 27.2 ms | 26.2 ms | 26.7 ms | 1.04× |  |
| 2 | Operation p95 | 24.2 µs | 24.9 µs | 16.5 µs | 27.2 µs | 1.47× |  |
| 2 | Bytes on the wire | 21.2 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.16× | Yjs |
| 2 | Peak memory | 46.4 MiB | 46.4 MiB | 42.9 MiB | 42.9 MiB | 1.08× |  |
| 2 | Memory retained | 128 KiB | 160 KiB | 80 KiB | 160 KiB | 1.6× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 29.9 ms | 30.5 ms | 26.7 ms | 28.3 ms | 1.12× | Yjs |
| 10 | Throughput | 2,340 ops/s | 2,359 ops/s | 2,626 ops/s | 2,641 ops/s | 0.891× | Yjs |
| 10 | Delivery p50 | 3.58 ms | 3.6 ms | 3.69 ms | 3.94 ms | 0.969× |  |
| 10 | Delivery p95 | 9.27 ms | 9.53 ms | 4.24 ms | 5.64 ms | 2.19× | Yjs |
| 10 | Delivery p99 | 9.27 ms | 9.53 ms | 4.24 ms | 5.64 ms | 2.19× | Yjs |
| 10 | Time to convergence | 9.27 ms | 9.53 ms | 4.24 ms | 5.64 ms | 2.19× | Yjs |
| 10 | Operation p95 | 36.5 µs | 39.2 µs | 12.6 µs | 15 µs | 2.89× | Yjs |
| 10 | Bytes on the wire | 138 KiB | 138 KiB | 77.2 KiB | 77.2 KiB | 1.79× | Yjs |
| 10 | Peak memory | 51.8 MiB | 51.8 MiB | 46.1 MiB | 46.1 MiB | 1.12× | Yjs |
| 10 | Memory retained | 1.61 MiB | 2.38 MiB | 976 KiB | 1.55 MiB | 1.69× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 450 ms | 599 ms | 573 ms | 785 ms | 0.786× |  |
| 50 | Throughput | 777 ops/s | 906 ops/s | 611 ops/s | 632 ops/s | 1.27× |  |
| 50 | Delivery p50 | 66.2 ms | 82.9 ms | 78.3 ms | 115 ms | 0.846× |  |
| 50 | Delivery p95 | 90.7 ms | 138 ms | 106 ms | 126 ms | 0.859× |  |
| 50 | Delivery p99 | 90.7 ms | 138 ms | 106 ms | 126 ms | 0.859× |  |
| 50 | Time to convergence | 66.2 ms | 138 ms | 81.1 ms | 106 ms | 0.816× |  |
| 50 | Operation p95 | 15.2 µs | 18 µs | 20.8 µs | 25.2 µs | 0.733× | Loro |
| 50 | Bytes on the wire | 3 MiB | 3 MiB | 1.75 MiB | 1.75 MiB | 1.71× | Yjs |
| 50 | Peak memory | 166 MiB | 166 MiB | 104 MiB | 104 MiB | 1.6× | Yjs |
| 50 | Memory retained | 37.4 MiB | 49.7 MiB | 17.9 MiB | 23.4 MiB | 2.09× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.25 ms | 6.28 ms | 6.83 ms | 17.5 ms | 0.914× |  |
| 2 | Throughput | 4,161 ops/s | 4,454 ops/s | 3,804 ops/s | 3,890 ops/s | 1.09× |  |
| 2 | Delivery p50 | 451 µs | 465 µs | 486 µs | 1.31 ms | 0.929× |  |
| 2 | Delivery p95 | 596 µs | 623 µs | 1.01 ms | 2.18 ms | 0.59× | Loro |
| 2 | Delivery p99 | 596 µs | 623 µs | 1.01 ms | 2.18 ms | 0.59× | Loro |
| 2 | Time to convergence | 475 µs | 525 µs | 1.01 ms | 2.18 ms | 0.47× | Loro |
| 2 | Operation p95 | 64.5 µs | 70.6 µs | 38.6 µs | 74.1 µs | 1.67× |  |
| 2 | Bytes on the wire | 8.32 KiB | 8.32 KiB | 3.12 KiB | 3.12 KiB | 2.66× | Yjs |
| 2 | Peak memory | 47.3 MiB | 47.3 MiB | 43.7 MiB | 43.7 MiB | 1.08× |  |
| 2 | Memory retained | 272 KiB | 288 KiB | 256 KiB | 256 KiB | 1.06× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 37.9 ms | 41.6 ms | 58.2 ms | 69.1 ms | 0.651× | Loro |
| 10 | Throughput | 3,431 ops/s | 3,786 ops/s | 2,235 ops/s | 2,450 ops/s | 1.54× | Loro |
| 10 | Delivery p50 | 2.77 ms | 2.81 ms | 4.31 ms | 4.94 ms | 0.644× | Loro |
| 10 | Delivery p95 | 3.45 ms | 6.76 ms | 8.37 ms | 8.94 ms | 0.413× | Loro |
| 10 | Delivery p99 | 3.45 ms | 6.76 ms | 8.37 ms | 8.94 ms | 0.413× | Loro |
| 10 | Time to convergence | 3.25 ms | 6.76 ms | 8.37 ms | 8.94 ms | 0.388× | Loro |
| 10 | Operation p95 | 70 µs | 73.1 µs | 40.8 µs | 48.4 µs | 1.71× | Yjs |
| 10 | Bytes on the wire | 175 KiB | 176 KiB | 58.9 KiB | 58.9 KiB | 2.97× | Yjs |
| 10 | Peak memory | 61 MiB | 61 MiB | 51.9 MiB | 51.9 MiB | 1.17× | Yjs |
| 10 | Memory retained | 4.28 MiB | 5.48 MiB | 2.38 MiB | 3.66 MiB | 1.8× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 929 ms | 949 ms | 1.79 s | 1.92 s | 0.52× | Loro |
| 50 | Throughput | 700 ops/s | 925 ops/s | 364 ops/s | 382 ops/s | 1.92× | Loro |
| 50 | Delivery p50 | 68.3 ms | 76.9 ms | 136 ms | 138 ms | 0.504× | Loro |
| 50 | Delivery p95 | 106 ms | 128 ms | 276 ms | 285 ms | 0.382× | Loro |
| 50 | Delivery p99 | 106 ms | 128 ms | 276 ms | 285 ms | 0.382× | Loro |
| 50 | Time to convergence | 77.2 ms | 102 ms | 276 ms | 285 ms | 0.28× | Loro |
| 50 | Operation p95 | 123 µs | 126 µs | 54.3 µs | 66 µs | 2.27× | Yjs |
| 50 | Bytes on the wire | 3.8 MiB | 3.82 MiB | 1.38 MiB | 1.38 MiB | 2.74× | Yjs |
| 50 | Peak memory | 362 MiB | 362 MiB | 193 MiB | 193 MiB | 1.87× | Yjs |
| 50 | Memory retained | 89.3 MiB | 139 MiB | 45.8 MiB | 54 MiB | 1.95× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 180 ms | 182 ms | 379 ms | 557 ms | 0.475× | Loro |
| 2 | Throughput | 3,331 ops/s | 3,609 ops/s | 1,583 ops/s | 1,628 ops/s | 2.1× | Loro |
| 2 | Delivery p50 | 1.08 ms | 1.08 ms | 2.24 ms | 2.6 ms | 0.483× | Loro |
| 2 | Delivery p95 | 1.61 ms | 1.68 ms | 3.88 ms | 6.17 ms | 0.416× | Loro |
| 2 | Delivery p99 | 1.97 ms | 2.02 ms | 4.95 ms | 51.9 ms | 0.398× | Loro |
| 2 | Delivery, first tenth of the rounds | 960 µs | 1.22 ms | 2.13 ms | 2.36 ms | 0.451× | Loro |
| 2 | Delivery, last tenth of the rounds | 975 µs | 1.21 ms | 2.71 ms | 3.35 ms | 0.36× | Loro |
| 2 | Time to convergence | 917 µs | 962 µs | 1.87 ms | 2.34 ms | 0.491× | Loro |
| 2 | Operation p95 | 33.7 µs | 38.7 µs | 52.5 µs | 52.9 µs | 0.641× | Loro |
| 2 | Bytes on the wire | 150 KiB | 150 KiB | 41.3 KiB | 41.3 KiB | 3.64× | Yjs |
| 2 | Peak memory | 48.6 MiB | 48.6 MiB | 49.1 MiB | 49.1 MiB | 0.99× |  |
| 2 | Memory retained | 528 KiB | 528 KiB | 1.28 MiB | 1.3 MiB | 0.402× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 726 ms | 993 ms | 3.8 s | 4.25 s | 0.191× | Loro |
| 10 | Throughput | 4,131 ops/s | 4,312 ops/s | 790 ops/s | 1,090 ops/s | 5.23× | Loro |
| 10 | Delivery p50 | 4.35 ms | 5.53 ms | 23.6 ms | 27.5 ms | 0.184× | Loro |
| 10 | Delivery p95 | 6.72 ms | 11.7 ms | 32.3 ms | 37.1 ms | 0.208× | Loro |
| 10 | Delivery p99 | 9.37 ms | 13.8 ms | 40.1 ms | 42 ms | 0.234× | Loro |
| 10 | Delivery, first tenth of the rounds | 4.31 ms | 4.65 ms | 18.3 ms | 21.2 ms | 0.235× | Loro |
| 10 | Delivery, last tenth of the rounds | 4.5 ms | 4.59 ms | 23.1 ms | 28.1 ms | 0.195× | Loro |
| 10 | Time to convergence | 5.99 ms | 8.54 ms | 24.8 ms | 29.4 ms | 0.241× | Loro |
| 10 | Operation p95 | 20.9 µs | 34.3 µs | 79.2 µs | 89.2 µs | 0.264× | Loro |
| 10 | Bytes on the wire | 2.26 MiB | 2.27 MiB | 739 KiB | 739 KiB | 3.13× | Yjs |
| 10 | Peak memory | 136 MiB | 136 MiB | 154 MiB | 154 MiB | 0.886× | Loro |
| 10 | Memory retained | 27 MiB | 34.9 MiB | 33.3 MiB | 40.6 MiB | 0.811× |  |
