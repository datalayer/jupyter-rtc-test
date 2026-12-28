# Stress, many concurrent consumers: ubuntu-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `c66762b`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `c66762b` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 7 min 11 s |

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
| 2 | Measured time | 2.15 ms | 2.16 ms | 3.06 ms | 3.09 ms | 0.703× | Loro |
| 2 | Throughput | 9,294 ops/s | 9,329 ops/s | 6,535 ops/s | 6,546 ops/s | 1.42× | Loro |
| 2 | Delivery p50 | 390 µs | 391 µs | 566 µs | 567 µs | 0.689× | Loro |
| 2 | Delivery p95 | 469 µs | 474 µs | 608 µs | 621 µs | 0.772× | Loro |
| 2 | Delivery p99 | 469 µs | 474 µs | 608 µs | 621 µs | 0.772× | Loro |
| 2 | Time to convergence | 371 µs | 391 µs | 558 µs | 597 µs | 0.666× | Loro |
| 2 | Operation p95 | 19.7 µs | 19.8 µs | 13 µs | 13.8 µs | 1.51× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 42.3 MiB | 42.3 MiB | 39.1 MiB | 39.1 MiB | 1.08× |  |
| 2 | Memory retained | 68 KiB | 72 KiB | 84 KiB | 112 KiB | 0.81× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 27.2 ms | 35.9 ms | 40 ms | 40 ms | 0.68× | Loro |
| 10 | Throughput | 3,680 ops/s | 3,700 ops/s | 2,503 ops/s | 2,540 ops/s | 1.47× | Loro |
| 10 | Delivery p50 | 5.27 ms | 5.28 ms | 7.73 ms | 7.75 ms | 0.682× | Loro |
| 10 | Delivery p95 | 5.47 ms | 11.2 ms | 7.89 ms | 7.91 ms | 0.694× |  |
| 10 | Delivery p99 | 5.47 ms | 11.2 ms | 7.89 ms | 7.91 ms | 0.694× |  |
| 10 | Time to convergence | 5.43 ms | 11.2 ms | 7.68 ms | 7.75 ms | 0.708× |  |
| 10 | Operation p95 | 16.9 µs | 16.9 µs | 14.2 µs | 14.6 µs | 1.19× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 46.4 MiB | 46.4 MiB | 42.3 MiB | 42.3 MiB | 1.1× |  |
| 10 | Memory retained | 1.21 MiB | 1.64 MiB | 1 MiB | 1.39 MiB | 1.21× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 650 ms | 661 ms | 816 ms | 829 ms | 0.796× | Loro |
| 50 | Throughput | 769 ops/s | 773 ops/s | 612 ops/s | 613 ops/s | 1.26× | Loro |
| 50 | Delivery p50 | 132 ms | 135 ms | 161 ms | 165 ms | 0.818× | Loro |
| 50 | Delivery p95 | 157 ms | 158 ms | 163 ms | 167 ms | 0.963× |  |
| 50 | Delivery p99 | 157 ms | 158 ms | 163 ms | 167 ms | 0.963× |  |
| 50 | Time to convergence | 157 ms | 158 ms | 161 ms | 165 ms | 0.975× |  |
| 50 | Operation p95 | 10.4 µs | 10.8 µs | 48.8 µs | 49.1 µs | 0.213× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 124 MiB | 124 MiB | 98.1 MiB | 98.1 MiB | 1.26× | Yjs |
| 50 | Memory retained | 28.2 MiB | 28.3 MiB | 18.7 MiB | 21.4 MiB | 1.5× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 3.11 s | 3.13 s | 3.91 s | 4.16 s | 0.796× | Loro |
| 100 | Throughput | 321 ops/s | 324 ops/s | 256 ops/s | 262 ops/s | 1.26× | Loro |
| 100 | Delivery p50 | 673 ms | 682 ms | 804 ms | 812 ms | 0.837× | Loro |
| 100 | Delivery p95 | 749 ms | 784 ms | 896 ms | 921 ms | 0.837× | Loro |
| 100 | Delivery p99 | 749 ms | 784 ms | 896 ms | 921 ms | 0.837× | Loro |
| 100 | Time to convergence | 749 ms | 784 ms | 844 ms | 896 ms | 0.888× | Loro |
| 100 | Operation p95 | 11.4 µs | 12.1 µs | 95.3 µs | 97.6 µs | 0.12× | Loro |
| 100 | Bytes on the wire | 9.55 MiB | 9.55 MiB | 1.48 MiB | 1.48 MiB | 6.44× | Yjs |
| 100 | Peak memory | 387 MiB | 387 MiB | 258 MiB | 258 MiB | 1.5× | Yjs |
| 100 | Memory retained | 113 MiB | 123 MiB | 71.1 MiB | 77 MiB | 1.59× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.32 ms | 3.35 ms | 3.83 ms | 3.88 ms | 0.866× | Loro |
| 2 | Throughput | 7,237 ops/s | 7,412 ops/s | 6,265 ops/s | 6,287 ops/s | 1.16× | Loro |
| 2 | Delivery p50 | 389 µs | 391 µs | 562 µs | 565 µs | 0.691× | Loro |
| 2 | Delivery p95 | 774 µs | 782 µs | 665 µs | 702 µs | 1.17× | Yjs |
| 2 | Delivery p99 | 774 µs | 782 µs | 665 µs | 702 µs | 1.17× | Yjs |
| 2 | Time to convergence | 774 µs | 782 µs | 639 µs | 702 µs | 1.21× | Yjs |
| 2 | Operation p95 | 49.7 µs | 53.7 µs | 30.5 µs | 31 µs | 1.63× | Yjs |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 44.1 MiB | 44.1 MiB | 40.3 MiB | 40.3 MiB | 1.1× |  |
| 2 | Memory retained | 240 KiB | 292 KiB | 236 KiB | 240 KiB | 1.02× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 38.9 ms | 39.6 ms | 48.7 ms | 49.3 ms | 0.799× | Loro |
| 10 | Throughput | 3,088 ops/s | 3,148 ops/s | 2,467 ops/s | 2,487 ops/s | 1.25× | Loro |
| 10 | Delivery p50 | 5.47 ms | 5.5 ms | 7.7 ms | 7.72 ms | 0.71× | Loro |
| 10 | Delivery p95 | 9.67 ms | 10.2 ms | 8.53 ms | 8.54 ms | 1.13× | Yjs |
| 10 | Delivery p99 | 9.67 ms | 10.2 ms | 8.53 ms | 8.54 ms | 1.13× | Yjs |
| 10 | Time to convergence | 9.67 ms | 10.2 ms | 8.53 ms | 8.54 ms | 1.13× | Yjs |
| 10 | Operation p95 | 27 µs | 29.3 µs | 27.5 µs | 28.9 µs | 0.981× |  |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 55.1 MiB | 55.1 MiB | 48 MiB | 48 MiB | 1.15× | Yjs |
| 10 | Memory retained | 3.74 MiB | 4.22 MiB | 2.49 MiB | 2.94 MiB | 1.5× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 947 ms | 962 ms | 1.02 s | 1.02 s | 0.932× |  |
| 50 | Throughput | 634 ops/s | 639 ops/s | 591 ops/s | 593 ops/s | 1.07× |  |
| 50 | Delivery p50 | 138 ms | 140 ms | 163 ms | 165 ms | 0.847× | Loro |
| 50 | Delivery p95 | 268 ms | 272 ms | 187 ms | 187 ms | 1.43× | Yjs |
| 50 | Delivery p99 | 268 ms | 272 ms | 187 ms | 187 ms | 1.43× | Yjs |
| 50 | Time to convergence | 268 ms | 272 ms | 187 ms | 187 ms | 1.43× | Yjs |
| 50 | Operation p95 | 37.8 µs | 39 µs | 27.6 µs | 27.8 µs | 1.37× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 241 MiB | 241 MiB | 182 MiB | 182 MiB | 1.32× | Yjs |
| 50 | Memory retained | 67.6 MiB | 68.1 MiB | 45 MiB | 48.1 MiB | 1.5× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 4.7 s | 4.72 s | 4.96 s | 4.98 s | 0.947× |  |
| 100 | Throughput | 256 ops/s | 257 ops/s | 242 ops/s | 247 ops/s | 1.06× |  |
| 100 | Delivery p50 | 695 ms | 702 ms | 791 ms | 795 ms | 0.879× | Loro |
| 100 | Delivery p95 | 1.38 s | 1.4 s | 978 ms | 987 ms | 1.41× | Yjs |
| 100 | Delivery p99 | 1.38 s | 1.4 s | 978 ms | 987 ms | 1.41× | Yjs |
| 100 | Time to convergence | 1.38 s | 1.4 s | 978 ms | 987 ms | 1.41× | Yjs |
| 100 | Operation p95 | 39.6 µs | 40.1 µs | 31.8 µs | 32.4 µs | 1.24× | Yjs |
| 100 | Bytes on the wire | 15 MiB | 15 MiB | 4.87 MiB | 4.87 MiB | 3.07× | Yjs |
| 100 | Peak memory | 798 MiB | 798 MiB | 564 MiB | 564 MiB | 1.42× | Yjs |
| 100 | Memory retained | 247 MiB | 263 MiB | 169 MiB | 176 MiB | 1.46× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.44 ms | 2.49 ms | 1.6 ms | 1.61 ms | 1.53× | Yjs |
| 2 | Throughput | 3,273 ops/s | 3,341 ops/s | 5,000 ops/s | 5,088 ops/s | 0.655× | Yjs |
| 2 | Delivery p50 | 755 µs | 778 µs | 636 µs | 652 µs | 1.19× | Yjs |
| 2 | Delivery p95 | 1.19 ms | 1.22 ms | 692 µs | 697 µs | 1.72× | Yjs |
| 2 | Delivery p99 | 1.19 ms | 1.22 ms | 692 µs | 697 µs | 1.72× | Yjs |
| 2 | Time to convergence | 755 µs | 778 µs | 636 µs | 652 µs | 1.19× | Yjs |
| 2 | Operation p95 | 195 µs | 207 µs | 52.3 µs | 52.7 µs | 3.73× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 45.6 MiB | 45.6 MiB | 41.8 MiB | 41.8 MiB | 1.09× |  |
| 2 | Memory retained | 496 KiB | 516 KiB | 444 KiB | 444 KiB | 1.12× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 23 ms | 23.3 ms | 18.7 ms | 18.8 ms | 1.23× | Yjs |
| 10 | Throughput | 1,741 ops/s | 1,755 ops/s | 2,134 ops/s | 2,138 ops/s | 0.816× | Yjs |
| 10 | Delivery p50 | 10.1 ms | 10.2 ms | 8.74 ms | 8.75 ms | 1.15× | Yjs |
| 10 | Delivery p95 | 11.4 ms | 11.5 ms | 8.82 ms | 9.04 ms | 1.29× | Yjs |
| 10 | Delivery p99 | 11.4 ms | 11.5 ms | 8.82 ms | 9.04 ms | 1.29× | Yjs |
| 10 | Time to convergence | 10.1 ms | 10.2 ms | 8.74 ms | 8.78 ms | 1.15× | Yjs |
| 10 | Operation p95 | 55.9 µs | 60.3 µs | 37.6 µs | 38 µs | 1.48× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 58.4 MiB | 58.4 MiB | 52.4 MiB | 52.4 MiB | 1.11× | Yjs |
| 10 | Memory retained | 4.37 MiB | 4.95 MiB | 3.56 MiB | 4.03 MiB | 1.23× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 455 ms | 456 ms | 403 ms | 423 ms | 1.13× | Yjs |
| 50 | Throughput | 440 ops/s | 440 ops/s | 496 ops/s | 498 ops/s | 0.887× | Yjs |
| 50 | Delivery p50 | 196 ms | 196 ms | 191 ms | 199 ms | 1.02× |  |
| 50 | Delivery p95 | 252 ms | 253 ms | 206 ms | 218 ms | 1.23× | Yjs |
| 50 | Delivery p99 | 252 ms | 253 ms | 206 ms | 218 ms | 1.23× | Yjs |
| 50 | Time to convergence | 252 ms | 253 ms | 206 ms | 218 ms | 1.23× | Yjs |
| 50 | Operation p95 | 53.2 µs | 53.9 µs | 45.5 µs | 47 µs | 1.17× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 266 MiB | 266 MiB | 207 MiB | 207 MiB | 1.29× | Yjs |
| 50 | Memory retained | 70.7 MiB | 77.4 MiB | 51.7 MiB | 55.3 MiB | 1.37× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 2.02 s | 2.07 s | 1.89 s | 2 s | 1.07× |  |
| 100 | Throughput | 198 ops/s | 200 ops/s | 212 ops/s | 214 ops/s | 0.934× |  |
| 100 | Delivery p50 | 800 ms | 809 ms | 872 ms | 878 ms | 0.918× |  |
| 100 | Delivery p95 | 1.21 s | 1.25 s | 1.05 s | 1.11 s | 1.16× | Yjs |
| 100 | Delivery p99 | 1.21 s | 1.25 s | 1.05 s | 1.11 s | 1.16× | Yjs |
| 100 | Time to convergence | 1.21 s | 1.25 s | 1.05 s | 1.11 s | 1.16× | Yjs |
| 100 | Operation p95 | 49.5 µs | 51.1 µs | 62 µs | 62.6 µs | 0.8× | Loro |
| 100 | Bytes on the wire | 10.7 MiB | 10.7 MiB | 6.54 MiB | 6.54 MiB | 1.63× | Yjs |
| 100 | Peak memory | 872 MiB | 872 MiB | 634 MiB | 634 MiB | 1.37× | Yjs |
| 100 | Memory retained | 265 MiB | 284 MiB | 188 MiB | 196 MiB | 1.41× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.05 ms | 4.06 ms | 1.37 ms | 1.37 ms | 2.96× | Yjs |
| 2 | Throughput | 1,977 ops/s | 1,992 ops/s | 5,846 ops/s | 6,032 ops/s | 0.338× | Yjs |
| 2 | Delivery p50 | 654 µs | 670 µs | 608 µs | 613 µs | 1.08× |  |
| 2 | Delivery p95 | 3.23 ms | 3.23 ms | 680 µs | 701 µs | 4.75× | Yjs |
| 2 | Delivery p99 | 3.23 ms | 3.23 ms | 680 µs | 701 µs | 4.75× | Yjs |
| 2 | Time to convergence | 654 µs | 670 µs | 608 µs | 613 µs | 1.08× |  |
| 2 | Operation p95 | 105 µs | 107 µs | 16 µs | 22.3 µs | 6.56× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 67.2 MiB | 67.2 MiB | 60.9 MiB | 60.9 MiB | 1.1× |  |
| 2 | Memory retained | 3.5 MiB | 3.58 MiB | 3.71 MiB | 3.73 MiB | 0.943× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 29.5 ms | 29.9 ms | 17.1 ms | 21 ms | 1.72× | Yjs |
| 10 | Throughput | 1,356 ops/s | 1,371 ops/s | 2,333 ops/s | 2,364 ops/s | 0.581× | Yjs |
| 10 | Delivery p50 | 7.25 ms | 7.33 ms | 8.11 ms | 8.5 ms | 0.894× | Loro |
| 10 | Delivery p95 | 21.8 ms | 22.1 ms | 8.77 ms | 12.2 ms | 2.49× | Yjs |
| 10 | Delivery p99 | 21.8 ms | 22.1 ms | 8.77 ms | 12.2 ms | 2.49× | Yjs |
| 10 | Time to convergence | 7.25 ms | 7.33 ms | 8.11 ms | 12.2 ms | 0.894× | Loro |
| 10 | Operation p95 | 13.8 µs | 15.6 µs | 8.47 µs | 9.56 µs | 1.62× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 116 MiB | 116 MiB | 102 MiB | 102 MiB | 1.13× | Yjs |
| 10 | Memory retained | 18.5 MiB | 18.6 MiB | 17.9 MiB | 18.2 MiB | 1.03× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 324 ms | 330 ms | 342 ms | 364 ms | 0.946× |  |
| 50 | Throughput | 618 ops/s | 619 ops/s | 585 ops/s | 588 ops/s | 1.06× |  |
| 50 | Delivery p50 | 147 ms | 150 ms | 165 ms | 171 ms | 0.89× | Loro |
| 50 | Delivery p95 | 176 ms | 180 ms | 176 ms | 191 ms | 1× |  |
| 50 | Delivery p99 | 176 ms | 180 ms | 176 ms | 191 ms | 1× |  |
| 50 | Time to convergence | 147 ms | 150 ms | 165 ms | 171 ms | 0.89× | Loro |
| 50 | Operation p95 | 15.4 µs | 15.6 µs | 9.4 µs | 9.44 µs | 1.64× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 370 MiB | 370 MiB | 320 MiB | 320 MiB | 1.16× | Yjs |
| 50 | Memory retained | 95.8 MiB | 101 MiB | 87.6 MiB | 92.4 MiB | 1.09× |  |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.21 s | 1.24 s | 1.44 s | 1.5 s | 0.844× | Loro |
| 100 | Throughput | 330 ops/s | 333 ops/s | 279 ops/s | 281 ops/s | 1.18× | Loro |
| 100 | Delivery p50 | 548 ms | 548 ms | 695 ms | 724 ms | 0.788× | Loro |
| 100 | Delivery p95 | 660 ms | 692 ms | 740 ms | 769 ms | 0.892× | Loro |
| 100 | Delivery p99 | 660 ms | 692 ms | 740 ms | 769 ms | 0.892× | Loro |
| 100 | Time to convergence | 660 ms | 692 ms | 724 ms | 740 ms | 0.912× |  |
| 100 | Operation p95 | 15.2 µs | 15.2 µs | 10 µs | 10.4 µs | 1.51× | Yjs |
| 100 | Bytes on the wire | 4.8 MiB | 4.8 MiB | 318 KiB | 318 KiB | 15.4× | Yjs |
| 100 | Peak memory | 740 MiB | 740 MiB | 597 MiB | 597 MiB | 1.24× | Yjs |
| 100 | Memory retained | 213 MiB | 225 MiB | 179 MiB | 185 MiB | 1.19× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.56 ms | 1.57 ms | 2.06 ms | 2.06 ms | 0.757× | Loro |
| 2 | Throughput | 5,144 ops/s | 5,377 ops/s | 3,893 ops/s | 4,013 ops/s | 1.32× | Loro |
| 2 | Delivery p50 | 455 µs | 548 µs | 680 µs | 717 µs | 0.67× | Loro |
| 2 | Delivery p95 | 856 µs | 899 µs | 730 µs | 740 µs | 1.17× | Yjs |
| 2 | Delivery p99 | 856 µs | 899 µs | 730 µs | 740 µs | 1.17× | Yjs |
| 2 | Time to convergence | 455 µs | 548 µs | 680 µs | 717 µs | 0.67× | Loro |
| 2 | Operation p95 | 112 µs | 122 µs | 117 µs | 137 µs | 0.95× |  |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 44.7 MiB | 44.7 MiB | 41.6 MiB | 41.6 MiB | 1.08× |  |
| 2 | Memory retained | 428 KiB | 452 KiB | 424 KiB | 444 KiB | 1.01× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 12.4 ms | 12.6 ms | – | – | – |  |
| 10 | Throughput | 3,217 ops/s | 3,248 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.29 ms | 5.4 ms | – | – | – |  |
| 10 | Delivery p95 | 6.77 ms | 6.85 ms | – | – | – |  |
| 10 | Delivery p99 | 6.77 ms | 6.85 ms | – | – | – |  |
| 10 | Time to convergence | 5.29 ms | 5.4 ms | – | – | – |  |
| 10 | Operation p95 | 11.6 µs | 22 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 51.7 MiB | 51.7 MiB | – | – | – |  |
| 10 | Memory retained | 2.36 MiB | 2.66 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 220 ms | 223 ms | – | – | – |  |
| 50 | Throughput | 909 ops/s | 910 ops/s | – | – | – |  |
| 50 | Delivery p50 | 97.6 ms | 98.8 ms | – | – | – |  |
| 50 | Delivery p95 | 121 ms | 123 ms | – | – | – |  |
| 50 | Delivery p99 | 121 ms | 123 ms | – | – | – |  |
| 50 | Time to convergence | 121 ms | 123 ms | – | – | – |  |
| 50 | Operation p95 | 13.8 µs | 14 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 108 MiB | 108 MiB | – | – | – |  |
| 50 | Memory retained | 20.2 MiB | 23.8 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 10 clients did not pass | | | |
| 100 | Measured time | 994 ms | 1.04 s | – | – | – |  |
| 100 | Throughput | 402 ops/s | 405 ops/s | – | – | – |  |
| 100 | Delivery p50 | 397 ms | 448 ms | – | – | – |  |
| 100 | Delivery p95 | 589 ms | 594 ms | – | – | – |  |
| 100 | Delivery p99 | 589 ms | 594 ms | – | – | – |  |
| 100 | Time to convergence | 589 ms | 594 ms | – | – | – |  |
| 100 | Operation p95 | 15 µs | 15.6 µs | – | – | – |  |
| 100 | Bytes on the wire | 4.57 MiB | 4.57 MiB | – | – | – |  |
| 100 | Peak memory | 233 MiB | 233 MiB | – | – | – |  |
| 100 | Memory retained | 60.6 MiB | 70.5 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.06 ms | 5.07 ms | 4.39 ms | 4.5 ms | 1.15× | Yjs |
| 2 | Throughput | 4,741 ops/s | 4,797 ops/s | 5,462 ops/s | 5,542 ops/s | 0.868× | Yjs |
| 2 | Delivery p50 | 396 µs | 429 µs | 355 µs | 361 µs | 1.12× | Yjs |
| 2 | Delivery p95 | 527 µs | 531 µs | 548 µs | 641 µs | 0.962× |  |
| 2 | Delivery p99 | 527 µs | 531 µs | 548 µs | 641 µs | 0.962× |  |
| 2 | Time to convergence | 454 µs | 463 µs | 548 µs | 641 µs | 0.829× | Loro |
| 2 | Operation p95 | 74.8 µs | 77.5 µs | 41.1 µs | 43.3 µs | 1.82× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 44.4 MiB | 44.4 MiB | 40.4 MiB | 40.4 MiB | 1.1× |  |
| 2 | Memory retained | 300 KiB | 332 KiB | 252 KiB | 264 KiB | 1.19× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 58.4 ms | 58.9 ms | 48.8 ms | 49.5 ms | 1.2× | Yjs |
| 10 | Throughput | 2,054 ops/s | 2,080 ops/s | 2,459 ops/s | 2,495 ops/s | 0.835× | Yjs |
| 10 | Delivery p50 | 4.96 ms | 5.01 ms | 4.12 ms | 4.15 ms | 1.2× | Yjs |
| 10 | Delivery p95 | 6.57 ms | 6.7 ms | 7.79 ms | 8.42 ms | 0.844× | Loro |
| 10 | Delivery p99 | 6.57 ms | 6.7 ms | 7.79 ms | 8.42 ms | 0.844× | Loro |
| 10 | Time to convergence | 6.57 ms | 6.7 ms | 7.79 ms | 8.42 ms | 0.844× | Loro |
| 10 | Operation p95 | 72.1 µs | 76.6 µs | 48.5 µs | 51.2 µs | 1.49× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 60.3 MiB | 60.3 MiB | 49.5 MiB | 49.5 MiB | 1.22× | Yjs |
| 10 | Memory retained | 5.6 MiB | 5.91 MiB | 2.87 MiB | 3.61 MiB | 1.95× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.58 s | 1.66 s | 1.21 s | 1.22 s | 1.3× | Yjs |
| 50 | Throughput | 381 ops/s | 382 ops/s | 495 ops/s | 512 ops/s | 0.769× | Yjs |
| 50 | Delivery p50 | 145 ms | 153 ms | 99.2 ms | 99.4 ms | 1.47× | Yjs |
| 50 | Delivery p95 | 204 ms | 205 ms | 221 ms | 240 ms | 0.92× |  |
| 50 | Delivery p99 | 204 ms | 205 ms | 221 ms | 240 ms | 0.92× |  |
| 50 | Time to convergence | 204 ms | 205 ms | 221 ms | 240 ms | 0.92× |  |
| 50 | Operation p95 | 67.4 µs | 67.6 µs | 53.9 µs | 55.6 µs | 1.25× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 387 MiB | 387 MiB | 206 MiB | 206 MiB | 1.88× | Yjs |
| 50 | Memory retained | 112 MiB | 118 MiB | 52.1 MiB | 56.8 MiB | 2.15× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 8.85 s | 8.93 s | 5.6 s | 5.67 s | 1.58× | Yjs |
| 100 | Throughput | 136 ops/s | 136 ops/s | 214 ops/s | 228 ops/s | 0.633× | Yjs |
| 100 | Delivery p50 | 848 ms | 858 ms | 453 ms | 457 ms | 1.87× | Yjs |
| 100 | Delivery p95 | 1.23 s | 1.25 s | 1.06 s | 1.12 s | 1.17× | Yjs |
| 100 | Delivery p99 | 1.23 s | 1.25 s | 1.06 s | 1.12 s | 1.17× | Yjs |
| 100 | Time to convergence | 1.23 s | 1.25 s | 1.06 s | 1.12 s | 1.17× | Yjs |
| 100 | Operation p95 | 71.9 µs | 72.5 µs | 71.3 µs | 76.9 µs | 1.01× |  |
| 100 | Bytes on the wire | 19.7 MiB | 19.7 MiB | 6.87 MiB | 6.87 MiB | 2.87× | Yjs |
| 100 | Peak memory | 1.32 GiB | 1.32 GiB | 656 MiB | 656 MiB | 2.06× | Yjs |
| 100 | Memory retained | 430 MiB | 446 MiB | 199 MiB | 209 MiB | 2.16× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 6.82 ms | 6.87 ms | – | – | – |  |
| 2 | Throughput | 5,279 ops/s | 5,375 ops/s | – | – | – |  |
| 2 | Delivery p50 | 316 µs | 317 µs | – | – | – |  |
| 2 | Delivery p95 | 573 µs | 576 µs | – | – | – |  |
| 2 | Delivery p99 | 573 µs | 576 µs | – | – | – |  |
| 2 | Time to convergence | 400 µs | 404 µs | – | – | – |  |
| 2 | Operation p95 | 76.1 µs | 82.3 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 44.3 MiB | 44.3 MiB | – | – | – |  |
| 2 | Memory retained | 316 KiB | 340 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 79.9 ms | 84.2 ms | – | – | – |  |
| 10 | Throughput | 2,253 ops/s | 2,259 ops/s | – | – | – |  |
| 10 | Delivery p50 | 4.53 ms | 4.71 ms | – | – | – |  |
| 10 | Delivery p95 | 7.6 ms | 7.75 ms | – | – | – |  |
| 10 | Delivery p99 | 7.6 ms | 7.75 ms | – | – | – |  |
| 10 | Time to convergence | 7.6 ms | 7.75 ms | – | – | – |  |
| 10 | Operation p95 | 61.9 µs | 75.2 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 60.8 MiB | 60.8 MiB | – | – | – |  |
| 10 | Memory retained | 5.98 MiB | 6.01 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 2.32 s | 2.33 s | – | – | – |  |
| 50 | Throughput | 387 ops/s | 392 ops/s | – | – | – |  |
| 50 | Delivery p50 | 130 ms | 130 ms | – | – | – |  |
| 50 | Delivery p95 | 238 ms | 239 ms | – | – | – |  |
| 50 | Delivery p99 | 238 ms | 239 ms | – | – | – |  |
| 50 | Time to convergence | 238 ms | 239 ms | – | – | – |  |
| 50 | Operation p95 | 57.2 µs | 60.7 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 402 MiB | 402 MiB | – | – | – |  |
| 50 | Memory retained | 117 MiB | 123 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 2 clients did not pass | | | |
| 100 | Measured time | 13.4 s | 13.5 s | – | – | – |  |
| 100 | Throughput | 134 ops/s | 136 ops/s | – | – | – |  |
| 100 | Delivery p50 | 710 ms | 719 ms | – | – | – |  |
| 100 | Delivery p95 | 1.54 s | 1.55 s | – | – | – |  |
| 100 | Delivery p99 | 1.54 s | 1.55 s | – | – | – |  |
| 100 | Time to convergence | 1.54 s | 1.55 s | – | – | – |  |
| 100 | Operation p95 | 59.3 µs | 60.5 µs | – | – | – |  |
| 100 | Bytes on the wire | 24.2 MiB | 24.2 MiB | – | – | – |  |
| 100 | Peak memory | 1.35 GiB | 1.35 GiB | – | – | – |  |
| 100 | Memory retained | 441 MiB | 458 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 10.6 ms | 10.7 ms | 11.5 ms | 11.5 ms | 0.923× |  |
| 2 | Throughput | 6,429 ops/s | 6,660 ops/s | 5,934 ops/s | 6,008 ops/s | 1.08× |  |
| 2 | Delivery p50 | 361 µs | 378 µs | 355 µs | 358 µs | 1.01× |  |
| 2 | Delivery p95 | 548 µs | 566 µs | 639 µs | 669 µs | 0.858× | Loro |
| 2 | Delivery p99 | 548 µs | 566 µs | 639 µs | 669 µs | 0.858× | Loro |
| 2 | Time to convergence | 365 µs | 391 µs | 566 µs | 567 µs | 0.645× | Loro |
| 2 | Operation p95 | 46.3 µs | 48.7 µs | 38.1 µs | 38.9 µs | 1.21× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 44.9 MiB | 44.9 MiB | 41 MiB | 41 MiB | 1.1× |  |
| 2 | Memory retained | 484 KiB | 520 KiB | 516 KiB | 516 KiB | 0.938× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 120 ms | 122 ms | 103 ms | 103 ms | 1.17× | Yjs |
| 10 | Throughput | 2,827 ops/s | 2,850 ops/s | 3,298 ops/s | 3,343 ops/s | 0.857× | Yjs |
| 10 | Delivery p50 | 3.77 ms | 3.78 ms | 4.28 ms | 4.32 ms | 0.882× | Loro |
| 10 | Delivery p95 | 9.53 ms | 9.62 ms | 8.16 ms | 8.18 ms | 1.17× | Yjs |
| 10 | Delivery p99 | 9.53 ms | 9.62 ms | 8.16 ms | 8.18 ms | 1.17× | Yjs |
| 10 | Time to convergence | 9.53 ms | 9.62 ms | 8.11 ms | 8.18 ms | 1.17× | Yjs |
| 10 | Operation p95 | 42 µs | 43.4 µs | 30.1 µs | 30.9 µs | 1.39× | Yjs |
| 10 | Bytes on the wire | 342 KiB | 342 KiB | 131 KiB | 131 KiB | 2.61× | Yjs |
| 10 | Peak memory | 65 MiB | 65 MiB | 54.6 MiB | 54.6 MiB | 1.19× | Yjs |
| 10 | Memory retained | 6.57 MiB | 7.73 MiB | 4.7 MiB | 5.17 MiB | 1.4× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.56 s | 2.58 s | 2.03 s | 2.07 s | 1.26× | Yjs |
| 50 | Throughput | 664 ops/s | 672 ops/s | 838 ops/s | 852 ops/s | 0.792× | Yjs |
| 50 | Delivery p50 | 88.3 ms | 90.5 ms | 82.8 ms | 83.8 ms | 1.07× |  |
| 50 | Delivery p95 | 192 ms | 201 ms | 223 ms | 235 ms | 0.861× | Loro |
| 50 | Delivery p99 | 192 ms | 201 ms | 223 ms | 235 ms | 0.861× | Loro |
| 50 | Time to convergence | 192 ms | 201 ms | 223 ms | 235 ms | 0.861× | Loro |
| 50 | Operation p95 | 48.7 µs | 49.7 µs | 37.9 µs | 39.6 µs | 1.28× | Yjs |
| 50 | Bytes on the wire | 6.84 MiB | 6.84 MiB | 2.68 MiB | 2.68 MiB | 2.55× | Yjs |
| 50 | Peak memory | 478 MiB | 478 MiB | 316 MiB | 316 MiB | 1.51× | Yjs |
| 50 | Memory retained | 136 MiB | 159 MiB | 89.2 MiB | 92.6 MiB | 1.52× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.1 ms | 28.5 ms | 28.7 ms | 28.7 ms | 0.981× |  |
| 2 | Throughput | 498 ops/s | 504 ops/s | 489 ops/s | 490 ops/s | 1.02× |  |
| 2 | Delivery p50 | 328 µs | 391 µs | 349 µs | 360 µs | 0.94× |  |
| 2 | Delivery p95 | 25.7 ms | 26.5 ms | 26.4 ms | 26.5 ms | 0.974× |  |
| 2 | Delivery p99 | 25.7 ms | 26.5 ms | 26.4 ms | 26.5 ms | 0.974× |  |
| 2 | Time to convergence | 25.7 ms | 26.5 ms | 26.4 ms | 26.5 ms | 0.974× |  |
| 2 | Operation p95 | 49 µs | 94.7 µs | 19.8 µs | 23.1 µs | 2.48× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 42.8 MiB | 42.8 MiB | 39.2 MiB | 39.2 MiB | 1.09× |  |
| 2 | Memory retained | 52 KiB | 52 KiB | 108 KiB | 108 KiB | 0.481× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 38.1 ms | 38.1 ms | 28.6 ms | 28.6 ms | 1.33× | Yjs |
| 10 | Throughput | 1,836 ops/s | 1,870 ops/s | 2,451 ops/s | 2,452 ops/s | 0.749× | Yjs |
| 10 | Delivery p50 | 5.02 ms | 5.03 ms | 3.86 ms | 3.93 ms | 1.3× | Yjs |
| 10 | Delivery p95 | 8.46 ms | 8.51 ms | 4.45 ms | 4.55 ms | 1.9× | Yjs |
| 10 | Delivery p99 | 8.46 ms | 8.51 ms | 4.45 ms | 4.55 ms | 1.9× | Yjs |
| 10 | Time to convergence | 8.46 ms | 8.51 ms | 4.45 ms | 4.55 ms | 1.9× | Yjs |
| 10 | Operation p95 | 30.7 µs | 41.4 µs | 16 µs | 16.9 µs | 1.92× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 48.2 MiB | 48.2 MiB | 42.4 MiB | 42.4 MiB | 1.14× | Yjs |
| 10 | Memory retained | 1.73 MiB | 1.94 MiB | 980 KiB | 1.41 MiB | 1.8× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.6 s | 1.63 s | 638 ms | 685 ms | 2.5× | Yjs |
| 50 | Throughput | 219 ops/s | 220 ops/s | 549 ops/s | 551 ops/s | 0.4× | Yjs |
| 50 | Delivery p50 | 236 ms | 237 ms | 90.8 ms | 96 ms | 2.6× | Yjs |
| 50 | Delivery p95 | 351 ms | 380 ms | 96.8 ms | 103 ms | 3.62× | Yjs |
| 50 | Delivery p99 | 351 ms | 380 ms | 96.8 ms | 103 ms | 3.62× | Yjs |
| 50 | Time to convergence | 351 ms | 380 ms | 88.9 ms | 95.5 ms | 3.95× | Yjs |
| 50 | Operation p95 | 19 µs | 19.9 µs | 27.6 µs | 28.8 µs | 0.689× | Loro |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 165 MiB | 165 MiB | 98.3 MiB | 98.3 MiB | 1.68× | Yjs |
| 50 | Memory retained | 39.6 MiB | 42.5 MiB | 18.3 MiB | 20.9 MiB | 2.17× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 8.64 s | 8.65 s | 3.56 s | 3.6 s | 2.43× | Yjs |
| 100 | Throughput | 81 ops/s | 82 ops/s | 197 ops/s | 205 ops/s | 0.412× | Yjs |
| 100 | Delivery p50 | 1.27 s | 1.28 s | 522 ms | 534 ms | 2.44× | Yjs |
| 100 | Delivery p95 | 1.87 s | 1.91 s | 539 ms | 561 ms | 3.48× | Yjs |
| 100 | Delivery p99 | 1.87 s | 1.91 s | 539 ms | 561 ms | 3.48× | Yjs |
| 100 | Time to convergence | 1.87 s | 1.91 s | 525 ms | 537 ms | 3.57× | Yjs |
| 100 | Operation p95 | 18.7 µs | 20.4 µs | 48.7 µs | 50.7 µs | 0.383× | Loro |
| 100 | Bytes on the wire | 13.2 MiB | 13.2 MiB | 6.93 MiB | 6.93 MiB | 1.91× | Yjs |
| 100 | Peak memory | 508 MiB | 508 MiB | 262 MiB | 262 MiB | 1.94× | Yjs |
| 100 | Memory retained | 151 MiB | 163 MiB | 69.9 MiB | 75.8 MiB | 2.15× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.45 ms | 4.45 ms | 4.69 ms | 4.7 ms | 0.949× |  |
| 2 | Throughput | 5,841 ops/s | 5,905 ops/s | 5,541 ops/s | 5,552 ops/s | 1.05× |  |
| 2 | Delivery p50 | 283 µs | 284 µs | 326 µs | 327 µs | 0.869× | Loro |
| 2 | Delivery p95 | 489 µs | 538 µs | 574 µs | 590 µs | 0.852× | Loro |
| 2 | Delivery p99 | 489 µs | 538 µs | 574 µs | 590 µs | 0.852× | Loro |
| 2 | Time to convergence | 395 µs | 447 µs | 574 µs | 590 µs | 0.689× | Loro |
| 2 | Operation p95 | 67 µs | 68.8 µs | 38.8 µs | 39.4 µs | 1.73× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 43.7 MiB | 43.7 MiB | 40.1 MiB | 40.1 MiB | 1.09× |  |
| 2 | Memory retained | 216 KiB | 260 KiB | 220 KiB | 228 KiB | 0.982× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 48.6 ms | 49.1 ms | 56.1 ms | 56.9 ms | 0.866× | Loro |
| 10 | Throughput | 2,675 ops/s | 2,695 ops/s | 2,317 ops/s | 2,339 ops/s | 1.15× | Loro |
| 10 | Delivery p50 | 3.51 ms | 3.53 ms | 4.19 ms | 4.21 ms | 0.837× | Loro |
| 10 | Delivery p95 | 6.2 ms | 6.29 ms | 8.03 ms | 8.16 ms | 0.772× | Loro |
| 10 | Delivery p99 | 6.2 ms | 6.29 ms | 8.03 ms | 8.16 ms | 0.772× | Loro |
| 10 | Time to convergence | 6.2 ms | 6.29 ms | 8.03 ms | 8.16 ms | 0.772× | Loro |
| 10 | Operation p95 | 65.2 µs | 66.1 µs | 46.6 µs | 47.7 µs | 1.4× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 55.6 MiB | 55.6 MiB | 48.1 MiB | 48.1 MiB | 1.16× | Yjs |
| 10 | Memory retained | 3.65 MiB | 4.9 MiB | 2.49 MiB | 3.25 MiB | 1.47× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.25 s | 1.36 s | 1.41 s | 1.45 s | 0.89× | Loro |
| 50 | Throughput | 519 ops/s | 525 ops/s | 461 ops/s | 462 ops/s | 1.12× | Loro |
| 50 | Delivery p50 | 89.2 ms | 97.5 ms | 110 ms | 112 ms | 0.81× | Loro |
| 50 | Delivery p95 | 225 ms | 226 ms | 235 ms | 240 ms | 0.959× |  |
| 50 | Delivery p99 | 225 ms | 226 ms | 235 ms | 240 ms | 0.959× |  |
| 50 | Time to convergence | 225 ms | 226 ms | 235 ms | 240 ms | 0.959× |  |
| 50 | Operation p95 | 66.5 µs | 68.9 µs | 43.3 µs | 44.2 µs | 1.54× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 274 MiB | 274 MiB | 190 MiB | 190 MiB | 1.44× | Yjs |
| 50 | Memory retained | 75.9 MiB | 82.5 MiB | 47.4 MiB | 52 MiB | 1.6× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 75.3 ms | 76.3 ms | 135 ms | 135 ms | 0.559× | Loro |
| 2 | Throughput | 7,963 ops/s | 8,013 ops/s | 4,455 ops/s | 4,494 ops/s | 1.79× | Loro |
| 2 | Delivery p50 | 456 µs | 465 µs | 809 µs | 813 µs | 0.563× | Loro |
| 2 | Delivery p95 | 548 µs | 549 µs | 1.03 ms | 1.05 ms | 0.531× | Loro |
| 2 | Delivery p99 | 591 µs | 615 µs | 1.08 ms | 1.12 ms | 0.546× | Loro |
| 2 | Delivery, first tenth of the rounds | 489 µs | 490 µs | 842 µs | 844 µs | 0.581× | Loro |
| 2 | Delivery, last tenth of the rounds | 436 µs | 442 µs | 800 µs | 805 µs | 0.545× | Loro |
| 2 | Time to convergence | 447 µs | 476 µs | 819 µs | 920 µs | 0.545× | Loro |
| 2 | Operation p95 | 13.2 µs | 13.4 µs | 14.3 µs | 16 µs | 0.92× |  |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 45.9 MiB | 45.9 MiB | 46.3 MiB | 46.3 MiB | 0.992× |  |
| 2 | Memory retained | 672 KiB | 728 KiB | 1.6 MiB | 1.61 MiB | 0.41× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 2.42 s | 2.43 s | 2.16 s | 2.21 s | 1.12× | Yjs |
| 10 | Throughput | 1,240 ops/s | 1,248 ops/s | 1,389 ops/s | 1,389 ops/s | 0.893× | Yjs |
| 10 | Delivery p50 | 15.8 ms | 16.1 ms | 13.4 ms | 13.4 ms | 1.18× | Yjs |
| 10 | Delivery p95 | 23.3 ms | 23.7 ms | 16.9 ms | 18.1 ms | 1.38× | Yjs |
| 10 | Delivery p99 | 24 ms | 24.1 ms | 19.5 ms | 19.5 ms | 1.23× | Yjs |
| 10 | Delivery, first tenth of the rounds | 8.55 ms | 8.69 ms | 12.7 ms | 13 ms | 0.673× | Loro |
| 10 | Delivery, last tenth of the rounds | 23.1 ms | 23.7 ms | 15.7 ms | 16.7 ms | 1.47× | Yjs |
| 10 | Time to convergence | 24 ms | 24.1 ms | 15.7 ms | 15.7 ms | 1.53× | Yjs |
| 10 | Operation p95 | 18.5 µs | 18.6 µs | 66.8 µs | 67.4 µs | 0.277× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 133 MiB | 133 MiB | 153 MiB | 153 MiB | 0.874× | Loro |
| 10 | Memory retained | 28.7 MiB | 32 MiB | 34.7 MiB | 39.5 MiB | 0.827× | Loro |
