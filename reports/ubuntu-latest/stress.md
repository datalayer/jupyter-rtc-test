# Stress, many concurrent consumers: ubuntu-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `dda4c8d`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `dda4c8d` |
| OS | Linux-7.0.0-1021-aws-x86_64-with-glibc2.43 |
| CPU | Intel(R) Xeon(R) 6975P-C, 4 logical CPUs, x86_64 |
| Memory | 15.3 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 6 min 46 s |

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

Levels run here: 2, 10, 50, 100 clients. A scenario with fewer rows runs up to its own top level.

| Scenario | Clients | Loro | Yjs |
|---|---|---|---|
| Every client types in the same cell | 2 | correct | correct |
| Every client types in the same cell | 10 | correct | correct |
| Every client types in the same cell | 50 | correct | correct |
| Every client types in the same cell | 100 | correct | correct |
| Every client edits across the notebook | 2 | correct | correct |
| Every client edits across the notebook | 10 | correct | correct |
| Every client edits across the notebook | 50 | correct | correct |
| Every client edits across the notebook | 100 | correct | correct |
| Every client inserts cells | 2 | correct | correct |
| Every client inserts cells | 10 | correct | correct |
| Every client inserts cells | 50 | correct | correct |
| Every client inserts cells | 100 | correct | correct |
| Every client deletes cells | 2 | correct | correct |
| Every client deletes cells | 10 | correct | correct |
| Every client deletes cells | 50 | correct | correct |
| Every client deletes cells | 100 | correct | correct |
| Every client moves cells | 2 | correct | correct |
| Every client moves cells | 10 | correct | converged to another value: 5 duplicated cell ids |
| Every client moves cells | 50 | correct | not run: 10 clients did not pass |
| Every client moves cells | 100 | correct | not run: 10 clients did not pass |
| Cells are inserted and deleted while others type in them | 2 | correct | correct |
| Cells are inserted and deleted while others type in them | 10 | correct | correct |
| Cells are inserted and deleted while others type in them | 50 | correct | correct |
| Cells are inserted and deleted while others type in them | 100 | correct | correct |
| Cells are moved while others edit them | 2 | correct | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 |
| Cells are moved while others edit them | 10 | correct | not run: 2 clients did not pass |
| Cells are moved while others edit them | 50 | correct | not run: 2 clients did not pass |
| Cells are moved while others edit them | 100 | correct | not run: 2 clients did not pass |
| Clients go offline, edit and come back together | 2 | correct | correct |
| Clients go offline, edit and come back together | 10 | correct | correct |
| Clients go offline, edit and come back together | 50 | correct | correct |
| A few clients paste while the others type, one reads late | 2 | correct | correct |
| A few clients paste while the others type, one reads late | 10 | correct | correct |
| A few clients paste while the others type, one reads late | 50 | correct | correct |
| A few clients paste while the others type, one reads late | 100 | correct | correct |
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
| 2 | Measured time | 2.27 ms | 2.28 ms | 3.12 ms | 3.14 ms | 0.726× | Loro |
| 2 | Throughput | 8,826 ops/s | 8,860 ops/s | 6,409 ops/s | 6,524 ops/s | 1.38× | Loro |
| 2 | Delivery p50 | 398 µs | 409 µs | 569 µs | 592 µs | 0.7× | Loro |
| 2 | Delivery p95 | 482 µs | 500 µs | 613 µs | 622 µs | 0.787× | Loro |
| 2 | Delivery p99 | 482 µs | 500 µs | 613 µs | 622 µs | 0.787× | Loro |
| 2 | Time to convergence | 358 µs | 378 µs | 563 µs | 569 µs | 0.635× | Loro |
| 2 | Operation p95 | 31.3 µs | 31.8 µs | 14.3 µs | 15.5 µs | 2.19× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 42.5 MiB | 42.5 MiB | 39.3 MiB | 39.3 MiB | 1.08× |  |
| 2 | Memory retained | 64 KiB | 92 KiB | 84 KiB | 108 KiB | 0.762× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 27.2 ms | 27.5 ms | 38.5 ms | 38.6 ms | 0.706× | Loro |
| 10 | Throughput | 3,677 ops/s | 3,681 ops/s | 2,596 ops/s | 2,614 ops/s | 1.42× | Loro |
| 10 | Delivery p50 | 5.34 ms | 5.37 ms | 7.46 ms | 7.46 ms | 0.716× | Loro |
| 10 | Delivery p95 | 5.46 ms | 5.5 ms | 7.55 ms | 7.64 ms | 0.723× | Loro |
| 10 | Delivery p99 | 5.46 ms | 5.5 ms | 7.55 ms | 7.64 ms | 0.723× | Loro |
| 10 | Time to convergence | 5.43 ms | 5.5 ms | 7.46 ms | 7.48 ms | 0.728× | Loro |
| 10 | Operation p95 | 23.5 µs | 23.7 µs | 16.2 µs | 17.5 µs | 1.45× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 46.8 MiB | 46.8 MiB | 42.4 MiB | 42.4 MiB | 1.1× |  |
| 10 | Memory retained | 1.2 MiB | 1.84 MiB | 1 MiB | 1.39 MiB | 1.2× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 670 ms | 675 ms | 896 ms | 900 ms | 0.747× | Loro |
| 50 | Throughput | 747 ops/s | 754 ops/s | 558 ops/s | 561 ops/s | 1.34× | Loro |
| 50 | Delivery p50 | 138 ms | 140 ms | 178 ms | 179 ms | 0.779× | Loro |
| 50 | Delivery p95 | 156 ms | 158 ms | 179 ms | 179 ms | 0.873× | Loro |
| 50 | Delivery p99 | 156 ms | 158 ms | 179 ms | 179 ms | 0.873× | Loro |
| 50 | Time to convergence | 156 ms | 158 ms | 179 ms | 179 ms | 0.874× | Loro |
| 50 | Operation p95 | 10.7 µs | 11.9 µs | 39.4 µs | 44.5 µs | 0.272× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 128 MiB | 128 MiB | 98.2 MiB | 98.2 MiB | 1.3× | Yjs |
| 50 | Memory retained | 28.4 MiB | 32.4 MiB | 18.7 MiB | 21.4 MiB | 1.51× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 3.34 s | 3.35 s | 3.71 s | 3.72 s | 0.9× | Loro |
| 100 | Throughput | 299 ops/s | 300 ops/s | 269 ops/s | 274 ops/s | 1.11× | Loro |
| 100 | Delivery p50 | 711 ms | 713 ms | 741 ms | 741 ms | 0.96× |  |
| 100 | Delivery p95 | 818 ms | 820 ms | 746 ms | 746 ms | 1.1× |  |
| 100 | Delivery p99 | 818 ms | 820 ms | 746 ms | 746 ms | 1.1× |  |
| 100 | Time to convergence | 818 ms | 820 ms | 741 ms | 746 ms | 1.1× |  |
| 100 | Operation p95 | 12.3 µs | 12.5 µs | 94.5 µs | 95.5 µs | 0.13× | Loro |
| 100 | Bytes on the wire | 9.55 MiB | 9.55 MiB | 1.48 MiB | 1.48 MiB | 6.44× | Yjs |
| 100 | Peak memory | 387 MiB | 387 MiB | 259 MiB | 259 MiB | 1.5× | Yjs |
| 100 | Memory retained | 113 MiB | 123 MiB | 71.1 MiB | 77 MiB | 1.59× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.69 ms | 3.71 ms | 4 ms | 4.02 ms | 0.922× |  |
| 2 | Throughput | 6,511 ops/s | 6,544 ops/s | 6,004 ops/s | 6,054 ops/s | 1.08× |  |
| 2 | Delivery p50 | 434 µs | 446 µs | 579 µs | 581 µs | 0.75× | Loro |
| 2 | Delivery p95 | 861 µs | 870 µs | 652 µs | 674 µs | 1.32× | Yjs |
| 2 | Delivery p99 | 861 µs | 870 µs | 652 µs | 674 µs | 1.32× | Yjs |
| 2 | Time to convergence | 861 µs | 870 µs | 652 µs | 674 µs | 1.32× | Yjs |
| 2 | Operation p95 | 58.5 µs | 59.2 µs | 49.7 µs | 54.7 µs | 1.18× | Yjs |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 44.1 MiB | 44.1 MiB | 40.4 MiB | 40.4 MiB | 1.09× |  |
| 2 | Memory retained | 252 KiB | 268 KiB | 240 KiB | 244 KiB | 1.05× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 40.2 ms | 40.7 ms | 49.1 ms | 49.4 ms | 0.819× | Loro |
| 10 | Throughput | 2,983 ops/s | 2,992 ops/s | 2,444 ops/s | 2,450 ops/s | 1.22× | Loro |
| 10 | Delivery p50 | 5.61 ms | 5.68 ms | 7.74 ms | 7.76 ms | 0.725× | Loro |
| 10 | Delivery p95 | 10.2 ms | 10.2 ms | 8.71 ms | 8.79 ms | 1.17× | Yjs |
| 10 | Delivery p99 | 10.2 ms | 10.2 ms | 8.71 ms | 8.79 ms | 1.17× | Yjs |
| 10 | Time to convergence | 10.2 ms | 10.2 ms | 8.71 ms | 8.79 ms | 1.17× | Yjs |
| 10 | Operation p95 | 34.2 µs | 36.4 µs | 31.9 µs | 33.3 µs | 1.07× |  |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 55.4 MiB | 55.4 MiB | 48.1 MiB | 48.1 MiB | 1.15× | Yjs |
| 10 | Memory retained | 3.73 MiB | 4.22 MiB | 2.48 MiB | 2.94 MiB | 1.5× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 995 ms | 1 s | 1.1 s | 1.11 s | 0.901× |  |
| 50 | Throughput | 603 ops/s | 603 ops/s | 543 ops/s | 544 ops/s | 1.11× |  |
| 50 | Delivery p50 | 145 ms | 149 ms | 178 ms | 180 ms | 0.812× | Loro |
| 50 | Delivery p95 | 286 ms | 286 ms | 203 ms | 204 ms | 1.41× | Yjs |
| 50 | Delivery p99 | 286 ms | 286 ms | 203 ms | 204 ms | 1.41× | Yjs |
| 50 | Time to convergence | 286 ms | 286 ms | 203 ms | 204 ms | 1.41× | Yjs |
| 50 | Operation p95 | 42 µs | 43.8 µs | 33.7 µs | 34.6 µs | 1.25× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 252 MiB | 252 MiB | 182 MiB | 182 MiB | 1.38× | Yjs |
| 50 | Memory retained | 67.4 MiB | 73.5 MiB | 44.9 MiB | 48.2 MiB | 1.5× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 4.92 s | 4.93 s | 4.55 s | 4.61 s | 1.08× |  |
| 100 | Throughput | 244 ops/s | 244 ops/s | 264 ops/s | 264 ops/s | 0.925× |  |
| 100 | Delivery p50 | 732 ms | 733 ms | 741 ms | 744 ms | 0.987× |  |
| 100 | Delivery p95 | 1.45 s | 1.46 s | 847 ms | 879 ms | 1.71× | Yjs |
| 100 | Delivery p99 | 1.45 s | 1.46 s | 847 ms | 879 ms | 1.71× | Yjs |
| 100 | Time to convergence | 1.45 s | 1.46 s | 847 ms | 879 ms | 1.71× | Yjs |
| 100 | Operation p95 | 43.1 µs | 43.6 µs | 37 µs | 37.1 µs | 1.17× | Yjs |
| 100 | Bytes on the wire | 15 MiB | 15 MiB | 4.87 MiB | 4.87 MiB | 3.07× | Yjs |
| 100 | Peak memory | 798 MiB | 798 MiB | 564 MiB | 564 MiB | 1.42× | Yjs |
| 100 | Memory retained | 246 MiB | 263 MiB | 169 MiB | 176 MiB | 1.46× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.56 ms | 2.57 ms | 1.75 ms | 1.79 ms | 1.46× | Yjs |
| 2 | Throughput | 3,121 ops/s | 3,161 ops/s | 4,559 ops/s | 4,732 ops/s | 0.685× | Yjs |
| 2 | Delivery p50 | 819 µs | 838 µs | 676 µs | 680 µs | 1.21× | Yjs |
| 2 | Delivery p95 | 1.22 ms | 1.24 ms | 787 µs | 801 µs | 1.55× | Yjs |
| 2 | Delivery p99 | 1.22 ms | 1.24 ms | 787 µs | 801 µs | 1.55× | Yjs |
| 2 | Time to convergence | 819 µs | 838 µs | 676 µs | 680 µs | 1.21× | Yjs |
| 2 | Operation p95 | 174 µs | 178 µs | 58.7 µs | 67.9 µs | 2.97× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 45.9 MiB | 45.9 MiB | 41.9 MiB | 41.9 MiB | 1.09× |  |
| 2 | Memory retained | 488 KiB | 504 KiB | 444 KiB | 444 KiB | 1.1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 24.1 ms | 24.3 ms | 19.2 ms | 19.2 ms | 1.26× | Yjs |
| 10 | Throughput | 1,658 ops/s | 1,666 ops/s | 2,087 ops/s | 2,090 ops/s | 0.794× | Yjs |
| 10 | Delivery p50 | 10.2 ms | 10.3 ms | 8.84 ms | 8.92 ms | 1.16× | Yjs |
| 10 | Delivery p95 | 12.1 ms | 12.1 ms | 8.95 ms | 9.04 ms | 1.35× | Yjs |
| 10 | Delivery p99 | 12.1 ms | 12.1 ms | 8.95 ms | 9.04 ms | 1.35× | Yjs |
| 10 | Time to convergence | 10.2 ms | 10.3 ms | 8.95 ms | 9.04 ms | 1.14× | Yjs |
| 10 | Operation p95 | 88.2 µs | 93.9 µs | 61.7 µs | 62.9 µs | 1.43× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 58.4 MiB | 58.4 MiB | 52.4 MiB | 52.4 MiB | 1.11× | Yjs |
| 10 | Memory retained | 4.31 MiB | 4.94 MiB | 3.56 MiB | 4.03 MiB | 1.21× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 480 ms | 482 ms | 411 ms | 412 ms | 1.17× | Yjs |
| 50 | Throughput | 417 ops/s | 418 ops/s | 487 ops/s | 487 ops/s | 0.855× | Yjs |
| 50 | Delivery p50 | 206 ms | 207 ms | 200 ms | 201 ms | 1.03× |  |
| 50 | Delivery p95 | 266 ms | 267 ms | 203 ms | 204 ms | 1.31× | Yjs |
| 50 | Delivery p99 | 266 ms | 267 ms | 203 ms | 204 ms | 1.31× | Yjs |
| 50 | Time to convergence | 266 ms | 267 ms | 203 ms | 204 ms | 1.31× | Yjs |
| 50 | Operation p95 | 62.6 µs | 63.5 µs | 47.8 µs | 48.8 µs | 1.31× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 265 MiB | 265 MiB | 207 MiB | 207 MiB | 1.28× | Yjs |
| 50 | Memory retained | 70.7 MiB | 76.3 MiB | 51.7 MiB | 55.3 MiB | 1.37× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 2.16 s | 2.16 s | 1.63 s | 1.64 s | 1.32× | Yjs |
| 100 | Throughput | 186 ops/s | 186 ops/s | 245 ops/s | 247 ops/s | 0.756× | Yjs |
| 100 | Delivery p50 | 847 ms | 848 ms | 792 ms | 792 ms | 1.07× |  |
| 100 | Delivery p95 | 1.29 s | 1.3 s | 824 ms | 830 ms | 1.57× | Yjs |
| 100 | Delivery p99 | 1.29 s | 1.3 s | 824 ms | 830 ms | 1.57× | Yjs |
| 100 | Time to convergence | 1.29 s | 1.3 s | 824 ms | 830 ms | 1.57× | Yjs |
| 100 | Operation p95 | 61.6 µs | 62.4 µs | 59 µs | 62.9 µs | 1.04× |  |
| 100 | Bytes on the wire | 10.7 MiB | 10.7 MiB | 6.54 MiB | 6.54 MiB | 1.63× | Yjs |
| 100 | Peak memory | 872 MiB | 872 MiB | 634 MiB | 634 MiB | 1.37× | Yjs |
| 100 | Memory retained | 265 MiB | 284 MiB | 188 MiB | 196 MiB | 1.41× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.62 ms | 4.76 ms | 1.59 ms | 1.61 ms | 2.9× | Yjs |
| 2 | Throughput | 1,731 ops/s | 1,736 ops/s | 5,026 ops/s | 5,200 ops/s | 0.344× | Yjs |
| 2 | Delivery p50 | 883 µs | 990 µs | 694 µs | 721 µs | 1.27× | Yjs |
| 2 | Delivery p95 | 3.53 ms | 3.58 ms | 818 µs | 825 µs | 4.32× | Yjs |
| 2 | Delivery p99 | 3.53 ms | 3.58 ms | 818 µs | 825 µs | 4.32× | Yjs |
| 2 | Time to convergence | 883 µs | 990 µs | 694 µs | 721 µs | 1.27× | Yjs |
| 2 | Operation p95 | 103 µs | 122 µs | 17.7 µs | 17.7 µs | 5.81× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 67.4 MiB | 67.4 MiB | 60.9 MiB | 60.9 MiB | 1.11× |  |
| 2 | Memory retained | 3.51 MiB | 3.57 MiB | 3.71 MiB | 3.74 MiB | 0.947× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 31.9 ms | 32.1 ms | 18.1 ms | 18.2 ms | 1.76× | Yjs |
| 10 | Throughput | 1,252 ops/s | 1,254 ops/s | 2,204 ops/s | 2,213 ops/s | 0.568× | Yjs |
| 10 | Delivery p50 | 7.32 ms | 7.33 ms | 8.78 ms | 8.82 ms | 0.834× | Loro |
| 10 | Delivery p95 | 24.1 ms | 24.2 ms | 9.02 ms | 9.1 ms | 2.67× | Yjs |
| 10 | Delivery p99 | 24.1 ms | 24.2 ms | 9.02 ms | 9.1 ms | 2.67× | Yjs |
| 10 | Time to convergence | 7.32 ms | 7.33 ms | 8.78 ms | 8.82 ms | 0.834× | Loro |
| 10 | Operation p95 | 26.2 µs | 27.7 µs | 9.76 µs | 13 µs | 2.68× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 116 MiB | 116 MiB | 103 MiB | 103 MiB | 1.13× | Yjs |
| 10 | Memory retained | 18.5 MiB | 18.5 MiB | 17.9 MiB | 18.2 MiB | 1.04× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 332 ms | 333 ms | 332 ms | 333 ms | 0.999× |  |
| 50 | Throughput | 603 ops/s | 615 ops/s | 603 ops/s | 604 ops/s | 1× |  |
| 50 | Delivery p50 | 147 ms | 148 ms | 158 ms | 159 ms | 0.927× |  |
| 50 | Delivery p95 | 182 ms | 183 ms | 172 ms | 172 ms | 1.06× |  |
| 50 | Delivery p99 | 182 ms | 183 ms | 172 ms | 172 ms | 1.06× |  |
| 50 | Time to convergence | 147 ms | 148 ms | 158 ms | 159 ms | 0.927× |  |
| 50 | Operation p95 | 18.5 µs | 18.6 µs | 11 µs | 11.1 µs | 1.68× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 370 MiB | 370 MiB | 320 MiB | 320 MiB | 1.16× | Yjs |
| 50 | Memory retained | 97.2 MiB | 99.7 MiB | 87.1 MiB | 92.4 MiB | 1.12× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.29 s | 1.3 s | 1.11 s | 1.11 s | 1.17× | Yjs |
| 100 | Throughput | 309 ops/s | 312 ops/s | 362 ops/s | 363 ops/s | 0.855× | Yjs |
| 100 | Delivery p50 | 581 ms | 584 ms | 524 ms | 527 ms | 1.11× |  |
| 100 | Delivery p95 | 708 ms | 708 ms | 577 ms | 578 ms | 1.23× | Yjs |
| 100 | Delivery p99 | 708 ms | 708 ms | 577 ms | 578 ms | 1.23× | Yjs |
| 100 | Time to convergence | 708 ms | 708 ms | 524 ms | 527 ms | 1.35× | Yjs |
| 100 | Operation p95 | 19 µs | 20.2 µs | 10.3 µs | 10.4 µs | 1.85× | Yjs |
| 100 | Bytes on the wire | 4.8 MiB | 4.8 MiB | 318 KiB | 318 KiB | 15.4× | Yjs |
| 100 | Peak memory | 740 MiB | 740 MiB | 597 MiB | 597 MiB | 1.24× | Yjs |
| 100 | Memory retained | 213 MiB | 225 MiB | 179 MiB | 185 MiB | 1.19× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.56 ms | 1.57 ms | 2.18 ms | 2.19 ms | 0.715× | Loro |
| 2 | Throughput | 5,130 ops/s | 5,241 ops/s | 3,669 ops/s | 3,681 ops/s | 1.4× | Loro |
| 2 | Delivery p50 | 512 µs | 516 µs | 702 µs | 724 µs | 0.729× | Loro |
| 2 | Delivery p95 | 853 µs | 858 µs | 781 µs | 813 µs | 1.09× |  |
| 2 | Delivery p99 | 853 µs | 858 µs | 781 µs | 813 µs | 1.09× |  |
| 2 | Time to convergence | 512 µs | 516 µs | 702 µs | 724 µs | 0.729× | Loro |
| 2 | Operation p95 | 108 µs | 113 µs | 112 µs | 118 µs | 0.968× |  |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 45 MiB | 45 MiB | 41.8 MiB | 41.8 MiB | 1.08× |  |
| 2 | Memory retained | 400 KiB | 452 KiB | 432 KiB | 444 KiB | 0.926× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 13 ms | 13 ms | – | – | – |  |
| 10 | Throughput | 3,086 ops/s | 3,112 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.38 ms | 5.41 ms | – | – | – |  |
| 10 | Delivery p95 | 7.1 ms | 7.11 ms | – | – | – |  |
| 10 | Delivery p99 | 7.1 ms | 7.11 ms | – | – | – |  |
| 10 | Time to convergence | 5.38 ms | 5.41 ms | – | – | – |  |
| 10 | Operation p95 | 16.3 µs | 29.5 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 51.8 MiB | 51.8 MiB | – | – | – |  |
| 10 | Memory retained | 2.42 MiB | 2.7 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 228 ms | 229 ms | – | – | – |  |
| 50 | Throughput | 875 ops/s | 878 ops/s | – | – | – |  |
| 50 | Delivery p50 | 101 ms | 101 ms | – | – | – |  |
| 50 | Delivery p95 | 126 ms | 126 ms | – | – | – |  |
| 50 | Delivery p99 | 126 ms | 126 ms | – | – | – |  |
| 50 | Time to convergence | 126 ms | 126 ms | – | – | – |  |
| 50 | Operation p95 | 14.3 µs | 14.3 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 106 MiB | 106 MiB | – | – | – |  |
| 50 | Memory retained | 19 MiB | 23.9 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 10 clients did not pass | | | |
| 100 | Measured time | 1.05 s | 1.05 s | – | – | – |  |
| 100 | Throughput | 382 ops/s | 385 ops/s | – | – | – |  |
| 100 | Delivery p50 | 420 ms | 421 ms | – | – | – |  |
| 100 | Delivery p95 | 622 ms | 623 ms | – | – | – |  |
| 100 | Delivery p99 | 622 ms | 623 ms | – | – | – |  |
| 100 | Time to convergence | 622 ms | 623 ms | – | – | – |  |
| 100 | Operation p95 | 15.4 µs | 16.2 µs | – | – | – |  |
| 100 | Bytes on the wire | 4.57 MiB | 4.57 MiB | – | – | – |  |
| 100 | Peak memory | 233 MiB | 233 MiB | – | – | – |  |
| 100 | Memory retained | 60.7 MiB | 70.5 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6 ms | 6.04 ms | 4.62 ms | 4.77 ms | 1.3× | Yjs |
| 2 | Throughput | 3,999 ops/s | 4,071 ops/s | 5,195 ops/s | 5,239 ops/s | 0.77× | Yjs |
| 2 | Delivery p50 | 454 µs | 479 µs | 371 µs | 382 µs | 1.23× | Yjs |
| 2 | Delivery p95 | 617 µs | 636 µs | 585 µs | 612 µs | 1.06× |  |
| 2 | Delivery p99 | 617 µs | 636 µs | 585 µs | 612 µs | 1.06× |  |
| 2 | Time to convergence | 450 µs | 479 µs | 585 µs | 612 µs | 0.769× | Loro |
| 2 | Operation p95 | 83.1 µs | 84.9 µs | 47.1 µs | 47.9 µs | 1.76× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 44.5 MiB | 44.5 MiB | 40.6 MiB | 40.6 MiB | 1.1× |  |
| 2 | Memory retained | 304 KiB | 332 KiB | 260 KiB | 264 KiB | 1.17× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 62.9 ms | 63.4 ms | 50.9 ms | 51.1 ms | 1.23× | Yjs |
| 10 | Throughput | 1,908 ops/s | 1,910 ops/s | 2,356 ops/s | 2,359 ops/s | 0.81× | Yjs |
| 10 | Delivery p50 | 5.35 ms | 5.38 ms | 4.27 ms | 4.29 ms | 1.25× | Yjs |
| 10 | Delivery p95 | 6.63 ms | 6.69 ms | 8.15 ms | 8.15 ms | 0.814× | Loro |
| 10 | Delivery p99 | 6.63 ms | 6.69 ms | 8.15 ms | 8.15 ms | 0.814× | Loro |
| 10 | Time to convergence | 6.63 ms | 6.69 ms | 8.15 ms | 8.15 ms | 0.814× | Loro |
| 10 | Operation p95 | 82.2 µs | 83.5 µs | 55.2 µs | 56.3 µs | 1.49× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 60.4 MiB | 60.4 MiB | 49.6 MiB | 49.6 MiB | 1.22× | Yjs |
| 10 | Memory retained | 5.09 MiB | 6.44 MiB | 2.84 MiB | 3.63 MiB | 1.79× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.67 s | 1.67 s | 1.05 s | 1.05 s | 1.59× | Yjs |
| 50 | Throughput | 360 ops/s | 361 ops/s | 573 ops/s | 573 ops/s | 0.628× | Yjs |
| 50 | Delivery p50 | 154 ms | 155 ms | 83.9 ms | 84.1 ms | 1.84× | Yjs |
| 50 | Delivery p95 | 209 ms | 211 ms | 185 ms | 185 ms | 1.13× | Yjs |
| 50 | Delivery p99 | 209 ms | 211 ms | 185 ms | 185 ms | 1.13× | Yjs |
| 50 | Time to convergence | 209 ms | 211 ms | 185 ms | 185 ms | 1.13× | Yjs |
| 50 | Operation p95 | 76 µs | 76 µs | 48.7 µs | 51.6 µs | 1.56× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 365 MiB | 365 MiB | 206 MiB | 206 MiB | 1.78× | Yjs |
| 50 | Memory retained | 101 MiB | 118 MiB | 52.1 MiB | 56.8 MiB | 1.94× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 9.18 s | 9.22 s | 4.42 s | 4.5 s | 2.08× | Yjs |
| 100 | Throughput | 131 ops/s | 131 ops/s | 272 ops/s | 280 ops/s | 0.481× | Yjs |
| 100 | Delivery p50 | 896 ms | 897 ms | 358 ms | 382 ms | 2.5× | Yjs |
| 100 | Delivery p95 | 1.29 s | 1.29 s | 817 ms | 882 ms | 1.57× | Yjs |
| 100 | Delivery p99 | 1.29 s | 1.29 s | 817 ms | 882 ms | 1.57× | Yjs |
| 100 | Time to convergence | 1.29 s | 1.29 s | 817 ms | 882 ms | 1.57× | Yjs |
| 100 | Operation p95 | 79.5 µs | 82.3 µs | 72.3 µs | 75.3 µs | 1.1× |  |
| 100 | Bytes on the wire | 19.7 MiB | 19.7 MiB | 6.87 MiB | 6.87 MiB | 2.87× | Yjs |
| 100 | Peak memory | 1.32 GiB | 1.32 GiB | 656 MiB | 656 MiB | 2.06× | Yjs |
| 100 | Memory retained | 430 MiB | 446 MiB | 199 MiB | 210 MiB | 2.16× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 7.7 ms | 7.71 ms | – | – | – |  |
| 2 | Throughput | 4,678 ops/s | 4,704 ops/s | – | – | – |  |
| 2 | Delivery p50 | 349 µs | 358 µs | – | – | – |  |
| 2 | Delivery p95 | 559 µs | 604 µs | – | – | – |  |
| 2 | Delivery p99 | 559 µs | 604 µs | – | – | – |  |
| 2 | Time to convergence | 422 µs | 447 µs | – | – | – |  |
| 2 | Operation p95 | 92 µs | 102 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 44.3 MiB | 44.3 MiB | – | – | – |  |
| 2 | Memory retained | 304 KiB | 348 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 84.3 ms | 84.7 ms | – | – | – |  |
| 10 | Throughput | 2,135 ops/s | 2,143 ops/s | – | – | – |  |
| 10 | Delivery p50 | 4.68 ms | 4.77 ms | – | – | – |  |
| 10 | Delivery p95 | 7.46 ms | 7.5 ms | – | – | – |  |
| 10 | Delivery p99 | 7.46 ms | 7.5 ms | – | – | – |  |
| 10 | Time to convergence | 7.46 ms | 7.5 ms | – | – | – |  |
| 10 | Operation p95 | 68.8 µs | 71.3 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 60.9 MiB | 60.9 MiB | – | – | – |  |
| 10 | Memory retained | 5.97 MiB | 6.02 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 2.39 s | 2.41 s | – | – | – |  |
| 50 | Throughput | 376 ops/s | 378 ops/s | – | – | – |  |
| 50 | Delivery p50 | 134 ms | 135 ms | – | – | – |  |
| 50 | Delivery p95 | 253 ms | 253 ms | – | – | – |  |
| 50 | Delivery p99 | 253 ms | 253 ms | – | – | – |  |
| 50 | Time to convergence | 253 ms | 253 ms | – | – | – |  |
| 50 | Operation p95 | 59.5 µs | 60.7 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 401 MiB | 401 MiB | – | – | – |  |
| 50 | Memory retained | 117 MiB | 123 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 2 clients did not pass | | | |
| 100 | Measured time | 14 s | 14 s | – | – | – |  |
| 100 | Throughput | 129 ops/s | 129 ops/s | – | – | – |  |
| 100 | Delivery p50 | 747 ms | 748 ms | – | – | – |  |
| 100 | Delivery p95 | 1.64 s | 1.64 s | – | – | – |  |
| 100 | Delivery p99 | 1.64 s | 1.64 s | – | – | – |  |
| 100 | Time to convergence | 1.64 s | 1.64 s | – | – | – |  |
| 100 | Operation p95 | 62 µs | 63.7 µs | – | – | – |  |
| 100 | Bytes on the wire | 24.2 MiB | 24.2 MiB | – | – | – |  |
| 100 | Peak memory | 1.35 GiB | 1.35 GiB | – | – | – |  |
| 100 | Memory retained | 440 MiB | 457 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 11.4 ms | 11.4 ms | 12.2 ms | 12.4 ms | 0.937× |  |
| 2 | Throughput | 5,971 ops/s | 6,002 ops/s | 5,595 ops/s | 5,607 ops/s | 1.07× |  |
| 2 | Delivery p50 | 372 µs | 395 µs | 366 µs | 389 µs | 1.02× |  |
| 2 | Delivery p95 | 608 µs | 609 µs | 707 µs | 710 µs | 0.86× | Loro |
| 2 | Delivery p99 | 608 µs | 609 µs | 707 µs | 710 µs | 0.86× | Loro |
| 2 | Time to convergence | 372 µs | 401 µs | 561 µs | 593 µs | 0.663× | Loro |
| 2 | Operation p95 | 54.9 µs | 79.4 µs | 45.5 µs | 52.7 µs | 1.21× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 45.1 MiB | 45.1 MiB | 41.1 MiB | 41.1 MiB | 1.1× |  |
| 2 | Memory retained | 484 KiB | 492 KiB | 516 KiB | 516 KiB | 0.938× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 117 ms | 117 ms | 102 ms | 103 ms | 1.14× | Yjs |
| 10 | Throughput | 2,901 ops/s | 2,935 ops/s | 3,318 ops/s | 3,321 ops/s | 0.874× | Yjs |
| 10 | Delivery p50 | 3.65 ms | 3.71 ms | 4.28 ms | 4.29 ms | 0.853× | Loro |
| 10 | Delivery p95 | 8.53 ms | 8.57 ms | 8.44 ms | 8.48 ms | 1.01× |  |
| 10 | Delivery p99 | 8.53 ms | 8.57 ms | 8.44 ms | 8.48 ms | 1.01× |  |
| 10 | Time to convergence | 8.53 ms | 8.57 ms | 8.44 ms | 8.48 ms | 1.01× |  |
| 10 | Operation p95 | 38.7 µs | 39.2 µs | 34.1 µs | 34.5 µs | 1.14× | Yjs |
| 10 | Bytes on the wire | 342 KiB | 342 KiB | 131 KiB | 131 KiB | 2.61× | Yjs |
| 10 | Peak memory | 65.7 MiB | 65.7 MiB | 54.7 MiB | 54.7 MiB | 1.2× | Yjs |
| 10 | Memory retained | 6.56 MiB | 8.2 MiB | 4.69 MiB | 5.2 MiB | 1.4× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.66 s | 2.67 s | 1.97 s | 1.97 s | 1.35× | Yjs |
| 50 | Throughput | 638 ops/s | 641 ops/s | 861 ops/s | 865 ops/s | 0.741× | Yjs |
| 50 | Delivery p50 | 87.9 ms | 88.7 ms | 84.7 ms | 85 ms | 1.04× |  |
| 50 | Delivery p95 | 203 ms | 204 ms | 187 ms | 188 ms | 1.09× |  |
| 50 | Delivery p99 | 203 ms | 204 ms | 187 ms | 188 ms | 1.09× |  |
| 50 | Time to convergence | 203 ms | 204 ms | 187 ms | 188 ms | 1.09× |  |
| 50 | Operation p95 | 47.9 µs | 50.8 µs | 38.9 µs | 38.9 µs | 1.23× | Yjs |
| 50 | Bytes on the wire | 6.84 MiB | 6.84 MiB | 2.68 MiB | 2.68 MiB | 2.55× | Yjs |
| 50 | Peak memory | 478 MiB | 478 MiB | 316 MiB | 316 MiB | 1.51× | Yjs |
| 50 | Memory retained | 136 MiB | 159 MiB | 89.1 MiB | 92.6 MiB | 1.52× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.1 ms | 28.1 ms | 28 ms | 28.1 ms | 1× |  |
| 2 | Throughput | 498 ops/s | 501 ops/s | 499 ops/s | 506 ops/s | 0.997× |  |
| 2 | Delivery p50 | 314 µs | 326 µs | 330 µs | 336 µs | 0.95× |  |
| 2 | Delivery p95 | 25.8 ms | 25.9 ms | 25.8 ms | 25.9 ms | 1× |  |
| 2 | Delivery p99 | 25.8 ms | 25.9 ms | 25.8 ms | 25.9 ms | 1× |  |
| 2 | Time to convergence | 25.8 ms | 25.9 ms | 25.8 ms | 25.9 ms | 1× |  |
| 2 | Operation p95 | 44 µs | 44.6 µs | 21 µs | 21.3 µs | 2.09× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 42.9 MiB | 42.9 MiB | 39.4 MiB | 39.4 MiB | 1.09× |  |
| 2 | Memory retained | 40 KiB | 52 KiB | 108 KiB | 108 KiB | 0.37× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 39.5 ms | 39.8 ms | 28.8 ms | 28.9 ms | 1.37× | Yjs |
| 10 | Throughput | 1,773 ops/s | 1,778 ops/s | 2,435 ops/s | 2,439 ops/s | 0.728× | Yjs |
| 10 | Delivery p50 | 5.33 ms | 5.35 ms | 3.88 ms | 3.93 ms | 1.37× | Yjs |
| 10 | Delivery p95 | 8.91 ms | 8.95 ms | 4.58 ms | 4.62 ms | 1.94× | Yjs |
| 10 | Delivery p99 | 8.91 ms | 8.95 ms | 4.58 ms | 4.62 ms | 1.94× | Yjs |
| 10 | Time to convergence | 8.91 ms | 8.95 ms | 4.58 ms | 4.62 ms | 1.94× | Yjs |
| 10 | Operation p95 | 29 µs | 29.7 µs | 18.7 µs | 18.7 µs | 1.55× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 47.8 MiB | 47.8 MiB | 42.4 MiB | 42.4 MiB | 1.13× | Yjs |
| 10 | Memory retained | 1.46 MiB | 1.93 MiB | 976 KiB | 1.41 MiB | 1.53× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.49 s | 1.49 s | 653 ms | 654 ms | 2.28× | Yjs |
| 50 | Throughput | 236 ops/s | 237 ops/s | 536 ops/s | 541 ops/s | 0.439× | Yjs |
| 50 | Delivery p50 | 203 ms | 203 ms | 92.7 ms | 92.8 ms | 2.19× | Yjs |
| 50 | Delivery p95 | 335 ms | 335 ms | 94 ms | 94.2 ms | 3.56× | Yjs |
| 50 | Delivery p99 | 335 ms | 335 ms | 94 ms | 94.2 ms | 3.56× | Yjs |
| 50 | Time to convergence | 335 ms | 335 ms | 92.5 ms | 92.6 ms | 3.62× | Yjs |
| 50 | Operation p95 | 25.4 µs | 26.9 µs | 29.2 µs | 30.9 µs | 0.871× | Loro |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 164 MiB | 164 MiB | 98.2 MiB | 98.2 MiB | 1.67× | Yjs |
| 50 | Memory retained | 38.8 MiB | 42.4 MiB | 18.2 MiB | 20.8 MiB | 2.14× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 9.12 s | 9.14 s | 2.61 s | 2.62 s | 3.49× | Yjs |
| 100 | Throughput | 77 ops/s | 77 ops/s | 268 ops/s | 269 ops/s | 0.287× | Yjs |
| 100 | Delivery p50 | 1.36 s | 1.36 s | 374 ms | 375 ms | 3.65× | Yjs |
| 100 | Delivery p95 | 1.98 s | 1.98 s | 376 ms | 377 ms | 5.26× | Yjs |
| 100 | Delivery p99 | 1.98 s | 1.98 s | 376 ms | 377 ms | 5.26× | Yjs |
| 100 | Time to convergence | 1.98 s | 1.98 s | 373 ms | 373 ms | 5.31× | Yjs |
| 100 | Operation p95 | 21.5 µs | 22.2 µs | 48.2 µs | 48.7 µs | 0.446× | Loro |
| 100 | Bytes on the wire | 13.2 MiB | 13.2 MiB | 6.93 MiB | 6.93 MiB | 1.91× | Yjs |
| 100 | Peak memory | 502 MiB | 502 MiB | 262 MiB | 262 MiB | 1.92× | Yjs |
| 100 | Memory retained | 145 MiB | 163 MiB | 69.9 MiB | 75.8 MiB | 2.08× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.87 ms | 4.89 ms | 4.84 ms | 4.86 ms | 1.01× |  |
| 2 | Throughput | 5,336 ops/s | 5,356 ops/s | 5,370 ops/s | 5,387 ops/s | 0.994× |  |
| 2 | Delivery p50 | 304 µs | 318 µs | 334 µs | 341 µs | 0.911× |  |
| 2 | Delivery p95 | 538 µs | 542 µs | 577 µs | 585 µs | 0.933× |  |
| 2 | Delivery p99 | 538 µs | 542 µs | 577 µs | 585 µs | 0.933× |  |
| 2 | Time to convergence | 431 µs | 432 µs | 577 µs | 585 µs | 0.747× | Loro |
| 2 | Operation p95 | 74.5 µs | 87.6 µs | 44.4 µs | 47.6 µs | 1.68× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 43.9 MiB | 43.9 MiB | 40.3 MiB | 40.3 MiB | 1.09× |  |
| 2 | Memory retained | 212 KiB | 256 KiB | 220 KiB | 228 KiB | 0.964× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 51.2 ms | 51.2 ms | 57.5 ms | 57.6 ms | 0.89× | Loro |
| 10 | Throughput | 2,539 ops/s | 2,591 ops/s | 2,260 ops/s | 2,264 ops/s | 1.12× | Loro |
| 10 | Delivery p50 | 3.62 ms | 3.67 ms | 4.25 ms | 4.26 ms | 0.852× | Loro |
| 10 | Delivery p95 | 6.12 ms | 6.24 ms | 8.17 ms | 8.18 ms | 0.749× | Loro |
| 10 | Delivery p99 | 6.12 ms | 6.24 ms | 8.17 ms | 8.18 ms | 0.749× | Loro |
| 10 | Time to convergence | 6.12 ms | 6.24 ms | 8.17 ms | 8.18 ms | 0.749× | Loro |
| 10 | Operation p95 | 67.8 µs | 76.5 µs | 51.5 µs | 51.7 µs | 1.32× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 55.7 MiB | 55.7 MiB | 48.3 MiB | 48.3 MiB | 1.15× | Yjs |
| 10 | Memory retained | 4.22 MiB | 4.33 MiB | 2.49 MiB | 3.25 MiB | 1.7× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.22 s | 1.23 s | 1.23 s | 1.24 s | 0.989× |  |
| 50 | Throughput | 533 ops/s | 535 ops/s | 527 ops/s | 528 ops/s | 1.01× |  |
| 50 | Delivery p50 | 85.5 ms | 86.3 ms | 94.6 ms | 94.8 ms | 0.904× |  |
| 50 | Delivery p95 | 236 ms | 236 ms | 183 ms | 184 ms | 1.29× | Yjs |
| 50 | Delivery p99 | 236 ms | 236 ms | 183 ms | 184 ms | 1.29× | Yjs |
| 50 | Time to convergence | 236 ms | 236 ms | 183 ms | 184 ms | 1.29× | Yjs |
| 50 | Operation p95 | 66.2 µs | 66.9 µs | 43.3 µs | 45.1 µs | 1.53× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 286 MiB | 286 MiB | 190 MiB | 190 MiB | 1.51× | Yjs |
| 50 | Memory retained | 82 MiB | 82.5 MiB | 47.4 MiB | 51.9 MiB | 1.73× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 77.2 ms | 78.1 ms | 142 ms | 142 ms | 0.545× | Loro |
| 2 | Throughput | 7,774 ops/s | 7,805 ops/s | 4,238 ops/s | 4,273 ops/s | 1.83× | Loro |
| 2 | Delivery p50 | 461 µs | 467 µs | 844 µs | 847 µs | 0.546× | Loro |
| 2 | Delivery p95 | 543 µs | 553 µs | 1.07 ms | 1.09 ms | 0.51× | Loro |
| 2 | Delivery p99 | 575 µs | 648 µs | 1.17 ms | 1.2 ms | 0.491× | Loro |
| 2 | Delivery, first tenth of the rounds | 483 µs | 499 µs | 832 µs | 851 µs | 0.58× | Loro |
| 2 | Delivery, last tenth of the rounds | 455 µs | 468 µs | 876 µs | 882 µs | 0.52× | Loro |
| 2 | Time to convergence | 477 µs | 480 µs | 906 µs | 942 µs | 0.527× | Loro |
| 2 | Operation p95 | 18.4 µs | 18.9 µs | 16.1 µs | 16.2 µs | 1.14× | Yjs |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 46.1 MiB | 46.1 MiB | 46.5 MiB | 46.5 MiB | 0.991× |  |
| 2 | Memory retained | 696 KiB | 704 KiB | 1.6 MiB | 1.61 MiB | 0.424× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 2.23 s | 2.24 s | 2.1 s | 2.11 s | 1.06× |  |
| 10 | Throughput | 1,345 ops/s | 1,350 ops/s | 1,429 ops/s | 1,435 ops/s | 0.941× |  |
| 10 | Delivery p50 | 14.4 ms | 14.5 ms | 13.4 ms | 13.5 ms | 1.08× |  |
| 10 | Delivery p95 | 21.8 ms | 22 ms | 15.1 ms | 15.2 ms | 1.44× | Yjs |
| 10 | Delivery p99 | 22.4 ms | 22.4 ms | 15.4 ms | 15.5 ms | 1.45× | Yjs |
| 10 | Delivery, first tenth of the rounds | 7.75 ms | 7.86 ms | 12.2 ms | 12.3 ms | 0.633× | Loro |
| 10 | Delivery, last tenth of the rounds | 21.8 ms | 22 ms | 13.7 ms | 13.7 ms | 1.59× | Yjs |
| 10 | Time to convergence | 22.4 ms | 22.6 ms | 13.8 ms | 14 ms | 1.62× | Yjs |
| 10 | Operation p95 | 13.4 µs | 13.8 µs | 48.5 µs | 53.2 µs | 0.275× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 133 MiB | 133 MiB | 153 MiB | 153 MiB | 0.873× | Loro |
| 10 | Memory retained | 28.7 MiB | 31.9 MiB | 34.9 MiB | 39.5 MiB | 0.822× | Loro |
