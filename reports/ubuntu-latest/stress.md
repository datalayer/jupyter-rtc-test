# Stress, many concurrent consumers: ubuntu-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `3675aa0`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `3675aa0` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 6 min 15 s |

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
| 2 | Measured time | 2.18 ms | 2.22 ms | 3.06 ms | 3.07 ms | 0.712× | Loro |
| 2 | Throughput | 9,172 ops/s | 9,241 ops/s | 6,533 ops/s | 6,581 ops/s | 1.4× | Loro |
| 2 | Delivery p50 | 382 µs | 401 µs | 563 µs | 567 µs | 0.68× | Loro |
| 2 | Delivery p95 | 471 µs | 520 µs | 601 µs | 615 µs | 0.783× | Loro |
| 2 | Delivery p99 | 471 µs | 520 µs | 601 µs | 615 µs | 0.783× | Loro |
| 2 | Time to convergence | 365 µs | 375 µs | 559 µs | 561 µs | 0.653× | Loro |
| 2 | Operation p95 | 18.7 µs | 19 µs | 13.9 µs | 14.4 µs | 1.35× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 42.4 MiB | 42.4 MiB | 39 MiB | 39 MiB | 1.09× |  |
| 2 | Memory retained | 68 KiB | 72 KiB | 84 KiB | 112 KiB | 0.81× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 26.3 ms | 26.5 ms | 39 ms | 39.8 ms | 0.674× | Loro |
| 10 | Throughput | 3,802 ops/s | 3,826 ops/s | 2,563 ops/s | 2,588 ops/s | 1.48× | Loro |
| 10 | Delivery p50 | 5.16 ms | 5.17 ms | 7.55 ms | 7.75 ms | 0.683× | Loro |
| 10 | Delivery p95 | 5.27 ms | 5.32 ms | 7.76 ms | 7.85 ms | 0.679× | Loro |
| 10 | Delivery p99 | 5.27 ms | 5.32 ms | 7.76 ms | 7.85 ms | 0.679× | Loro |
| 10 | Time to convergence | 5.27 ms | 5.32 ms | 7.51 ms | 7.75 ms | 0.702× | Loro |
| 10 | Operation p95 | 17 µs | 17.3 µs | 13.1 µs | 15.4 µs | 1.3× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 46.7 MiB | 46.7 MiB | 42.3 MiB | 42.3 MiB | 1.1× |  |
| 10 | Memory retained | 1.38 MiB | 1.64 MiB | 1 MiB | 1.39 MiB | 1.38× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 627 ms | 631 ms | 790 ms | 792 ms | 0.794× | Loro |
| 50 | Throughput | 798 ops/s | 803 ops/s | 633 ops/s | 635 ops/s | 1.26× | Loro |
| 50 | Delivery p50 | 128 ms | 129 ms | 157 ms | 158 ms | 0.818× | Loro |
| 50 | Delivery p95 | 149 ms | 153 ms | 157 ms | 158 ms | 0.947× |  |
| 50 | Delivery p99 | 149 ms | 153 ms | 157 ms | 158 ms | 0.947× |  |
| 50 | Time to convergence | 149 ms | 153 ms | 157 ms | 157 ms | 0.948× |  |
| 50 | Operation p95 | 9.26 µs | 9.64 µs | 40.7 µs | 43 µs | 0.228× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 132 MiB | 132 MiB | 98 MiB | 98 MiB | 1.35× | Yjs |
| 50 | Memory retained | 28.9 MiB | 32.4 MiB | 18.7 MiB | 21.4 MiB | 1.54× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 3.11 s | 3.12 s | 3.46 s | 3.52 s | 0.898× | Loro |
| 100 | Throughput | 321 ops/s | 324 ops/s | 289 ops/s | 302 ops/s | 1.11× | Loro |
| 100 | Delivery p50 | 659 ms | 689 ms | 697 ms | 699 ms | 0.946× |  |
| 100 | Delivery p95 | 769 ms | 788 ms | 726 ms | 731 ms | 1.06× |  |
| 100 | Delivery p99 | 769 ms | 788 ms | 726 ms | 731 ms | 1.06× |  |
| 100 | Time to convergence | 769 ms | 788 ms | 721 ms | 728 ms | 1.07× |  |
| 100 | Operation p95 | 11.4 µs | 11.5 µs | 91 µs | 94.1 µs | 0.126× | Loro |
| 100 | Bytes on the wire | 9.55 MiB | 9.55 MiB | 1.48 MiB | 1.48 MiB | 6.44× | Yjs |
| 100 | Peak memory | 387 MiB | 387 MiB | 259 MiB | 259 MiB | 1.5× | Yjs |
| 100 | Memory retained | 113 MiB | 123 MiB | 71.1 MiB | 77 MiB | 1.59× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.49 ms | 3.53 ms | 3.77 ms | 3.89 ms | 0.925× |  |
| 2 | Throughput | 6,879 ops/s | 7,023 ops/s | 6,363 ops/s | 6,388 ops/s | 1.08× |  |
| 2 | Delivery p50 | 377 µs | 407 µs | 558 µs | 559 µs | 0.675× | Loro |
| 2 | Delivery p95 | 827 µs | 838 µs | 634 µs | 665 µs | 1.3× | Yjs |
| 2 | Delivery p99 | 827 µs | 838 µs | 634 µs | 665 µs | 1.3× | Yjs |
| 2 | Time to convergence | 827 µs | 838 µs | 634 µs | 665 µs | 1.3× | Yjs |
| 2 | Operation p95 | 60.8 µs | 63.9 µs | 31.1 µs | 31.8 µs | 1.96× | Yjs |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 44.2 MiB | 44.2 MiB | 40.3 MiB | 40.3 MiB | 1.1× |  |
| 2 | Memory retained | 252 KiB | 268 KiB | 236 KiB | 240 KiB | 1.07× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 42.4 ms | 56.9 ms | 50.6 ms | 51.4 ms | 0.838× |  |
| 10 | Throughput | 2,832 ops/s | 2,980 ops/s | 2,373 ops/s | 2,419 ops/s | 1.19× |  |
| 10 | Delivery p50 | 6.03 ms | 8.21 ms | 8.01 ms | 8.08 ms | 0.752× |  |
| 10 | Delivery p95 | 10.6 ms | 14.3 ms | 8.86 ms | 8.89 ms | 1.2× | Yjs |
| 10 | Delivery p99 | 10.6 ms | 14.3 ms | 8.86 ms | 8.89 ms | 1.2× | Yjs |
| 10 | Time to convergence | 10.6 ms | 14.3 ms | 8.86 ms | 8.89 ms | 1.2× | Yjs |
| 10 | Operation p95 | 35.1 µs | 56.2 µs | 29.4 µs | 30.1 µs | 1.19× |  |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 55.1 MiB | 55.1 MiB | 48 MiB | 48 MiB | 1.15× | Yjs |
| 10 | Memory retained | 3.46 MiB | 4.48 MiB | 2.49 MiB | 2.94 MiB | 1.39× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 959 ms | 965 ms | 1.05 s | 1.07 s | 0.912× |  |
| 50 | Throughput | 626 ops/s | 626 ops/s | 571 ops/s | 580 ops/s | 1.1× |  |
| 50 | Delivery p50 | 141 ms | 141 ms | 169 ms | 173 ms | 0.834× | Loro |
| 50 | Delivery p95 | 269 ms | 273 ms | 193 ms | 195 ms | 1.39× | Yjs |
| 50 | Delivery p99 | 269 ms | 273 ms | 193 ms | 195 ms | 1.39× | Yjs |
| 50 | Time to convergence | 269 ms | 273 ms | 193 ms | 195 ms | 1.39× | Yjs |
| 50 | Operation p95 | 37.5 µs | 38.5 µs | 29.5 µs | 30.2 µs | 1.27× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 247 MiB | 247 MiB | 183 MiB | 183 MiB | 1.35× | Yjs |
| 50 | Memory retained | 67.3 MiB | 73.7 MiB | 45 MiB | 48.3 MiB | 1.5× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 4.51 s | 4.52 s | 4.47 s | 4.48 s | 1.01× |  |
| 100 | Throughput | 266 ops/s | 269 ops/s | 268 ops/s | 270 ops/s | 0.993× |  |
| 100 | Delivery p50 | 672 ms | 673 ms | 709 ms | 728 ms | 0.947× |  |
| 100 | Delivery p95 | 1.32 s | 1.33 s | 880 ms | 1.06 s | 1.51× | Yjs |
| 100 | Delivery p99 | 1.32 s | 1.33 s | 880 ms | 1.06 s | 1.51× | Yjs |
| 100 | Time to convergence | 1.32 s | 1.33 s | 880 ms | 1.06 s | 1.51× | Yjs |
| 100 | Operation p95 | 38.3 µs | 38.4 µs | 30.9 µs | 37.2 µs | 1.24× | Yjs |
| 100 | Bytes on the wire | 15 MiB | 15 MiB | 4.87 MiB | 4.87 MiB | 3.07× | Yjs |
| 100 | Peak memory | 798 MiB | 798 MiB | 564 MiB | 564 MiB | 1.42× | Yjs |
| 100 | Memory retained | 247 MiB | 263 MiB | 168 MiB | 175 MiB | 1.46× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.33 ms | 2.36 ms | 1.64 ms | 1.67 ms | 1.42× | Yjs |
| 2 | Throughput | 3,435 ops/s | 3,459 ops/s | 4,874 ops/s | 4,912 ops/s | 0.705× | Yjs |
| 2 | Delivery p50 | 739 µs | 756 µs | 660 µs | 668 µs | 1.12× | Yjs |
| 2 | Delivery p95 | 1.17 ms | 1.18 ms | 729 µs | 730 µs | 1.6× | Yjs |
| 2 | Delivery p99 | 1.17 ms | 1.18 ms | 729 µs | 730 µs | 1.6× | Yjs |
| 2 | Time to convergence | 739 µs | 756 µs | 660 µs | 668 µs | 1.12× | Yjs |
| 2 | Operation p95 | 155 µs | 157 µs | 54.7 µs | 55.7 µs | 2.84× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 45.7 MiB | 45.7 MiB | 41.7 MiB | 41.7 MiB | 1.1× |  |
| 2 | Memory retained | 472 KiB | 508 KiB | 444 KiB | 444 KiB | 1.06× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 23.1 ms | 24.3 ms | 18.6 ms | 18.9 ms | 1.24× | Yjs |
| 10 | Throughput | 1,735 ops/s | 1,750 ops/s | 2,154 ops/s | 2,193 ops/s | 0.805× | Yjs |
| 10 | Delivery p50 | 10.3 ms | 10.4 ms | 8.65 ms | 8.85 ms | 1.19× | Yjs |
| 10 | Delivery p95 | 11.2 ms | 12.2 ms | 8.73 ms | 8.86 ms | 1.28× | Yjs |
| 10 | Delivery p99 | 11.2 ms | 12.2 ms | 8.73 ms | 8.86 ms | 1.28× | Yjs |
| 10 | Time to convergence | 10.3 ms | 10.4 ms | 8.65 ms | 8.85 ms | 1.19× | Yjs |
| 10 | Operation p95 | 58.7 µs | 66.1 µs | 41.4 µs | 52.6 µs | 1.42× |  |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 58.5 MiB | 58.5 MiB | 52.3 MiB | 52.3 MiB | 1.12× | Yjs |
| 10 | Memory retained | 4.35 MiB | 4.94 MiB | 3.56 MiB | 4.02 MiB | 1.22× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 454 ms | 469 ms | 375 ms | 387 ms | 1.21× | Yjs |
| 50 | Throughput | 440 ops/s | 458 ops/s | 534 ops/s | 535 ops/s | 0.825× | Yjs |
| 50 | Delivery p50 | 203 ms | 214 ms | 183 ms | 189 ms | 1.11× |  |
| 50 | Delivery p95 | 244 ms | 244 ms | 186 ms | 191 ms | 1.32× | Yjs |
| 50 | Delivery p99 | 244 ms | 244 ms | 186 ms | 191 ms | 1.32× | Yjs |
| 50 | Time to convergence | 244 ms | 244 ms | 186 ms | 191 ms | 1.32× | Yjs |
| 50 | Operation p95 | 54.8 µs | 150 µs | 42.4 µs | 44.6 µs | 1.29× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 268 MiB | 268 MiB | 207 MiB | 207 MiB | 1.29× | Yjs |
| 50 | Memory retained | 70.9 MiB | 77.4 MiB | 51.7 MiB | 55.3 MiB | 1.37× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.92 s | 1.94 s | 1.65 s | 1.66 s | 1.16× | Yjs |
| 100 | Throughput | 208 ops/s | 212 ops/s | 242 ops/s | 245 ops/s | 0.862× | Yjs |
| 100 | Delivery p50 | 762 ms | 766 ms | 767 ms | 771 ms | 0.992× |  |
| 100 | Delivery p95 | 1.14 s | 1.17 s | 873 ms | 874 ms | 1.31× | Yjs |
| 100 | Delivery p99 | 1.14 s | 1.17 s | 873 ms | 874 ms | 1.31× | Yjs |
| 100 | Time to convergence | 1.14 s | 1.17 s | 873 ms | 874 ms | 1.31× | Yjs |
| 100 | Operation p95 | 46.5 µs | 48.7 µs | 60.4 µs | 60.7 µs | 0.77× | Loro |
| 100 | Bytes on the wire | 10.7 MiB | 10.7 MiB | 6.54 MiB | 6.54 MiB | 1.63× | Yjs |
| 100 | Peak memory | 871 MiB | 871 MiB | 634 MiB | 634 MiB | 1.37× | Yjs |
| 100 | Memory retained | 265 MiB | 284 MiB | 188 MiB | 196 MiB | 1.41× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.22 ms | 4.33 ms | 1.41 ms | 2.07 ms | 3× | Yjs |
| 2 | Throughput | 1,894 ops/s | 1,938 ops/s | 5,686 ops/s | 5,856 ops/s | 0.333× | Yjs |
| 2 | Delivery p50 | 736 µs | 794 µs | 616 µs | 959 µs | 1.19× |  |
| 2 | Delivery p95 | 3.29 ms | 3.32 ms | 731 µs | 1.03 ms | 4.49× | Yjs |
| 2 | Delivery p99 | 3.29 ms | 3.32 ms | 731 µs | 1.03 ms | 4.49× | Yjs |
| 2 | Time to convergence | 736 µs | 794 µs | 616 µs | 959 µs | 1.19× |  |
| 2 | Operation p95 | 130 µs | 136 µs | 17.4 µs | 21.5 µs | 7.49× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 67.1 MiB | 67.1 MiB | 60.7 MiB | 60.7 MiB | 1.11× |  |
| 2 | Memory retained | 3.51 MiB | 3.59 MiB | 3.7 MiB | 3.73 MiB | 0.948× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 30.7 ms | 30.8 ms | 16.7 ms | 16.9 ms | 1.84× | Yjs |
| 10 | Throughput | 1,301 ops/s | 1,307 ops/s | 2,388 ops/s | 2,399 ops/s | 0.545× | Yjs |
| 10 | Delivery p50 | 7.87 ms | 8 ms | 7.98 ms | 7.99 ms | 0.986× |  |
| 10 | Delivery p95 | 22.4 ms | 22.6 ms | 8.49 ms | 8.62 ms | 2.64× | Yjs |
| 10 | Delivery p99 | 22.4 ms | 22.6 ms | 8.49 ms | 8.62 ms | 2.64× | Yjs |
| 10 | Time to convergence | 7.87 ms | 8 ms | 7.98 ms | 7.99 ms | 0.986× |  |
| 10 | Operation p95 | 21.8 µs | 26.1 µs | 9.54 µs | 9.62 µs | 2.28× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 116 MiB | 116 MiB | 103 MiB | 103 MiB | 1.13× | Yjs |
| 10 | Memory retained | 18.5 MiB | 18.5 MiB | 17.9 MiB | 18.2 MiB | 1.03× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 316 ms | 318 ms | 324 ms | 325 ms | 0.974× |  |
| 50 | Throughput | 634 ops/s | 639 ops/s | 617 ops/s | 633 ops/s | 1.03× |  |
| 50 | Delivery p50 | 142 ms | 144 ms | 155 ms | 158 ms | 0.911× |  |
| 50 | Delivery p95 | 170 ms | 175 ms | 165 ms | 167 ms | 1.03× |  |
| 50 | Delivery p99 | 170 ms | 175 ms | 165 ms | 167 ms | 1.03× |  |
| 50 | Time to convergence | 142 ms | 144 ms | 155 ms | 158 ms | 0.911× |  |
| 50 | Operation p95 | 14.8 µs | 14.9 µs | 9.11 µs | 9.32 µs | 1.62× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 370 MiB | 370 MiB | 320 MiB | 320 MiB | 1.16× | Yjs |
| 50 | Memory retained | 97.1 MiB | 99.9 MiB | 87.1 MiB | 92.4 MiB | 1.11× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.14 s | 1.15 s | 1.13 s | 1.15 s | 1.01× |  |
| 100 | Throughput | 352 ops/s | 355 ops/s | 355 ops/s | 357 ops/s | 0.991× |  |
| 100 | Delivery p50 | 518 ms | 530 ms | 544 ms | 569 ms | 0.953× |  |
| 100 | Delivery p95 | 607 ms | 626 ms | 577 ms | 593 ms | 1.05× |  |
| 100 | Delivery p99 | 607 ms | 626 ms | 577 ms | 593 ms | 1.05× |  |
| 100 | Time to convergence | 607 ms | 626 ms | 544 ms | 569 ms | 1.12× | Yjs |
| 100 | Operation p95 | 13.8 µs | 14.1 µs | 8.48 µs | 8.83 µs | 1.62× | Yjs |
| 100 | Bytes on the wire | 4.8 MiB | 4.8 MiB | 318 KiB | 318 KiB | 15.4× | Yjs |
| 100 | Peak memory | 740 MiB | 740 MiB | 597 MiB | 597 MiB | 1.24× | Yjs |
| 100 | Memory retained | 213 MiB | 225 MiB | 179 MiB | 185 MiB | 1.19× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.24 ms | 1.25 ms | 1.92 ms | 1.93 ms | 0.646× | Loro |
| 2 | Throughput | 6,460 ops/s | 6,474 ops/s | 4,171 ops/s | 4,241 ops/s | 1.55× | Loro |
| 2 | Delivery p50 | 401 µs | 414 µs | 629 µs | 654 µs | 0.637× | Loro |
| 2 | Delivery p95 | 689 µs | 695 µs | 689 µs | 706 µs | 1× |  |
| 2 | Delivery p99 | 689 µs | 695 µs | 689 µs | 706 µs | 1× |  |
| 2 | Time to convergence | 401 µs | 414 µs | 629 µs | 654 µs | 0.637× | Loro |
| 2 | Operation p95 | 83.8 µs | 84.4 µs | 98.2 µs | 101 µs | 0.853× | Loro |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 44.8 MiB | 44.8 MiB | 41.5 MiB | 41.5 MiB | 1.08× |  |
| 2 | Memory retained | 440 KiB | 444 KiB | 428 KiB | 444 KiB | 1.03× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 11.7 ms | 11.8 ms | – | – | – |  |
| 10 | Throughput | 3,420 ops/s | 3,431 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.1 ms | 5.11 ms | – | – | – |  |
| 10 | Delivery p95 | 6.27 ms | 6.4 ms | – | – | – |  |
| 10 | Delivery p99 | 6.27 ms | 6.4 ms | – | – | – |  |
| 10 | Time to convergence | 5.1 ms | 5.11 ms | – | – | – |  |
| 10 | Operation p95 | 10.8 µs | 18.7 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 51.7 MiB | 51.7 MiB | – | – | – |  |
| 10 | Memory retained | 2.38 MiB | 2.62 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 215 ms | 216 ms | – | – | – |  |
| 50 | Throughput | 932 ops/s | 937 ops/s | – | – | – |  |
| 50 | Delivery p50 | 95.1 ms | 95.7 ms | – | – | – |  |
| 50 | Delivery p95 | 117 ms | 120 ms | – | – | – |  |
| 50 | Delivery p99 | 117 ms | 120 ms | – | – | – |  |
| 50 | Time to convergence | 117 ms | 120 ms | – | – | – |  |
| 50 | Operation p95 | 11.9 µs | 12.5 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 106 MiB | 106 MiB | – | – | – |  |
| 50 | Memory retained | 20.1 MiB | 22.7 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 10 clients did not pass | | | |
| 100 | Measured time | 963 ms | 966 ms | – | – | – |  |
| 100 | Throughput | 415 ops/s | 419 ops/s | – | – | – |  |
| 100 | Delivery p50 | 382 ms | 386 ms | – | – | – |  |
| 100 | Delivery p95 | 577 ms | 579 ms | – | – | – |  |
| 100 | Delivery p99 | 577 ms | 579 ms | – | – | – |  |
| 100 | Time to convergence | 577 ms | 579 ms | – | – | – |  |
| 100 | Operation p95 | 12.4 µs | 14.1 µs | – | – | – |  |
| 100 | Bytes on the wire | 4.57 MiB | 4.57 MiB | – | – | – |  |
| 100 | Peak memory | 233 MiB | 233 MiB | – | – | – |  |
| 100 | Memory retained | 60.6 MiB | 70.5 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.19 ms | 5.23 ms | 4.45 ms | 4.48 ms | 1.17× | Yjs |
| 2 | Throughput | 4,628 ops/s | 4,670 ops/s | 5,398 ops/s | 5,461 ops/s | 0.857× | Yjs |
| 2 | Delivery p50 | 411 µs | 428 µs | 355 µs | 361 µs | 1.16× | Yjs |
| 2 | Delivery p95 | 509 µs | 552 µs | 593 µs | 604 µs | 0.859× |  |
| 2 | Delivery p99 | 509 µs | 552 µs | 593 µs | 604 µs | 0.859× |  |
| 2 | Time to convergence | 443 µs | 445 µs | 593 µs | 604 µs | 0.748× | Loro |
| 2 | Operation p95 | 70 µs | 84.6 µs | 41.4 µs | 42 µs | 1.69× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 44.3 MiB | 44.3 MiB | 40.4 MiB | 40.4 MiB | 1.1× |  |
| 2 | Memory retained | 296 KiB | 332 KiB | 264 KiB | 264 KiB | 1.12× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 55.4 ms | 65.1 ms | 47.9 ms | 48.2 ms | 1.16× | Yjs |
| 10 | Throughput | 2,166 ops/s | 2,183 ops/s | 2,507 ops/s | 2,508 ops/s | 0.864× | Yjs |
| 10 | Delivery p50 | 4.73 ms | 5.16 ms | 4.09 ms | 4.13 ms | 1.16× | Yjs |
| 10 | Delivery p95 | 6.18 ms | 8.2 ms | 7.8 ms | 7.84 ms | 0.792× |  |
| 10 | Delivery p99 | 6.18 ms | 8.2 ms | 7.8 ms | 7.84 ms | 0.792× |  |
| 10 | Time to convergence | 6.18 ms | 6.23 ms | 7.8 ms | 7.84 ms | 0.792× | Loro |
| 10 | Operation p95 | 67.3 µs | 69.7 µs | 43.7 µs | 45 µs | 1.54× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 60.2 MiB | 60.2 MiB | 49.4 MiB | 49.4 MiB | 1.22× | Yjs |
| 10 | Memory retained | 5.09 MiB | 6.43 MiB | 2.87 MiB | 3.62 MiB | 1.78× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.5 s | 1.57 s | 935 ms | 967 ms | 1.6× | Yjs |
| 50 | Throughput | 400 ops/s | 411 ops/s | 641 ops/s | 648 ops/s | 0.624× | Yjs |
| 50 | Delivery p50 | 137 ms | 142 ms | 75.2 ms | 75.9 ms | 1.82× | Yjs |
| 50 | Delivery p95 | 189 ms | 193 ms | 180 ms | 193 ms | 1.05× |  |
| 50 | Delivery p99 | 189 ms | 193 ms | 180 ms | 193 ms | 1.05× |  |
| 50 | Time to convergence | 189 ms | 193 ms | 180 ms | 193 ms | 1.05× |  |
| 50 | Operation p95 | 62.2 µs | 81.7 µs | 38.1 µs | 38.7 µs | 1.63× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 366 MiB | 366 MiB | 206 MiB | 206 MiB | 1.78× | Yjs |
| 50 | Memory retained | 107 MiB | 112 MiB | 52.1 MiB | 56.8 MiB | 2.06× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 8.26 s | 8.27 s | 4.37 s | 4.69 s | 1.89× | Yjs |
| 100 | Throughput | 145 ops/s | 147 ops/s | 275 ops/s | 277 ops/s | 0.529× | Yjs |
| 100 | Delivery p50 | 797 ms | 835 ms | 349 ms | 400 ms | 2.29× | Yjs |
| 100 | Delivery p95 | 1.18 s | 1.23 s | 861 ms | 911 ms | 1.36× | Yjs |
| 100 | Delivery p99 | 1.18 s | 1.23 s | 861 ms | 911 ms | 1.36× | Yjs |
| 100 | Time to convergence | 1.18 s | 1.23 s | 861 ms | 911 ms | 1.36× | Yjs |
| 100 | Operation p95 | 65.3 µs | 67.2 µs | 67.2 µs | 68.4 µs | 0.971× |  |
| 100 | Bytes on the wire | 19.7 MiB | 19.7 MiB | 6.87 MiB | 6.87 MiB | 2.87× | Yjs |
| 100 | Peak memory | 1.32 GiB | 1.32 GiB | 656 MiB | 656 MiB | 2.06× | Yjs |
| 100 | Memory retained | 430 MiB | 446 MiB | 199 MiB | 210 MiB | 2.16× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 6.16 ms | 6.2 ms | – | – | – |  |
| 2 | Throughput | 5,847 ops/s | 5,880 ops/s | – | – | – |  |
| 2 | Delivery p50 | 294 µs | 298 µs | – | – | – |  |
| 2 | Delivery p95 | 485 µs | 489 µs | – | – | – |  |
| 2 | Delivery p99 | 485 µs | 489 µs | – | – | – |  |
| 2 | Time to convergence | 371 µs | 381 µs | – | – | – |  |
| 2 | Operation p95 | 63.2 µs | 64.1 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 44.3 MiB | 44.3 MiB | – | – | – |  |
| 2 | Memory retained | 328 KiB | 360 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 72.5 ms | 73.6 ms | – | – | – |  |
| 10 | Throughput | 2,482 ops/s | 2,513 ops/s | – | – | – |  |
| 10 | Delivery p50 | 4.04 ms | 4.07 ms | – | – | – |  |
| 10 | Delivery p95 | 6.75 ms | 6.81 ms | – | – | – |  |
| 10 | Delivery p99 | 6.75 ms | 6.81 ms | – | – | – |  |
| 10 | Time to convergence | 6.75 ms | 6.81 ms | – | – | – |  |
| 10 | Operation p95 | 50.7 µs | 51.3 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 61.6 MiB | 61.6 MiB | – | – | – |  |
| 10 | Memory retained | 6 MiB | 6.8 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 2.13 s | 2.14 s | – | – | – |  |
| 50 | Throughput | 422 ops/s | 428 ops/s | – | – | – |  |
| 50 | Delivery p50 | 120 ms | 123 ms | – | – | – |  |
| 50 | Delivery p95 | 223 ms | 230 ms | – | – | – |  |
| 50 | Delivery p99 | 223 ms | 230 ms | – | – | – |  |
| 50 | Time to convergence | 223 ms | 230 ms | – | – | – |  |
| 50 | Operation p95 | 46.5 µs | 50.7 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 384 MiB | 384 MiB | – | – | – |  |
| 50 | Memory retained | 117 MiB | 123 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 2 clients did not pass | | | |
| 100 | Measured time | 12.6 s | 12.7 s | – | – | – |  |
| 100 | Throughput | 143 ops/s | 144 ops/s | – | – | – |  |
| 100 | Delivery p50 | 674 ms | 683 ms | – | – | – |  |
| 100 | Delivery p95 | 1.44 s | 1.46 s | – | – | – |  |
| 100 | Delivery p99 | 1.44 s | 1.46 s | – | – | – |  |
| 100 | Time to convergence | 1.44 s | 1.46 s | – | – | – |  |
| 100 | Operation p95 | 53.9 µs | 54.4 µs | – | – | – |  |
| 100 | Bytes on the wire | 24.2 MiB | 24.2 MiB | – | – | – |  |
| 100 | Peak memory | 1.35 GiB | 1.35 GiB | – | – | – |  |
| 100 | Memory retained | 440 MiB | 458 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 9.71 ms | 9.93 ms | 10.6 ms | 10.8 ms | 0.919× |  |
| 2 | Throughput | 7,000 ops/s | 7,019 ops/s | 6,433 ops/s | 6,471 ops/s | 1.09× |  |
| 2 | Delivery p50 | 343 µs | 353 µs | 332 µs | 352 µs | 1.03× |  |
| 2 | Delivery p95 | 514 µs | 537 µs | 588 µs | 603 µs | 0.874× | Loro |
| 2 | Delivery p99 | 514 µs | 537 µs | 588 µs | 603 µs | 0.874× | Loro |
| 2 | Time to convergence | 348 µs | 360 µs | 511 µs | 540 µs | 0.681× | Loro |
| 2 | Operation p95 | 47.5 µs | 48.8 µs | 36.8 µs | 37.8 µs | 1.29× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 44.9 MiB | 44.9 MiB | 40.9 MiB | 40.9 MiB | 1.1× |  |
| 2 | Memory retained | 480 KiB | 500 KiB | 516 KiB | 516 KiB | 0.93× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 102 ms | 104 ms | 96.5 ms | 99.8 ms | 1.05× |  |
| 10 | Throughput | 3,344 ops/s | 3,463 ops/s | 3,523 ops/s | 3,554 ops/s | 0.949× |  |
| 10 | Delivery p50 | 3.22 ms | 3.31 ms | 4.09 ms | 4.1 ms | 0.786× | Loro |
| 10 | Delivery p95 | 7.45 ms | 7.72 ms | 7.67 ms | 7.86 ms | 0.972× |  |
| 10 | Delivery p99 | 7.45 ms | 7.72 ms | 7.67 ms | 7.86 ms | 0.972× |  |
| 10 | Time to convergence | 7.45 ms | 7.72 ms | 7.64 ms | 7.65 ms | 0.976× |  |
| 10 | Operation p95 | 29.6 µs | 33.9 µs | 27.5 µs | 27.6 µs | 1.07× |  |
| 10 | Bytes on the wire | 342 KiB | 342 KiB | 131 KiB | 131 KiB | 2.61× | Yjs |
| 10 | Peak memory | 65 MiB | 65 MiB | 54.6 MiB | 54.6 MiB | 1.19× | Yjs |
| 10 | Memory retained | 6.6 MiB | 7.74 MiB | 4.69 MiB | 5.19 MiB | 1.41× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.46 s | 2.48 s | 1.73 s | 1.77 s | 1.42× | Yjs |
| 50 | Throughput | 692 ops/s | 708 ops/s | 981 ops/s | 1,021 ops/s | 0.705× | Yjs |
| 50 | Delivery p50 | 83.3 ms | 85 ms | 74 ms | 74.3 ms | 1.13× | Yjs |
| 50 | Delivery p95 | 188 ms | 191 ms | 174 ms | 177 ms | 1.08× |  |
| 50 | Delivery p99 | 188 ms | 191 ms | 174 ms | 177 ms | 1.08× |  |
| 50 | Time to convergence | 188 ms | 191 ms | 174 ms | 177 ms | 1.08× |  |
| 50 | Operation p95 | 44 µs | 46.1 µs | 32.2 µs | 35.6 µs | 1.37× | Yjs |
| 50 | Bytes on the wire | 6.84 MiB | 6.84 MiB | 2.68 MiB | 2.68 MiB | 2.55× | Yjs |
| 50 | Peak memory | 508 MiB | 508 MiB | 316 MiB | 316 MiB | 1.6× | Yjs |
| 50 | Memory retained | 151 MiB | 159 MiB | 89.2 MiB | 92.7 MiB | 1.69× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.3 ms | 28.3 ms | 28.4 ms | 28.4 ms | 0.997× |  |
| 2 | Throughput | 495 ops/s | 497 ops/s | 494 ops/s | 494 ops/s | 1× |  |
| 2 | Delivery p50 | 272 µs | 277 µs | 319 µs | 323 µs | 0.855× | Loro |
| 2 | Delivery p95 | 26.3 ms | 26.4 ms | 26.3 ms | 26.3 ms | 1× |  |
| 2 | Delivery p99 | 26.3 ms | 26.4 ms | 26.3 ms | 26.3 ms | 1× |  |
| 2 | Time to convergence | 26.3 ms | 26.4 ms | 26.3 ms | 26.3 ms | 1× |  |
| 2 | Operation p95 | 32.8 µs | 42.2 µs | 16.6 µs | 17.2 µs | 1.98× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 42.7 MiB | 42.7 MiB | 39.3 MiB | 39.3 MiB | 1.09× |  |
| 2 | Memory retained | 48 KiB | 76 KiB | 108 KiB | 108 KiB | 0.444× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 33.9 ms | 34 ms | 27.9 ms | 27.9 ms | 1.22× | Yjs |
| 10 | Throughput | 2,065 ops/s | 2,122 ops/s | 2,509 ops/s | 2,534 ops/s | 0.823× | Yjs |
| 10 | Delivery p50 | 4.55 ms | 4.59 ms | 3.81 ms | 3.82 ms | 1.19× | Yjs |
| 10 | Delivery p95 | 7.03 ms | 7.16 ms | 4.29 ms | 4.31 ms | 1.64× | Yjs |
| 10 | Delivery p99 | 7.03 ms | 7.16 ms | 4.29 ms | 4.31 ms | 1.64× | Yjs |
| 10 | Time to convergence | 7.03 ms | 7.16 ms | 4.29 ms | 4.31 ms | 1.64× | Yjs |
| 10 | Operation p95 | 20.1 µs | 23.6 µs | 14.4 µs | 14.6 µs | 1.39× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 47.8 MiB | 47.8 MiB | 42.4 MiB | 42.4 MiB | 1.13× | Yjs |
| 10 | Memory retained | 1.46 MiB | 1.96 MiB | 972 KiB | 1.41 MiB | 1.54× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.33 s | 1.34 s | 581 ms | 591 ms | 2.29× | Yjs |
| 50 | Throughput | 263 ops/s | 263 ops/s | 602 ops/s | 619 ops/s | 0.437× | Yjs |
| 50 | Delivery p50 | 181 ms | 184 ms | 81.3 ms | 84 ms | 2.23× | Yjs |
| 50 | Delivery p95 | 301 ms | 302 ms | 84.6 ms | 91.5 ms | 3.55× | Yjs |
| 50 | Delivery p99 | 301 ms | 302 ms | 84.6 ms | 91.5 ms | 3.55× | Yjs |
| 50 | Time to convergence | 301 ms | 302 ms | 80.6 ms | 82.7 ms | 3.73× | Yjs |
| 50 | Operation p95 | 15.7 µs | 16.9 µs | 24.8 µs | 26.8 µs | 0.633× | Loro |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 158 MiB | 158 MiB | 98.2 MiB | 98.2 MiB | 1.6× | Yjs |
| 50 | Memory retained | 37.7 MiB | 43.4 MiB | 18.2 MiB | 20.9 MiB | 2.07× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 7.84 s | 8.08 s | 2.33 s | 2.42 s | 3.36× | Yjs |
| 100 | Throughput | 89 ops/s | 90 ops/s | 300 ops/s | 306 ops/s | 0.297× | Yjs |
| 100 | Delivery p50 | 1.17 s | 1.25 s | 334 ms | 346 ms | 3.48× | Yjs |
| 100 | Delivery p95 | 1.73 s | 1.76 s | 348 ms | 362 ms | 4.97× | Yjs |
| 100 | Delivery p99 | 1.73 s | 1.76 s | 348 ms | 362 ms | 4.97× | Yjs |
| 100 | Time to convergence | 1.68 s | 1.73 s | 336 ms | 351 ms | 5.01× | Yjs |
| 100 | Operation p95 | 15.6 µs | 15.8 µs | 42.1 µs | 42.9 µs | 0.371× | Loro |
| 100 | Bytes on the wire | 13.2 MiB | 13.2 MiB | 6.93 MiB | 6.93 MiB | 1.91× | Yjs |
| 100 | Peak memory | 508 MiB | 508 MiB | 262 MiB | 262 MiB | 1.94× | Yjs |
| 100 | Memory retained | 151 MiB | 163 MiB | 69.8 MiB | 76 MiB | 2.17× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.77 ms | 4.92 ms | 4.35 ms | 4.38 ms | 1.1× |  |
| 2 | Throughput | 5,449 ops/s | 6,259 ops/s | 5,977 ops/s | 6,063 ops/s | 0.912× |  |
| 2 | Delivery p50 | 308 µs | 310 µs | 304 µs | 311 µs | 1.01× |  |
| 2 | Delivery p95 | 506 µs | 533 µs | 539 µs | 544 µs | 0.94× |  |
| 2 | Delivery p99 | 506 µs | 533 µs | 539 µs | 544 µs | 0.94× |  |
| 2 | Time to convergence | 449 µs | 456 µs | 539 µs | 544 µs | 0.833× | Loro |
| 2 | Operation p95 | 64.8 µs | 70.8 µs | 38.6 µs | 39.7 µs | 1.68× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 43.4 MiB | 43.4 MiB | 40 MiB | 40 MiB | 1.08× |  |
| 2 | Memory retained | 216 KiB | 256 KiB | 216 KiB | 232 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 45.8 ms | 46.1 ms | 52.4 ms | 53.5 ms | 0.874× | Loro |
| 10 | Throughput | 2,838 ops/s | 2,839 ops/s | 2,481 ops/s | 2,485 ops/s | 1.14× | Loro |
| 10 | Delivery p50 | 3.28 ms | 3.29 ms | 3.87 ms | 4 ms | 0.849× | Loro |
| 10 | Delivery p95 | 5.92 ms | 6.03 ms | 7.41 ms | 7.44 ms | 0.799× | Loro |
| 10 | Delivery p99 | 5.92 ms | 6.03 ms | 7.41 ms | 7.44 ms | 0.799× | Loro |
| 10 | Time to convergence | 5.92 ms | 6.03 ms | 7.41 ms | 7.44 ms | 0.799× | Loro |
| 10 | Operation p95 | 62.1 µs | 63.1 µs | 45.2 µs | 46.4 µs | 1.37× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 55.7 MiB | 55.7 MiB | 48.2 MiB | 48.2 MiB | 1.16× | Yjs |
| 10 | Memory retained | 4.21 MiB | 4.33 MiB | 2.5 MiB | 3.26 MiB | 1.69× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.16 s | 1.18 s | 1.09 s | 1.11 s | 1.06× |  |
| 50 | Throughput | 558 ops/s | 571 ops/s | 594 ops/s | 606 ops/s | 0.94× |  |
| 50 | Delivery p50 | 86.5 ms | 89.1 ms | 82.3 ms | 83.6 ms | 1.05× |  |
| 50 | Delivery p95 | 218 ms | 218 ms | 170 ms | 172 ms | 1.28× | Yjs |
| 50 | Delivery p99 | 218 ms | 218 ms | 170 ms | 172 ms | 1.28× | Yjs |
| 50 | Time to convergence | 218 ms | 218 ms | 170 ms | 172 ms | 1.28× | Yjs |
| 50 | Operation p95 | 54.3 µs | 54.5 µs | 34.1 µs | 35.7 µs | 1.59× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 286 MiB | 286 MiB | 190 MiB | 190 MiB | 1.51× | Yjs |
| 50 | Memory retained | 82.3 MiB | 88.1 MiB | 47.4 MiB | 51.9 MiB | 1.74× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 70.4 ms | 70.9 ms | 137 ms | 138 ms | 0.513× | Loro |
| 2 | Throughput | 8,518 ops/s | 8,665 ops/s | 4,368 ops/s | 4,773 ops/s | 1.95× | Loro |
| 2 | Delivery p50 | 427 µs | 431 µs | 775 µs | 777 µs | 0.551× | Loro |
| 2 | Delivery p95 | 502 µs | 508 µs | 1.28 ms | 1.39 ms | 0.392× | Loro |
| 2 | Delivery p99 | 537 µs | 566 µs | 1.73 ms | 2.01 ms | 0.311× | Loro |
| 2 | Delivery, first tenth of the rounds | 455 µs | 487 µs | 794 µs | 1.24 ms | 0.572× | Loro |
| 2 | Delivery, last tenth of the rounds | 411 µs | 424 µs | 749 µs | 890 µs | 0.549× | Loro |
| 2 | Time to convergence | 412 µs | 433 µs | 795 µs | 818 µs | 0.518× | Loro |
| 2 | Operation p95 | 12.2 µs | 12.2 µs | 13.4 µs | 13.5 µs | 0.909× |  |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 45.9 MiB | 45.9 MiB | 46.3 MiB | 46.3 MiB | 0.992× |  |
| 2 | Memory retained | 696 KiB | 704 KiB | 1.6 MiB | 1.61 MiB | 0.424× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 2.06 s | 2.09 s | 1.88 s | 1.92 s | 1.1× |  |
| 10 | Throughput | 1,453 ops/s | 1,479 ops/s | 1,597 ops/s | 1,626 ops/s | 0.91× |  |
| 10 | Delivery p50 | 13.4 ms | 13.7 ms | 11.9 ms | 12 ms | 1.12× | Yjs |
| 10 | Delivery p95 | 20.7 ms | 20.9 ms | 13.7 ms | 13.7 ms | 1.51× | Yjs |
| 10 | Delivery p99 | 21.4 ms | 29.1 ms | 14.9 ms | 16.3 ms | 1.44× | Yjs |
| 10 | Delivery, first tenth of the rounds | 7.24 ms | 7.33 ms | 11.6 ms | 11.8 ms | 0.623× | Loro |
| 10 | Delivery, last tenth of the rounds | 20.1 ms | 20.9 ms | 12.2 ms | 12.7 ms | 1.65× | Yjs |
| 10 | Time to convergence | 19.5 ms | 20.4 ms | 12.2 ms | 12.7 ms | 1.6× | Yjs |
| 10 | Operation p95 | 12.7 µs | 12.9 µs | 56.2 µs | 57.9 µs | 0.227× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 141 MiB | 141 MiB | 152 MiB | 152 MiB | 0.925× |  |
| 10 | Memory retained | 32.1 MiB | 36.2 MiB | 34.6 MiB | 39.5 MiB | 0.928× |  |
