# Stress, many concurrent consumers: ubuntu-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `bdffdad`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `bdffdad` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | Intel(R) Xeon(R) 6973P-C, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.10.3, loro-sync 2.2.1 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 4 min 55 s |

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
| 2 | Measured time | 1.95 ms | 2.33 ms | 3.06 ms | 3.28 ms | 0.637× | Loro |
| 2 | Throughput | 10,244 ops/s | 10,353 ops/s | 6,526 ops/s | 6,575 ops/s | 1.57× | Loro |
| 2 | Delivery p50 | 317 µs | 393 µs | 569 µs | 604 µs | 0.557× | Loro |
| 2 | Delivery p95 | 438 µs | 506 µs | 628 µs | 674 µs | 0.697× | Loro |
| 2 | Delivery p99 | 438 µs | 506 µs | 628 µs | 674 µs | 0.697× | Loro |
| 2 | Time to convergence | 339 µs | 412 µs | 564 µs | 566 µs | 0.601× | Loro |
| 2 | Operation p95 | 22.4 µs | 24.3 µs | 13.6 µs | 39.7 µs | 1.65× |  |
| 2 | Bytes on the wire | 3.43 KiB | 3.43 KiB | 963 B | 963 B | 3.65× | Yjs |
| 2 | Peak memory | 40.8 MiB | 40.8 MiB | 39.1 MiB | 39.1 MiB | 1.04× |  |
| 2 | Memory retained | 68 KiB | 112 KiB | 104 KiB | 104 KiB | 0.654× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 12.5 ms | 12.6 ms | 36 ms | 36.6 ms | 0.346× | Loro |
| 10 | Throughput | 8,029 ops/s | 8,198 ops/s | 2,780 ops/s | 2,799 ops/s | 2.89× | Loro |
| 10 | Delivery p50 | 2.26 ms | 2.27 ms | 6.93 ms | 7.01 ms | 0.326× | Loro |
| 10 | Delivery p95 | 2.38 ms | 2.45 ms | 7.25 ms | 7.41 ms | 0.328× | Loro |
| 10 | Delivery p99 | 2.38 ms | 2.45 ms | 7.25 ms | 7.41 ms | 0.328× | Loro |
| 10 | Time to convergence | 2.23 ms | 2.26 ms | 7.04 ms | 7.12 ms | 0.317× | Loro |
| 10 | Operation p95 | 30 µs | 32.7 µs | 14.6 µs | 14.9 µs | 2.05× | Yjs |
| 10 | Bytes on the wire | 58.2 KiB | 58.2 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 45.4 MiB | 45.4 MiB | 42.3 MiB | 42.3 MiB | 1.07× |  |
| 10 | Memory retained | 1.59 MiB | 2.02 MiB | 1020 KiB | 1.39 MiB | 1.59× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 181 ms | 186 ms | 848 ms | 874 ms | 0.214× | Loro |
| 50 | Throughput | 2,760 ops/s | 2,859 ops/s | 590 ops/s | 600 ops/s | 4.68× | Loro |
| 50 | Delivery p50 | 36.2 ms | 36.9 ms | 168 ms | 168 ms | 0.216× | Loro |
| 50 | Delivery p95 | 37 ms | 38.6 ms | 172 ms | 186 ms | 0.216× | Loro |
| 50 | Delivery p99 | 37 ms | 38.6 ms | 172 ms | 186 ms | 0.216× | Loro |
| 50 | Time to convergence | 37 ms | 38.6 ms | 167 ms | 168 ms | 0.221× | Loro |
| 50 | Operation p95 | 22.9 µs | 23.6 µs | 47 µs | 49.6 µs | 0.486× | Loro |
| 50 | Bytes on the wire | 1.14 MiB | 1.14 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 128 MiB | 128 MiB | 98.1 MiB | 98.1 MiB | 1.31× | Yjs |
| 50 | Memory retained | 28.6 MiB | 33.5 MiB | 18.8 MiB | 21.3 MiB | 1.53× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 829 ms | 865 ms | 3.75 s | 3.79 s | 0.221× | Loro |
| 100 | Throughput | 1,207 ops/s | 1,286 ops/s | 267 ops/s | 269 ops/s | 4.52× | Loro |
| 100 | Delivery p50 | 175 ms | 182 ms | 753 ms | 765 ms | 0.232× | Loro |
| 100 | Delivery p95 | 186 ms | 187 ms | 770 ms | 773 ms | 0.241× | Loro |
| 100 | Delivery p99 | 186 ms | 187 ms | 770 ms | 773 ms | 0.241× | Loro |
| 100 | Time to convergence | 178 ms | 181 ms | 750 ms | 753 ms | 0.238× | Loro |
| 100 | Operation p95 | 30.2 µs | 32.8 µs | 104 µs | 104 µs | 0.292× | Loro |
| 100 | Bytes on the wire | 4.41 MiB | 4.41 MiB | 1.48 MiB | 1.48 MiB | 2.97× | Yjs |
| 100 | Peak memory | 423 MiB | 423 MiB | 259 MiB | 259 MiB | 1.64× | Yjs |
| 100 | Memory retained | 125 MiB | 133 MiB | 71 MiB | 77.2 MiB | 1.76× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.07 ms | 3.3 ms | 4.2 ms | 4.22 ms | 0.731× | Loro |
| 2 | Throughput | 7,808 ops/s | 7,977 ops/s | 5,708 ops/s | 6,473 ops/s | 1.37× | Loro |
| 2 | Delivery p50 | 360 µs | 372 µs | 603 µs | 607 µs | 0.597× | Loro |
| 2 | Delivery p95 | 679 µs | 780 µs | 708 µs | 713 µs | 0.96× |  |
| 2 | Delivery p99 | 679 µs | 780 µs | 708 µs | 713 µs | 0.96× |  |
| 2 | Time to convergence | 679 µs | 780 µs | 672 µs | 673 µs | 1.01× |  |
| 2 | Operation p95 | 56.8 µs | 58.3 µs | 34.6 µs | 40.8 µs | 1.64× | Yjs |
| 2 | Bytes on the wire | 6.04 KiB | 6.04 KiB | 3.04 KiB | 3.04 KiB | 1.99× | Yjs |
| 2 | Peak memory | 42.7 MiB | 42.7 MiB | 40.3 MiB | 40.3 MiB | 1.06× |  |
| 2 | Memory retained | 252 KiB | 268 KiB | 236 KiB | 248 KiB | 1.07× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 24.1 ms | 25.8 ms | 47.5 ms | 49.8 ms | 0.507× | Loro |
| 10 | Throughput | 4,977 ops/s | 4,986 ops/s | 2,525 ops/s | 2,586 ops/s | 1.97× | Loro |
| 10 | Delivery p50 | 2.86 ms | 2.86 ms | 7.43 ms | 7.8 ms | 0.385× | Loro |
| 10 | Delivery p95 | 7.2 ms | 7.21 ms | 8.34 ms | 9.2 ms | 0.864× | Loro |
| 10 | Delivery p99 | 7.2 ms | 7.21 ms | 8.34 ms | 9.2 ms | 0.864× | Loro |
| 10 | Time to convergence | 7.2 ms | 7.21 ms | 8.34 ms | 9.2 ms | 0.864× | Loro |
| 10 | Operation p95 | 42.8 µs | 44.6 µs | 30.7 µs | 35.9 µs | 1.39× | Yjs |
| 10 | Bytes on the wire | 104 KiB | 104 KiB | 54.5 KiB | 54.5 KiB | 1.91× | Yjs |
| 10 | Peak memory | 54.2 MiB | 54.2 MiB | 48.1 MiB | 48.1 MiB | 1.13× | Yjs |
| 10 | Memory retained | 3.69 MiB | 4.16 MiB | 2.5 MiB | 2.93 MiB | 1.48× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 359 ms | 421 ms | 1.13 s | 1.24 s | 0.317× | Loro |
| 50 | Throughput | 1,672 ops/s | 1,682 ops/s | 530 ops/s | 555 ops/s | 3.16× | Loro |
| 50 | Delivery p50 | 41.2 ms | 41.5 ms | 180 ms | 200 ms | 0.228× | Loro |
| 50 | Delivery p95 | 147 ms | 212 ms | 203 ms | 221 ms | 0.726× |  |
| 50 | Delivery p99 | 147 ms | 212 ms | 203 ms | 221 ms | 0.726× |  |
| 50 | Time to convergence | 147 ms | 212 ms | 200 ms | 221 ms | 0.735× |  |
| 50 | Operation p95 | 46.8 µs | 47.1 µs | 32.7 µs | 37.3 µs | 1.43× | Yjs |
| 50 | Bytes on the wire | 2.13 MiB | 2.13 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 270 MiB | 270 MiB | 182 MiB | 182 MiB | 1.48× | Yjs |
| 50 | Memory retained | 76.6 MiB | 80 MiB | 45 MiB | 48.2 MiB | 1.7× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.61 s | 1.63 s | 4.76 s | 4.78 s | 0.339× | Loro |
| 100 | Throughput | 745 ops/s | 766 ops/s | 252 ops/s | 255 ops/s | 2.95× | Loro |
| 100 | Delivery p50 | 192 ms | 192 ms | 754 ms | 765 ms | 0.254× | Loro |
| 100 | Delivery p95 | 693 ms | 700 ms | 923 ms | 937 ms | 0.751× | Loro |
| 100 | Delivery p99 | 693 ms | 700 ms | 923 ms | 937 ms | 0.751× | Loro |
| 100 | Time to convergence | 693 ms | 700 ms | 923 ms | 937 ms | 0.751× | Loro |
| 100 | Operation p95 | 57.6 µs | 63.4 µs | 36.7 µs | 37.3 µs | 1.57× | Yjs |
| 100 | Bytes on the wire | 8.32 MiB | 8.32 MiB | 4.87 MiB | 4.87 MiB | 1.71× | Yjs |
| 100 | Peak memory | 913 MiB | 913 MiB | 564 MiB | 564 MiB | 1.62× | Yjs |
| 100 | Memory retained | 270 MiB | 282 MiB | 169 MiB | 175 MiB | 1.6× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.08 ms | 2.17 ms | 1.94 ms | 2.02 ms | 1.07× |  |
| 2 | Throughput | 3,854 ops/s | 3,889 ops/s | 4,131 ops/s | 4,186 ops/s | 0.933× |  |
| 2 | Delivery p50 | 716 µs | 743 µs | 751 µs | 758 µs | 0.954× |  |
| 2 | Delivery p95 | 896 µs | 904 µs | 832 µs | 882 µs | 1.08× |  |
| 2 | Delivery p99 | 896 µs | 904 µs | 832 µs | 882 µs | 1.08× |  |
| 2 | Time to convergence | 716 µs | 743 µs | 751 µs | 758 µs | 0.954× |  |
| 2 | Operation p95 | 115 µs | 149 µs | 73.3 µs | 81.2 µs | 1.56× | Yjs |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 45 MiB | 45 MiB | 41.8 MiB | 41.8 MiB | 1.08× |  |
| 2 | Memory retained | 544 KiB | 556 KiB | 444 KiB | 452 KiB | 1.23× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 15.6 ms | 17.1 ms | 18.4 ms | 19.1 ms | 0.845× | Loro |
| 10 | Throughput | 2,565 ops/s | 2,592 ops/s | 2,169 ops/s | 2,173 ops/s | 1.18× | Loro |
| 10 | Delivery p50 | 6.51 ms | 7.24 ms | 8.56 ms | 8.65 ms | 0.76× | Loro |
| 10 | Delivery p95 | 7.3 ms | 7.89 ms | 8.62 ms | 9.01 ms | 0.847× | Loro |
| 10 | Delivery p99 | 7.3 ms | 7.89 ms | 8.62 ms | 9.01 ms | 0.847× | Loro |
| 10 | Time to convergence | 6.51 ms | 7.24 ms | 8.62 ms | 8.65 ms | 0.755× | Loro |
| 10 | Operation p95 | 75.5 µs | 86 µs | 37.1 µs | 55.2 µs | 2.03× | Yjs |
| 10 | Bytes on the wire | 84.2 KiB | 84.2 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 60.8 MiB | 60.8 MiB | 52.5 MiB | 52.5 MiB | 1.16× | Yjs |
| 10 | Memory retained | 4.66 MiB | 5.04 MiB | 3.56 MiB | 4.03 MiB | 1.31× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 291 ms | 293 ms | 399 ms | 410 ms | 0.73× | Loro |
| 50 | Throughput | 687 ops/s | 688 ops/s | 501 ops/s | 505 ops/s | 1.37× | Loro |
| 50 | Delivery p50 | 130 ms | 130 ms | 193 ms | 194 ms | 0.673× | Loro |
| 50 | Delivery p95 | 153 ms | 154 ms | 198 ms | 210 ms | 0.775× | Loro |
| 50 | Delivery p99 | 153 ms | 154 ms | 198 ms | 210 ms | 0.775× | Loro |
| 50 | Time to convergence | 153 ms | 154 ms | 198 ms | 210 ms | 0.775× | Loro |
| 50 | Operation p95 | 67.7 µs | 74.2 µs | 51 µs | 51.8 µs | 1.33× | Yjs |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 305 MiB | 305 MiB | 207 MiB | 207 MiB | 1.47× | Yjs |
| 50 | Memory retained | 77.7 MiB | 82.1 MiB | 51.7 MiB | 55.3 MiB | 1.5× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.23 s | 1.28 s | 1.7 s | 1.73 s | 0.727× | Loro |
| 100 | Throughput | 324 ops/s | 333 ops/s | 236 ops/s | 243 ops/s | 1.38× | Loro |
| 100 | Delivery p50 | 504 ms | 506 ms | 809 ms | 810 ms | 0.622× | Loro |
| 100 | Delivery p95 | 713 ms | 754 ms | 873 ms | 898 ms | 0.817× | Loro |
| 100 | Delivery p99 | 713 ms | 754 ms | 873 ms | 898 ms | 0.817× | Loro |
| 100 | Time to convergence | 713 ms | 754 ms | 873 ms | 898 ms | 0.817× | Loro |
| 100 | Operation p95 | 67 µs | 67 µs | 68.2 µs | 85.3 µs | 0.982× |  |
| 100 | Bytes on the wire | 7.15 MiB | 7.15 MiB | 6.54 MiB | 6.54 MiB | 1.09× |  |
| 100 | Peak memory | 1.01 GiB | 1.01 GiB | 634 MiB | 634 MiB | 1.63× | Yjs |
| 100 | Memory retained | 296 MiB | 305 MiB | 188 MiB | 196 MiB | 1.57× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.08 ms | 4.18 ms | 1.54 ms | 1.58 ms | 2.64× | Yjs |
| 2 | Throughput | 1,959 ops/s | 1,965 ops/s | 5,179 ops/s | 5,422 ops/s | 0.378× | Yjs |
| 2 | Delivery p50 | 820 µs | 903 µs | 687 µs | 701 µs | 1.19× | Yjs |
| 2 | Delivery p95 | 3.02 ms | 3.03 ms | 787 µs | 809 µs | 3.84× | Yjs |
| 2 | Delivery p99 | 3.02 ms | 3.03 ms | 787 µs | 809 µs | 3.84× | Yjs |
| 2 | Time to convergence | 820 µs | 903 µs | 687 µs | 701 µs | 1.19× | Yjs |
| 2 | Operation p95 | 84.8 µs | 84.9 µs | 19.6 µs | 26.3 µs | 4.33× | Yjs |
| 2 | Bytes on the wire | 1.84 KiB | 1.84 KiB | 243 B | 243 B | 7.75× | Yjs |
| 2 | Peak memory | 73.2 MiB | 73.2 MiB | 61 MiB | 61 MiB | 1.2× | Yjs |
| 2 | Memory retained | 4.7 MiB | 5.28 MiB | 3.71 MiB | 3.74 MiB | 1.27× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 25.3 ms | 25.4 ms | 19.6 ms | 19.7 ms | 1.29× | Yjs |
| 10 | Throughput | 1,581 ops/s | 1,595 ops/s | 2,039 ops/s | 2,181 ops/s | 0.775× | Yjs |
| 10 | Delivery p50 | 4.45 ms | 4.62 ms | 9.43 ms | 9.44 ms | 0.473× | Loro |
| 10 | Delivery p95 | 19.9 ms | 19.9 ms | 9.84 ms | 9.89 ms | 2.03× | Yjs |
| 10 | Delivery p99 | 19.9 ms | 19.9 ms | 9.84 ms | 9.89 ms | 2.03× | Yjs |
| 10 | Time to convergence | 4.45 ms | 4.62 ms | 9.43 ms | 9.44 ms | 0.473× | Loro |
| 10 | Operation p95 | 39.2 µs | 48.7 µs | 13.3 µs | 13.7 µs | 2.96× | Yjs |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 135 MiB | 135 MiB | 103 MiB | 103 MiB | 1.31× | Yjs |
| 10 | Memory retained | 17.8 MiB | 18.7 MiB | 17.9 MiB | 18.2 MiB | 0.994× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 160 ms | 163 ms | 320 ms | 337 ms | 0.5× | Loro |
| 50 | Throughput | 1,249 ops/s | 1,269 ops/s | 624 ops/s | 637 ops/s | 2× | Loro |
| 50 | Delivery p50 | 48 ms | 49.4 ms | 150 ms | 154 ms | 0.32× | Loro |
| 50 | Delivery p95 | 108 ms | 109 ms | 165 ms | 185 ms | 0.655× | Loro |
| 50 | Delivery p99 | 108 ms | 109 ms | 165 ms | 185 ms | 0.655× | Loro |
| 50 | Time to convergence | 48 ms | 49.4 ms | 150 ms | 154 ms | 0.32× | Loro |
| 50 | Operation p95 | 34 µs | 39.2 µs | 13 µs | 16.3 µs | 2.61× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 438 MiB | 438 MiB | 320 MiB | 320 MiB | 1.37× | Yjs |
| 50 | Memory retained | 92.4 MiB | 92.9 MiB | 87.1 MiB | 92.4 MiB | 1.06× |  |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 440 ms | 485 ms | 1.17 s | 1.21 s | 0.375× | Loro |
| 100 | Throughput | 909 ops/s | 911 ops/s | 341 ops/s | 343 ops/s | 2.67× | Loro |
| 100 | Delivery p50 | 175 ms | 187 ms | 564 ms | 585 ms | 0.311× | Loro |
| 100 | Delivery p95 | 259 ms | 289 ms | 615 ms | 617 ms | 0.42× | Loro |
| 100 | Delivery p99 | 259 ms | 289 ms | 615 ms | 617 ms | 0.42× | Loro |
| 100 | Time to convergence | 175 ms | 187 ms | 564 ms | 585 ms | 0.311× | Loro |
| 100 | Operation p95 | 35.8 µs | 38.9 µs | 12.2 µs | 12.6 µs | 2.92× | Yjs |
| 100 | Bytes on the wire | 2.39 MiB | 2.39 MiB | 318 KiB | 318 KiB | 7.69× | Yjs |
| 100 | Peak memory | 806 MiB | 806 MiB | 597 MiB | 597 MiB | 1.35× | Yjs |
| 100 | Memory retained | 208 MiB | 214 MiB | 179 MiB | 185 MiB | 1.16× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.18 ms | 1.27 ms | 2.09 ms | 2.32 ms | 0.562× | Loro |
| 2 | Throughput | 6,801 ops/s | 6,984 ops/s | 3,824 ops/s | 3,930 ops/s | 1.78× | Loro |
| 2 | Delivery p50 | 409 µs | 428 µs | 651 µs | 741 µs | 0.628× | Loro |
| 2 | Delivery p95 | 570 µs | 630 µs | 785 µs | 853 µs | 0.726× | Loro |
| 2 | Delivery p99 | 570 µs | 630 µs | 785 µs | 853 µs | 0.726× | Loro |
| 2 | Time to convergence | 409 µs | 428 µs | 651 µs | 741 µs | 0.628× | Loro |
| 2 | Operation p95 | 81.9 µs | 86.5 µs | 108 µs | 131 µs | 0.758× | Loro |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 43.9 MiB | 43.9 MiB | 41.6 MiB | 41.6 MiB | 1.06× |  |
| 2 | Memory retained | 540 KiB | 564 KiB | 428 KiB | 432 KiB | 1.26× | Yjs |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 6.04 ms | 6.14 ms | – | – | – |  |
| 10 | Throughput | 6,625 ops/s | 6,680 ops/s | – | – | – |  |
| 10 | Delivery p50 | 2.34 ms | 2.42 ms | – | – | – |  |
| 10 | Delivery p95 | 3.06 ms | 3.09 ms | – | – | – |  |
| 10 | Delivery p99 | 3.06 ms | 3.09 ms | – | – | – |  |
| 10 | Time to convergence | 2.34 ms | 2.42 ms | – | – | – |  |
| 10 | Operation p95 | 22.7 µs | 35.1 µs | – | – | – |  |
| 10 | Bytes on the wire | 29.9 KiB | 29.9 KiB | – | – | – |  |
| 10 | Peak memory | 52.6 MiB | 52.6 MiB | – | – | – |  |
| 10 | Memory retained | 2.44 MiB | 2.67 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 67.3 ms | 67.6 ms | – | – | – |  |
| 50 | Throughput | 2,972 ops/s | 3,017 ops/s | – | – | – |  |
| 50 | Delivery p50 | 29.5 ms | 29.7 ms | – | – | – |  |
| 50 | Delivery p95 | 34.6 ms | 35.1 ms | – | – | – |  |
| 50 | Delivery p99 | 34.6 ms | 35.1 ms | – | – | – |  |
| 50 | Time to convergence | 34.6 ms | 35.1 ms | – | – | – |  |
| 50 | Operation p95 | 21.8 µs | 22.2 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 610 KiB | – | – | – |  |
| 50 | Peak memory | 123 MiB | 123 MiB | – | – | – |  |
| 50 | Memory retained | 22.3 MiB | 24.3 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 10 clients did not pass | | | |
| 100 | Measured time | 256 ms | 274 ms | – | – | – |  |
| 100 | Throughput | 1,562 ops/s | 1,598 ops/s | – | – | – |  |
| 100 | Delivery p50 | 99.8 ms | 103 ms | – | – | – |  |
| 100 | Delivery p95 | 150 ms | 165 ms | – | – | – |  |
| 100 | Delivery p99 | 150 ms | 165 ms | – | – | – |  |
| 100 | Time to convergence | 150 ms | 165 ms | – | – | – |  |
| 100 | Operation p95 | 24 µs | 26.9 µs | – | – | – |  |
| 100 | Bytes on the wire | 2.31 MiB | 2.31 MiB | – | – | – |  |
| 100 | Peak memory | 283 MiB | 283 MiB | – | – | – |  |
| 100 | Memory retained | 69.7 MiB | 74 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.17 ms | 6.17 ms | 4.55 ms | 4.94 ms | 1.35× | Yjs |
| 2 | Throughput | 3,892 ops/s | 4,368 ops/s | 5,271 ops/s | 5,304 ops/s | 0.738× | Yjs |
| 2 | Delivery p50 | 457 µs | 479 µs | 374 µs | 407 µs | 1.22× | Yjs |
| 2 | Delivery p95 | 575 µs | 616 µs | 577 µs | 588 µs | 0.997× |  |
| 2 | Delivery p99 | 575 µs | 616 µs | 577 µs | 588 µs | 0.997× |  |
| 2 | Time to convergence | 402 µs | 433 µs | 577 µs | 588 µs | 0.698× | Loro |
| 2 | Operation p95 | 96.2 µs | 108 µs | 48.7 µs | 54.9 µs | 1.98× | Yjs |
| 2 | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.4× | Yjs |
| 2 | Peak memory | 43.1 MiB | 43.1 MiB | 40.7 MiB | 40.7 MiB | 1.06× |  |
| 2 | Memory retained | 392 KiB | 440 KiB | 256 KiB | 272 KiB | 1.53× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 35.8 ms | 35.9 ms | 50.4 ms | 55.6 ms | 0.71× | Loro |
| 10 | Throughput | 3,352 ops/s | 3,407 ops/s | 2,381 ops/s | 2,422 ops/s | 1.41× | Loro |
| 10 | Delivery p50 | 2.87 ms | 2.94 ms | 4.17 ms | 4.56 ms | 0.69× | Loro |
| 10 | Delivery p95 | 3.22 ms | 3.26 ms | 7.77 ms | 8.83 ms | 0.414× | Loro |
| 10 | Delivery p99 | 3.22 ms | 3.26 ms | 7.77 ms | 8.83 ms | 0.414× | Loro |
| 10 | Time to convergence | 2.63 ms | 2.63 ms | 7.77 ms | 8.83 ms | 0.338× | Loro |
| 10 | Operation p95 | 84.7 µs | 86.8 µs | 56.5 µs | 62.3 µs | 1.5× | Yjs |
| 10 | Bytes on the wire | 199 KiB | 199 KiB | 76.6 KiB | 76.6 KiB | 2.59× | Yjs |
| 10 | Peak memory | 58.8 MiB | 58.8 MiB | 49.6 MiB | 49.6 MiB | 1.19× | Yjs |
| 10 | Memory retained | 4.95 MiB | 5.62 MiB | 2.88 MiB | 3.58 MiB | 1.72× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 645 ms | 679 ms | 1.03 s | 1.04 s | 0.627× | Loro |
| 50 | Throughput | 930 ops/s | 948 ops/s | 583 ops/s | 586 ops/s | 1.59× | Loro |
| 50 | Delivery p50 | 58.8 ms | 59 ms | 79.9 ms | 84.1 ms | 0.736× | Loro |
| 50 | Delivery p95 | 61.9 ms | 73.7 ms | 190 ms | 201 ms | 0.327× | Loro |
| 50 | Delivery p99 | 61.9 ms | 73.7 ms | 190 ms | 201 ms | 0.327× | Loro |
| 50 | Time to convergence | 51.4 ms | 58.8 ms | 190 ms | 201 ms | 0.271× | Loro |
| 50 | Operation p95 | 84.4 µs | 87.1 µs | 49.3 µs | 52.3 µs | 1.71× | Yjs |
| 50 | Bytes on the wire | 4.28 MiB | 4.28 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 350 MiB | 350 MiB | 206 MiB | 206 MiB | 1.7× | Yjs |
| 50 | Memory retained | 101 MiB | 105 MiB | 52.1 MiB | 56.8 MiB | 1.93× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 2.85 s | 2.92 s | 4.91 s | 4.92 s | 0.581× | Loro |
| 100 | Throughput | 421 ops/s | 427 ops/s | 245 ops/s | 251 ops/s | 1.72× | Loro |
| 100 | Delivery p50 | 267 ms | 270 ms | 401 ms | 401 ms | 0.666× | Loro |
| 100 | Delivery p95 | 280 ms | 299 ms | 930 ms | 956 ms | 0.301× | Loro |
| 100 | Delivery p99 | 280 ms | 299 ms | 930 ms | 956 ms | 0.301× | Loro |
| 100 | Time to convergence | 257 ms | 276 ms | 930 ms | 956 ms | 0.276× | Loro |
| 100 | Operation p95 | 85.5 µs | 88.5 µs | 81.9 µs | 82.9 µs | 1.04× |  |
| 100 | Bytes on the wire | 16.8 MiB | 16.8 MiB | 6.87 MiB | 6.87 MiB | 2.45× | Yjs |
| 100 | Peak memory | 1.41 GiB | 1.41 GiB | 656 MiB | 656 MiB | 2.2× | Yjs |
| 100 | Memory retained | 460 MiB | 471 MiB | 198 MiB | 209 MiB | 2.32× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 7.9 ms | 8.27 ms | – | – | – |  |
| 2 | Throughput | 4,557 ops/s | 4,995 ops/s | – | – | – |  |
| 2 | Delivery p50 | 386 µs | 397 µs | – | – | – |  |
| 2 | Delivery p95 | 579 µs | 582 µs | – | – | – |  |
| 2 | Delivery p99 | 579 µs | 582 µs | – | – | – |  |
| 2 | Time to convergence | 370 µs | 397 µs | – | – | – |  |
| 2 | Operation p95 | 79.7 µs | 105 µs | – | – | – |  |
| 2 | Bytes on the wire | 12 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 43.3 MiB | 43.3 MiB | – | – | – |  |
| 2 | Memory retained | 364 KiB | 388 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 46.1 ms | 47.1 ms | – | – | – |  |
| 10 | Throughput | 3,902 ops/s | 4,009 ops/s | – | – | – |  |
| 10 | Delivery p50 | 2.61 ms | 2.68 ms | – | – | – |  |
| 10 | Delivery p95 | 3.03 ms | 3.09 ms | – | – | – |  |
| 10 | Delivery p99 | 3.03 ms | 3.09 ms | – | – | – |  |
| 10 | Time to convergence | 2.69 ms | 2.72 ms | – | – | – |  |
| 10 | Operation p95 | 68.7 µs | 70.2 µs | – | – | – |  |
| 10 | Bytes on the wire | 246 KiB | 246 KiB | – | – | – |  |
| 10 | Peak memory | 62.6 MiB | 62.6 MiB | – | – | – |  |
| 10 | Memory retained | 6.77 MiB | 7.54 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 760 ms | 766 ms | – | – | – |  |
| 50 | Throughput | 1,183 ops/s | 1,212 ops/s | – | – | – |  |
| 50 | Delivery p50 | 47.2 ms | 48.1 ms | – | – | – |  |
| 50 | Delivery p95 | 60.3 ms | 61.4 ms | – | – | – |  |
| 50 | Delivery p99 | 60.3 ms | 61.4 ms | – | – | – |  |
| 50 | Time to convergence | 52.9 ms | 53.2 ms | – | – | – |  |
| 50 | Operation p95 | 66.2 µs | 68 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.14 MiB | 5.14 MiB | – | – | – |  |
| 50 | Peak memory | 414 MiB | 414 MiB | – | – | – |  |
| 50 | Memory retained | 116 MiB | 142 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 2 clients did not pass | | | |
| 100 | Measured time | 3.36 s | 3.81 s | – | – | – |  |
| 100 | Throughput | 536 ops/s | 540 ops/s | – | – | – |  |
| 100 | Delivery p50 | 222 ms | 246 ms | – | – | – |  |
| 100 | Delivery p95 | 284 ms | 325 ms | – | – | – |  |
| 100 | Delivery p99 | 284 ms | 325 ms | – | – | – |  |
| 100 | Time to convergence | 256 ms | 276 ms | – | – | – |  |
| 100 | Operation p95 | 71.5 µs | 80.1 µs | – | – | – |  |
| 100 | Bytes on the wire | 20.1 MiB | 20.1 MiB | – | – | – |  |
| 100 | Peak memory | 1.64 GiB | 1.64 GiB | – | – | – |  |
| 100 | Memory retained | 538 MiB | 548 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 12 ms | 12.2 ms | 13.4 ms | 13.6 ms | 0.893× | Loro |
| 2 | Throughput | 5,686 ops/s | 5,713 ops/s | 5,077 ops/s | 5,197 ops/s | 1.12× | Loro |
| 2 | Delivery p50 | 377 µs | 400 µs | 426 µs | 449 µs | 0.886× | Loro |
| 2 | Delivery p95 | 602 µs | 709 µs | 764 µs | 826 µs | 0.788× | Loro |
| 2 | Delivery p99 | 602 µs | 709 µs | 764 µs | 826 µs | 0.788× | Loro |
| 2 | Time to convergence | 375 µs | 377 µs | 637 µs | 638 µs | 0.589× | Loro |
| 2 | Operation p95 | 61.7 µs | 62.5 µs | 46.7 µs | 56.9 µs | 1.32× | Yjs |
| 2 | Bytes on the wire | 24.4 KiB | 24.4 KiB | 13.8 KiB | 13.8 KiB | 1.77× | Yjs |
| 2 | Peak memory | 43.6 MiB | 43.6 MiB | 41.1 MiB | 41.1 MiB | 1.06× |  |
| 2 | Memory retained | 596 KiB | 612 KiB | 524 KiB | 524 KiB | 1.14× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 70.5 ms | 73.2 ms | 95.8 ms | 95.9 ms | 0.736× | Loro |
| 10 | Throughput | 4,824 ops/s | 4,901 ops/s | 3,550 ops/s | 3,587 ops/s | 1.36× | Loro |
| 10 | Delivery p50 | 1.62 ms | 1.72 ms | 3.94 ms | 3.98 ms | 0.411× | Loro |
| 10 | Delivery p95 | 2.93 ms | 3.1 ms | 7.84 ms | 8 ms | 0.374× | Loro |
| 10 | Delivery p99 | 2.93 ms | 3.1 ms | 7.84 ms | 8 ms | 0.374× | Loro |
| 10 | Time to convergence | 2.68 ms | 2.93 ms | 7.84 ms | 8 ms | 0.342× | Loro |
| 10 | Operation p95 | 41.3 µs | 42.5 µs | 33.1 µs | 33.2 µs | 1.25× | Yjs |
| 10 | Bytes on the wire | 288 KiB | 288 KiB | 131 KiB | 131 KiB | 2.2× | Yjs |
| 10 | Peak memory | 66.3 MiB | 66.3 MiB | 54.8 MiB | 54.8 MiB | 1.21× | Yjs |
| 10 | Memory retained | 6.53 MiB | 10.2 MiB | 4.67 MiB | 5.19 MiB | 1.4× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.33 s | 1.36 s | 1.93 s | 2.13 s | 0.69× | Loro |
| 50 | Throughput | 1,275 ops/s | 1,277 ops/s | 880 ops/s | 916 ops/s | 1.45× | Loro |
| 50 | Delivery p50 | 28.9 ms | 29.4 ms | 83.3 ms | 94.2 ms | 0.347× | Loro |
| 50 | Delivery p95 | 57.7 ms | 58.1 ms | 198 ms | 200 ms | 0.292× | Loro |
| 50 | Delivery p99 | 57.7 ms | 58.1 ms | 198 ms | 200 ms | 0.292× | Loro |
| 50 | Time to convergence | 57.7 ms | 58.1 ms | 177 ms | 200 ms | 0.326× | Loro |
| 50 | Operation p95 | 56 µs | 56.4 µs | 38.6 µs | 48.8 µs | 1.45× | Yjs |
| 50 | Bytes on the wire | 4.9 MiB | 4.9 MiB | 2.68 MiB | 2.68 MiB | 1.83× | Yjs |
| 50 | Peak memory | 472 MiB | 472 MiB | 316 MiB | 316 MiB | 1.49× | Yjs |
| 50 | Memory retained | 133 MiB | 142 MiB | 89.2 MiB | 92.6 MiB | 1.5× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.2 ms | 28.2 ms | 27.8 ms | 27.9 ms | 1.01× |  |
| 2 | Throughput | 497 ops/s | 497 ops/s | 504 ops/s | 515 ops/s | 0.987× |  |
| 2 | Delivery p50 | 374 µs | 386 µs | 391 µs | 405 µs | 0.955× |  |
| 2 | Delivery p95 | 25.6 ms | 25.6 ms | 25.4 ms | 25.4 ms | 1.01× |  |
| 2 | Delivery p99 | 25.6 ms | 25.6 ms | 25.4 ms | 25.4 ms | 1.01× |  |
| 2 | Time to convergence | 25.6 ms | 25.6 ms | 25.4 ms | 25.4 ms | 1.01× |  |
| 2 | Operation p95 | 44.7 µs | 47.1 µs | 26.9 µs | 30.8 µs | 1.66× | Yjs |
| 2 | Bytes on the wire | 21.2 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.16× | Yjs |
| 2 | Peak memory | 41.4 MiB | 41.4 MiB | 39.4 MiB | 39.4 MiB | 1.05× |  |
| 2 | Memory retained | 36 KiB | 60 KiB | 108 KiB | 120 KiB | 0.333× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 29.2 ms | 29.4 ms | 29.6 ms | 31.6 ms | 0.985× |  |
| 10 | Throughput | 2,401 ops/s | 2,417 ops/s | 2,365 ops/s | 2,549 ops/s | 1.02× |  |
| 10 | Delivery p50 | 2.65 ms | 2.72 ms | 4.15 ms | 4.26 ms | 0.638× | Loro |
| 10 | Delivery p95 | 12.6 ms | 12.7 ms | 4.54 ms | 4.91 ms | 2.77× | Yjs |
| 10 | Delivery p99 | 12.6 ms | 12.7 ms | 4.54 ms | 4.91 ms | 2.77× | Yjs |
| 10 | Time to convergence | 12.6 ms | 12.7 ms | 4.54 ms | 4.91 ms | 2.77× | Yjs |
| 10 | Operation p95 | 39.2 µs | 39.6 µs | 20.9 µs | 22.1 µs | 1.88× | Yjs |
| 10 | Bytes on the wire | 138 KiB | 138 KiB | 77.2 KiB | 77.2 KiB | 1.79× | Yjs |
| 10 | Peak memory | 47.2 MiB | 47.2 MiB | 42.5 MiB | 42.5 MiB | 1.11× |  |
| 10 | Memory retained | 2.05 MiB | 2.06 MiB | 968 KiB | 1.41 MiB | 2.17× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 388 ms | 419 ms | 621 ms | 623 ms | 0.625× | Loro |
| 50 | Throughput | 902 ops/s | 920 ops/s | 564 ops/s | 571 ops/s | 1.6× | Loro |
| 50 | Delivery p50 | 48.9 ms | 51.4 ms | 87.3 ms | 87.4 ms | 0.56× | Loro |
| 50 | Delivery p95 | 74.2 ms | 81.6 ms | 91.1 ms | 92 ms | 0.814× | Loro |
| 50 | Delivery p99 | 74.2 ms | 81.6 ms | 91.1 ms | 92 ms | 0.814× | Loro |
| 50 | Time to convergence | 34.7 ms | 36.9 ms | 87.3 ms | 92 ms | 0.398× | Loro |
| 50 | Operation p95 | 32.9 µs | 33.3 µs | 27.2 µs | 27.2 µs | 1.21× | Yjs |
| 50 | Bytes on the wire | 3 MiB | 3 MiB | 1.75 MiB | 1.75 MiB | 1.71× | Yjs |
| 50 | Peak memory | 164 MiB | 164 MiB | 98.3 MiB | 98.3 MiB | 1.67× | Yjs |
| 50 | Memory retained | 38.2 MiB | 45.8 MiB | 18.2 MiB | 20.9 MiB | 2.1× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.73 s | 1.78 s | 2.62 s | 2.62 s | 0.657× | Loro |
| 100 | Throughput | 406 ops/s | 411 ops/s | 267 ops/s | 267 ops/s | 1.52× | Loro |
| 100 | Delivery p50 | 211 ms | 228 ms | 371 ms | 377 ms | 0.569× | Loro |
| 100 | Delivery p95 | 349 ms | 388 ms | 395 ms | 404 ms | 0.883× |  |
| 100 | Delivery p99 | 349 ms | 388 ms | 395 ms | 404 ms | 0.883× |  |
| 100 | Time to convergence | 152 ms | 158 ms | 377 ms | 404 ms | 0.403× | Loro |
| 100 | Operation p95 | 33.2 µs | 36.2 µs | 49.8 µs | 49.8 µs | 0.666× | Loro |
| 100 | Bytes on the wire | 11.8 MiB | 11.8 MiB | 6.93 MiB | 6.93 MiB | 1.71× | Yjs |
| 100 | Peak memory | 591 MiB | 591 MiB | 262 MiB | 262 MiB | 2.25× | Yjs |
| 100 | Memory retained | 174 MiB | 185 MiB | 69.7 MiB | 75.8 MiB | 2.5× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.5 ms | 4.53 ms | 4.67 ms | 5.2 ms | 0.963× |  |
| 2 | Throughput | 5,776 ops/s | 5,829 ops/s | 5,564 ops/s | 5,597 ops/s | 1.04× |  |
| 2 | Delivery p50 | 291 µs | 297 µs | 338 µs | 368 µs | 0.86× | Loro |
| 2 | Delivery p95 | 405 µs | 415 µs | 567 µs | 568 µs | 0.713× | Loro |
| 2 | Delivery p99 | 405 µs | 415 µs | 567 µs | 568 µs | 0.713× | Loro |
| 2 | Time to convergence | 369 µs | 370 µs | 567 µs | 568 µs | 0.651× | Loro |
| 2 | Operation p95 | 68.9 µs | 69.8 µs | 47.6 µs | 49.1 µs | 1.45× | Yjs |
| 2 | Bytes on the wire | 8.53 KiB | 8.53 KiB | 3.12 KiB | 3.12 KiB | 2.73× | Yjs |
| 2 | Peak memory | 42.5 MiB | 42.5 MiB | 40.3 MiB | 40.3 MiB | 1.06× |  |
| 2 | Memory retained | 280 KiB | 304 KiB | 220 KiB | 232 KiB | 1.27× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 32.8 ms | 33.2 ms | 55.1 ms | 55.3 ms | 0.595× | Loro |
| 10 | Throughput | 3,961 ops/s | 4,010 ops/s | 2,357 ops/s | 2,403 ops/s | 1.68× | Loro |
| 10 | Delivery p50 | 2.4 ms | 2.44 ms | 4.03 ms | 4.06 ms | 0.595× | Loro |
| 10 | Delivery p95 | 2.84 ms | 2.88 ms | 7.66 ms | 7.74 ms | 0.372× | Loro |
| 10 | Delivery p99 | 2.84 ms | 2.88 ms | 7.66 ms | 7.74 ms | 0.372× | Loro |
| 10 | Time to convergence | 2.65 ms | 2.67 ms | 7.66 ms | 7.74 ms | 0.346× | Loro |
| 10 | Operation p95 | 69.2 µs | 74.5 µs | 50 µs | 50.8 µs | 1.38× | Yjs |
| 10 | Bytes on the wire | 173 KiB | 173 KiB | 58.9 KiB | 58.9 KiB | 2.93× | Yjs |
| 10 | Peak memory | 56.6 MiB | 56.6 MiB | 48.1 MiB | 48.1 MiB | 1.18× | Yjs |
| 10 | Memory retained | 4.87 MiB | 5.03 MiB | 2.51 MiB | 3.25 MiB | 1.94× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 606 ms | 624 ms | 1.22 s | 1.28 s | 0.498× | Loro |
| 50 | Throughput | 1,073 ops/s | 1,144 ops/s | 534 ops/s | 543 ops/s | 2.01× | Loro |
| 50 | Delivery p50 | 47.6 ms | 49.2 ms | 90.7 ms | 92.3 ms | 0.525× | Loro |
| 50 | Delivery p95 | 55.6 ms | 59.7 ms | 187 ms | 202 ms | 0.297× | Loro |
| 50 | Delivery p99 | 55.6 ms | 59.7 ms | 187 ms | 202 ms | 0.297× | Loro |
| 50 | Time to convergence | 47.6 ms | 54.1 ms | 187 ms | 202 ms | 0.254× | Loro |
| 50 | Operation p95 | 73.8 µs | 74 µs | 45.1 µs | 46.6 µs | 1.64× | Yjs |
| 50 | Bytes on the wire | 3.73 MiB | 3.73 MiB | 1.38 MiB | 1.38 MiB | 2.7× | Yjs |
| 50 | Peak memory | 362 MiB | 362 MiB | 190 MiB | 190 MiB | 1.9× | Yjs |
| 50 | Memory retained | 105 MiB | 109 MiB | 47.5 MiB | 52 MiB | 2.2× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 77.6 ms | 79.6 ms | 133 ms | 135 ms | 0.582× | Loro |
| 2 | Throughput | 7,729 ops/s | 8,555 ops/s | 4,496 ops/s | 4,507 ops/s | 1.72× | Loro |
| 2 | Delivery p50 | 433 µs | 441 µs | 794 µs | 801 µs | 0.546× | Loro |
| 2 | Delivery p95 | 505 µs | 508 µs | 1.04 ms | 1.09 ms | 0.485× | Loro |
| 2 | Delivery p99 | 535 µs | 568 µs | 1.18 ms | 1.25 ms | 0.455× | Loro |
| 2 | Delivery, first tenth of the rounds | 406 µs | 464 µs | 868 µs | 869 µs | 0.467× | Loro |
| 2 | Delivery, last tenth of the rounds | 439 µs | 443 µs | 818 µs | 920 µs | 0.537× | Loro |
| 2 | Time to convergence | 448 µs | 492 µs | 846 µs | 1 ms | 0.53× | Loro |
| 2 | Operation p95 | 25 µs | 26.2 µs | 15.6 µs | 16.4 µs | 1.6× | Yjs |
| 2 | Bytes on the wire | 149 KiB | 149 KiB | 41.3 KiB | 41.3 KiB | 3.61× | Yjs |
| 2 | Peak memory | 46.7 MiB | 46.7 MiB | 46.4 MiB | 46.4 MiB | 1× |  |
| 2 | Memory retained | 1.03 MiB | 1.05 MiB | 1.61 MiB | 1.62 MiB | 0.639× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 526 ms | 538 ms | 2.05 s | 2.07 s | 0.256× | Loro |
| 10 | Throughput | 5,702 ops/s | 5,703 ops/s | 1,461 ops/s | 1,488 ops/s | 3.9× | Loro |
| 10 | Delivery p50 | 3.09 ms | 3.19 ms | 12.8 ms | 13.1 ms | 0.242× | Loro |
| 10 | Delivery p95 | 3.42 ms | 3.55 ms | 14.8 ms | 15.4 ms | 0.231× | Loro |
| 10 | Delivery p99 | 3.58 ms | 3.71 ms | 16.7 ms | 18.6 ms | 0.214× | Loro |
| 10 | Delivery, first tenth of the rounds | 3 ms | 3.2 ms | 13 ms | 13 ms | 0.232× | Loro |
| 10 | Delivery, last tenth of the rounds | 3.1 ms | 3.2 ms | 12.9 ms | 12.9 ms | 0.241× | Loro |
| 10 | Time to convergence | 3.06 ms | 3.23 ms | 13 ms | 13.1 ms | 0.236× | Loro |
| 10 | Operation p95 | 23.5 µs | 23.6 µs | 51.8 µs | 56.8 µs | 0.454× | Loro |
| 10 | Bytes on the wire | 2.25 MiB | 2.25 MiB | 739 KiB | 739 KiB | 3.12× | Yjs |
| 10 | Peak memory | 126 MiB | 126 MiB | 153 MiB | 153 MiB | 0.829× | Loro |
| 10 | Memory retained | 26.7 MiB | 29.5 MiB | 34.5 MiB | 39.5 MiB | 0.775× | Loro |
