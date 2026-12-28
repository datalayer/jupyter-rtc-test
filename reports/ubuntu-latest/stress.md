# Stress, many concurrent consumers: ubuntu-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `18c974e`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `18c974e` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | Intel(R) Xeon(R) 6973P-C, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 4 min 58 s |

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
| 2 | Measured time | 2.15 ms | 2.46 ms | 3.53 ms | 3.6 ms | 0.609× | Loro |
| 2 | Throughput | 9,314 ops/s | 9,471 ops/s | 5,672 ops/s | 5,757 ops/s | 1.64× | Loro |
| 2 | Delivery p50 | 368 µs | 468 µs | 654 µs | 688 µs | 0.563× | Loro |
| 2 | Delivery p95 | 476 µs | 510 µs | 670 µs | 697 µs | 0.711× | Loro |
| 2 | Delivery p99 | 476 µs | 510 µs | 670 µs | 697 µs | 0.711× | Loro |
| 2 | Time to convergence | 380 µs | 384 µs | 647 µs | 652 µs | 0.588× | Loro |
| 2 | Operation p95 | 28.2 µs | 28.7 µs | 16 µs | 19.8 µs | 1.77× | Yjs |
| 2 | Bytes on the wire | 3.43 KiB | 3.43 KiB | 963 B | 963 B | 3.65× | Yjs |
| 2 | Peak memory | 42.4 MiB | 42.4 MiB | 38.9 MiB | 38.9 MiB | 1.09× |  |
| 2 | Memory retained | 88 KiB | 124 KiB | 104 KiB | 108 KiB | 0.846× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 13.4 ms | 13.6 ms | 36.9 ms | 37.1 ms | 0.363× | Loro |
| 10 | Throughput | 7,463 ops/s | 7,470 ops/s | 2,710 ops/s | 2,711 ops/s | 2.75× | Loro |
| 10 | Delivery p50 | 2.58 ms | 2.59 ms | 7.13 ms | 7.21 ms | 0.361× | Loro |
| 10 | Delivery p95 | 2.63 ms | 2.64 ms | 7.24 ms | 7.29 ms | 0.364× | Loro |
| 10 | Delivery p99 | 2.63 ms | 2.64 ms | 7.24 ms | 7.29 ms | 0.364× | Loro |
| 10 | Time to convergence | 2.58 ms | 2.59 ms | 7.12 ms | 7.13 ms | 0.362× | Loro |
| 10 | Operation p95 | 22.2 µs | 22.7 µs | 14.7 µs | 15.3 µs | 1.51× | Yjs |
| 10 | Bytes on the wire | 58.2 KiB | 58.2 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 46.1 MiB | 46.1 MiB | 42.2 MiB | 42.2 MiB | 1.09× |  |
| 10 | Memory retained | 1.21 MiB | 1.6 MiB | 1016 KiB | 1.39 MiB | 1.22× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 227 ms | 230 ms | 863 ms | 873 ms | 0.263× | Loro |
| 50 | Throughput | 2,203 ops/s | 2,241 ops/s | 579 ops/s | 581 ops/s | 3.8× | Loro |
| 50 | Delivery p50 | 49.1 ms | 49.4 ms | 170 ms | 170 ms | 0.288× | Loro |
| 50 | Delivery p95 | 50.7 ms | 50.9 ms | 175 ms | 187 ms | 0.29× | Loro |
| 50 | Delivery p99 | 50.7 ms | 50.9 ms | 175 ms | 187 ms | 0.29× | Loro |
| 50 | Time to convergence | 50.7 ms | 50.9 ms | 170 ms | 175 ms | 0.298× | Loro |
| 50 | Operation p95 | 12.9 µs | 13.7 µs | 49.1 µs | 49.2 µs | 0.263× | Loro |
| 50 | Bytes on the wire | 1.14 MiB | 1.14 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 115 MiB | 115 MiB | 98.1 MiB | 98.1 MiB | 1.17× | Yjs |
| 50 | Memory retained | 24.8 MiB | 27.3 MiB | 18.7 MiB | 21.4 MiB | 1.33× |  |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.06 s | 1.1 s | 3.75 s | 3.79 s | 0.282× | Loro |
| 100 | Throughput | 943 ops/s | 952 ops/s | 266 ops/s | 277 ops/s | 3.54× | Loro |
| 100 | Delivery p50 | 239 ms | 240 ms | 734 ms | 736 ms | 0.326× | Loro |
| 100 | Delivery p95 | 248 ms | 269 ms | 762 ms | 795 ms | 0.325× | Loro |
| 100 | Delivery p99 | 248 ms | 269 ms | 762 ms | 795 ms | 0.325× | Loro |
| 100 | Time to convergence | 243 ms | 248 ms | 732 ms | 734 ms | 0.333× | Loro |
| 100 | Operation p95 | 13.1 µs | 13.8 µs | 99.9 µs | 106 µs | 0.132× | Loro |
| 100 | Bytes on the wire | 4.41 MiB | 4.41 MiB | 1.48 MiB | 1.48 MiB | 2.97× | Yjs |
| 100 | Peak memory | 331 MiB | 331 MiB | 258 MiB | 258 MiB | 1.28× | Yjs |
| 100 | Memory retained | 94.4 MiB | 99.9 MiB | 71.1 MiB | 77 MiB | 1.33× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.55 ms | 3.64 ms | 3.83 ms | 3.85 ms | 0.927× |  |
| 2 | Throughput | 6,758 ops/s | 7,023 ops/s | 6,264 ops/s | 6,356 ops/s | 1.08× |  |
| 2 | Delivery p50 | 473 µs | 488 µs | 568 µs | 578 µs | 0.832× | Loro |
| 2 | Delivery p95 | 823 µs | 827 µs | 617 µs | 660 µs | 1.33× | Yjs |
| 2 | Delivery p99 | 823 µs | 827 µs | 617 µs | 660 µs | 1.33× | Yjs |
| 2 | Time to convergence | 823 µs | 827 µs | 617 µs | 660 µs | 1.33× | Yjs |
| 2 | Operation p95 | 56.3 µs | 58.4 µs | 34 µs | 52.8 µs | 1.66× | Yjs |
| 2 | Bytes on the wire | 6.04 KiB | 6.04 KiB | 3.04 KiB | 3.04 KiB | 1.99× | Yjs |
| 2 | Peak memory | 44.2 MiB | 44.2 MiB | 40.3 MiB | 40.3 MiB | 1.1× |  |
| 2 | Memory retained | 336 KiB | 364 KiB | 236 KiB | 252 KiB | 1.42× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 23.3 ms | 23.3 ms | 46.2 ms | 46.2 ms | 0.505× | Loro |
| 10 | Throughput | 5,148 ops/s | 5,168 ops/s | 2,598 ops/s | 2,607 ops/s | 1.98× | Loro |
| 10 | Delivery p50 | 2.83 ms | 2.83 ms | 7.23 ms | 7.24 ms | 0.391× | Loro |
| 10 | Delivery p95 | 6.74 ms | 6.83 ms | 8.31 ms | 8.31 ms | 0.811× | Loro |
| 10 | Delivery p99 | 6.74 ms | 6.83 ms | 8.31 ms | 8.31 ms | 0.811× | Loro |
| 10 | Time to convergence | 6.74 ms | 6.83 ms | 8.31 ms | 8.31 ms | 0.811× | Loro |
| 10 | Operation p95 | 34.3 µs | 38.6 µs | 29.9 µs | 30.6 µs | 1.15× | Yjs |
| 10 | Bytes on the wire | 104 KiB | 104 KiB | 54.5 KiB | 54.5 KiB | 1.91× | Yjs |
| 10 | Peak memory | 54.9 MiB | 54.9 MiB | 47.9 MiB | 47.9 MiB | 1.15× | Yjs |
| 10 | Memory retained | 3.63 MiB | 4.24 MiB | 2.5 MiB | 2.94 MiB | 1.46× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 416 ms | 461 ms | 1.13 s | 1.16 s | 0.369× | Loro |
| 50 | Throughput | 1,441 ops/s | 1,462 ops/s | 532 ops/s | 573 ops/s | 2.71× | Loro |
| 50 | Delivery p50 | 54.5 ms | 58.4 ms | 172 ms | 192 ms | 0.317× | Loro |
| 50 | Delivery p95 | 152 ms | 169 ms | 197 ms | 221 ms | 0.772× | Loro |
| 50 | Delivery p99 | 152 ms | 169 ms | 197 ms | 221 ms | 0.772× | Loro |
| 50 | Time to convergence | 152 ms | 169 ms | 197 ms | 221 ms | 0.772× | Loro |
| 50 | Operation p95 | 48 µs | 60.6 µs | 32.3 µs | 39.3 µs | 1.49× | Yjs |
| 50 | Bytes on the wire | 2.13 MiB | 2.13 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 228 MiB | 228 MiB | 182 MiB | 182 MiB | 1.25× | Yjs |
| 50 | Memory retained | 61.2 MiB | 62.9 MiB | 45.1 MiB | 48.1 MiB | 1.36× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.84 s | 1.85 s | 4.6 s | 4.76 s | 0.399× | Loro |
| 100 | Throughput | 653 ops/s | 659 ops/s | 261 ops/s | 266 ops/s | 2.51× | Loro |
| 100 | Delivery p50 | 258 ms | 259 ms | 752 ms | 764 ms | 0.343× | Loro |
| 100 | Delivery p95 | 636 ms | 672 ms | 868 ms | 943 ms | 0.733× | Loro |
| 100 | Delivery p99 | 636 ms | 672 ms | 868 ms | 943 ms | 0.733× | Loro |
| 100 | Time to convergence | 636 ms | 672 ms | 868 ms | 943 ms | 0.733× | Loro |
| 100 | Operation p95 | 45.8 µs | 46 µs | 35.9 µs | 36.4 µs | 1.28× | Yjs |
| 100 | Bytes on the wire | 8.32 MiB | 8.32 MiB | 4.87 MiB | 4.87 MiB | 1.71× | Yjs |
| 100 | Peak memory | 725 MiB | 725 MiB | 564 MiB | 564 MiB | 1.29× | Yjs |
| 100 | Memory retained | 221 MiB | 229 MiB | 168 MiB | 175 MiB | 1.31× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.31 ms | 3.39 ms | 1.65 ms | 1.9 ms | 2.01× | Yjs |
| 2 | Throughput | 2,418 ops/s | 2,785 ops/s | 4,849 ops/s | 5,070 ops/s | 0.499× | Yjs |
| 2 | Delivery p50 | 1.04 ms | 1.13 ms | 657 µs | 726 µs | 1.59× | Yjs |
| 2 | Delivery p95 | 1.51 ms | 1.53 ms | 724 µs | 835 µs | 2.09× | Yjs |
| 2 | Delivery p99 | 1.51 ms | 1.53 ms | 724 µs | 835 µs | 2.09× | Yjs |
| 2 | Time to convergence | 1.04 ms | 1.13 ms | 657 µs | 726 µs | 1.59× | Yjs |
| 2 | Operation p95 | 209 µs | 227 µs | 65.6 µs | 85.7 µs | 3.18× | Yjs |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 45.7 MiB | 45.7 MiB | 41.8 MiB | 41.8 MiB | 1.09× |  |
| 2 | Memory retained | 556 KiB | 600 KiB | 448 KiB | 448 KiB | 1.24× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 16.4 ms | 18.7 ms | 19.3 ms | 21.4 ms | 0.85× |  |
| 10 | Throughput | 2,442 ops/s | 2,492 ops/s | 2,076 ops/s | 2,176 ops/s | 1.18× |  |
| 10 | Delivery p50 | 6.37 ms | 8.1 ms | 8.74 ms | 9.87 ms | 0.728× | Loro |
| 10 | Delivery p95 | 8.4 ms | 8.62 ms | 9.09 ms | 10 ms | 0.924× |  |
| 10 | Delivery p99 | 8.4 ms | 8.62 ms | 9.09 ms | 10 ms | 0.924× |  |
| 10 | Time to convergence | 6.37 ms | 8.1 ms | 8.74 ms | 10 ms | 0.728× | Loro |
| 10 | Operation p95 | 60.6 µs | 78.8 µs | 58.6 µs | 63.3 µs | 1.03× |  |
| 10 | Bytes on the wire | 84.2 KiB | 84.2 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 58.8 MiB | 58.8 MiB | 52.5 MiB | 52.5 MiB | 1.12× | Yjs |
| 10 | Memory retained | 4.57 MiB | 5.04 MiB | 3.56 MiB | 4.03 MiB | 1.28× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 269 ms | 269 ms | 392 ms | 398 ms | 0.685× | Loro |
| 50 | Throughput | 745 ops/s | 746 ops/s | 510 ops/s | 514 ops/s | 1.46× | Loro |
| 50 | Delivery p50 | 117 ms | 117 ms | 192 ms | 195 ms | 0.609× | Loro |
| 50 | Delivery p95 | 144 ms | 144 ms | 193 ms | 196 ms | 0.745× | Loro |
| 50 | Delivery p99 | 144 ms | 144 ms | 193 ms | 196 ms | 0.745× | Loro |
| 50 | Time to convergence | 144 ms | 144 ms | 193 ms | 196 ms | 0.745× | Loro |
| 50 | Operation p95 | 55.7 µs | 59.9 µs | 52.2 µs | 55.3 µs | 1.07× |  |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 264 MiB | 264 MiB | 207 MiB | 207 MiB | 1.27× | Yjs |
| 50 | Memory retained | 70 MiB | 74.1 MiB | 51.7 MiB | 55.3 MiB | 1.35× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.13 s | 1.14 s | 1.64 s | 1.74 s | 0.688× | Loro |
| 100 | Throughput | 355 ops/s | 367 ops/s | 244 ops/s | 245 ops/s | 1.45× | Loro |
| 100 | Delivery p50 | 436 ms | 486 ms | 787 ms | 861 ms | 0.555× | Loro |
| 100 | Delivery p95 | 639 ms | 674 ms | 855 ms | 863 ms | 0.748× | Loro |
| 100 | Delivery p99 | 639 ms | 674 ms | 855 ms | 863 ms | 0.748× | Loro |
| 100 | Time to convergence | 639 ms | 674 ms | 855 ms | 861 ms | 0.748× | Loro |
| 100 | Operation p95 | 57.4 µs | 66.5 µs | 67.1 µs | 67.9 µs | 0.854× |  |
| 100 | Bytes on the wire | 7.15 MiB | 7.15 MiB | 6.54 MiB | 6.54 MiB | 1.09× |  |
| 100 | Peak memory | 852 MiB | 852 MiB | 634 MiB | 634 MiB | 1.34× | Yjs |
| 100 | Memory retained | 258 MiB | 268 MiB | 188 MiB | 196 MiB | 1.37× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.77 ms | 4.78 ms | 1.57 ms | 1.59 ms | 3.03× | Yjs |
| 2 | Throughput | 1,678 ops/s | 1,711 ops/s | 5,083 ops/s | 5,302 ops/s | 0.33× | Yjs |
| 2 | Delivery p50 | 1.07 ms | 1.1 ms | 683 µs | 710 µs | 1.56× | Yjs |
| 2 | Delivery p95 | 3.48 ms | 3.49 ms | 804 µs | 821 µs | 4.32× | Yjs |
| 2 | Delivery p99 | 3.48 ms | 3.49 ms | 804 µs | 821 µs | 4.32× | Yjs |
| 2 | Time to convergence | 1.07 ms | 1.1 ms | 683 µs | 710 µs | 1.56× | Yjs |
| 2 | Operation p95 | 112 µs | 113 µs | 18.9 µs | 19.5 µs | 5.94× | Yjs |
| 2 | Bytes on the wire | 1.84 KiB | 1.84 KiB | 243 B | 243 B | 7.75× | Yjs |
| 2 | Peak memory | 66.6 MiB | 66.6 MiB | 60.9 MiB | 60.9 MiB | 1.09× |  |
| 2 | Memory retained | 3.47 MiB | 3.54 MiB | 3.7 MiB | 3.72 MiB | 0.938× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 23.7 ms | 26.9 ms | 17.2 ms | 17.4 ms | 1.38× | Yjs |
| 10 | Throughput | 1,690 ops/s | 1,694 ops/s | 2,329 ops/s | 2,340 ops/s | 0.726× | Yjs |
| 10 | Delivery p50 | 4.67 ms | 5.41 ms | 8.27 ms | 8.3 ms | 0.565× | Loro |
| 10 | Delivery p95 | 18.4 ms | 20.9 ms | 8.59 ms | 8.82 ms | 2.14× | Yjs |
| 10 | Delivery p99 | 18.4 ms | 20.9 ms | 8.59 ms | 8.82 ms | 2.14× | Yjs |
| 10 | Time to convergence | 4.67 ms | 5.41 ms | 8.27 ms | 8.3 ms | 0.565× | Loro |
| 10 | Operation p95 | 29.3 µs | 32 µs | 10.4 µs | 11.1 µs | 2.83× | Yjs |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 119 MiB | 119 MiB | 103 MiB | 103 MiB | 1.15× | Yjs |
| 10 | Memory retained | 19.2 MiB | 19.4 MiB | 17.9 MiB | 18.2 MiB | 1.07× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 162 ms | 185 ms | 314 ms | 353 ms | 0.515× | Loro |
| 50 | Throughput | 1,237 ops/s | 1,240 ops/s | 637 ops/s | 639 ops/s | 1.94× | Loro |
| 50 | Delivery p50 | 50.8 ms | 57.2 ms | 150 ms | 164 ms | 0.339× | Loro |
| 50 | Delivery p95 | 109 ms | 126 ms | 163 ms | 187 ms | 0.67× | Loro |
| 50 | Delivery p99 | 109 ms | 126 ms | 163 ms | 187 ms | 0.67× | Loro |
| 50 | Time to convergence | 50.8 ms | 57.2 ms | 150 ms | 164 ms | 0.339× | Loro |
| 50 | Operation p95 | 19.8 µs | 22.6 µs | 11.5 µs | 12.5 µs | 1.72× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 382 MiB | 382 MiB | 319 MiB | 319 MiB | 1.19× | Yjs |
| 50 | Memory retained | 100 MiB | 103 MiB | 87.1 MiB | 92.4 MiB | 1.15× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 494 ms | 498 ms | 1.11 s | 1.12 s | 0.445× | Loro |
| 100 | Throughput | 810 ops/s | 811 ops/s | 361 ops/s | 368 ops/s | 2.25× | Loro |
| 100 | Delivery p50 | 227 ms | 227 ms | 534 ms | 555 ms | 0.424× | Loro |
| 100 | Delivery p95 | 262 ms | 267 ms | 568 ms | 572 ms | 0.461× | Loro |
| 100 | Delivery p99 | 262 ms | 267 ms | 568 ms | 572 ms | 0.461× | Loro |
| 100 | Time to convergence | 227 ms | 227 ms | 534 ms | 565 ms | 0.424× | Loro |
| 100 | Operation p95 | 19.7 µs | 19.8 µs | 11.5 µs | 11.6 µs | 1.71× | Yjs |
| 100 | Bytes on the wire | 2.39 MiB | 2.39 MiB | 318 KiB | 318 KiB | 7.69× | Yjs |
| 100 | Peak memory | 761 MiB | 761 MiB | 597 MiB | 597 MiB | 1.27× | Yjs |
| 100 | Memory retained | 220 MiB | 226 MiB | 179 MiB | 185 MiB | 1.23× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.47 ms | 1.69 ms | 2.09 ms | 2.13 ms | 0.703× | Loro |
| 2 | Throughput | 5,453 ops/s | 5,552 ops/s | 3,834 ops/s | 3,931 ops/s | 1.42× | Loro |
| 2 | Delivery p50 | 453 µs | 530 µs | 657 µs | 680 µs | 0.688× | Loro |
| 2 | Delivery p95 | 802 µs | 950 µs | 780 µs | 822 µs | 1.03× |  |
| 2 | Delivery p99 | 802 µs | 950 µs | 780 µs | 822 µs | 1.03× |  |
| 2 | Time to convergence | 453 µs | 530 µs | 657 µs | 680 µs | 0.688× | Loro |
| 2 | Operation p95 | 110 µs | 111 µs | 107 µs | 113 µs | 1.02× |  |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 44.9 MiB | 44.9 MiB | 41.7 MiB | 41.7 MiB | 1.08× |  |
| 2 | Memory retained | 456 KiB | 460 KiB | 424 KiB | 436 KiB | 1.08× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 7.72 ms | 7.74 ms | – | – | – |  |
| 10 | Throughput | 5,183 ops/s | 5,270 ops/s | – | – | – |  |
| 10 | Delivery p50 | 2.78 ms | 2.83 ms | – | – | – |  |
| 10 | Delivery p95 | 4.43 ms | 4.44 ms | – | – | – |  |
| 10 | Delivery p99 | 4.43 ms | 4.44 ms | – | – | – |  |
| 10 | Time to convergence | 2.78 ms | 2.83 ms | – | – | – |  |
| 10 | Operation p95 | 15.6 µs | 17.2 µs | – | – | – |  |
| 10 | Bytes on the wire | 29.9 KiB | 29.9 KiB | – | – | – |  |
| 10 | Peak memory | 52 MiB | 52 MiB | – | – | – |  |
| 10 | Memory retained | 2.55 MiB | 2.82 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 94.7 ms | 99.4 ms | – | – | – |  |
| 50 | Throughput | 2,111 ops/s | 2,113 ops/s | – | – | – |  |
| 50 | Delivery p50 | 40.2 ms | 40.8 ms | – | – | – |  |
| 50 | Delivery p95 | 53.5 ms | 56.5 ms | – | – | – |  |
| 50 | Delivery p99 | 53.5 ms | 56.5 ms | – | – | – |  |
| 50 | Time to convergence | 53.5 ms | 56.5 ms | – | – | – |  |
| 50 | Operation p95 | 14.8 µs | 17.8 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 610 KiB | – | – | – |  |
| 50 | Peak memory | 106 MiB | 106 MiB | – | – | – |  |
| 50 | Memory retained | 20.5 MiB | 21.3 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 10 clients did not pass | | | |
| 100 | Measured time | 413 ms | 416 ms | – | – | – |  |
| 100 | Throughput | 969 ops/s | 973 ops/s | – | – | – |  |
| 100 | Delivery p50 | 138 ms | 139 ms | – | – | – |  |
| 100 | Delivery p95 | 270 ms | 274 ms | – | – | – |  |
| 100 | Delivery p99 | 270 ms | 274 ms | – | – | – |  |
| 100 | Time to convergence | 270 ms | 274 ms | – | – | – |  |
| 100 | Operation p95 | 16.5 µs | 16.7 µs | – | – | – |  |
| 100 | Bytes on the wire | 2.31 MiB | 2.31 MiB | – | – | – |  |
| 100 | Peak memory | 230 MiB | 230 MiB | – | – | – |  |
| 100 | Memory retained | 60 MiB | 64.3 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.14 ms | 6.27 ms | 4.93 ms | 5.49 ms | 1.24× | Yjs |
| 2 | Throughput | 3,911 ops/s | 3,917 ops/s | 4,864 ops/s | 5,052 ops/s | 0.804× | Yjs |
| 2 | Delivery p50 | 481 µs | 482 µs | 389 µs | 425 µs | 1.23× | Yjs |
| 2 | Delivery p95 | 662 µs | 682 µs | 602 µs | 643 µs | 1.1× |  |
| 2 | Delivery p99 | 662 µs | 682 µs | 602 µs | 643 µs | 1.1× |  |
| 2 | Time to convergence | 460 µs | 465 µs | 602 µs | 643 µs | 0.763× | Loro |
| 2 | Operation p95 | 79 µs | 81.6 µs | 56.8 µs | 73.7 µs | 1.39× | Yjs |
| 2 | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.4× | Yjs |
| 2 | Peak memory | 44.4 MiB | 44.4 MiB | 40.5 MiB | 40.5 MiB | 1.1× |  |
| 2 | Memory retained | 396 KiB | 424 KiB | 260 KiB | 260 KiB | 1.52× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 40.9 ms | 43.4 ms | 50.2 ms | 57.2 ms | 0.814× | Loro |
| 10 | Throughput | 2,936 ops/s | 2,983 ops/s | 2,390 ops/s | 2,500 ops/s | 1.23× | Loro |
| 10 | Delivery p50 | 3.37 ms | 3.67 ms | 4.03 ms | 4.7 ms | 0.835× | Loro |
| 10 | Delivery p95 | 4.04 ms | 4.29 ms | 7.73 ms | 9.85 ms | 0.523× | Loro |
| 10 | Delivery p99 | 4.04 ms | 4.29 ms | 7.73 ms | 9.85 ms | 0.523× | Loro |
| 10 | Time to convergence | 3.15 ms | 3.19 ms | 7.73 ms | 9.85 ms | 0.407× | Loro |
| 10 | Operation p95 | 84.9 µs | 86.3 µs | 54.7 µs | 60.9 µs | 1.55× | Yjs |
| 10 | Bytes on the wire | 199 KiB | 199 KiB | 76.6 KiB | 76.6 KiB | 2.59× | Yjs |
| 10 | Peak memory | 61.1 MiB | 61.1 MiB | 49.4 MiB | 49.4 MiB | 1.24× | Yjs |
| 10 | Memory retained | 5.57 MiB | 6.25 MiB | 2.86 MiB | 3.58 MiB | 1.94× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 805 ms | 873 ms | 1.02 s | 1.02 s | 0.791× | Loro |
| 50 | Throughput | 745 ops/s | 756 ops/s | 589 ops/s | 590 ops/s | 1.26× | Loro |
| 50 | Delivery p50 | 73.4 ms | 78.7 ms | 80.1 ms | 82.9 ms | 0.916× |  |
| 50 | Delivery p95 | 77.6 ms | 88 ms | 183 ms | 200 ms | 0.425× | Loro |
| 50 | Delivery p99 | 77.6 ms | 88 ms | 183 ms | 200 ms | 0.425× | Loro |
| 50 | Time to convergence | 70.3 ms | 78.7 ms | 183 ms | 200 ms | 0.385× | Loro |
| 50 | Operation p95 | 83.4 µs | 86.5 µs | 51.2 µs | 53.2 µs | 1.63× | Yjs |
| 50 | Bytes on the wire | 4.28 MiB | 4.28 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 397 MiB | 397 MiB | 206 MiB | 206 MiB | 1.93× | Yjs |
| 50 | Memory retained | 119 MiB | 124 MiB | 52.1 MiB | 56.8 MiB | 2.28× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 3.48 s | 3.5 s | 4.78 s | 5.1 s | 0.728× | Loro |
| 100 | Throughput | 345 ops/s | 345 ops/s | 251 ops/s | 264 ops/s | 1.37× | Loro |
| 100 | Delivery p50 | 333 ms | 335 ms | 375 ms | 409 ms | 0.887× | Loro |
| 100 | Delivery p95 | 368 ms | 378 ms | 909 ms | 932 ms | 0.406× | Loro |
| 100 | Delivery p99 | 368 ms | 378 ms | 909 ms | 932 ms | 0.406× | Loro |
| 100 | Time to convergence | 335 ms | 338 ms | 909 ms | 932 ms | 0.369× | Loro |
| 100 | Operation p95 | 81.2 µs | 82.4 µs | 78.1 µs | 85.1 µs | 1.04× |  |
| 100 | Bytes on the wire | 16.8 MiB | 16.8 MiB | 6.87 MiB | 6.87 MiB | 2.45× | Yjs |
| 100 | Peak memory | 1.4 GiB | 1.4 GiB | 656 MiB | 656 MiB | 2.18× | Yjs |
| 100 | Memory retained | 455 MiB | 466 MiB | 199 MiB | 209 MiB | 2.28× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 7.64 ms | 7.81 ms | – | – | – |  |
| 2 | Throughput | 4,712 ops/s | 4,720 ops/s | – | – | – |  |
| 2 | Delivery p50 | 358 µs | 373 µs | – | – | – |  |
| 2 | Delivery p95 | 552 µs | 600 µs | – | – | – |  |
| 2 | Delivery p99 | 552 µs | 600 µs | – | – | – |  |
| 2 | Time to convergence | 412 µs | 424 µs | – | – | – |  |
| 2 | Operation p95 | 78 µs | 79.2 µs | – | – | – |  |
| 2 | Bytes on the wire | 12 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 44.3 MiB | 44.3 MiB | – | – | – |  |
| 2 | Memory retained | 392 KiB | 424 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 51.1 ms | 51.6 ms | – | – | – |  |
| 10 | Throughput | 3,524 ops/s | 3,538 ops/s | – | – | – |  |
| 10 | Delivery p50 | 2.75 ms | 2.85 ms | – | – | – |  |
| 10 | Delivery p95 | 3.46 ms | 3.58 ms | – | – | – |  |
| 10 | Delivery p99 | 3.46 ms | 3.58 ms | – | – | – |  |
| 10 | Time to convergence | 3.1 ms | 3.17 ms | – | – | – |  |
| 10 | Operation p95 | 66.6 µs | 70.3 µs | – | – | – |  |
| 10 | Bytes on the wire | 246 KiB | 246 KiB | – | – | – |  |
| 10 | Peak memory | 60.7 MiB | 60.7 MiB | – | – | – |  |
| 10 | Memory retained | 5.5 MiB | 6.2 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 985 ms | 988 ms | – | – | – |  |
| 50 | Throughput | 914 ops/s | 920 ops/s | – | – | – |  |
| 50 | Delivery p50 | 59.8 ms | 60.6 ms | – | – | – |  |
| 50 | Delivery p95 | 71.3 ms | 72.1 ms | – | – | – |  |
| 50 | Delivery p99 | 71.3 ms | 72.1 ms | – | – | – |  |
| 50 | Time to convergence | 71.3 ms | 72.1 ms | – | – | – |  |
| 50 | Operation p95 | 58.2 µs | 60.1 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.14 MiB | 5.14 MiB | – | – | – |  |
| 50 | Peak memory | 391 MiB | 391 MiB | – | – | – |  |
| 50 | Memory retained | 119 MiB | 124 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 2 clients did not pass | | | |
| 100 | Measured time | 4.68 s | 4.87 s | – | – | – |  |
| 100 | Throughput | 385 ops/s | 393 ops/s | – | – | – |  |
| 100 | Delivery p50 | 301 ms | 304 ms | – | – | – |  |
| 100 | Delivery p95 | 359 ms | 360 ms | – | – | – |  |
| 100 | Delivery p99 | 359 ms | 360 ms | – | – | – |  |
| 100 | Time to convergence | 345 ms | 346 ms | – | – | – |  |
| 100 | Operation p95 | 66.6 µs | 66.9 µs | – | – | – |  |
| 100 | Bytes on the wire | 20.1 MiB | 20.1 MiB | – | – | – |  |
| 100 | Peak memory | 1.37 GiB | 1.37 GiB | – | – | – |  |
| 100 | Memory retained | 447 MiB | 457 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 11 ms | 11.6 ms | 11.6 ms | 12.4 ms | 0.95× |  |
| 2 | Throughput | 6,166 ops/s | 6,296 ops/s | 5,855 ops/s | 5,874 ops/s | 1.05× |  |
| 2 | Delivery p50 | 353 µs | 362 µs | 380 µs | 414 µs | 0.93× |  |
| 2 | Delivery p95 | 587 µs | 596 µs | 684 µs | 691 µs | 0.858× | Loro |
| 2 | Delivery p99 | 587 µs | 596 µs | 684 µs | 691 µs | 0.858× | Loro |
| 2 | Time to convergence | 375 µs | 404 µs | 554 µs | 562 µs | 0.678× | Loro |
| 2 | Operation p95 | 53.5 µs | 65 µs | 41.9 µs | 43.1 µs | 1.28× | Yjs |
| 2 | Bytes on the wire | 24.6 KiB | 24.6 KiB | 13.8 KiB | 13.8 KiB | 1.78× | Yjs |
| 2 | Peak memory | 44.9 MiB | 44.9 MiB | 41.1 MiB | 41.1 MiB | 1.09× |  |
| 2 | Memory retained | 516 KiB | 544 KiB | 508 KiB | 528 KiB | 1.02× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 74.3 ms | 75.3 ms | 95.5 ms | 95.7 ms | 0.778× | Loro |
| 10 | Throughput | 4,573 ops/s | 4,581 ops/s | 3,559 ops/s | 3,571 ops/s | 1.28× | Loro |
| 10 | Delivery p50 | 1.86 ms | 1.9 ms | 3.95 ms | 4.01 ms | 0.472× | Loro |
| 10 | Delivery p95 | 3.26 ms | 3.29 ms | 7.74 ms | 7.77 ms | 0.422× | Loro |
| 10 | Delivery p99 | 3.26 ms | 3.29 ms | 7.74 ms | 7.77 ms | 0.422× | Loro |
| 10 | Time to convergence | 2.99 ms | 3.09 ms | 7.74 ms | 7.77 ms | 0.386× | Loro |
| 10 | Operation p95 | 40 µs | 40.5 µs | 31.1 µs | 32 µs | 1.29× | Yjs |
| 10 | Bytes on the wire | 289 KiB | 289 KiB | 131 KiB | 131 KiB | 2.2× | Yjs |
| 10 | Peak memory | 65.9 MiB | 65.9 MiB | 54.8 MiB | 54.8 MiB | 1.2× | Yjs |
| 10 | Memory retained | 7.26 MiB | 8.16 MiB | 4.7 MiB | 5.18 MiB | 1.55× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.37 s | 1.38 s | 1.93 s | 1.96 s | 0.711× | Loro |
| 50 | Throughput | 1,237 ops/s | 1,238 ops/s | 879 ops/s | 880 ops/s | 1.41× | Loro |
| 50 | Delivery p50 | 34.9 ms | 37.4 ms | 83.3 ms | 83.7 ms | 0.419× | Loro |
| 50 | Delivery p95 | 75.7 ms | 84.5 ms | 179 ms | 188 ms | 0.422× | Loro |
| 50 | Delivery p99 | 75.7 ms | 84.5 ms | 179 ms | 188 ms | 0.422× | Loro |
| 50 | Time to convergence | 75.7 ms | 84.5 ms | 178 ms | 179 ms | 0.426× | Loro |
| 50 | Operation p95 | 49.3 µs | 53.4 µs | 39.4 µs | 39.9 µs | 1.25× | Yjs |
| 50 | Bytes on the wire | 4.9 MiB | 4.9 MiB | 2.68 MiB | 2.68 MiB | 1.83× | Yjs |
| 50 | Peak memory | 480 MiB | 480 MiB | 316 MiB | 316 MiB | 1.52× | Yjs |
| 50 | Memory retained | 135 MiB | 163 MiB | 89.1 MiB | 92.7 MiB | 1.51× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.2 ms | 28.4 ms | 27.8 ms | 27.9 ms | 1.01× |  |
| 2 | Throughput | 496 ops/s | 499 ops/s | 503 ops/s | 509 ops/s | 0.987× |  |
| 2 | Delivery p50 | 404 µs | 413 µs | 368 µs | 379 µs | 1.1× |  |
| 2 | Delivery p95 | 25.5 ms | 25.6 ms | 25.4 ms | 25.4 ms | 1.01× |  |
| 2 | Delivery p99 | 25.5 ms | 25.6 ms | 25.4 ms | 25.4 ms | 1.01× |  |
| 2 | Time to convergence | 25.5 ms | 25.6 ms | 25.4 ms | 25.4 ms | 1.01× |  |
| 2 | Operation p95 | 46 µs | 46 µs | 34 µs | 47.1 µs | 1.35× |  |
| 2 | Bytes on the wire | 21.2 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.16× | Yjs |
| 2 | Peak memory | 42.9 MiB | 42.9 MiB | 39.3 MiB | 39.3 MiB | 1.09× |  |
| 2 | Memory retained | 76 KiB | 108 KiB | 116 KiB | 116 KiB | 0.655× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 29.1 ms | 29.1 ms | 30 ms | 30 ms | 0.971× |  |
| 10 | Throughput | 2,405 ops/s | 2,417 ops/s | 2,335 ops/s | 2,354 ops/s | 1.03× |  |
| 10 | Delivery p50 | 3.18 ms | 3.21 ms | 4.12 ms | 4.13 ms | 0.771× | Loro |
| 10 | Delivery p95 | 10.3 ms | 10.4 ms | 4.94 ms | 5.27 ms | 2.09× | Yjs |
| 10 | Delivery p99 | 10.3 ms | 10.4 ms | 4.94 ms | 5.27 ms | 2.09× | Yjs |
| 10 | Time to convergence | 10.3 ms | 10.4 ms | 4.94 ms | 5.27 ms | 2.09× | Yjs |
| 10 | Operation p95 | 27.3 µs | 28.1 µs | 19.3 µs | 20.7 µs | 1.42× | Yjs |
| 10 | Bytes on the wire | 138 KiB | 138 KiB | 77.2 KiB | 77.2 KiB | 1.79× | Yjs |
| 10 | Peak memory | 47.6 MiB | 47.6 MiB | 42.3 MiB | 42.3 MiB | 1.12× | Yjs |
| 10 | Memory retained | 1.45 MiB | 1.95 MiB | 976 KiB | 1.4 MiB | 1.52× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 438 ms | 447 ms | 628 ms | 648 ms | 0.697× | Loro |
| 50 | Throughput | 800 ops/s | 816 ops/s | 557 ops/s | 560 ops/s | 1.44× | Loro |
| 50 | Delivery p50 | 64.1 ms | 64.8 ms | 88.7 ms | 89.3 ms | 0.722× | Loro |
| 50 | Delivery p95 | 79.6 ms | 82.4 ms | 90 ms | 102 ms | 0.884× | Loro |
| 50 | Delivery p99 | 79.6 ms | 82.4 ms | 90 ms | 102 ms | 0.884× | Loro |
| 50 | Time to convergence | 47.9 ms | 50.5 ms | 88.6 ms | 88.7 ms | 0.541× | Loro |
| 50 | Operation p95 | 24.2 µs | 25.2 µs | 27.6 µs | 28.4 µs | 0.878× | Loro |
| 50 | Bytes on the wire | 3 MiB | 3 MiB | 1.75 MiB | 1.75 MiB | 1.71× | Yjs |
| 50 | Peak memory | 150 MiB | 150 MiB | 98.2 MiB | 98.2 MiB | 1.53× | Yjs |
| 50 | Memory retained | 36.3 MiB | 39.1 MiB | 18.2 MiB | 20.9 MiB | 1.99× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 2.07 s | 2.08 s | 2.71 s | 2.74 s | 0.765× | Loro |
| 100 | Throughput | 338 ops/s | 341 ops/s | 259 ops/s | 265 ops/s | 1.31× | Loro |
| 100 | Delivery p50 | 301 ms | 325 ms | 381 ms | 384 ms | 0.789× | Loro |
| 100 | Delivery p95 | 374 ms | 375 ms | 398 ms | 418 ms | 0.94× |  |
| 100 | Delivery p99 | 374 ms | 375 ms | 398 ms | 418 ms | 0.94× |  |
| 100 | Time to convergence | 227 ms | 228 ms | 398 ms | 400 ms | 0.572× | Loro |
| 100 | Operation p95 | 23.3 µs | 24.3 µs | 51.1 µs | 54.5 µs | 0.456× | Loro |
| 100 | Bytes on the wire | 11.8 MiB | 11.8 MiB | 6.93 MiB | 6.93 MiB | 1.71× | Yjs |
| 100 | Peak memory | 473 MiB | 473 MiB | 262 MiB | 262 MiB | 1.81× | Yjs |
| 100 | Memory retained | 139 MiB | 145 MiB | 69.8 MiB | 75.9 MiB | 1.99× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.01 ms | 5.28 ms | 5.21 ms | 5.33 ms | 0.962× |  |
| 2 | Throughput | 5,185 ops/s | 5,298 ops/s | 4,986 ops/s | 4,992 ops/s | 1.04× |  |
| 2 | Delivery p50 | 335 µs | 350 µs | 366 µs | 379 µs | 0.917× |  |
| 2 | Delivery p95 | 510 µs | 546 µs | 601 µs | 605 µs | 0.848× | Loro |
| 2 | Delivery p99 | 510 µs | 546 µs | 601 µs | 605 µs | 0.848× | Loro |
| 2 | Time to convergence | 398 µs | 401 µs | 601 µs | 605 µs | 0.662× | Loro |
| 2 | Operation p95 | 72 µs | 77 µs | 48.5 µs | 49.7 µs | 1.49× | Yjs |
| 2 | Bytes on the wire | 8.53 KiB | 8.53 KiB | 3.12 KiB | 3.12 KiB | 2.73× | Yjs |
| 2 | Peak memory | 43.6 MiB | 43.6 MiB | 40.2 MiB | 40.2 MiB | 1.09× |  |
| 2 | Memory retained | 276 KiB | 292 KiB | 220 KiB | 224 KiB | 1.25× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 35.6 ms | 38.2 ms | 53.5 ms | 53.5 ms | 0.665× | Loro |
| 10 | Throughput | 3,654 ops/s | 3,673 ops/s | 2,428 ops/s | 2,438 ops/s | 1.5× | Loro |
| 10 | Delivery p50 | 2.64 ms | 2.79 ms | 3.94 ms | 3.95 ms | 0.671× | Loro |
| 10 | Delivery p95 | 3.21 ms | 3.61 ms | 7.56 ms | 7.78 ms | 0.425× | Loro |
| 10 | Delivery p99 | 3.21 ms | 3.61 ms | 7.56 ms | 7.78 ms | 0.425× | Loro |
| 10 | Time to convergence | 3 ms | 3.22 ms | 7.56 ms | 7.78 ms | 0.397× | Loro |
| 10 | Operation p95 | 75.7 µs | 84.1 µs | 50.2 µs | 50.6 µs | 1.51× | Yjs |
| 10 | Bytes on the wire | 173 KiB | 173 KiB | 58.9 KiB | 58.9 KiB | 2.93× | Yjs |
| 10 | Peak memory | 57.1 MiB | 57.1 MiB | 48.1 MiB | 48.1 MiB | 1.19× | Yjs |
| 10 | Memory retained | 4.59 MiB | 5.18 MiB | 2.52 MiB | 3.26 MiB | 1.82× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 651 ms | 661 ms | 1.26 s | 1.3 s | 0.515× | Loro |
| 50 | Throughput | 999 ops/s | 999 ops/s | 514 ops/s | 516 ops/s | 1.94× | Loro |
| 50 | Delivery p50 | 53 ms | 53 ms | 96.1 ms | 98.3 ms | 0.551× | Loro |
| 50 | Delivery p95 | 67.4 ms | 68 ms | 190 ms | 197 ms | 0.354× | Loro |
| 50 | Delivery p99 | 67.4 ms | 68 ms | 190 ms | 197 ms | 0.354× | Loro |
| 50 | Time to convergence | 67.4 ms | 68 ms | 190 ms | 197 ms | 0.354× | Loro |
| 50 | Operation p95 | 69.3 µs | 69.8 µs | 49.2 µs | 49.6 µs | 1.41× | Yjs |
| 50 | Bytes on the wire | 3.73 MiB | 3.73 MiB | 1.38 MiB | 1.38 MiB | 2.7× | Yjs |
| 50 | Peak memory | 294 MiB | 294 MiB | 190 MiB | 190 MiB | 1.55× | Yjs |
| 50 | Memory retained | 84.9 MiB | 89.2 MiB | 47.5 MiB | 51.9 MiB | 1.79× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 67.7 ms | 67.9 ms | 137 ms | 138 ms | 0.493× | Loro |
| 2 | Throughput | 8,865 ops/s | 8,888 ops/s | 4,374 ops/s | 4,375 ops/s | 2.03× | Loro |
| 2 | Delivery p50 | 398 µs | 402 µs | 820 µs | 828 µs | 0.486× | Loro |
| 2 | Delivery p95 | 480 µs | 513 µs | 1.05 ms | 1.05 ms | 0.459× | Loro |
| 2 | Delivery p99 | 558 µs | 568 µs | 1.13 ms | 1.15 ms | 0.492× | Loro |
| 2 | Delivery, first tenth of the rounds | 439 µs | 451 µs | 846 µs | 869 µs | 0.519× | Loro |
| 2 | Delivery, last tenth of the rounds | 396 µs | 403 µs | 823 µs | 825 µs | 0.48× | Loro |
| 2 | Time to convergence | 409 µs | 412 µs | 836 µs | 847 µs | 0.489× | Loro |
| 2 | Operation p95 | 16.5 µs | 16.9 µs | 15.8 µs | 15.9 µs | 1.04× |  |
| 2 | Bytes on the wire | 149 KiB | 149 KiB | 41.3 KiB | 41.3 KiB | 3.61× | Yjs |
| 2 | Peak memory | 44.9 MiB | 44.9 MiB | 46.4 MiB | 46.4 MiB | 0.968× |  |
| 2 | Memory retained | 540 KiB | 552 KiB | 1.61 MiB | 1.61 MiB | 0.328× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 548 ms | 601 ms | 2.05 s | 2.2 s | 0.267× | Loro |
| 10 | Throughput | 5,478 ops/s | 5,722 ops/s | 1,464 ops/s | 1,466 ops/s | 3.74× | Loro |
| 10 | Delivery p50 | 3.45 ms | 3.86 ms | 13 ms | 13.9 ms | 0.265× | Loro |
| 10 | Delivery p95 | 3.65 ms | 4.42 ms | 15.2 ms | 16.2 ms | 0.241× | Loro |
| 10 | Delivery p99 | 3.99 ms | 4.78 ms | 16.4 ms | 16.7 ms | 0.244× | Loro |
| 10 | Delivery, first tenth of the rounds | 3.41 ms | 3.45 ms | 11.8 ms | 13.2 ms | 0.288× | Loro |
| 10 | Delivery, last tenth of the rounds | 3.49 ms | 4 ms | 13.4 ms | 14.5 ms | 0.26× | Loro |
| 10 | Time to convergence | 3.51 ms | 3.65 ms | 13.4 ms | 14.5 ms | 0.261× | Loro |
| 10 | Operation p95 | 12.5 µs | 15.5 µs | 53.5 µs | 55 µs | 0.234× | Loro |
| 10 | Bytes on the wire | 2.25 MiB | 2.25 MiB | 739 KiB | 739 KiB | 3.12× | Yjs |
| 10 | Peak memory | 131 MiB | 131 MiB | 152 MiB | 152 MiB | 0.859× | Loro |
| 10 | Memory retained | 28.9 MiB | 33.3 MiB | 34.5 MiB | 39.2 MiB | 0.838× | Loro |
