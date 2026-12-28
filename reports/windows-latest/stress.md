# Stress, many concurrent consumers: windows-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `3675aa0`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `3675aa0` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 2 min 53 s |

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
| 2 | Measured time | 2.83 ms | 2.84 ms | 3.45 ms | 3.47 ms | 0.82× | Loro |
| 2 | Throughput | 7,064 ops/s | 7,166 ops/s | 5,790 ops/s | 5,891 ops/s | 1.22× | Loro |
| 2 | Delivery p50 | 488 µs | 499 µs | 639 µs | 655 µs | 0.764× | Loro |
| 2 | Delivery p95 | 590 µs | 596 µs | 674 µs | 692 µs | 0.876× | Loro |
| 2 | Delivery p99 | 590 µs | 596 µs | 674 µs | 692 µs | 0.876× | Loro |
| 2 | Time to convergence | 481 µs | 499 µs | 639 µs | 645 µs | 0.752× | Loro |
| 2 | Operation p95 | 27.3 µs | 38.1 µs | 12.7 µs | 13.7 µs | 2.15× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 39.2 MiB | 39.2 MiB | 37.6 MiB | 37.6 MiB | 1.04× |  |
| 2 | Memory retained | 56 KiB | 76 KiB | 80 KiB | 104 KiB | 0.7× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 28.8 ms | 29.4 ms | 47.6 ms | 48 ms | 0.606× | Loro |
| 10 | Throughput | 3,468 ops/s | 3,635 ops/s | 2,103 ops/s | 2,110 ops/s | 1.65× | Loro |
| 10 | Delivery p50 | 5.45 ms | 5.62 ms | 9.24 ms | 9.34 ms | 0.59× | Loro |
| 10 | Delivery p95 | 5.74 ms | 5.91 ms | 9.54 ms | 9.57 ms | 0.602× | Loro |
| 10 | Delivery p99 | 5.74 ms | 5.91 ms | 9.54 ms | 9.57 ms | 0.602× | Loro |
| 10 | Time to convergence | 5.63 ms | 5.67 ms | 9.24 ms | 9.31 ms | 0.609× | Loro |
| 10 | Operation p95 | 32.9 µs | 34.6 µs | 16.6 µs | 18.2 µs | 1.98× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 45.8 MiB | 45.8 MiB | 42.2 MiB | 42.2 MiB | 1.08× |  |
| 10 | Memory retained | 2.76 MiB | 3.34 MiB | 2.12 MiB | 2.45 MiB | 1.3× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 637 ms | 660 ms | 1.17 s | 1.22 s | 0.542× | Loro |
| 50 | Throughput | 785 ops/s | 799 ops/s | 426 ops/s | 484 ops/s | 1.85× | Loro |
| 50 | Delivery p50 | 130 ms | 132 ms | 230 ms | 248 ms | 0.566× | Loro |
| 50 | Delivery p95 | 141 ms | 152 ms | 255 ms | 259 ms | 0.554× | Loro |
| 50 | Delivery p99 | 141 ms | 152 ms | 255 ms | 259 ms | 0.554× | Loro |
| 50 | Time to convergence | 139 ms | 141 ms | 240 ms | 255 ms | 0.582× | Loro |
| 50 | Operation p95 | 18.9 µs | 20.3 µs | 58.7 µs | 59.6 µs | 0.322× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 137 MiB | 137 MiB | 104 MiB | 104 MiB | 1.32× | Yjs |
| 50 | Memory retained | 38 MiB | 39.7 MiB | 25.5 MiB | 28 MiB | 1.49× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.13 ms | 4.15 ms | 4.54 ms | 4.66 ms | 0.911× |  |
| 2 | Throughput | 5,805 ops/s | 5,884 ops/s | 5,290 ops/s | 5,415 ops/s | 1.1× |  |
| 2 | Delivery p50 | 507 µs | 532 µs | 651 µs | 690 µs | 0.779× | Loro |
| 2 | Delivery p95 | 964 µs | 970 µs | 765 µs | 776 µs | 1.26× | Yjs |
| 2 | Delivery p99 | 964 µs | 970 µs | 765 µs | 776 µs | 1.26× | Yjs |
| 2 | Time to convergence | 964 µs | 970 µs | 765 µs | 776 µs | 1.26× | Yjs |
| 2 | Operation p95 | 48.1 µs | 51.2 µs | 34.3 µs | 59.7 µs | 1.4× |  |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 41.9 MiB | 41.9 MiB | 38.9 MiB | 38.9 MiB | 1.08× |  |
| 2 | Memory retained | 316 KiB | 356 KiB | 240 KiB | 352 KiB | 1.32× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 47.8 ms | 54.8 ms | 65.2 ms | 65.7 ms | 0.734× | Loro |
| 10 | Throughput | 2,510 ops/s | 2,554 ops/s | 1,842 ops/s | 1,961 ops/s | 1.36× | Loro |
| 10 | Delivery p50 | 6.56 ms | 6.78 ms | 9.81 ms | 10.1 ms | 0.668× | Loro |
| 10 | Delivery p95 | 12 ms | 13.6 ms | 12.6 ms | 13.1 ms | 0.953× |  |
| 10 | Delivery p99 | 12 ms | 13.6 ms | 12.6 ms | 13.1 ms | 0.953× |  |
| 10 | Time to convergence | 12 ms | 13.6 ms | 11 ms | 11.5 ms | 1.09× |  |
| 10 | Operation p95 | 54.4 µs | 58.7 µs | 29.4 µs | 31.4 µs | 1.85× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 54.7 MiB | 54.7 MiB | 48.2 MiB | 48.2 MiB | 1.13× | Yjs |
| 10 | Memory retained | 5.29 MiB | 5.88 MiB | 3.73 MiB | 4.46 MiB | 1.42× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 954 ms | 970 ms | 1.73 s | 1.79 s | 0.551× | Loro |
| 50 | Throughput | 629 ops/s | 646 ops/s | 347 ops/s | 381 ops/s | 1.81× | Loro |
| 50 | Delivery p50 | 136 ms | 141 ms | 247 ms | 273 ms | 0.553× | Loro |
| 50 | Delivery p95 | 286 ms | 287 ms | 343 ms | 394 ms | 0.836× | Loro |
| 50 | Delivery p99 | 286 ms | 287 ms | 343 ms | 394 ms | 0.836× | Loro |
| 50 | Time to convergence | 286 ms | 287 ms | 343 ms | 349 ms | 0.836× | Loro |
| 50 | Operation p95 | 44 µs | 44.5 µs | 32.1 µs | 35.6 µs | 1.37× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 262 MiB | 262 MiB | 189 MiB | 189 MiB | 1.38× | Yjs |
| 50 | Memory retained | 73.7 MiB | 83.6 MiB | 50.2 MiB | 56.3 MiB | 1.47× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.5 ms | 2.56 ms | 1.92 ms | 2.27 ms | 1.3× | Yjs |
| 2 | Throughput | 3,202 ops/s | 3,244 ops/s | 4,176 ops/s | 4,312 ops/s | 0.767× | Yjs |
| 2 | Delivery p50 | 899 µs | 910 µs | 767 µs | 834 µs | 1.17× | Yjs |
| 2 | Delivery p95 | 1.17 ms | 1.18 ms | 842 µs | 1.08 ms | 1.39× | Yjs |
| 2 | Delivery p99 | 1.17 ms | 1.18 ms | 842 µs | 1.08 ms | 1.39× | Yjs |
| 2 | Time to convergence | 899 µs | 910 µs | 785 µs | 834 µs | 1.15× | Yjs |
| 2 | Operation p95 | 164 µs | 176 µs | 79.7 µs | 86.5 µs | 2.06× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 43.8 MiB | 43.8 MiB | 41 MiB | 41 MiB | 1.07× |  |
| 2 | Memory retained | 652 KiB | 676 KiB | 684 KiB | 712 KiB | 0.953× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 26.7 ms | 29 ms | 22.3 ms | 22.6 ms | 1.2× | Yjs |
| 10 | Throughput | 1,497 ops/s | 1,562 ops/s | 1,794 ops/s | 1,798 ops/s | 0.834× | Yjs |
| 10 | Delivery p50 | 11.6 ms | 11.7 ms | 10.4 ms | 10.6 ms | 1.11× | Yjs |
| 10 | Delivery p95 | 12.7 ms | 15.4 ms | 10.8 ms | 10.8 ms | 1.18× | Yjs |
| 10 | Delivery p99 | 12.7 ms | 15.4 ms | 10.8 ms | 10.8 ms | 1.18× | Yjs |
| 10 | Time to convergence | 12 ms | 15.4 ms | 10.6 ms | 10.8 ms | 1.14× | Yjs |
| 10 | Operation p95 | 101 µs | 123 µs | 53.9 µs | 68.7 µs | 1.88× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 58.8 MiB | 58.8 MiB | 52.7 MiB | 52.7 MiB | 1.12× | Yjs |
| 10 | Memory retained | 6.4 MiB | 7.08 MiB | 5.59 MiB | 5.72 MiB | 1.14× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 530 ms | 535 ms | 580 ms | 666 ms | 0.913× |  |
| 50 | Throughput | 378 ops/s | 385 ops/s | 345 ops/s | 387 ops/s | 1.1× |  |
| 50 | Delivery p50 | 230 ms | 242 ms | 263 ms | 299 ms | 0.873× | Loro |
| 50 | Delivery p95 | 284 ms | 290 ms | 310 ms | 360 ms | 0.915× |  |
| 50 | Delivery p99 | 284 ms | 290 ms | 310 ms | 360 ms | 0.915× |  |
| 50 | Time to convergence | 284 ms | 290 ms | 310 ms | 360 ms | 0.915× |  |
| 50 | Operation p95 | 73.7 µs | 90.2 µs | 47.6 µs | 48 µs | 1.55× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 277 MiB | 277 MiB | 212 MiB | 212 MiB | 1.3× | Yjs |
| 50 | Memory retained | 78.5 MiB | 87 MiB | 56 MiB | 62.9 MiB | 1.4× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.6 ms | 6.71 ms | 2.09 ms | 2.18 ms | 3.16× | Yjs |
| 2 | Throughput | 1,212 ops/s | 1,234 ops/s | 3,827 ops/s | 4,091 ops/s | 0.317× | Yjs |
| 2 | Delivery p50 | 1.3 ms | 1.31 ms | 835 µs | 847 µs | 1.55× | Yjs |
| 2 | Delivery p95 | 5.02 ms | 5.05 ms | 1.15 ms | 1.23 ms | 4.38× | Yjs |
| 2 | Delivery p99 | 5.02 ms | 5.05 ms | 1.15 ms | 1.23 ms | 4.38× | Yjs |
| 2 | Time to convergence | 1.3 ms | 1.31 ms | 835 µs | 847 µs | 1.55× | Yjs |
| 2 | Operation p95 | 109 µs | 187 µs | 28.8 µs | 31.5 µs | 3.78× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 66.5 MiB | 66.5 MiB | 60.5 MiB | 60.5 MiB | 1.1× |  |
| 2 | Memory retained | 6.42 MiB | 6.43 MiB | 5.49 MiB | 5.97 MiB | 1.17× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 35.9 ms | 39 ms | 23.2 ms | 26.1 ms | 1.54× | Yjs |
| 10 | Throughput | 1,116 ops/s | 1,170 ops/s | 1,721 ops/s | 1,833 ops/s | 0.648× | Yjs |
| 10 | Delivery p50 | 9.21 ms | 9.34 ms | 10.5 ms | 12.5 ms | 0.876× | Loro |
| 10 | Delivery p95 | 25.7 ms | 28.8 ms | 12.3 ms | 13 ms | 2.09× | Yjs |
| 10 | Delivery p99 | 25.7 ms | 28.8 ms | 12.3 ms | 13 ms | 2.09× | Yjs |
| 10 | Time to convergence | 9.21 ms | 9.34 ms | 10.5 ms | 12.5 ms | 0.876× | Loro |
| 10 | Operation p95 | 42.1 µs | 58.9 µs | 14.2 µs | 17 µs | 2.96× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 117 MiB | 117 MiB | 105 MiB | 105 MiB | 1.11× | Yjs |
| 10 | Memory retained | 20.5 MiB | 21.5 MiB | 20.9 MiB | 21.6 MiB | 0.982× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 323 ms | 328 ms | 573 ms | 591 ms | 0.563× | Loro |
| 50 | Throughput | 620 ops/s | 627 ops/s | 349 ops/s | 379 ops/s | 1.78× | Loro |
| 50 | Delivery p50 | 137 ms | 137 ms | 275 ms | 290 ms | 0.497× | Loro |
| 50 | Delivery p95 | 184 ms | 187 ms | 296 ms | 299 ms | 0.621× | Loro |
| 50 | Delivery p99 | 184 ms | 187 ms | 296 ms | 299 ms | 0.621× | Loro |
| 50 | Time to convergence | 137 ms | 137 ms | 275 ms | 290 ms | 0.497× | Loro |
| 50 | Operation p95 | 27.3 µs | 29.3 µs | 12.6 µs | 12.7 µs | 2.17× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 380 MiB | 380 MiB | 333 MiB | 333 MiB | 1.14× | Yjs |
| 50 | Memory retained | 98 MiB | 110 MiB | 97.6 MiB | 102 MiB | 1× |  |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.5 ms | 1.5 ms | 2.38 ms | 2.39 ms | 0.632× | Loro |
| 2 | Throughput | 5,322 ops/s | 5,724 ops/s | 3,364 ops/s | 3,389 ops/s | 1.58× | Loro |
| 2 | Delivery p50 | 554 µs | 611 µs | 813 µs | 872 µs | 0.682× | Loro |
| 2 | Delivery p95 | 712 µs | 764 µs | 905 µs | 944 µs | 0.786× | Loro |
| 2 | Delivery p99 | 712 µs | 764 µs | 905 µs | 944 µs | 0.786× | Loro |
| 2 | Time to convergence | 554 µs | 611 µs | 813 µs | 889 µs | 0.682× | Loro |
| 2 | Operation p95 | 74.3 µs | 76.5 µs | 126 µs | 128 µs | 0.59× | Loro |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 43 MiB | 43 MiB | 40.9 MiB | 40.9 MiB | 1.05× |  |
| 2 | Memory retained | 588 KiB | 616 KiB | 640 KiB | 860 KiB | 0.919× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 12.9 ms | 14 ms | – | – | – |  |
| 10 | Throughput | 3,092 ops/s | 3,168 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.98 ms | 6.09 ms | – | – | – |  |
| 10 | Delivery p95 | 6.24 ms | 7.14 ms | – | – | – |  |
| 10 | Delivery p99 | 6.24 ms | 7.14 ms | – | – | – |  |
| 10 | Time to convergence | 5.98 ms | 6.09 ms | – | – | – |  |
| 10 | Operation p95 | 27.1 µs | 29.9 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 51.2 MiB | 51.2 MiB | – | – | – |  |
| 10 | Memory retained | 3.89 MiB | 4.54 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 222 ms | 225 ms | – | – | – |  |
| 50 | Throughput | 900 ops/s | 908 ops/s | – | – | – |  |
| 50 | Delivery p50 | 98.7 ms | 99 ms | – | – | – |  |
| 50 | Delivery p95 | 121 ms | 123 ms | – | – | – |  |
| 50 | Delivery p99 | 121 ms | 123 ms | – | – | – |  |
| 50 | Time to convergence | 121 ms | 123 ms | – | – | – |  |
| 50 | Operation p95 | 21.2 µs | 22.4 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 120 MiB | 120 MiB | – | – | – |  |
| 50 | Memory retained | 27.3 MiB | 34 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6 ms | 6.06 ms | 5.11 ms | 6.41 ms | 1.17× |  |
| 2 | Throughput | 3,999 ops/s | 4,039 ops/s | 4,694 ops/s | 4,722 ops/s | 0.852× |  |
| 2 | Delivery p50 | 473 µs | 483 µs | 412 µs | 500 µs | 1.15× |  |
| 2 | Delivery p95 | 624 µs | 628 µs | 701 µs | 739 µs | 0.89× | Loro |
| 2 | Delivery p99 | 624 µs | 628 µs | 701 µs | 739 µs | 0.89× | Loro |
| 2 | Time to convergence | 536 µs | 557 µs | 701 µs | 739 µs | 0.765× | Loro |
| 2 | Operation p95 | 90.4 µs | 90.8 µs | 54.7 µs | 64.6 µs | 1.65× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 42.9 MiB | 42.9 MiB | 38.9 MiB | 38.9 MiB | 1.1× |  |
| 2 | Memory retained | 604 KiB | 992 KiB | 364 KiB | 368 KiB | 1.66× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 73.7 ms | 82.5 ms | 60.1 ms | 61.2 ms | 1.23× | Yjs |
| 10 | Throughput | 1,627 ops/s | 1,671 ops/s | 1,997 ops/s | 2,032 ops/s | 0.815× | Yjs |
| 10 | Delivery p50 | 6.18 ms | 7.19 ms | 5.12 ms | 5.22 ms | 1.21× | Yjs |
| 10 | Delivery p95 | 7.55 ms | 8.7 ms | 9.52 ms | 9.59 ms | 0.792× | Loro |
| 10 | Delivery p99 | 7.55 ms | 8.7 ms | 9.52 ms | 9.59 ms | 0.792× | Loro |
| 10 | Time to convergence | 7.55 ms | 7.88 ms | 9.52 ms | 9.59 ms | 0.792× | Loro |
| 10 | Operation p95 | 113 µs | 127 µs | 58.7 µs | 59.5 µs | 1.93× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 59.6 MiB | 59.6 MiB | 49.7 MiB | 49.7 MiB | 1.2× | Yjs |
| 10 | Memory retained | 6.69 MiB | 7.68 MiB | 4.11 MiB | 5.04 MiB | 1.63× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.59 s | 1.6 s | 1.82 s | 1.87 s | 0.872× | Loro |
| 50 | Throughput | 378 ops/s | 381 ops/s | 330 ops/s | 337 ops/s | 1.15× | Loro |
| 50 | Delivery p50 | 147 ms | 148 ms | 144 ms | 152 ms | 1.02× |  |
| 50 | Delivery p95 | 189 ms | 191 ms | 325 ms | 340 ms | 0.582× | Loro |
| 50 | Delivery p99 | 189 ms | 191 ms | 325 ms | 340 ms | 0.582× | Loro |
| 50 | Time to convergence | 189 ms | 191 ms | 325 ms | 340 ms | 0.582× | Loro |
| 50 | Operation p95 | 90 µs | 91.8 µs | 60.7 µs | 62.1 µs | 1.48× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 372 MiB | 372 MiB | 213 MiB | 213 MiB | 1.74× | Yjs |
| 50 | Memory retained | 101 MiB | 127 MiB | 57.1 MiB | 65 MiB | 1.77× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 8.01 ms | 10.7 ms | – | – | – |  |
| 2 | Throughput | 4,495 ops/s | 4,498 ops/s | – | – | – |  |
| 2 | Delivery p50 | 366 µs | 490 µs | – | – | – |  |
| 2 | Delivery p95 | 574 µs | 950 µs | – | – | – |  |
| 2 | Delivery p99 | 574 µs | 950 µs | – | – | – |  |
| 2 | Time to convergence | 511 µs | 654 µs | – | – | – |  |
| 2 | Operation p95 | 120 µs | 140 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 42.7 MiB | 42.7 MiB | – | – | – |  |
| 2 | Memory retained | 544 KiB | 572 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 102 ms | 104 ms | – | – | – |  |
| 10 | Throughput | 1,756 ops/s | 1,788 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.88 ms | 5.9 ms | – | – | – |  |
| 10 | Delivery p95 | 8.77 ms | 8.86 ms | – | – | – |  |
| 10 | Delivery p99 | 8.77 ms | 8.86 ms | – | – | – |  |
| 10 | Time to convergence | 8.77 ms | 8.86 ms | – | – | – |  |
| 10 | Operation p95 | 95.9 µs | 99.9 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 60.6 MiB | 60.6 MiB | – | – | – |  |
| 10 | Memory retained | 7.62 MiB | 7.72 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 2.2 s | 2.21 s | – | – | – |  |
| 50 | Throughput | 409 ops/s | 411 ops/s | – | – | – |  |
| 50 | Delivery p50 | 125 ms | 127 ms | – | – | – |  |
| 50 | Delivery p95 | 226 ms | 231 ms | – | – | – |  |
| 50 | Delivery p99 | 226 ms | 231 ms | – | – | – |  |
| 50 | Time to convergence | 226 ms | 231 ms | – | – | – |  |
| 50 | Operation p95 | 75.9 µs | 76.4 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 414 MiB | 414 MiB | – | – | – |  |
| 50 | Memory retained | 117 MiB | 138 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 15.4 ms | 16.1 ms | 15.8 ms | 15.8 ms | 0.974× |  |
| 2 | Throughput | 4,426 ops/s | 4,566 ops/s | 4,312 ops/s | 4,315 ops/s | 1.03× |  |
| 2 | Delivery p50 | 492 µs | 496 µs | 440 µs | 446 µs | 1.12× | Yjs |
| 2 | Delivery p95 | 835 µs | 836 µs | 806 µs | 840 µs | 1.04× |  |
| 2 | Delivery p99 | 835 µs | 836 µs | 806 µs | 840 µs | 1.04× |  |
| 2 | Time to convergence | 529 µs | 551 µs | 698 µs | 746 µs | 0.759× | Loro |
| 2 | Operation p95 | 59.3 µs | 60.1 µs | 46.4 µs | 51.5 µs | 1.28× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 43.1 MiB | 43.1 MiB | 40.3 MiB | 40.3 MiB | 1.07× |  |
| 2 | Memory retained | 1.29 MiB | 1.41 MiB | 1.11 MiB | 1.3 MiB | 1.16× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 146 ms | 150 ms | 131 ms | 134 ms | 1.11× | Yjs |
| 10 | Throughput | 2,326 ops/s | 2,345 ops/s | 2,589 ops/s | 2,604 ops/s | 0.898× | Yjs |
| 10 | Delivery p50 | 4.24 ms | 4.58 ms | 5.3 ms | 5.34 ms | 0.8× | Loro |
| 10 | Delivery p95 | 9.43 ms | 9.49 ms | 10.2 ms | 10.4 ms | 0.921× |  |
| 10 | Delivery p99 | 9.43 ms | 9.49 ms | 10.2 ms | 10.4 ms | 0.921× |  |
| 10 | Time to convergence | 9.42 ms | 9.43 ms | 10.2 ms | 10.4 ms | 0.92× |  |
| 10 | Operation p95 | 59.8 µs | 62.2 µs | 31.6 µs | 33.2 µs | 1.89× | Yjs |
| 10 | Bytes on the wire | 344 KiB | 344 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 68.1 MiB | 68.1 MiB | 56.6 MiB | 56.6 MiB | 1.2× | Yjs |
| 10 | Memory retained | 9.33 MiB | 11.1 MiB | 7.28 MiB | 7.95 MiB | 1.28× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 4.61 s | 5.29 s | 2.99 s | 3.05 s | 1.54× | Yjs |
| 50 | Throughput | 368 ops/s | 392 ops/s | 568 ops/s | 620 ops/s | 0.648× | Yjs |
| 50 | Delivery p50 | 85.8 ms | 114 ms | 110 ms | 114 ms | 0.778× |  |
| 50 | Delivery p95 | 197 ms | 214 ms | 325 ms | 333 ms | 0.608× | Loro |
| 50 | Delivery p99 | 197 ms | 214 ms | 325 ms | 333 ms | 0.608× | Loro |
| 50 | Time to convergence | 194 ms | 194 ms | 325 ms | 333 ms | 0.597× | Loro |
| 50 | Operation p95 | 54 µs | 55.5 µs | 36.5 µs | 37.4 µs | 1.48× | Yjs |
| 50 | Bytes on the wire | 6.87 MiB | 6.87 MiB | 2.64 MiB | 2.64 MiB | 2.6× | Yjs |
| 50 | Peak memory | 532 MiB | 532 MiB | 333 MiB | 333 MiB | 1.6× | Yjs |
| 50 | Memory retained | 155 MiB | 180 MiB | 99.9 MiB | 109 MiB | 1.55× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 29.5 ms | 31 ms | 29 ms | 29.6 ms | 1.02× |  |
| 2 | Throughput | 474 ops/s | 479 ops/s | 482 ops/s | 501 ops/s | 0.983× |  |
| 2 | Delivery p50 | 356 µs | 380 µs | 364 µs | 383 µs | 0.977× |  |
| 2 | Delivery p95 | 27.1 ms | 28.5 ms | 26.5 ms | 27.2 ms | 1.02× |  |
| 2 | Delivery p99 | 27.1 ms | 28.5 ms | 26.5 ms | 27.2 ms | 1.02× |  |
| 2 | Time to convergence | 27.1 ms | 28.5 ms | 26.5 ms | 27.2 ms | 1.02× |  |
| 2 | Operation p95 | 45 µs | 65.7 µs | 20.9 µs | 23.9 µs | 2.15× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 40.2 MiB | 40.2 MiB | 38.2 MiB | 38.2 MiB | 1.05× |  |
| 2 | Memory retained | 68 KiB | 104 KiB | 156 KiB | 164 KiB | 0.436× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 41.9 ms | 42.2 ms | 34.5 ms | 36.6 ms | 1.22× | Yjs |
| 10 | Throughput | 1,669 ops/s | 1,707 ops/s | 2,031 ops/s | 2,052 ops/s | 0.822× | Yjs |
| 10 | Delivery p50 | 5.67 ms | 5.68 ms | 4.71 ms | 4.82 ms | 1.2× | Yjs |
| 10 | Delivery p95 | 8.49 ms | 8.72 ms | 5.2 ms | 6.22 ms | 1.63× | Yjs |
| 10 | Delivery p99 | 8.49 ms | 8.72 ms | 5.2 ms | 6.22 ms | 1.63× | Yjs |
| 10 | Time to convergence | 8.49 ms | 8.72 ms | 4.82 ms | 4.83 ms | 1.76× | Yjs |
| 10 | Operation p95 | 56.7 µs | 57 µs | 18.7 µs | 21.8 µs | 3.03× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 47.8 MiB | 47.8 MiB | 42.6 MiB | 42.6 MiB | 1.12× | Yjs |
| 10 | Memory retained | 2.67 MiB | 3.62 MiB | 2.4 MiB | 2.67 MiB | 1.11× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.09 s | 1.09 s | 817 ms | 818 ms | 1.34× | Yjs |
| 50 | Throughput | 320 ops/s | 322 ops/s | 429 ops/s | 449 ops/s | 0.746× | Yjs |
| 50 | Delivery p50 | 168 ms | 171 ms | 116 ms | 116 ms | 1.45× | Yjs |
| 50 | Delivery p95 | 214 ms | 230 ms | 119 ms | 129 ms | 1.8× | Yjs |
| 50 | Delivery p99 | 214 ms | 230 ms | 119 ms | 129 ms | 1.8× | Yjs |
| 50 | Time to convergence | 197 ms | 230 ms | 111 ms | 118 ms | 1.77× | Yjs |
| 50 | Operation p95 | 31.4 µs | 32.6 µs | 30.4 µs | 30.4 µs | 1.03× |  |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 174 MiB | 174 MiB | 105 MiB | 105 MiB | 1.66× | Yjs |
| 50 | Memory retained | 46.3 MiB | 53.2 MiB | 24.5 MiB | 28.1 MiB | 1.89× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.86 ms | 5.18 ms | 5.24 ms | 5.54 ms | 0.928× |  |
| 2 | Throughput | 5,349 ops/s | 5,353 ops/s | 4,963 ops/s | 5,023 ops/s | 1.08× |  |
| 2 | Delivery p50 | 312 µs | 316 µs | 375 µs | 411 µs | 0.833× | Loro |
| 2 | Delivery p95 | 468 µs | 621 µs | 649 µs | 665 µs | 0.722× | Loro |
| 2 | Delivery p99 | 468 µs | 621 µs | 649 µs | 665 µs | 0.722× | Loro |
| 2 | Time to convergence | 467 µs | 518 µs | 649 µs | 665 µs | 0.72× | Loro |
| 2 | Operation p95 | 77.3 µs | 78.2 µs | 38.2 µs | 42.5 µs | 2.02× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 42 MiB | 42 MiB | 38.8 MiB | 38.8 MiB | 1.08× |  |
| 2 | Memory retained | 492 KiB | 944 KiB | 208 KiB | 208 KiB | 2.37× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 55.2 ms | 56.3 ms | 66.5 ms | 67.3 ms | 0.831× | Loro |
| 10 | Throughput | 2,354 ops/s | 2,451 ops/s | 1,955 ops/s | 1,963 ops/s | 1.2× | Loro |
| 10 | Delivery p50 | 4.02 ms | 4.12 ms | 4.92 ms | 4.97 ms | 0.816× | Loro |
| 10 | Delivery p95 | 6.32 ms | 7.04 ms | 9.66 ms | 9.75 ms | 0.654× | Loro |
| 10 | Delivery p99 | 6.32 ms | 7.04 ms | 9.66 ms | 9.75 ms | 0.654× | Loro |
| 10 | Time to convergence | 6.32 ms | 7.04 ms | 9.66 ms | 9.75 ms | 0.654× | Loro |
| 10 | Operation p95 | 84.2 µs | 91.1 µs | 53.9 µs | 54.4 µs | 1.56× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 55.2 MiB | 55.2 MiB | 48.7 MiB | 48.7 MiB | 1.13× | Yjs |
| 10 | Memory retained | 5.75 MiB | 5.9 MiB | 3.68 MiB | 4.65 MiB | 1.56× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.2 s | 1.21 s | 1.92 s | 2.04 s | 0.624× | Loro |
| 50 | Throughput | 543 ops/s | 549 ops/s | 339 ops/s | 400 ops/s | 1.6× | Loro |
| 50 | Delivery p50 | 88.8 ms | 91.3 ms | 139 ms | 160 ms | 0.64× | Loro |
| 50 | Delivery p95 | 200 ms | 205 ms | 311 ms | 339 ms | 0.644× | Loro |
| 50 | Delivery p99 | 200 ms | 205 ms | 311 ms | 339 ms | 0.644× | Loro |
| 50 | Time to convergence | 200 ms | 205 ms | 311 ms | 339 ms | 0.644× | Loro |
| 50 | Operation p95 | 77.9 µs | 79.2 µs | 44 µs | 48.1 µs | 1.77× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 278 MiB | 278 MiB | 196 MiB | 196 MiB | 1.42× | Yjs |
| 50 | Memory retained | 76.5 MiB | 95.7 MiB | 50.9 MiB | 59.6 MiB | 1.5× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 97.4 ms | 98.4 ms | 154 ms | 155 ms | 0.631× | Loro |
| 2 | Throughput | 6,162 ops/s | 6,267 ops/s | 3,887 ops/s | 3,956 ops/s | 1.59× | Loro |
| 2 | Delivery p50 | 564 µs | 570 µs | 915 µs | 926 µs | 0.617× | Loro |
| 2 | Delivery p95 | 664 µs | 723 µs | 1.15 ms | 1.27 ms | 0.576× | Loro |
| 2 | Delivery p99 | 731 µs | 908 µs | 1.35 ms | 1.43 ms | 0.542× | Loro |
| 2 | Delivery, first tenth of the rounds | 579 µs | 588 µs | 914 µs | 960 µs | 0.634× | Loro |
| 2 | Delivery, last tenth of the rounds | 542 µs | 555 µs | 906 µs | 910 µs | 0.598× | Loro |
| 2 | Time to convergence | 522 µs | 562 µs | 918 µs | 921 µs | 0.569× | Loro |
| 2 | Operation p95 | 20.6 µs | 20.7 µs | 19.8 µs | 20.8 µs | 1.04× |  |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 47 MiB | 47 MiB | 44.9 MiB | 44.9 MiB | 1.05× |  |
| 2 | Memory retained | 1.16 MiB | 1.64 MiB | 1.5 MiB | 1.84 MiB | 0.776× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 2.44 s | 2.44 s | 2.76 s | 2.96 s | 0.882× | Loro |
| 10 | Throughput | 1,232 ops/s | 1,242 ops/s | 1,087 ops/s | 1,101 ops/s | 1.13× | Loro |
| 10 | Delivery p50 | 15.8 ms | 16.5 ms | 17.3 ms | 18.5 ms | 0.911× |  |
| 10 | Delivery p95 | 23.6 ms | 23.6 ms | 23.2 ms | 25.4 ms | 1.02× |  |
| 10 | Delivery p99 | 24.9 ms | 25.2 ms | 27 ms | 28.1 ms | 0.923× |  |
| 10 | Delivery, first tenth of the rounds | 8.18 ms | 8.73 ms | 14.4 ms | 14.8 ms | 0.57× | Loro |
| 10 | Delivery, last tenth of the rounds | 23.6 ms | 23.6 ms | 23 ms | 23.5 ms | 1.03× |  |
| 10 | Time to convergence | 24.3 ms | 24.9 ms | 22.5 ms | 23.5 ms | 1.08× |  |
| 10 | Operation p95 | 22.9 µs | 23.1 µs | 72.9 µs | 73.9 µs | 0.314× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 146 MiB | 146 MiB | 150 MiB | 150 MiB | 0.976× |  |
| 10 | Memory retained | 35.3 MiB | 37.9 MiB | 34 MiB | 39.9 MiB | 1.04× |  |
