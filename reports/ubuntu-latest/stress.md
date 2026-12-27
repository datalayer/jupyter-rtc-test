# Stress, many concurrent consumers: ubuntu-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-27, commit `fe0a5f1`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `fe0a5f1` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 6 min 27 s |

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
| 2 | Measured time | 2.36 ms | 2.4 ms | 3.06 ms | 3.18 ms | 0.772× | Loro |
| 2 | Throughput | 8,467 ops/s | 8,876 ops/s | 6,534 ops/s | 6,539 ops/s | 1.3× | Loro |
| 2 | Delivery p50 | 399 µs | 431 µs | 563 µs | 600 µs | 0.709× | Loro |
| 2 | Delivery p95 | 536 µs | 545 µs | 607 µs | 628 µs | 0.883× | Loro |
| 2 | Delivery p99 | 536 µs | 545 µs | 607 µs | 628 µs | 0.883× | Loro |
| 2 | Time to convergence | 381 µs | 390 µs | 550 µs | 561 µs | 0.693× | Loro |
| 2 | Operation p95 | 21 µs | 27.7 µs | 13.6 µs | 16 µs | 1.54× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 42.3 MiB | 42.3 MiB | 39.1 MiB | 39.1 MiB | 1.08× |  |
| 2 | Memory retained | 64 KiB | 76 KiB | 84 KiB | 108 KiB | 0.762× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 26.9 ms | 27.4 ms | 40.1 ms | 41.7 ms | 0.672× | Loro |
| 10 | Throughput | 3,714 ops/s | 3,754 ops/s | 2,496 ops/s | 2,510 ops/s | 1.49× | Loro |
| 10 | Delivery p50 | 5.25 ms | 5.28 ms | 7.74 ms | 7.83 ms | 0.678× | Loro |
| 10 | Delivery p95 | 5.31 ms | 5.97 ms | 7.94 ms | 9.25 ms | 0.669× | Loro |
| 10 | Delivery p99 | 5.31 ms | 5.97 ms | 7.94 ms | 9.25 ms | 0.669× | Loro |
| 10 | Time to convergence | 5.31 ms | 5.33 ms | 7.93 ms | 9.25 ms | 0.669× | Loro |
| 10 | Operation p95 | 16.8 µs | 16.9 µs | 13.8 µs | 18.1 µs | 1.22× |  |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 46.4 MiB | 46.4 MiB | 42.3 MiB | 42.3 MiB | 1.1× |  |
| 10 | Memory retained | 1.2 MiB | 1.63 MiB | 1 MiB | 1.39 MiB | 1.2× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 662 ms | 667 ms | 814 ms | 818 ms | 0.814× | Loro |
| 50 | Throughput | 755 ops/s | 769 ops/s | 614 ops/s | 615 ops/s | 1.23× | Loro |
| 50 | Delivery p50 | 136 ms | 136 ms | 161 ms | 161 ms | 0.842× | Loro |
| 50 | Delivery p95 | 158 ms | 159 ms | 162 ms | 162 ms | 0.977× |  |
| 50 | Delivery p99 | 158 ms | 159 ms | 162 ms | 162 ms | 0.977× |  |
| 50 | Time to convergence | 158 ms | 159 ms | 162 ms | 162 ms | 0.979× |  |
| 50 | Operation p95 | 11.1 µs | 11.3 µs | 36.7 µs | 45.3 µs | 0.303× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 128 MiB | 128 MiB | 98 MiB | 98 MiB | 1.3× | Yjs |
| 50 | Memory retained | 29 MiB | 32.4 MiB | 18.8 MiB | 21.4 MiB | 1.54× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 3.08 s | 3.13 s | 3.54 s | 3.73 s | 0.87× | Loro |
| 100 | Throughput | 325 ops/s | 326 ops/s | 283 ops/s | 286 ops/s | 1.15× | Loro |
| 100 | Delivery p50 | 653 ms | 658 ms | 719 ms | 737 ms | 0.908× |  |
| 100 | Delivery p95 | 759 ms | 800 ms | 737 ms | 796 ms | 1.03× |  |
| 100 | Delivery p99 | 759 ms | 800 ms | 737 ms | 796 ms | 1.03× |  |
| 100 | Time to convergence | 759 ms | 800 ms | 703 ms | 721 ms | 1.08× |  |
| 100 | Operation p95 | 10.8 µs | 11.4 µs | 90.1 µs | 93.5 µs | 0.12× | Loro |
| 100 | Bytes on the wire | 9.55 MiB | 9.55 MiB | 1.48 MiB | 1.48 MiB | 6.44× | Yjs |
| 100 | Peak memory | 387 MiB | 387 MiB | 259 MiB | 259 MiB | 1.5× | Yjs |
| 100 | Memory retained | 114 MiB | 123 MiB | 71.1 MiB | 77 MiB | 1.6× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.32 ms | 3.33 ms | 3.82 ms | 3.84 ms | 0.868× | Loro |
| 2 | Throughput | 7,239 ops/s | 7,300 ops/s | 6,282 ops/s | 6,297 ops/s | 1.15× | Loro |
| 2 | Delivery p50 | 393 µs | 409 µs | 559 µs | 567 µs | 0.703× | Loro |
| 2 | Delivery p95 | 769 µs | 800 µs | 630 µs | 637 µs | 1.22× | Yjs |
| 2 | Delivery p99 | 769 µs | 800 µs | 630 µs | 637 µs | 1.22× | Yjs |
| 2 | Time to convergence | 769 µs | 800 µs | 618 µs | 637 µs | 1.24× | Yjs |
| 2 | Operation p95 | 47.2 µs | 47.6 µs | 30.9 µs | 31.4 µs | 1.53× | Yjs |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 43.9 MiB | 43.9 MiB | 40.3 MiB | 40.3 MiB | 1.09× |  |
| 2 | Memory retained | 248 KiB | 268 KiB | 236 KiB | 240 KiB | 1.05× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 38.2 ms | 38.3 ms | 48.4 ms | 48.8 ms | 0.789× | Loro |
| 10 | Throughput | 3,145 ops/s | 3,178 ops/s | 2,481 ops/s | 2,501 ops/s | 1.27× | Loro |
| 10 | Delivery p50 | 5.45 ms | 5.46 ms | 7.61 ms | 7.72 ms | 0.716× | Loro |
| 10 | Delivery p95 | 9.28 ms | 9.3 ms | 8.38 ms | 8.66 ms | 1.11× |  |
| 10 | Delivery p99 | 9.28 ms | 9.3 ms | 8.38 ms | 8.66 ms | 1.11× |  |
| 10 | Time to convergence | 9.28 ms | 9.3 ms | 8.38 ms | 8.66 ms | 1.11× |  |
| 10 | Operation p95 | 25.3 µs | 25.3 µs | 27 µs | 27.7 µs | 0.937× |  |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 54.8 MiB | 54.8 MiB | 48 MiB | 48 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.48 MiB | 4.22 MiB | 2.5 MiB | 2.92 MiB | 1.39× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 985 ms | 1.01 s | 1 s | 1.01 s | 0.982× |  |
| 50 | Throughput | 609 ops/s | 631 ops/s | 598 ops/s | 602 ops/s | 1.02× |  |
| 50 | Delivery p50 | 152 ms | 158 ms | 162 ms | 164 ms | 0.944× |  |
| 50 | Delivery p95 | 269 ms | 272 ms | 185 ms | 189 ms | 1.45× | Yjs |
| 50 | Delivery p99 | 269 ms | 272 ms | 185 ms | 189 ms | 1.45× | Yjs |
| 50 | Time to convergence | 269 ms | 272 ms | 185 ms | 189 ms | 1.45× | Yjs |
| 50 | Operation p95 | 37.6 µs | 39 µs | 27.9 µs | 28.2 µs | 1.35× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 236 MiB | 236 MiB | 182 MiB | 182 MiB | 1.29× | Yjs |
| 50 | Memory retained | 62.1 MiB | 68.1 MiB | 44.9 MiB | 48.3 MiB | 1.38× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 4.47 s | 4.5 s | 4.78 s | 4.8 s | 0.935× |  |
| 100 | Throughput | 268 ops/s | 269 ops/s | 251 ops/s | 261 ops/s | 1.07× |  |
| 100 | Delivery p50 | 670 ms | 672 ms | 775 ms | 802 ms | 0.864× | Loro |
| 100 | Delivery p95 | 1.29 s | 1.31 s | 907 ms | 976 ms | 1.42× | Yjs |
| 100 | Delivery p99 | 1.29 s | 1.31 s | 907 ms | 976 ms | 1.42× | Yjs |
| 100 | Time to convergence | 1.29 s | 1.31 s | 907 ms | 976 ms | 1.42× | Yjs |
| 100 | Operation p95 | 37.4 µs | 39.4 µs | 31.3 µs | 31.4 µs | 1.19× | Yjs |
| 100 | Bytes on the wire | 15 MiB | 15 MiB | 4.87 MiB | 4.87 MiB | 3.07× | Yjs |
| 100 | Peak memory | 798 MiB | 798 MiB | 564 MiB | 564 MiB | 1.41× | Yjs |
| 100 | Memory retained | 247 MiB | 263 MiB | 169 MiB | 176 MiB | 1.46× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.17 ms | 2.32 ms | 1.57 ms | 1.57 ms | 1.38× | Yjs |
| 2 | Throughput | 3,693 ops/s | 3,706 ops/s | 5,105 ops/s | 5,185 ops/s | 0.723× | Yjs |
| 2 | Delivery p50 | 694 µs | 696 µs | 621 µs | 627 µs | 1.12× | Yjs |
| 2 | Delivery p95 | 1.06 ms | 1.14 ms | 661 µs | 677 µs | 1.61× | Yjs |
| 2 | Delivery p99 | 1.06 ms | 1.14 ms | 661 µs | 677 µs | 1.61× | Yjs |
| 2 | Time to convergence | 694 µs | 696 µs | 621 µs | 627 µs | 1.12× | Yjs |
| 2 | Operation p95 | 153 µs | 218 µs | 55.1 µs | 58.9 µs | 2.78× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 45.7 MiB | 45.7 MiB | 41.8 MiB | 41.8 MiB | 1.09× |  |
| 2 | Memory retained | 480 KiB | 492 KiB | 444 KiB | 444 KiB | 1.08× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 21.5 ms | 21.6 ms | 18.4 ms | 18.6 ms | 1.17× | Yjs |
| 10 | Throughput | 1,860 ops/s | 1,882 ops/s | 2,174 ops/s | 2,200 ops/s | 0.856× | Yjs |
| 10 | Delivery p50 | 9.4 ms | 9.43 ms | 8.62 ms | 8.7 ms | 1.09× |  |
| 10 | Delivery p95 | 10.7 ms | 10.7 ms | 8.63 ms | 8.75 ms | 1.24× | Yjs |
| 10 | Delivery p99 | 10.7 ms | 10.7 ms | 8.63 ms | 8.75 ms | 1.24× | Yjs |
| 10 | Time to convergence | 9.4 ms | 9.43 ms | 8.62 ms | 8.7 ms | 1.09× |  |
| 10 | Operation p95 | 59.6 µs | 61.5 µs | 38.3 µs | 43.4 µs | 1.56× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 58.4 MiB | 58.4 MiB | 52.4 MiB | 52.4 MiB | 1.11× | Yjs |
| 10 | Memory retained | 4.36 MiB | 4.93 MiB | 3.56 MiB | 4.03 MiB | 1.22× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 424 ms | 434 ms | 377 ms | 378 ms | 1.12× | Yjs |
| 50 | Throughput | 472 ops/s | 478 ops/s | 530 ops/s | 536 ops/s | 0.891× | Yjs |
| 50 | Delivery p50 | 184 ms | 187 ms | 182 ms | 185 ms | 1.01× |  |
| 50 | Delivery p95 | 234 ms | 241 ms | 187 ms | 191 ms | 1.25× | Yjs |
| 50 | Delivery p99 | 234 ms | 241 ms | 187 ms | 191 ms | 1.25× | Yjs |
| 50 | Time to convergence | 234 ms | 241 ms | 187 ms | 191 ms | 1.25× | Yjs |
| 50 | Operation p95 | 46 µs | 47.5 µs | 41.9 µs | 42.1 µs | 1.1× |  |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 267 MiB | 267 MiB | 207 MiB | 207 MiB | 1.29× | Yjs |
| 50 | Memory retained | 70.8 MiB | 77.4 MiB | 51.7 MiB | 55.3 MiB | 1.37× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 2.03 s | 2.07 s | 1.69 s | 1.77 s | 1.2× | Yjs |
| 100 | Throughput | 197 ops/s | 199 ops/s | 236 ops/s | 257 ops/s | 0.834× | Yjs |
| 100 | Delivery p50 | 783 ms | 814 ms | 760 ms | 794 ms | 1.03× |  |
| 100 | Delivery p95 | 1.23 s | 1.24 s | 885 ms | 994 ms | 1.39× | Yjs |
| 100 | Delivery p99 | 1.23 s | 1.24 s | 885 ms | 994 ms | 1.39× | Yjs |
| 100 | Time to convergence | 1.23 s | 1.24 s | 885 ms | 994 ms | 1.39× | Yjs |
| 100 | Operation p95 | 49 µs | 50.7 µs | 57.9 µs | 58.3 µs | 0.846× | Loro |
| 100 | Bytes on the wire | 10.7 MiB | 10.7 MiB | 6.54 MiB | 6.54 MiB | 1.63× | Yjs |
| 100 | Peak memory | 872 MiB | 872 MiB | 634 MiB | 634 MiB | 1.37× | Yjs |
| 100 | Memory retained | 265 MiB | 284 MiB | 188 MiB | 196 MiB | 1.41× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.17 ms | 4.17 ms | 1.39 ms | 1.42 ms | 2.99× | Yjs |
| 2 | Throughput | 1,918 ops/s | 2,050 ops/s | 5,736 ops/s | 5,977 ops/s | 0.334× | Yjs |
| 2 | Delivery p50 | 667 µs | 711 µs | 610 µs | 618 µs | 1.09× |  |
| 2 | Delivery p95 | 3.26 ms | 3.3 ms | 722 µs | 741 µs | 4.52× | Yjs |
| 2 | Delivery p99 | 3.26 ms | 3.3 ms | 722 µs | 741 µs | 4.52× | Yjs |
| 2 | Time to convergence | 667 µs | 711 µs | 610 µs | 618 µs | 1.09× |  |
| 2 | Operation p95 | 128 µs | 133 µs | 18.2 µs | 18.7 µs | 7× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 67.2 MiB | 67.2 MiB | 60.8 MiB | 60.8 MiB | 1.1× |  |
| 2 | Memory retained | 3.5 MiB | 3.6 MiB | 3.71 MiB | 3.74 MiB | 0.943× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 30.2 ms | 31.1 ms | 16.8 ms | 17.1 ms | 1.8× | Yjs |
| 10 | Throughput | 1,325 ops/s | 1,394 ops/s | 2,380 ops/s | 2,400 ops/s | 0.557× | Yjs |
| 10 | Delivery p50 | 7.54 ms | 7.73 ms | 8.09 ms | 8.21 ms | 0.932× |  |
| 10 | Delivery p95 | 22.2 ms | 22.8 ms | 8.44 ms | 8.59 ms | 2.63× | Yjs |
| 10 | Delivery p99 | 22.2 ms | 22.8 ms | 8.44 ms | 8.59 ms | 2.63× | Yjs |
| 10 | Time to convergence | 7.54 ms | 7.73 ms | 8.09 ms | 8.21 ms | 0.932× |  |
| 10 | Operation p95 | 24.6 µs | 27.5 µs | 9.32 µs | 10.5 µs | 2.64× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 116 MiB | 116 MiB | 103 MiB | 103 MiB | 1.13× | Yjs |
| 10 | Memory retained | 18.5 MiB | 18.6 MiB | 17.9 MiB | 18.2 MiB | 1.03× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 304 ms | 334 ms | 317 ms | 325 ms | 0.959× |  |
| 50 | Throughput | 659 ops/s | 670 ops/s | 632 ops/s | 642 ops/s | 1.04× |  |
| 50 | Delivery p50 | 137 ms | 140 ms | 152 ms | 154 ms | 0.9× | Loro |
| 50 | Delivery p95 | 165 ms | 192 ms | 163 ms | 169 ms | 1.01× |  |
| 50 | Delivery p99 | 165 ms | 192 ms | 163 ms | 169 ms | 1.01× |  |
| 50 | Time to convergence | 137 ms | 140 ms | 152 ms | 154 ms | 0.9× | Loro |
| 50 | Operation p95 | 13.8 µs | 14.3 µs | 9.07 µs | 9.3 µs | 1.52× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 371 MiB | 371 MiB | 319 MiB | 319 MiB | 1.16× | Yjs |
| 50 | Memory retained | 97.5 MiB | 100 MiB | 87.1 MiB | 92.4 MiB | 1.12× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.16 s | 1.2 s | 1.14 s | 1.14 s | 1.02× |  |
| 100 | Throughput | 344 ops/s | 346 ops/s | 352 ops/s | 354 ops/s | 0.976× |  |
| 100 | Delivery p50 | 538 ms | 553 ms | 548 ms | 551 ms | 0.982× |  |
| 100 | Delivery p95 | 621 ms | 648 ms | 584 ms | 594 ms | 1.06× |  |
| 100 | Delivery p99 | 621 ms | 648 ms | 584 ms | 594 ms | 1.06× |  |
| 100 | Time to convergence | 621 ms | 648 ms | 548 ms | 551 ms | 1.13× | Yjs |
| 100 | Operation p95 | 14.7 µs | 14.8 µs | 8.72 µs | 8.96 µs | 1.69× | Yjs |
| 100 | Bytes on the wire | 4.8 MiB | 4.8 MiB | 318 KiB | 318 KiB | 15.4× | Yjs |
| 100 | Peak memory | 740 MiB | 740 MiB | 597 MiB | 597 MiB | 1.24× | Yjs |
| 100 | Memory retained | 213 MiB | 225 MiB | 179 MiB | 185 MiB | 1.19× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.34 ms | 1.37 ms | 2 ms | 2.02 ms | 0.672× | Loro |
| 2 | Throughput | 5,962 ops/s | 6,024 ops/s | 4,008 ops/s | 4,121 ops/s | 1.49× | Loro |
| 2 | Delivery p50 | 435 µs | 442 µs | 663 µs | 665 µs | 0.656× | Loro |
| 2 | Delivery p95 | 748 µs | 766 µs | 746 µs | 748 µs | 1× |  |
| 2 | Delivery p99 | 748 µs | 766 µs | 746 µs | 748 µs | 1× |  |
| 2 | Time to convergence | 435 µs | 442 µs | 663 µs | 665 µs | 0.656× | Loro |
| 2 | Operation p95 | 89.1 µs | 91 µs | 122 µs | 127 µs | 0.73× | Loro |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 44.7 MiB | 44.7 MiB | 41.6 MiB | 41.6 MiB | 1.08× |  |
| 2 | Memory retained | 436 KiB | 440 KiB | 432 KiB | 440 KiB | 1.01× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 12.3 ms | 12.4 ms | – | – | – |  |
| 10 | Throughput | 3,247 ops/s | 3,301 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.34 ms | 5.35 ms | – | – | – |  |
| 10 | Delivery p95 | 6.61 ms | 6.62 ms | – | – | – |  |
| 10 | Delivery p99 | 6.61 ms | 6.62 ms | – | – | – |  |
| 10 | Time to convergence | 5.34 ms | 5.35 ms | – | – | – |  |
| 10 | Operation p95 | 13.5 µs | 23.6 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 51.6 MiB | 51.6 MiB | – | – | – |  |
| 10 | Memory retained | 2.37 MiB | 2.63 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 216 ms | 219 ms | – | – | – |  |
| 50 | Throughput | 926 ops/s | 936 ops/s | – | – | – |  |
| 50 | Delivery p50 | 96.5 ms | 96.8 ms | – | – | – |  |
| 50 | Delivery p95 | 119 ms | 120 ms | – | – | – |  |
| 50 | Delivery p99 | 119 ms | 120 ms | – | – | – |  |
| 50 | Time to convergence | 119 ms | 120 ms | – | – | – |  |
| 50 | Operation p95 | 13.9 µs | 14.1 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 107 MiB | 107 MiB | – | – | – |  |
| 50 | Memory retained | 20.1 MiB | 23.8 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 10 clients did not pass | | | |
| 100 | Measured time | 983 ms | 1.03 s | – | – | – |  |
| 100 | Throughput | 407 ops/s | 414 ops/s | – | – | – |  |
| 100 | Delivery p50 | 396 ms | 445 ms | – | – | – |  |
| 100 | Delivery p95 | 582 ms | 583 ms | – | – | – |  |
| 100 | Delivery p99 | 582 ms | 583 ms | – | – | – |  |
| 100 | Time to convergence | 582 ms | 583 ms | – | – | – |  |
| 100 | Operation p95 | 14.6 µs | 14.7 µs | – | – | – |  |
| 100 | Bytes on the wire | 4.57 MiB | 4.57 MiB | – | – | – |  |
| 100 | Peak memory | 233 MiB | 233 MiB | – | – | – |  |
| 100 | Memory retained | 60.7 MiB | 70.5 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5 ms | 5.02 ms | 4.34 ms | 4.42 ms | 1.15× | Yjs |
| 2 | Throughput | 4,798 ops/s | 4,885 ops/s | 5,529 ops/s | 5,600 ops/s | 0.868× | Yjs |
| 2 | Delivery p50 | 377 µs | 378 µs | 347 µs | 357 µs | 1.08× |  |
| 2 | Delivery p95 | 538 µs | 542 µs | 557 µs | 578 µs | 0.966× |  |
| 2 | Delivery p99 | 538 µs | 542 µs | 557 µs | 578 µs | 0.966× |  |
| 2 | Time to convergence | 416 µs | 435 µs | 557 µs | 578 µs | 0.748× | Loro |
| 2 | Operation p95 | 75 µs | 77.9 µs | 42.4 µs | 44.3 µs | 1.77× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 44.4 MiB | 44.4 MiB | 40.5 MiB | 40.5 MiB | 1.1× |  |
| 2 | Memory retained | 300 KiB | 336 KiB | 260 KiB | 260 KiB | 1.15× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 56.6 ms | 58.3 ms | 48.1 ms | 48.4 ms | 1.18× | Yjs |
| 10 | Throughput | 2,120 ops/s | 2,125 ops/s | 2,495 ops/s | 2,512 ops/s | 0.85× | Yjs |
| 10 | Delivery p50 | 4.82 ms | 4.96 ms | 4.09 ms | 4.13 ms | 1.18× | Yjs |
| 10 | Delivery p95 | 6.35 ms | 6.66 ms | 7.77 ms | 7.9 ms | 0.818× | Loro |
| 10 | Delivery p99 | 6.35 ms | 6.66 ms | 7.77 ms | 7.9 ms | 0.818× | Loro |
| 10 | Time to convergence | 6.35 ms | 6.66 ms | 7.77 ms | 7.9 ms | 0.818× | Loro |
| 10 | Operation p95 | 71.5 µs | 73 µs | 46.7 µs | 51.2 µs | 1.53× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 60.3 MiB | 60.3 MiB | 49.5 MiB | 49.5 MiB | 1.22× | Yjs |
| 10 | Memory retained | 5.09 MiB | 6.44 MiB | 2.85 MiB | 3.62 MiB | 1.79× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.54 s | 1.59 s | 993 ms | 1.02 s | 1.55× | Yjs |
| 50 | Throughput | 389 ops/s | 394 ops/s | 604 ops/s | 625 ops/s | 0.644× | Yjs |
| 50 | Delivery p50 | 143 ms | 144 ms | 81.4 ms | 82.3 ms | 1.76× | Yjs |
| 50 | Delivery p95 | 198 ms | 234 ms | 176 ms | 189 ms | 1.12× | Yjs |
| 50 | Delivery p99 | 198 ms | 234 ms | 176 ms | 189 ms | 1.12× | Yjs |
| 50 | Time to convergence | 198 ms | 234 ms | 176 ms | 189 ms | 1.12× | Yjs |
| 50 | Operation p95 | 62.2 µs | 63.5 µs | 45.5 µs | 47.9 µs | 1.37× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 377 MiB | 377 MiB | 206 MiB | 206 MiB | 1.83× | Yjs |
| 50 | Memory retained | 112 MiB | 119 MiB | 52.1 MiB | 56.8 MiB | 2.15× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 8.37 s | 8.48 s | 4.82 s | 4.93 s | 1.74× | Yjs |
| 100 | Throughput | 143 ops/s | 146 ops/s | 249 ops/s | 271 ops/s | 0.576× | Yjs |
| 100 | Delivery p50 | 822 ms | 831 ms | 390 ms | 414 ms | 2.11× | Yjs |
| 100 | Delivery p95 | 1.15 s | 1.18 s | 926 ms | 1.04 s | 1.24× | Yjs |
| 100 | Delivery p99 | 1.15 s | 1.18 s | 926 ms | 1.04 s | 1.24× | Yjs |
| 100 | Time to convergence | 1.15 s | 1.18 s | 926 ms | 1.04 s | 1.24× | Yjs |
| 100 | Operation p95 | 62 µs | 66.6 µs | 68.3 µs | 70.4 µs | 0.908× |  |
| 100 | Bytes on the wire | 19.7 MiB | 19.7 MiB | 6.87 MiB | 6.87 MiB | 2.87× | Yjs |
| 100 | Peak memory | 1.32 GiB | 1.32 GiB | 656 MiB | 656 MiB | 2.06× | Yjs |
| 100 | Memory retained | 429 MiB | 446 MiB | 199 MiB | 209 MiB | 2.15× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 6.73 ms | 7.25 ms | – | – | – |  |
| 2 | Throughput | 5,349 ops/s | 5,518 ops/s | – | – | – |  |
| 2 | Delivery p50 | 323 µs | 353 µs | – | – | – |  |
| 2 | Delivery p95 | 554 µs | 569 µs | – | – | – |  |
| 2 | Delivery p99 | 554 µs | 569 µs | – | – | – |  |
| 2 | Time to convergence | 421 µs | 554 µs | – | – | – |  |
| 2 | Operation p95 | 71 µs | 74.2 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 44.4 MiB | 44.4 MiB | – | – | – |  |
| 2 | Memory retained | 328 KiB | 344 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 74.7 ms | 75.6 ms | – | – | – |  |
| 10 | Throughput | 2,410 ops/s | 2,430 ops/s | – | – | – |  |
| 10 | Delivery p50 | 4.08 ms | 4.15 ms | – | – | – |  |
| 10 | Delivery p95 | 6.91 ms | 6.98 ms | – | – | – |  |
| 10 | Delivery p99 | 6.91 ms | 6.98 ms | – | – | – |  |
| 10 | Time to convergence | 6.91 ms | 6.98 ms | – | – | – |  |
| 10 | Operation p95 | 56.1 µs | 57.3 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 60.6 MiB | 60.6 MiB | – | – | – |  |
| 10 | Memory retained | 5.98 MiB | 5.99 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 2.19 s | 2.22 s | – | – | – |  |
| 50 | Throughput | 412 ops/s | 414 ops/s | – | – | – |  |
| 50 | Delivery p50 | 122 ms | 122 ms | – | – | – |  |
| 50 | Delivery p95 | 225 ms | 228 ms | – | – | – |  |
| 50 | Delivery p99 | 225 ms | 228 ms | – | – | – |  |
| 50 | Time to convergence | 225 ms | 228 ms | – | – | – |  |
| 50 | Operation p95 | 49.8 µs | 54.4 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 350 MiB | 350 MiB | – | – | – |  |
| 50 | Memory retained | 99.7 MiB | 106 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 2 clients did not pass | | | |
| 100 | Measured time | 12.7 s | 12.7 s | – | – | – |  |
| 100 | Throughput | 142 ops/s | 142 ops/s | – | – | – |  |
| 100 | Delivery p50 | 669 ms | 674 ms | – | – | – |  |
| 100 | Delivery p95 | 1.46 s | 1.48 s | – | – | – |  |
| 100 | Delivery p99 | 1.46 s | 1.48 s | – | – | – |  |
| 100 | Time to convergence | 1.46 s | 1.48 s | – | – | – |  |
| 100 | Operation p95 | 55 µs | 56.5 µs | – | – | – |  |
| 100 | Bytes on the wire | 24.2 MiB | 24.2 MiB | – | – | – |  |
| 100 | Peak memory | 1.35 GiB | 1.35 GiB | – | – | – |  |
| 100 | Memory retained | 440 MiB | 458 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 10.1 ms | 10.1 ms | 11.3 ms | 11.5 ms | 0.892× | Loro |
| 2 | Throughput | 6,755 ops/s | 6,789 ops/s | 6,026 ops/s | 6,031 ops/s | 1.12× | Loro |
| 2 | Delivery p50 | 364 µs | 375 µs | 353 µs | 356 µs | 1.03× |  |
| 2 | Delivery p95 | 539 µs | 542 µs | 662 µs | 665 µs | 0.814× | Loro |
| 2 | Delivery p99 | 539 µs | 542 µs | 662 µs | 665 µs | 0.814× | Loro |
| 2 | Time to convergence | 358 µs | 364 µs | 548 µs | 561 µs | 0.653× | Loro |
| 2 | Operation p95 | 45 µs | 45.6 µs | 37.6 µs | 39.1 µs | 1.2× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 45 MiB | 45 MiB | 40.9 MiB | 40.9 MiB | 1.1× |  |
| 2 | Memory retained | 496 KiB | 500 KiB | 516 KiB | 520 KiB | 0.961× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 102 ms | 102 ms | 98.7 ms | 99.5 ms | 1.03× |  |
| 10 | Throughput | 3,343 ops/s | 3,355 ops/s | 3,445 ops/s | 3,527 ops/s | 0.97× |  |
| 10 | Delivery p50 | 3.26 ms | 3.29 ms | 4.14 ms | 4.19 ms | 0.788× | Loro |
| 10 | Delivery p95 | 7.61 ms | 7.76 ms | 7.97 ms | 8.09 ms | 0.955× |  |
| 10 | Delivery p99 | 7.61 ms | 7.76 ms | 7.97 ms | 8.09 ms | 0.955× |  |
| 10 | Time to convergence | 7.61 ms | 7.76 ms | 7.97 ms | 8.09 ms | 0.955× |  |
| 10 | Operation p95 | 29.4 µs | 29.4 µs | 28.5 µs | 28.8 µs | 1.03× |  |
| 10 | Bytes on the wire | 342 KiB | 342 KiB | 131 KiB | 131 KiB | 2.61× | Yjs |
| 10 | Peak memory | 66.2 MiB | 66.2 MiB | 54.7 MiB | 54.7 MiB | 1.21× | Yjs |
| 10 | Memory retained | 7.27 MiB | 8.2 MiB | 4.7 MiB | 5.2 MiB | 1.55× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.5 s | 2.56 s | 1.81 s | 1.85 s | 1.39× | Yjs |
| 50 | Throughput | 679 ops/s | 695 ops/s | 941 ops/s | 961 ops/s | 0.722× | Yjs |
| 50 | Delivery p50 | 85.6 ms | 87.9 ms | 77.1 ms | 78.5 ms | 1.11× |  |
| 50 | Delivery p95 | 193 ms | 204 ms | 197 ms | 198 ms | 0.979× |  |
| 50 | Delivery p99 | 193 ms | 204 ms | 197 ms | 198 ms | 0.979× |  |
| 50 | Time to convergence | 193 ms | 204 ms | 197 ms | 198 ms | 0.979× |  |
| 50 | Operation p95 | 47 µs | 47.2 µs | 32.6 µs | 32.8 µs | 1.44× | Yjs |
| 50 | Bytes on the wire | 6.84 MiB | 6.84 MiB | 2.68 MiB | 2.68 MiB | 2.55× | Yjs |
| 50 | Peak memory | 493 MiB | 493 MiB | 316 MiB | 316 MiB | 1.56× | Yjs |
| 50 | Memory retained | 150 MiB | 159 MiB | 89.1 MiB | 92.6 MiB | 1.69× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.5 ms | 28.5 ms | 26.1 ms | 28.4 ms | 1.09× |  |
| 2 | Throughput | 492 ops/s | 496 ops/s | 535 ops/s | 599 ops/s | 0.919× |  |
| 2 | Delivery p50 | 270 µs | 310 µs | 638 µs | 909 µs | 0.423× | Loro |
| 2 | Delivery p95 | 26.4 ms | 26.5 ms | 22.3 ms | 26.3 ms | 1.18× | Yjs |
| 2 | Delivery p99 | 26.4 ms | 26.5 ms | 22.3 ms | 26.3 ms | 1.18× | Yjs |
| 2 | Time to convergence | 26.4 ms | 26.5 ms | 22.3 ms | 26.3 ms | 1.18× | Yjs |
| 2 | Operation p95 | 33.2 µs | 45.6 µs | 35.9 µs | 71.2 µs | 0.924× |  |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 42.8 MiB | 42.8 MiB | 39.2 MiB | 39.2 MiB | 1.09× |  |
| 2 | Memory retained | 48 KiB | 52 KiB | 108 KiB | 108 KiB | 0.444× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 36.9 ms | 37.2 ms | 29.1 ms | 29.3 ms | 1.27× | Yjs |
| 10 | Throughput | 1,899 ops/s | 1,962 ops/s | 2,402 ops/s | 2,411 ops/s | 0.79× | Yjs |
| 10 | Delivery p50 | 4.9 ms | 5 ms | 3.97 ms | 3.99 ms | 1.23× | Yjs |
| 10 | Delivery p95 | 7.99 ms | 8.06 ms | 4.59 ms | 4.6 ms | 1.74× | Yjs |
| 10 | Delivery p99 | 7.99 ms | 8.06 ms | 4.59 ms | 4.6 ms | 1.74× | Yjs |
| 10 | Time to convergence | 7.99 ms | 8.06 ms | 4.59 ms | 4.6 ms | 1.74× | Yjs |
| 10 | Operation p95 | 22.8 µs | 23.9 µs | 15.9 µs | 16.7 µs | 1.43× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 47.9 MiB | 47.9 MiB | 42.4 MiB | 42.4 MiB | 1.13× | Yjs |
| 10 | Memory retained | 1.71 MiB | 1.97 MiB | 988 KiB | 1.41 MiB | 1.77× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.35 s | 1.36 s | 595 ms | 610 ms | 2.27× | Yjs |
| 50 | Throughput | 259 ops/s | 259 ops/s | 589 ops/s | 592 ops/s | 0.44× | Yjs |
| 50 | Delivery p50 | 186 ms | 188 ms | 83.4 ms | 83.5 ms | 2.24× | Yjs |
| 50 | Delivery p95 | 307 ms | 310 ms | 88.1 ms | 108 ms | 3.49× | Yjs |
| 50 | Delivery p99 | 307 ms | 310 ms | 88.1 ms | 108 ms | 3.49× | Yjs |
| 50 | Time to convergence | 307 ms | 310 ms | 82.5 ms | 83.4 ms | 3.72× | Yjs |
| 50 | Operation p95 | 16.6 µs | 22.6 µs | 24.4 µs | 24.6 µs | 0.683× | Loro |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 159 MiB | 159 MiB | 98.1 MiB | 98.1 MiB | 1.62× | Yjs |
| 50 | Memory retained | 38.8 MiB | 42.4 MiB | 18.2 MiB | 20.9 MiB | 2.13× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 8.1 s | 8.16 s | 2.57 s | 2.79 s | 3.15× | Yjs |
| 100 | Throughput | 86 ops/s | 87 ops/s | 272 ops/s | 288 ops/s | 0.318× | Yjs |
| 100 | Delivery p50 | 1.2 s | 1.2 s | 358 ms | 419 ms | 3.34× | Yjs |
| 100 | Delivery p95 | 1.76 s | 1.77 s | 393 ms | 448 ms | 4.49× | Yjs |
| 100 | Delivery p99 | 1.76 s | 1.77 s | 393 ms | 448 ms | 4.49× | Yjs |
| 100 | Time to convergence | 1.76 s | 1.77 s | 375 ms | 448 ms | 4.71× | Yjs |
| 100 | Operation p95 | 16.4 µs | 16.9 µs | 42.9 µs | 45.3 µs | 0.382× | Loro |
| 100 | Bytes on the wire | 13.2 MiB | 13.2 MiB | 6.93 MiB | 6.93 MiB | 1.91× | Yjs |
| 100 | Peak memory | 514 MiB | 514 MiB | 262 MiB | 262 MiB | 1.96× | Yjs |
| 100 | Memory retained | 152 MiB | 163 MiB | 70 MiB | 76 MiB | 2.18× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.27 ms | 4.43 ms | 4.66 ms | 4.83 ms | 0.916× |  |
| 2 | Throughput | 6,088 ops/s | 6,149 ops/s | 5,576 ops/s | 5,600 ops/s | 1.09× |  |
| 2 | Delivery p50 | 266 µs | 276 µs | 338 µs | 344 µs | 0.788× | Loro |
| 2 | Delivery p95 | 452 µs | 489 µs | 556 µs | 566 µs | 0.813× | Loro |
| 2 | Delivery p99 | 452 µs | 489 µs | 556 µs | 566 µs | 0.813× | Loro |
| 2 | Time to convergence | 391 µs | 407 µs | 556 µs | 566 µs | 0.703× | Loro |
| 2 | Operation p95 | 64.9 µs | 70.8 µs | 43.7 µs | 45.2 µs | 1.49× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 43.8 MiB | 43.8 MiB | 40.1 MiB | 40.1 MiB | 1.09× |  |
| 2 | Memory retained | 208 KiB | 260 KiB | 216 KiB | 232 KiB | 0.963× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 46.1 ms | 46.5 ms | 54 ms | 54.5 ms | 0.853× | Loro |
| 10 | Throughput | 2,821 ops/s | 2,825 ops/s | 2,407 ops/s | 2,422 ops/s | 1.17× | Loro |
| 10 | Delivery p50 | 3.34 ms | 3.42 ms | 4.01 ms | 4.09 ms | 0.833× | Loro |
| 10 | Delivery p95 | 5.9 ms | 5.93 ms | 7.7 ms | 7.79 ms | 0.766× | Loro |
| 10 | Delivery p99 | 5.9 ms | 5.93 ms | 7.7 ms | 7.79 ms | 0.766× | Loro |
| 10 | Time to convergence | 5.9 ms | 5.93 ms | 7.7 ms | 7.79 ms | 0.766× | Loro |
| 10 | Operation p95 | 57.2 µs | 59 µs | 42.1 µs | 43.6 µs | 1.36× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 55.5 MiB | 55.5 MiB | 48.1 MiB | 48.1 MiB | 1.15× | Yjs |
| 10 | Memory retained | 4.21 MiB | 4.34 MiB | 2.5 MiB | 3.26 MiB | 1.68× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.15 s | 1.18 s | 1.13 s | 1.15 s | 1.01× |  |
| 50 | Throughput | 565 ops/s | 567 ops/s | 573 ops/s | 574 ops/s | 0.985× |  |
| 50 | Delivery p50 | 82.3 ms | 83.3 ms | 86.7 ms | 87 ms | 0.949× |  |
| 50 | Delivery p95 | 216 ms | 224 ms | 168 ms | 171 ms | 1.29× | Yjs |
| 50 | Delivery p99 | 216 ms | 224 ms | 168 ms | 171 ms | 1.29× | Yjs |
| 50 | Time to convergence | 216 ms | 224 ms | 168 ms | 171 ms | 1.29× | Yjs |
| 50 | Operation p95 | 52 µs | 56.9 µs | 36.5 µs | 36.7 µs | 1.42× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 298 MiB | 298 MiB | 190 MiB | 190 MiB | 1.57× | Yjs |
| 50 | Memory retained | 82.2 MiB | 87.9 MiB | 47.5 MiB | 51.9 MiB | 1.73× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 73.9 ms | 75 ms | 131 ms | 131 ms | 0.566× | Loro |
| 2 | Throughput | 8,114 ops/s | 8,219 ops/s | 4,595 ops/s | 4,606 ops/s | 1.77× | Loro |
| 2 | Delivery p50 | 450 µs | 456 µs | 789 µs | 792 µs | 0.57× | Loro |
| 2 | Delivery p95 | 536 µs | 543 µs | 1 ms | 1.01 ms | 0.534× | Loro |
| 2 | Delivery p99 | 584 µs | 603 µs | 1.06 ms | 1.08 ms | 0.552× | Loro |
| 2 | Delivery, first tenth of the rounds | 481 µs | 481 µs | 787 µs | 806 µs | 0.611× | Loro |
| 2 | Delivery, last tenth of the rounds | 440 µs | 454 µs | 775 µs | 815 µs | 0.568× | Loro |
| 2 | Time to convergence | 454 µs | 472 µs | 775 µs | 815 µs | 0.585× | Loro |
| 2 | Operation p95 | 13 µs | 13.5 µs | 13.1 µs | 13.1 µs | 0.992× |  |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 46 MiB | 46 MiB | 46.3 MiB | 46.3 MiB | 0.993× |  |
| 2 | Memory retained | 696 KiB | 704 KiB | 1.6 MiB | 1.61 MiB | 0.424× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 2.03 s | 2.05 s | 1.91 s | 1.97 s | 1.06× |  |
| 10 | Throughput | 1,478 ops/s | 1,493 ops/s | 1,571 ops/s | 1,587 ops/s | 0.941× |  |
| 10 | Delivery p50 | 13.4 ms | 13.5 ms | 12 ms | 12.4 ms | 1.12× | Yjs |
| 10 | Delivery p95 | 20.4 ms | 20.7 ms | 13.9 ms | 14.5 ms | 1.47× | Yjs |
| 10 | Delivery p99 | 21.9 ms | 22.4 ms | 15.7 ms | 18.4 ms | 1.39× | Yjs |
| 10 | Delivery, first tenth of the rounds | 7.64 ms | 7.79 ms | 11.9 ms | 11.9 ms | 0.644× | Loro |
| 10 | Delivery, last tenth of the rounds | 20 ms | 20.4 ms | 12.2 ms | 13 ms | 1.64× | Yjs |
| 10 | Time to convergence | 19.9 ms | 22.7 ms | 12.2 ms | 12.8 ms | 1.64× | Yjs |
| 10 | Operation p95 | 11.4 µs | 11.7 µs | 52.7 µs | 59.2 µs | 0.216× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 133 MiB | 133 MiB | 153 MiB | 153 MiB | 0.874× | Loro |
| 10 | Memory retained | 28.7 MiB | 32 MiB | 34.7 MiB | 39.4 MiB | 0.827× | Loro |
