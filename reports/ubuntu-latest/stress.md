# Stress, many concurrent consumers: ubuntu-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-27, commit `9a0e4a3`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `9a0e4a3` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 10 min 16 s |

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
| 2 | Measured time | 4.32 ms | 4.37 ms | 6.48 ms | 6.52 ms | 0.668× | Loro |
| 2 | Throughput | 4,626 ops/s | 4,638 ops/s | 3,089 ops/s | 3,105 ops/s | 1.5× | Loro |
| 2 | Delivery p50 | 794 µs | 805 µs | 1.2 ms | 1.2 ms | 0.663× | Loro |
| 2 | Delivery p95 | 848 µs | 866 µs | 1.25 ms | 1.29 ms | 0.678× | Loro |
| 2 | Delivery p99 | 848 µs | 866 µs | 1.25 ms | 1.29 ms | 0.678× | Loro |
| 2 | Time to convergence | 784 µs | 794 µs | 1.18 ms | 1.18 ms | 0.665× | Loro |
| 2 | Operation p95 | 30.8 µs | 30.9 µs | 28.3 µs | 38.2 µs | 1.09× |  |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 42.5 MiB | 42.5 MiB | 39.1 MiB | 39.1 MiB | 1.09× |  |
| 2 | Memory retained | 68 KiB | 88 KiB | 100 KiB | 104 KiB | 0.68× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 47.3 ms | 47.6 ms | 80 ms | 80.3 ms | 0.592× | Loro |
| 10 | Throughput | 2,113 ops/s | 2,115 ops/s | 1,250 ops/s | 1,250 ops/s | 1.69× | Loro |
| 10 | Delivery p50 | 9.21 ms | 9.25 ms | 15.5 ms | 15.6 ms | 0.593× | Loro |
| 10 | Delivery p95 | 9.36 ms | 9.47 ms | 15.8 ms | 15.9 ms | 0.59× | Loro |
| 10 | Delivery p99 | 9.36 ms | 9.47 ms | 15.8 ms | 15.9 ms | 0.59× | Loro |
| 10 | Time to convergence | 9.34 ms | 9.36 ms | 15.5 ms | 15.6 ms | 0.601× | Loro |
| 10 | Operation p95 | 30.2 µs | 31.1 µs | 25.9 µs | 26.1 µs | 1.16× |  |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 46.4 MiB | 46.4 MiB | 42.3 MiB | 42.3 MiB | 1.1× |  |
| 10 | Memory retained | 1.2 MiB | 1.63 MiB | 1.01 MiB | 1.38 MiB | 1.19× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.02 s | 1.02 s | 1.65 s | 1.66 s | 0.619× | Loro |
| 50 | Throughput | 489 ops/s | 490 ops/s | 303 ops/s | 303 ops/s | 1.62× | Loro |
| 50 | Delivery p50 | 213 ms | 214 ms | 327 ms | 327 ms | 0.652× | Loro |
| 50 | Delivery p95 | 234 ms | 234 ms | 329 ms | 341 ms | 0.712× | Loro |
| 50 | Delivery p99 | 234 ms | 234 ms | 329 ms | 341 ms | 0.712× | Loro |
| 50 | Time to convergence | 234 ms | 234 ms | 328 ms | 341 ms | 0.714× | Loro |
| 50 | Operation p95 | 27.1 µs | 27.4 µs | 48.1 µs | 53.4 µs | 0.563× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 132 MiB | 132 MiB | 98.2 MiB | 98.2 MiB | 1.35× | Yjs |
| 50 | Memory retained | 28.9 MiB | 32.5 MiB | 18.7 MiB | 21.3 MiB | 1.54× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 4.77 s | 4.78 s | 6.8 s | 6.8 s | 0.702× | Loro |
| 100 | Throughput | 210 ops/s | 210 ops/s | 147 ops/s | 149 ops/s | 1.42× | Loro |
| 100 | Delivery p50 | 1.01 s | 1.01 s | 1.36 s | 1.36 s | 0.745× | Loro |
| 100 | Delivery p95 | 1.16 s | 1.16 s | 1.37 s | 1.38 s | 0.845× | Loro |
| 100 | Delivery p99 | 1.16 s | 1.16 s | 1.37 s | 1.38 s | 0.845× | Loro |
| 100 | Time to convergence | 1.16 s | 1.16 s | 1.37 s | 1.38 s | 0.845× | Loro |
| 100 | Operation p95 | 24.9 µs | 26.9 µs | 94.1 µs | 95.5 µs | 0.265× | Loro |
| 100 | Bytes on the wire | 9.55 MiB | 9.55 MiB | 1.48 MiB | 1.48 MiB | 6.44× | Yjs |
| 100 | Peak memory | 387 MiB | 387 MiB | 258 MiB | 258 MiB | 1.5× | Yjs |
| 100 | Memory retained | 114 MiB | 123 MiB | 71.1 MiB | 77 MiB | 1.61× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.39 ms | 6.41 ms | 8.01 ms | 8.18 ms | 0.797× | Loro |
| 2 | Throughput | 3,757 ops/s | 3,767 ops/s | 2,996 ops/s | 3,038 ops/s | 1.25× | Loro |
| 2 | Delivery p50 | 833 µs | 837 µs | 1.19 ms | 1.22 ms | 0.699× | Loro |
| 2 | Delivery p95 | 1.31 ms | 1.31 ms | 1.32 ms | 1.33 ms | 0.992× |  |
| 2 | Delivery p99 | 1.31 ms | 1.31 ms | 1.32 ms | 1.33 ms | 0.992× |  |
| 2 | Time to convergence | 1.31 ms | 1.31 ms | 1.32 ms | 1.33 ms | 0.994× |  |
| 2 | Operation p95 | 93.5 µs | 94.7 µs | 76.6 µs | 77.6 µs | 1.22× | Yjs |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 44.2 MiB | 44.2 MiB | 40.3 MiB | 40.3 MiB | 1.1× |  |
| 2 | Memory retained | 252 KiB | 280 KiB | 236 KiB | 240 KiB | 1.07× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 66.8 ms | 67.4 ms | 99.5 ms | 100 ms | 0.672× | Loro |
| 10 | Throughput | 1,797 ops/s | 1,804 ops/s | 1,207 ops/s | 1,211 ops/s | 1.49× | Loro |
| 10 | Delivery p50 | 9.34 ms | 9.4 ms | 15.7 ms | 15.7 ms | 0.596× | Loro |
| 10 | Delivery p95 | 15.4 ms | 15.5 ms | 17.7 ms | 17.9 ms | 0.873× | Loro |
| 10 | Delivery p99 | 15.4 ms | 15.5 ms | 17.7 ms | 17.9 ms | 0.873× | Loro |
| 10 | Time to convergence | 15.4 ms | 15.5 ms | 17.7 ms | 17.9 ms | 0.873× | Loro |
| 10 | Operation p95 | 78.5 µs | 79.7 µs | 64.5 µs | 65.9 µs | 1.22× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 54.9 MiB | 54.9 MiB | 48 MiB | 48 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.48 MiB | 4.21 MiB | 2.49 MiB | 2.94 MiB | 1.4× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.48 s | 1.48 s | 2.05 s | 2.05 s | 0.722× | Loro |
| 50 | Throughput | 405 ops/s | 406 ops/s | 293 ops/s | 293 ops/s | 1.38× | Loro |
| 50 | Delivery p50 | 218 ms | 222 ms | 330 ms | 331 ms | 0.662× | Loro |
| 50 | Delivery p95 | 407 ms | 416 ms | 382 ms | 382 ms | 1.07× |  |
| 50 | Delivery p99 | 407 ms | 416 ms | 382 ms | 382 ms | 1.07× |  |
| 50 | Time to convergence | 407 ms | 416 ms | 382 ms | 382 ms | 1.07× |  |
| 50 | Operation p95 | 80.8 µs | 80.9 µs | 64.7 µs | 64.9 µs | 1.25× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 252 MiB | 252 MiB | 182 MiB | 182 MiB | 1.38× | Yjs |
| 50 | Memory retained | 67.4 MiB | 73.1 MiB | 45 MiB | 48.1 MiB | 1.5× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 6.96 s | 6.99 s | 8.44 s | 8.46 s | 0.825× | Loro |
| 100 | Throughput | 172 ops/s | 173 ops/s | 142 ops/s | 143 ops/s | 1.21× | Loro |
| 100 | Delivery p50 | 1.04 s | 1.04 s | 1.36 s | 1.36 s | 0.763× | Loro |
| 100 | Delivery p95 | 1.98 s | 2 s | 1.64 s | 1.68 s | 1.21× | Yjs |
| 100 | Delivery p99 | 1.98 s | 2 s | 1.64 s | 1.68 s | 1.21× | Yjs |
| 100 | Time to convergence | 1.98 s | 2 s | 1.64 s | 1.68 s | 1.21× | Yjs |
| 100 | Operation p95 | 82.7 µs | 82.7 µs | 67.4 µs | 70.2 µs | 1.23× | Yjs |
| 100 | Bytes on the wire | 15 MiB | 15 MiB | 4.87 MiB | 4.87 MiB | 3.07× | Yjs |
| 100 | Peak memory | 798 MiB | 798 MiB | 564 MiB | 564 MiB | 1.42× | Yjs |
| 100 | Memory retained | 247 MiB | 263 MiB | 169 MiB | 175 MiB | 1.46× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.7 ms | 3.75 ms | 3.19 ms | 3.23 ms | 1.16× | Yjs |
| 2 | Throughput | 2,164 ops/s | 2,185 ops/s | 2,508 ops/s | 2,510 ops/s | 0.863× | Yjs |
| 2 | Delivery p50 | 1.2 ms | 1.22 ms | 1.29 ms | 1.33 ms | 0.928× |  |
| 2 | Delivery p95 | 1.65 ms | 1.69 ms | 1.36 ms | 1.36 ms | 1.22× | Yjs |
| 2 | Delivery p99 | 1.65 ms | 1.69 ms | 1.36 ms | 1.36 ms | 1.22× | Yjs |
| 2 | Time to convergence | 1.2 ms | 1.22 ms | 1.29 ms | 1.33 ms | 0.928× |  |
| 2 | Operation p95 | 216 µs | 246 µs | 83.6 µs | 84.4 µs | 2.58× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 45.8 MiB | 45.8 MiB | 41.7 MiB | 41.7 MiB | 1.1× |  |
| 2 | Memory retained | 488 KiB | 492 KiB | 444 KiB | 452 KiB | 1.1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 38.3 ms | 38.7 ms | 38.1 ms | 38.1 ms | 1.01× |  |
| 10 | Throughput | 1,044 ops/s | 1,073 ops/s | 1,050 ops/s | 1,054 ops/s | 0.994× |  |
| 10 | Delivery p50 | 15.6 ms | 16.3 ms | 17.7 ms | 17.8 ms | 0.881× | Loro |
| 10 | Delivery p95 | 18.7 ms | 19 ms | 17.8 ms | 17.8 ms | 1.05× |  |
| 10 | Delivery p99 | 18.7 ms | 19 ms | 17.8 ms | 17.8 ms | 1.05× |  |
| 10 | Time to convergence | 15.6 ms | 16.3 ms | 17.8 ms | 17.8 ms | 0.88× | Loro |
| 10 | Operation p95 | 126 µs | 128 µs | 81.9 µs | 84.3 µs | 1.54× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 58.5 MiB | 58.5 MiB | 52.4 MiB | 52.4 MiB | 1.12× | Yjs |
| 10 | Memory retained | 4.35 MiB | 4.94 MiB | 3.57 MiB | 4.04 MiB | 1.22× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 684 ms | 698 ms | 778 ms | 780 ms | 0.878× | Loro |
| 50 | Throughput | 293 ops/s | 294 ops/s | 257 ops/s | 257 ops/s | 1.14× | Loro |
| 50 | Delivery p50 | 294 ms | 295 ms | 378 ms | 379 ms | 0.777× | Loro |
| 50 | Delivery p95 | 371 ms | 387 ms | 388 ms | 389 ms | 0.956× |  |
| 50 | Delivery p99 | 371 ms | 387 ms | 388 ms | 389 ms | 0.956× |  |
| 50 | Time to convergence | 371 ms | 387 ms | 388 ms | 389 ms | 0.956× |  |
| 50 | Operation p95 | 116 µs | 117 µs | 86.7 µs | 92 µs | 1.34× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 266 MiB | 266 MiB | 207 MiB | 207 MiB | 1.29× | Yjs |
| 50 | Memory retained | 70.8 MiB | 76.3 MiB | 51.7 MiB | 55.3 MiB | 1.37× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 2.96 s | 2.97 s | 3.12 s | 3.13 s | 0.949× |  |
| 100 | Throughput | 135 ops/s | 135 ops/s | 128 ops/s | 129 ops/s | 1.05× |  |
| 100 | Delivery p50 | 1.18 s | 1.18 s | 1.5 s | 1.52 s | 0.783× | Loro |
| 100 | Delivery p95 | 1.74 s | 1.75 s | 1.59 s | 1.59 s | 1.1× |  |
| 100 | Delivery p99 | 1.74 s | 1.75 s | 1.59 s | 1.59 s | 1.1× |  |
| 100 | Time to convergence | 1.74 s | 1.75 s | 1.59 s | 1.59 s | 1.1× |  |
| 100 | Operation p95 | 113 µs | 117 µs | 94 µs | 99.9 µs | 1.2× | Yjs |
| 100 | Bytes on the wire | 10.7 MiB | 10.7 MiB | 6.54 MiB | 6.54 MiB | 1.63× | Yjs |
| 100 | Peak memory | 871 MiB | 871 MiB | 634 MiB | 634 MiB | 1.37× | Yjs |
| 100 | Memory retained | 265 MiB | 284 MiB | 188 MiB | 196 MiB | 1.41× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.88 ms | 5.91 ms | 2.6 ms | 2.73 ms | 2.26× | Yjs |
| 2 | Throughput | 1,360 ops/s | 1,379 ops/s | 3,073 ops/s | 3,085 ops/s | 0.443× | Yjs |
| 2 | Delivery p50 | 1.06 ms | 1.08 ms | 1.24 ms | 1.28 ms | 0.853× | Loro |
| 2 | Delivery p95 | 4.56 ms | 4.6 ms | 1.27 ms | 1.34 ms | 3.59× | Yjs |
| 2 | Delivery p99 | 4.56 ms | 4.6 ms | 1.27 ms | 1.34 ms | 3.59× | Yjs |
| 2 | Time to convergence | 1.06 ms | 1.08 ms | 1.24 ms | 1.28 ms | 0.853× | Loro |
| 2 | Operation p95 | 113 µs | 124 µs | 19.9 µs | 20.3 µs | 5.66× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 67.3 MiB | 67.3 MiB | 60.8 MiB | 60.8 MiB | 1.11× |  |
| 2 | Memory retained | 3.52 MiB | 3.57 MiB | 3.71 MiB | 3.73 MiB | 0.949× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 45 ms | 45.2 ms | 33 ms | 33.3 ms | 1.36× | Yjs |
| 10 | Throughput | 890 ops/s | 919 ops/s | 1,213 ops/s | 1,217 ops/s | 0.733× | Yjs |
| 10 | Delivery p50 | 10.8 ms | 11.7 ms | 16 ms | 16.3 ms | 0.676× | Loro |
| 10 | Delivery p95 | 32.7 ms | 33.3 ms | 16.5 ms | 16.6 ms | 1.98× | Yjs |
| 10 | Delivery p99 | 32.7 ms | 33.3 ms | 16.5 ms | 16.6 ms | 1.98× | Yjs |
| 10 | Time to convergence | 10.8 ms | 11.7 ms | 16 ms | 16.3 ms | 0.676× | Loro |
| 10 | Operation p95 | 31.4 µs | 33.4 µs | 15.1 µs | 16.9 µs | 2.08× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 116 MiB | 116 MiB | 103 MiB | 103 MiB | 1.13× | Yjs |
| 10 | Memory retained | 18.6 MiB | 18.7 MiB | 17.9 MiB | 18.2 MiB | 1.04× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 460 ms | 461 ms | 597 ms | 601 ms | 0.771× | Loro |
| 50 | Throughput | 434 ops/s | 436 ops/s | 335 ops/s | 337 ops/s | 1.3× | Loro |
| 50 | Delivery p50 | 203 ms | 204 ms | 286 ms | 290 ms | 0.71× | Loro |
| 50 | Delivery p95 | 254 ms | 254 ms | 308 ms | 309 ms | 0.822× | Loro |
| 50 | Delivery p99 | 254 ms | 254 ms | 308 ms | 309 ms | 0.822× | Loro |
| 50 | Time to convergence | 203 ms | 204 ms | 286 ms | 290 ms | 0.71× | Loro |
| 50 | Operation p95 | 25.4 µs | 25.7 µs | 15.6 µs | 16 µs | 1.62× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 372 MiB | 372 MiB | 320 MiB | 320 MiB | 1.16× | Yjs |
| 50 | Memory retained | 96.7 MiB | 100 MiB | 87.1 MiB | 92.4 MiB | 1.11× |  |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.78 s | 1.78 s | 2.05 s | 2.1 s | 0.866× | Loro |
| 100 | Throughput | 225 ops/s | 225 ops/s | 195 ops/s | 196 ops/s | 1.15× | Loro |
| 100 | Delivery p50 | 821 ms | 823 ms | 979 ms | 1.02 s | 0.839× | Loro |
| 100 | Delivery p95 | 949 ms | 953 ms | 1.07 s | 1.08 s | 0.887× | Loro |
| 100 | Delivery p99 | 949 ms | 953 ms | 1.07 s | 1.08 s | 0.887× | Loro |
| 100 | Time to convergence | 949 ms | 953 ms | 979 ms | 1.02 s | 0.969× |  |
| 100 | Operation p95 | 25.9 µs | 27.7 µs | 13.8 µs | 16.5 µs | 1.88× | Yjs |
| 100 | Bytes on the wire | 4.8 MiB | 4.8 MiB | 318 KiB | 318 KiB | 15.4× | Yjs |
| 100 | Peak memory | 741 MiB | 741 MiB | 597 MiB | 597 MiB | 1.24× | Yjs |
| 100 | Memory retained | 213 MiB | 225 MiB | 180 MiB | 185 MiB | 1.19× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.36 ms | 2.37 ms | 3.94 ms | 4 ms | 0.599× | Loro |
| 2 | Throughput | 3,388 ops/s | 3,442 ops/s | 2,029 ops/s | 2,044 ops/s | 1.67× | Loro |
| 2 | Delivery p50 | 845 µs | 847 µs | 1.36 ms | 1.37 ms | 0.62× | Loro |
| 2 | Delivery p95 | 1.22 ms | 1.24 ms | 1.43 ms | 1.46 ms | 0.856× | Loro |
| 2 | Delivery p99 | 1.22 ms | 1.24 ms | 1.43 ms | 1.46 ms | 0.856× | Loro |
| 2 | Time to convergence | 845 µs | 847 µs | 1.36 ms | 1.37 ms | 0.62× | Loro |
| 2 | Operation p95 | 127 µs | 157 µs | 172 µs | 180 µs | 0.739× | Loro |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 44.9 MiB | 44.9 MiB | 41.6 MiB | 41.6 MiB | 1.08× |  |
| 2 | Memory retained | 420 KiB | 452 KiB | 428 KiB | 432 KiB | 0.981× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 21.5 ms | 21.5 ms | – | – | – |  |
| 10 | Throughput | 1,859 ops/s | 1,887 ops/s | – | – | – |  |
| 10 | Delivery p50 | 9.16 ms | 9.22 ms | – | – | – |  |
| 10 | Delivery p95 | 11.5 ms | 11.5 ms | – | – | – |  |
| 10 | Delivery p99 | 11.5 ms | 11.5 ms | – | – | – |  |
| 10 | Time to convergence | 9.16 ms | 9.22 ms | – | – | – |  |
| 10 | Operation p95 | 27.5 µs | 33.6 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 51.7 MiB | 51.7 MiB | – | – | – |  |
| 10 | Memory retained | 2.37 MiB | 2.62 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 353 ms | 356 ms | – | – | – |  |
| 50 | Throughput | 567 ops/s | 568 ops/s | – | – | – |  |
| 50 | Delivery p50 | 155 ms | 158 ms | – | – | – |  |
| 50 | Delivery p95 | 194 ms | 194 ms | – | – | – |  |
| 50 | Delivery p99 | 194 ms | 194 ms | – | – | – |  |
| 50 | Time to convergence | 194 ms | 194 ms | – | – | – |  |
| 50 | Operation p95 | 25.3 µs | 27.1 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 108 MiB | 108 MiB | – | – | – |  |
| 50 | Memory retained | 20.2 MiB | 23.8 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 10 clients did not pass | | | |
| 100 | Measured time | 1.5 s | 1.51 s | – | – | – |  |
| 100 | Throughput | 266 ops/s | 266 ops/s | – | – | – |  |
| 100 | Delivery p50 | 606 ms | 608 ms | – | – | – |  |
| 100 | Delivery p95 | 890 ms | 890 ms | – | – | – |  |
| 100 | Delivery p99 | 890 ms | 890 ms | – | – | – |  |
| 100 | Time to convergence | 890 ms | 890 ms | – | – | – |  |
| 100 | Operation p95 | 25.9 µs | 27.2 µs | – | – | – |  |
| 100 | Bytes on the wire | 4.57 MiB | 4.57 MiB | – | – | – |  |
| 100 | Peak memory | 233 MiB | 233 MiB | – | – | – |  |
| 100 | Memory retained | 60.6 MiB | 70.4 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.99 ms | 8.99 ms | 8.89 ms | 9 ms | 1.01× |  |
| 2 | Throughput | 2,670 ops/s | 2,671 ops/s | 2,700 ops/s | 2,710 ops/s | 0.989× |  |
| 2 | Delivery p50 | 717 µs | 734 µs | 718 µs | 720 µs | 0.999× |  |
| 2 | Delivery p95 | 865 µs | 869 µs | 1.19 ms | 1.19 ms | 0.728× | Loro |
| 2 | Delivery p99 | 865 µs | 869 µs | 1.19 ms | 1.19 ms | 0.728× | Loro |
| 2 | Time to convergence | 808 µs | 832 µs | 1.19 ms | 1.19 ms | 0.68× | Loro |
| 2 | Operation p95 | 96.1 µs | 97 µs | 75.2 µs | 78.3 µs | 1.28× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 44.4 MiB | 44.4 MiB | 40.6 MiB | 40.6 MiB | 1.09× |  |
| 2 | Memory retained | 300 KiB | 332 KiB | 256 KiB | 260 KiB | 1.17× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 98 ms | 98 ms | 99.8 ms | 100 ms | 0.982× |  |
| 10 | Throughput | 1,224 ops/s | 1,234 ops/s | 1,203 ops/s | 1,210 ops/s | 1.02× |  |
| 10 | Delivery p50 | 8.27 ms | 8.33 ms | 8.51 ms | 8.53 ms | 0.972× |  |
| 10 | Delivery p95 | 10.8 ms | 10.9 ms | 16.1 ms | 16.1 ms | 0.675× | Loro |
| 10 | Delivery p99 | 10.8 ms | 10.9 ms | 16.1 ms | 16.1 ms | 0.675× | Loro |
| 10 | Time to convergence | 10.8 ms | 10.9 ms | 16.1 ms | 16.1 ms | 0.675× | Loro |
| 10 | Operation p95 | 105 µs | 109 µs | 79.3 µs | 82.1 µs | 1.33× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 60.4 MiB | 60.4 MiB | 49.4 MiB | 49.4 MiB | 1.22× | Yjs |
| 10 | Memory retained | 5.09 MiB | 6.43 MiB | 2.86 MiB | 3.62 MiB | 1.78× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.4 s | 2.4 s | 1.96 s | 1.96 s | 1.22× | Yjs |
| 50 | Throughput | 250 ops/s | 251 ops/s | 306 ops/s | 308 ops/s | 0.818× | Yjs |
| 50 | Delivery p50 | 222 ms | 222 ms | 158 ms | 159 ms | 1.4× | Yjs |
| 50 | Delivery p95 | 296 ms | 296 ms | 345 ms | 346 ms | 0.857× | Loro |
| 50 | Delivery p99 | 296 ms | 296 ms | 345 ms | 346 ms | 0.857× | Loro |
| 50 | Time to convergence | 296 ms | 296 ms | 345 ms | 346 ms | 0.857× | Loro |
| 50 | Operation p95 | 115 µs | 119 µs | 78.8 µs | 80.3 µs | 1.46× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 376 MiB | 376 MiB | 206 MiB | 206 MiB | 1.83× | Yjs |
| 50 | Memory retained | 112 MiB | 118 MiB | 52.1 MiB | 56.8 MiB | 2.15× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 12.1 s | 12.2 s | 8.34 s | 8.41 s | 1.45× | Yjs |
| 100 | Throughput | 99 ops/s | 99 ops/s | 144 ops/s | 145 ops/s | 0.688× | Yjs |
| 100 | Delivery p50 | 1.11 s | 1.11 s | 662 ms | 667 ms | 1.67× | Yjs |
| 100 | Delivery p95 | 1.7 s | 1.7 s | 1.52 s | 1.55 s | 1.12× | Yjs |
| 100 | Delivery p99 | 1.7 s | 1.7 s | 1.52 s | 1.55 s | 1.12× | Yjs |
| 100 | Time to convergence | 1.7 s | 1.7 s | 1.52 s | 1.55 s | 1.12× | Yjs |
| 100 | Operation p95 | 125 µs | 126 µs | 102 µs | 103 µs | 1.23× | Yjs |
| 100 | Bytes on the wire | 19.7 MiB | 19.7 MiB | 6.87 MiB | 6.87 MiB | 2.87× | Yjs |
| 100 | Peak memory | 1.32 GiB | 1.32 GiB | 656 MiB | 656 MiB | 2.06× | Yjs |
| 100 | Memory retained | 430 MiB | 446 MiB | 199 MiB | 210 MiB | 2.15× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 12.4 ms | 12.4 ms | – | – | – |  |
| 2 | Throughput | 2,913 ops/s | 2,915 ops/s | – | – | – |  |
| 2 | Delivery p50 | 605 µs | 610 µs | – | – | – |  |
| 2 | Delivery p95 | 835 µs | 849 µs | – | – | – |  |
| 2 | Delivery p99 | 835 µs | 849 µs | – | – | – |  |
| 2 | Time to convergence | 788 µs | 802 µs | – | – | – |  |
| 2 | Operation p95 | 98.7 µs | 112 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 44.3 MiB | 44.3 MiB | – | – | – |  |
| 2 | Memory retained | 324 KiB | 356 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 134 ms | 134 ms | – | – | – |  |
| 10 | Throughput | 1,347 ops/s | 1,353 ops/s | – | – | – |  |
| 10 | Delivery p50 | 7.34 ms | 7.35 ms | – | – | – |  |
| 10 | Delivery p95 | 12 ms | 12.1 ms | – | – | – |  |
| 10 | Delivery p99 | 12 ms | 12.1 ms | – | – | – |  |
| 10 | Time to convergence | 12 ms | 12.1 ms | – | – | – |  |
| 10 | Operation p95 | 96.3 µs | 96.7 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 60 MiB | 60 MiB | – | – | – |  |
| 10 | Memory retained | 5.18 MiB | 5.99 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 3.42 s | 3.44 s | – | – | – |  |
| 50 | Throughput | 263 ops/s | 265 ops/s | – | – | – |  |
| 50 | Delivery p50 | 191 ms | 193 ms | – | – | – |  |
| 50 | Delivery p95 | 350 ms | 364 ms | – | – | – |  |
| 50 | Delivery p99 | 350 ms | 364 ms | – | – | – |  |
| 50 | Time to convergence | 350 ms | 364 ms | – | – | – |  |
| 50 | Operation p95 | 96.5 µs | 96.6 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 384 MiB | 384 MiB | – | – | – |  |
| 50 | Memory retained | 117 MiB | 117 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 2 clients did not pass | | | |
| 100 | Measured time | 18.3 s | 18.4 s | – | – | – |  |
| 100 | Throughput | 98 ops/s | 98 ops/s | – | – | – |  |
| 100 | Delivery p50 | 972 ms | 982 ms | – | – | – |  |
| 100 | Delivery p95 | 2.1 s | 2.11 s | – | – | – |  |
| 100 | Delivery p99 | 2.1 s | 2.11 s | – | – | – |  |
| 100 | Time to convergence | 2.1 s | 2.11 s | – | – | – |  |
| 100 | Operation p95 | 99.6 µs | 99.9 µs | – | – | – |  |
| 100 | Bytes on the wire | 24.2 MiB | 24.2 MiB | – | – | – |  |
| 100 | Peak memory | 1.35 GiB | 1.35 GiB | – | – | – |  |
| 100 | Memory retained | 440 MiB | 457 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 18.2 ms | 18.3 ms | 22.8 ms | 23 ms | 0.8× | Loro |
| 2 | Throughput | 3,731 ops/s | 3,739 ops/s | 2,985 ops/s | 2,986 ops/s | 1.25× | Loro |
| 2 | Delivery p50 | 752 µs | 771 µs | 742 µs | 753 µs | 1.01× |  |
| 2 | Delivery p95 | 941 µs | 943 µs | 1.31 ms | 1.32 ms | 0.716× | Loro |
| 2 | Delivery p99 | 941 µs | 943 µs | 1.31 ms | 1.32 ms | 0.716× | Loro |
| 2 | Time to convergence | 771 µs | 805 µs | 1.19 ms | 1.23 ms | 0.649× | Loro |
| 2 | Operation p95 | 88.5 µs | 94.4 µs | 74 µs | 76.3 µs | 1.2× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 44.8 MiB | 44.8 MiB | 41 MiB | 41 MiB | 1.09× |  |
| 2 | Memory retained | 480 KiB | 496 KiB | 516 KiB | 528 KiB | 0.93× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 174 ms | 176 ms | 199 ms | 199 ms | 0.876× | Loro |
| 10 | Throughput | 1,952 ops/s | 1,956 ops/s | 1,710 ops/s | 1,713 ops/s | 1.14× | Loro |
| 10 | Delivery p50 | 5.66 ms | 5.67 ms | 8.54 ms | 8.61 ms | 0.663× | Loro |
| 10 | Delivery p95 | 12.8 ms | 13.2 ms | 16.2 ms | 16.3 ms | 0.79× | Loro |
| 10 | Delivery p99 | 12.8 ms | 13.2 ms | 16.2 ms | 16.3 ms | 0.79× | Loro |
| 10 | Time to convergence | 12.8 ms | 13.2 ms | 16.1 ms | 16.1 ms | 0.798× | Loro |
| 10 | Operation p95 | 81.6 µs | 81.9 µs | 62.9 µs | 63.5 µs | 1.3× | Yjs |
| 10 | Bytes on the wire | 342 KiB | 342 KiB | 131 KiB | 131 KiB | 2.61× | Yjs |
| 10 | Peak memory | 65.7 MiB | 65.7 MiB | 54.7 MiB | 54.7 MiB | 1.2× | Yjs |
| 10 | Memory retained | 6.57 MiB | 8.45 MiB | 4.69 MiB | 5.16 MiB | 1.4× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.71 s | 3.71 s | 3.51 s | 3.56 s | 1.06× |  |
| 50 | Throughput | 459 ops/s | 461 ops/s | 484 ops/s | 486 ops/s | 0.947× |  |
| 50 | Delivery p50 | 132 ms | 132 ms | 150 ms | 157 ms | 0.877× | Loro |
| 50 | Delivery p95 | 285 ms | 286 ms | 340 ms | 342 ms | 0.84× | Loro |
| 50 | Delivery p99 | 285 ms | 286 ms | 340 ms | 342 ms | 0.84× | Loro |
| 50 | Time to convergence | 285 ms | 286 ms | 340 ms | 342 ms | 0.84× | Loro |
| 50 | Operation p95 | 90.5 µs | 94.5 µs | 69.6 µs | 71.1 µs | 1.3× | Yjs |
| 50 | Bytes on the wire | 6.84 MiB | 6.84 MiB | 2.68 MiB | 2.68 MiB | 2.55× | Yjs |
| 50 | Peak memory | 493 MiB | 493 MiB | 316 MiB | 316 MiB | 1.56× | Yjs |
| 50 | Memory retained | 150 MiB | 159 MiB | 89.2 MiB | 92.6 MiB | 1.69× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 26.5 ms | 27.5 ms | 26.3 ms | 26.4 ms | 1.01× |  |
| 2 | Throughput | 528 ops/s | 529 ops/s | 532 ops/s | 532 ops/s | 0.992× |  |
| 2 | Delivery p50 | 546 µs | 550 µs | 688 µs | 703 µs | 0.793× | Loro |
| 2 | Delivery p95 | 22.9 ms | 23.9 ms | 21.9 ms | 21.9 ms | 1.05× |  |
| 2 | Delivery p99 | 22.9 ms | 23.9 ms | 21.9 ms | 21.9 ms | 1.05× |  |
| 2 | Time to convergence | 22.9 ms | 23.9 ms | 21.9 ms | 21.9 ms | 1.05× |  |
| 2 | Operation p95 | 44.1 µs | 51.2 µs | 30 µs | 30.1 µs | 1.47× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 42.8 MiB | 42.8 MiB | 39.3 MiB | 39.3 MiB | 1.09× |  |
| 2 | Memory retained | 44 KiB | 52 KiB | 104 KiB | 112 KiB | 0.423× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 54.2 ms | 54.5 ms | 59.2 ms | 59.4 ms | 0.917× |  |
| 10 | Throughput | 1,290 ops/s | 1,301 ops/s | 1,183 ops/s | 1,191 ops/s | 1.09× |  |
| 10 | Delivery p50 | 6.71 ms | 7.08 ms | 8.14 ms | 8.19 ms | 0.824× | Loro |
| 10 | Delivery p95 | 10.7 ms | 10.9 ms | 8.73 ms | 8.8 ms | 1.22× | Yjs |
| 10 | Delivery p99 | 10.7 ms | 10.9 ms | 8.73 ms | 8.8 ms | 1.22× | Yjs |
| 10 | Time to convergence | 6.71 ms | 6.86 ms | 8.14 ms | 8.14 ms | 0.824× | Loro |
| 10 | Operation p95 | 34.6 µs | 36.3 µs | 30 µs | 32.3 µs | 1.15× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 48.1 MiB | 48.1 MiB | 42.5 MiB | 42.5 MiB | 1.13× | Yjs |
| 10 | Memory retained | 1.75 MiB | 1.91 MiB | 972 KiB | 1.41 MiB | 1.84× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.45 s | 2.45 s | 1.19 s | 1.2 s | 2.05× | Yjs |
| 50 | Throughput | 143 ops/s | 144 ops/s | 293 ops/s | 294 ops/s | 0.487× | Yjs |
| 50 | Delivery p50 | 342 ms | 343 ms | 170 ms | 171 ms | 2.01× | Yjs |
| 50 | Delivery p95 | 551 ms | 612 ms | 170 ms | 172 ms | 3.23× | Yjs |
| 50 | Delivery p99 | 551 ms | 612 ms | 170 ms | 172 ms | 3.23× | Yjs |
| 50 | Time to convergence | 551 ms | 612 ms | 168 ms | 170 ms | 3.28× | Yjs |
| 50 | Operation p95 | 32.5 µs | 34 µs | 36.4 µs | 36.5 µs | 0.892× | Loro |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 159 MiB | 159 MiB | 98.1 MiB | 98.1 MiB | 1.62× | Yjs |
| 50 | Memory retained | 39.9 MiB | 42.4 MiB | 18.2 MiB | 20.9 MiB | 2.19× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 12.2 s | 12.2 s | 4.87 s | 4.88 s | 2.49× | Yjs |
| 100 | Throughput | 58 ops/s | 58 ops/s | 144 ops/s | 144 ops/s | 0.401× | Yjs |
| 100 | Delivery p50 | 1.83 s | 1.84 s | 695 ms | 699 ms | 2.64× | Yjs |
| 100 | Delivery p95 | 2.65 s | 2.68 s | 709 ms | 710 ms | 3.74× | Yjs |
| 100 | Delivery p99 | 2.65 s | 2.68 s | 709 ms | 710 ms | 3.74× | Yjs |
| 100 | Time to convergence | 2.65 s | 2.68 s | 695 ms | 699 ms | 3.82× | Yjs |
| 100 | Operation p95 | 33.7 µs | 34.1 µs | 54 µs | 55.1 µs | 0.624× | Loro |
| 100 | Bytes on the wire | 13.2 MiB | 13.2 MiB | 6.93 MiB | 6.93 MiB | 1.91× | Yjs |
| 100 | Peak memory | 502 MiB | 502 MiB | 262 MiB | 262 MiB | 1.92× | Yjs |
| 100 | Memory retained | 146 MiB | 163 MiB | 69.9 MiB | 75.9 MiB | 2.09× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.29 ms | 8.32 ms | 9.62 ms | 9.66 ms | 0.862× | Loro |
| 2 | Throughput | 3,136 ops/s | 3,156 ops/s | 2,703 ops/s | 2,784 ops/s | 1.16× | Loro |
| 2 | Delivery p50 | 561 µs | 566 µs | 684 µs | 688 µs | 0.82× | Loro |
| 2 | Delivery p95 | 795 µs | 805 µs | 1.18 ms | 1.18 ms | 0.676× | Loro |
| 2 | Delivery p99 | 795 µs | 805 µs | 1.18 ms | 1.18 ms | 0.676× | Loro |
| 2 | Time to convergence | 795 µs | 805 µs | 1.18 ms | 1.18 ms | 0.676× | Loro |
| 2 | Operation p95 | 91.4 µs | 91.5 µs | 72 µs | 73.2 µs | 1.27× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 43.8 MiB | 43.8 MiB | 40.2 MiB | 40.2 MiB | 1.09× |  |
| 2 | Memory retained | 216 KiB | 260 KiB | 224 KiB | 228 KiB | 0.964× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 86 ms | 88.1 ms | 111 ms | 112 ms | 0.774× | Loro |
| 10 | Throughput | 1,512 ops/s | 1,531 ops/s | 1,170 ops/s | 1,173 ops/s | 1.29× | Loro |
| 10 | Delivery p50 | 6.2 ms | 6.69 ms | 8.27 ms | 8.3 ms | 0.749× | Loro |
| 10 | Delivery p95 | 10.3 ms | 10.6 ms | 15.8 ms | 15.9 ms | 0.653× | Loro |
| 10 | Delivery p99 | 10.3 ms | 10.6 ms | 15.8 ms | 15.9 ms | 0.653× | Loro |
| 10 | Time to convergence | 10.3 ms | 10.6 ms | 15.8 ms | 15.9 ms | 0.653× | Loro |
| 10 | Operation p95 | 96.9 µs | 98.4 µs | 73.7 µs | 77.2 µs | 1.32× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 55.8 MiB | 55.8 MiB | 48.2 MiB | 48.2 MiB | 1.16× | Yjs |
| 10 | Memory retained | 4.21 MiB | 4.33 MiB | 2.51 MiB | 3.27 MiB | 1.68× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.87 s | 1.88 s | 2.33 s | 2.34 s | 0.801× | Loro |
| 50 | Throughput | 348 ops/s | 348 ops/s | 278 ops/s | 279 ops/s | 1.25× | Loro |
| 50 | Delivery p50 | 134 ms | 135 ms | 179 ms | 179 ms | 0.749× | Loro |
| 50 | Delivery p95 | 344 ms | 349 ms | 345 ms | 346 ms | 0.998× |  |
| 50 | Delivery p99 | 344 ms | 349 ms | 345 ms | 346 ms | 0.998× |  |
| 50 | Time to convergence | 344 ms | 349 ms | 345 ms | 346 ms | 0.998× |  |
| 50 | Operation p95 | 102 µs | 106 µs | 74 µs | 74.7 µs | 1.38× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 274 MiB | 274 MiB | 190 MiB | 190 MiB | 1.44× | Yjs |
| 50 | Memory retained | 70.2 MiB | 87.9 MiB | 47.5 MiB | 51.9 MiB | 1.48× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 151 ms | 152 ms | 285 ms | 295 ms | 0.532× | Loro |
| 2 | Throughput | 3,962 ops/s | 3,967 ops/s | 2,109 ops/s | 2,119 ops/s | 1.88× | Loro |
| 2 | Delivery p50 | 918 µs | 920 µs | 1.72 ms | 1.8 ms | 0.535× | Loro |
| 2 | Delivery p95 | 1.06 ms | 1.07 ms | 2.2 ms | 2.3 ms | 0.481× | Loro |
| 2 | Delivery p99 | 1.08 ms | 1.12 ms | 2.28 ms | 2.38 ms | 0.474× | Loro |
| 2 | Delivery, first tenth of the rounds | 968 µs | 993 µs | 1.73 ms | 1.83 ms | 0.559× | Loro |
| 2 | Delivery, last tenth of the rounds | 895 µs | 900 µs | 1.69 ms | 1.71 ms | 0.528× | Loro |
| 2 | Time to convergence | 936 µs | 938 µs | 1.73 ms | 1.77 ms | 0.54× | Loro |
| 2 | Operation p95 | 24.5 µs | 24.5 µs | 27.8 µs | 32 µs | 0.883× | Loro |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 46 MiB | 46 MiB | 46.4 MiB | 46.4 MiB | 0.991× |  |
| 2 | Memory retained | 684 KiB | 712 KiB | 1.61 MiB | 1.61 MiB | 0.416× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 3.35 s | 3.35 s | 3.78 s | 3.79 s | 0.885× | Loro |
| 10 | Throughput | 896 ops/s | 897 ops/s | 793 ops/s | 796 ops/s | 1.13× | Loro |
| 10 | Delivery p50 | 21.8 ms | 22.2 ms | 24.3 ms | 24.4 ms | 0.899× | Loro |
| 10 | Delivery p95 | 31.4 ms | 31.6 ms | 27.1 ms | 27.4 ms | 1.16× | Yjs |
| 10 | Delivery p99 | 32.4 ms | 32.5 ms | 27.8 ms | 28 ms | 1.17× | Yjs |
| 10 | Delivery, first tenth of the rounds | 13.2 ms | 13.3 ms | 24 ms | 24.1 ms | 0.551× | Loro |
| 10 | Delivery, last tenth of the rounds | 31.3 ms | 31.6 ms | 24.4 ms | 24.4 ms | 1.28× | Yjs |
| 10 | Time to convergence | 32.4 ms | 32.5 ms | 24.4 ms | 24.4 ms | 1.33× | Yjs |
| 10 | Operation p95 | 25.3 µs | 25.4 µs | 52.3 µs | 54.3 µs | 0.484× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 147 MiB | 147 MiB | 153 MiB | 153 MiB | 0.965× |  |
| 10 | Memory retained | 35.7 MiB | 39.6 MiB | 34.9 MiB | 39.4 MiB | 1.02× |  |
