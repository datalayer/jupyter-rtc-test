# Stress, many concurrent consumers: windows-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `d38be46`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `d38be46` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 3 min 19 s |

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
| 2 | Measured time | 3.59 ms | 3.66 ms | 5.03 ms | 5.07 ms | 0.714× | Loro |
| 2 | Throughput | 5,573 ops/s | 5,573 ops/s | 3,977 ops/s | 4,043 ops/s | 1.4× | Loro |
| 2 | Delivery p50 | 675 µs | 681 µs | 901 µs | 952 µs | 0.749× | Loro |
| 2 | Delivery p95 | 745 µs | 773 µs | 1.02 ms | 1.08 ms | 0.733× | Loro |
| 2 | Delivery p99 | 745 µs | 773 µs | 1.02 ms | 1.08 ms | 0.733× | Loro |
| 2 | Time to convergence | 628 µs | 699 µs | 888 µs | 957 µs | 0.707× | Loro |
| 2 | Operation p95 | 29.6 µs | 30.1 µs | 20.7 µs | 22.4 µs | 1.43× | Yjs |
| 2 | Bytes on the wire | 3.43 KiB | 3.43 KiB | 963 B | 963 B | 3.65× | Yjs |
| 2 | Peak memory | 40 MiB | 40 MiB | 37.6 MiB | 37.6 MiB | 1.06× |  |
| 2 | Memory retained | 68 KiB | 96 KiB | 88 KiB | 92 KiB | 0.773× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 24.8 ms | 25.9 ms | 65 ms | 70.4 ms | 0.382× | Loro |
| 10 | Throughput | 4,031 ops/s | 4,061 ops/s | 1,538 ops/s | 1,542 ops/s | 2.62× | Loro |
| 10 | Delivery p50 | 4.74 ms | 4.94 ms | 12.7 ms | 12.9 ms | 0.374× | Loro |
| 10 | Delivery p95 | 4.92 ms | 5.01 ms | 12.9 ms | 17.5 ms | 0.382× | Loro |
| 10 | Delivery p99 | 4.92 ms | 5.01 ms | 12.9 ms | 17.5 ms | 0.382× | Loro |
| 10 | Time to convergence | 4.83 ms | 4.88 ms | 12.6 ms | 12.7 ms | 0.383× | Loro |
| 10 | Operation p95 | 33.9 µs | 38 µs | 21.8 µs | 21.8 µs | 1.56× | Yjs |
| 10 | Bytes on the wire | 58.2 KiB | 58.2 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 45.2 MiB | 45.2 MiB | 42.3 MiB | 42.3 MiB | 1.07× |  |
| 10 | Memory retained | 2.16 MiB | 2.99 MiB | 2.15 MiB | 2.47 MiB | 1× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 356 ms | 359 ms | 1.73 s | 1.78 s | 0.205× | Loro |
| 50 | Throughput | 1,405 ops/s | 1,409 ops/s | 289 ops/s | 296 ops/s | 4.87× | Loro |
| 50 | Delivery p50 | 74.7 ms | 75.2 ms | 342 ms | 351 ms | 0.218× | Loro |
| 50 | Delivery p95 | 79.5 ms | 81.5 ms | 350 ms | 372 ms | 0.227× | Loro |
| 50 | Delivery p99 | 79.5 ms | 81.5 ms | 350 ms | 372 ms | 0.227× | Loro |
| 50 | Time to convergence | 79.5 ms | 81.5 ms | 342 ms | 351 ms | 0.232× | Loro |
| 50 | Operation p95 | 19.9 µs | 22.2 µs | 63.8 µs | 64 µs | 0.312× | Loro |
| 50 | Bytes on the wire | 1.14 MiB | 1.14 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 126 MiB | 126 MiB | 104 MiB | 104 MiB | 1.2× | Yjs |
| 50 | Memory retained | 30 MiB | 36.6 MiB | 25.9 MiB | 28.4 MiB | 1.16× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.3 ms | 6.46 ms | 6.33 ms | 6.41 ms | 0.994× |  |
| 2 | Throughput | 3,812 ops/s | 4,332 ops/s | 3,790 ops/s | 3,866 ops/s | 1.01× |  |
| 2 | Delivery p50 | 773 µs | 868 µs | 952 µs | 956 µs | 0.812× | Loro |
| 2 | Delivery p95 | 1.37 ms | 1.42 ms | 1.04 ms | 1.06 ms | 1.32× | Yjs |
| 2 | Delivery p99 | 1.37 ms | 1.42 ms | 1.04 ms | 1.06 ms | 1.32× | Yjs |
| 2 | Time to convergence | 1.37 ms | 1.42 ms | 1.02 ms | 1.06 ms | 1.35× | Yjs |
| 2 | Operation p95 | 93.3 µs | 111 µs | 44.2 µs | 57.5 µs | 2.11× | Yjs |
| 2 | Bytes on the wire | 6.04 KiB | 6.04 KiB | 3.04 KiB | 3.04 KiB | 1.99× | Yjs |
| 2 | Peak memory | 42.1 MiB | 42.1 MiB | 38.8 MiB | 38.8 MiB | 1.08× |  |
| 2 | Memory retained | 368 KiB | 420 KiB | 272 KiB | 412 KiB | 1.35× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 41.3 ms | 41.5 ms | 80 ms | 82.7 ms | 0.517× | Loro |
| 10 | Throughput | 2,904 ops/s | 2,998 ops/s | 1,500 ops/s | 1,511 ops/s | 1.94× | Loro |
| 10 | Delivery p50 | 5.2 ms | 5.26 ms | 12.6 ms | 12.8 ms | 0.413× | Loro |
| 10 | Delivery p95 | 11.3 ms | 11.5 ms | 14.3 ms | 14.8 ms | 0.793× | Loro |
| 10 | Delivery p99 | 11.3 ms | 11.5 ms | 14.3 ms | 14.8 ms | 0.793× | Loro |
| 10 | Time to convergence | 11.3 ms | 11.5 ms | 14.3 ms | 14.7 ms | 0.793× | Loro |
| 10 | Operation p95 | 62.8 µs | 64.8 µs | 36.3 µs | 38 µs | 1.73× | Yjs |
| 10 | Bytes on the wire | 104 KiB | 104 KiB | 54.5 KiB | 54.5 KiB | 1.91× | Yjs |
| 10 | Peak memory | 55.4 MiB | 55.4 MiB | 48.7 MiB | 48.7 MiB | 1.14× | Yjs |
| 10 | Memory retained | 5.46 MiB | 5.77 MiB | 3.98 MiB | 4.31 MiB | 1.37× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 613 ms | 634 ms | 2.07 s | 2.18 s | 0.297× | Loro |
| 50 | Throughput | 978 ops/s | 990 ops/s | 291 ops/s | 293 ops/s | 3.37× | Loro |
| 50 | Delivery p50 | 82.6 ms | 84.4 ms | 326 ms | 350 ms | 0.253× | Loro |
| 50 | Delivery p95 | 210 ms | 223 ms | 408 ms | 411 ms | 0.516× | Loro |
| 50 | Delivery p99 | 210 ms | 223 ms | 408 ms | 411 ms | 0.516× | Loro |
| 50 | Time to convergence | 210 ms | 223 ms | 408 ms | 411 ms | 0.516× | Loro |
| 50 | Operation p95 | 57.8 µs | 59.2 µs | 38.1 µs | 38.3 µs | 1.52× | Yjs |
| 50 | Bytes on the wire | 2.13 MiB | 2.13 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 248 MiB | 248 MiB | 189 MiB | 189 MiB | 1.31× | Yjs |
| 50 | Memory retained | 69.2 MiB | 77.1 MiB | 49.7 MiB | 56.5 MiB | 1.39× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.33 ms | 3.54 ms | 2.57 ms | 2.58 ms | 1.3× | Yjs |
| 2 | Throughput | 2,404 ops/s | 2,450 ops/s | 3,113 ops/s | 3,169 ops/s | 0.772× | Yjs |
| 2 | Delivery p50 | 1.06 ms | 1.09 ms | 1.03 ms | 1.09 ms | 1.03× |  |
| 2 | Delivery p95 | 1.49 ms | 1.61 ms | 1.11 ms | 1.13 ms | 1.35× | Yjs |
| 2 | Delivery p99 | 1.49 ms | 1.61 ms | 1.11 ms | 1.13 ms | 1.35× | Yjs |
| 2 | Time to convergence | 1.06 ms | 1.09 ms | 1.03 ms | 1.09 ms | 1.03× |  |
| 2 | Operation p95 | 255 µs | 277 µs | 81.6 µs | 116 µs | 3.13× | Yjs |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 44 MiB | 44 MiB | 40.6 MiB | 40.6 MiB | 1.08× |  |
| 2 | Memory retained | 548 KiB | 1.45 MiB | 732 KiB | 796 KiB | 0.749× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 26.8 ms | 26.9 ms | 31.4 ms | 31.8 ms | 0.855× | Loro |
| 10 | Throughput | 1,491 ops/s | 1,506 ops/s | 1,275 ops/s | 1,300 ops/s | 1.17× | Loro |
| 10 | Delivery p50 | 10.8 ms | 10.9 ms | 14.8 ms | 14.8 ms | 0.729× | Loro |
| 10 | Delivery p95 | 13.2 ms | 13.4 ms | 14.9 ms | 15.3 ms | 0.882× | Loro |
| 10 | Delivery p99 | 13.2 ms | 13.4 ms | 14.9 ms | 15.3 ms | 0.882× | Loro |
| 10 | Time to convergence | 10.8 ms | 10.9 ms | 14.8 ms | 14.8 ms | 0.729× | Loro |
| 10 | Operation p95 | 86.1 µs | 120 µs | 58.5 µs | 74.3 µs | 1.47× | Yjs |
| 10 | Bytes on the wire | 84.2 KiB | 84.2 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 58.9 MiB | 58.9 MiB | 52.9 MiB | 52.9 MiB | 1.11× | Yjs |
| 10 | Memory retained | 5.84 MiB | 7.5 MiB | 5.07 MiB | 5.87 MiB | 1.15× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 440 ms | 455 ms | 807 ms | 1.16 s | 0.545× | Loro |
| 50 | Throughput | 455 ops/s | 494 ops/s | 248 ops/s | 255 ops/s | 1.84× | Loro |
| 50 | Delivery p50 | 193 ms | 216 ms | 377 ms | 394 ms | 0.511× | Loro |
| 50 | Delivery p95 | 227 ms | 234 ms | 421 ms | 754 ms | 0.539× | Loro |
| 50 | Delivery p99 | 227 ms | 234 ms | 421 ms | 754 ms | 0.539× | Loro |
| 50 | Time to convergence | 227 ms | 234 ms | 411 ms | 421 ms | 0.552× | Loro |
| 50 | Operation p95 | 101 µs | 103 µs | 71.3 µs | 76.8 µs | 1.42× | Yjs |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 270 MiB | 270 MiB | 212 MiB | 212 MiB | 1.27× | Yjs |
| 50 | Memory retained | 75.3 MiB | 84.4 MiB | 56.1 MiB | 62.9 MiB | 1.34× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.32 ms | 10.9 ms | 2.61 ms | 2.69 ms | 3.19× | Yjs |
| 2 | Throughput | 961 ops/s | 1,055 ops/s | 3,070 ops/s | 3,179 ops/s | 0.313× | Yjs |
| 2 | Delivery p50 | 2.12 ms | 2.65 ms | 1.09 ms | 1.1 ms | 1.94× | Yjs |
| 2 | Delivery p95 | 5.84 ms | 7.87 ms | 1.41 ms | 1.49 ms | 4.14× | Yjs |
| 2 | Delivery p99 | 5.84 ms | 7.87 ms | 1.41 ms | 1.49 ms | 4.14× | Yjs |
| 2 | Time to convergence | 2.12 ms | 2.65 ms | 1.09 ms | 1.1 ms | 1.94× | Yjs |
| 2 | Operation p95 | 209 µs | 212 µs | 25.9 µs | 26.7 µs | 8.05× | Yjs |
| 2 | Bytes on the wire | 1.84 KiB | 1.84 KiB | 243 B | 243 B | 7.75× | Yjs |
| 2 | Peak memory | 66.2 MiB | 66.2 MiB | 60.5 MiB | 60.5 MiB | 1.09× |  |
| 2 | Memory retained | 5.36 MiB | 6.77 MiB | 5.46 MiB | 5.97 MiB | 0.981× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 39.7 ms | 43.9 ms | 31.8 ms | 33.2 ms | 1.25× | Yjs |
| 10 | Throughput | 1,009 ops/s | 1,023 ops/s | 1,257 ops/s | 1,380 ops/s | 0.802× | Yjs |
| 10 | Delivery p50 | 9.11 ms | 12.1 ms | 14 ms | 14.8 ms | 0.652× | Loro |
| 10 | Delivery p95 | 29.7 ms | 30.6 ms | 16.5 ms | 18.8 ms | 1.81× | Yjs |
| 10 | Delivery p99 | 29.7 ms | 30.6 ms | 16.5 ms | 18.8 ms | 1.81× | Yjs |
| 10 | Time to convergence | 9.11 ms | 12.1 ms | 14 ms | 14.8 ms | 0.652× | Loro |
| 10 | Operation p95 | 32.2 µs | 67.4 µs | 14.9 µs | 19.5 µs | 2.16× | Yjs |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 120 MiB | 120 MiB | 105 MiB | 105 MiB | 1.14× | Yjs |
| 10 | Memory retained | 21.9 MiB | 24.1 MiB | 20.9 MiB | 21.9 MiB | 1.05× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 261 ms | 282 ms | 743 ms | 765 ms | 0.351× | Loro |
| 50 | Throughput | 767 ops/s | 818 ops/s | 269 ops/s | 285 ops/s | 2.85× | Loro |
| 50 | Delivery p50 | 76.1 ms | 86.5 ms | 369 ms | 369 ms | 0.206× | Loro |
| 50 | Delivery p95 | 170 ms | 201 ms | 371 ms | 393 ms | 0.459× | Loro |
| 50 | Delivery p99 | 170 ms | 201 ms | 371 ms | 393 ms | 0.459× | Loro |
| 50 | Time to convergence | 76.1 ms | 86.5 ms | 369 ms | 371 ms | 0.206× | Loro |
| 50 | Operation p95 | 32.7 µs | 45.7 µs | 18.9 µs | 21.1 µs | 1.73× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 387 MiB | 387 MiB | 334 MiB | 334 MiB | 1.16× | Yjs |
| 50 | Memory retained | 100 MiB | 112 MiB | 94.9 MiB | 98 MiB | 1.06× |  |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.94 ms | 4.72 ms | 3.25 ms | 3.56 ms | 0.905× |  |
| 2 | Throughput | 2,717 ops/s | 3,466 ops/s | 2,458 ops/s | 2,652 ops/s | 1.11× |  |
| 2 | Delivery p50 | 1.05 ms | 1.37 ms | 1.08 ms | 1.17 ms | 0.968× |  |
| 2 | Delivery p95 | 1.57 ms | 2.57 ms | 1.21 ms | 1.47 ms | 1.3× |  |
| 2 | Delivery p99 | 1.57 ms | 2.57 ms | 1.21 ms | 1.47 ms | 1.3× |  |
| 2 | Time to convergence | 1.05 ms | 1.37 ms | 1.08 ms | 1.17 ms | 0.968× |  |
| 2 | Operation p95 | 209 µs | 529 µs | 161 µs | 187 µs | 1.3× | Yjs |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 43 MiB | 43 MiB | 40.7 MiB | 40.7 MiB | 1.06× |  |
| 2 | Memory retained | 580 KiB | 628 KiB | 692 KiB | 736 KiB | 0.838× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 20.7 ms | 29.2 ms | – | – | – |  |
| 10 | Throughput | 1,930 ops/s | 2,225 ops/s | – | – | – |  |
| 10 | Delivery p50 | 8.46 ms | 10 ms | – | – | – |  |
| 10 | Delivery p95 | 10.3 ms | 14.1 ms | – | – | – |  |
| 10 | Delivery p99 | 10.3 ms | 14.1 ms | – | – | – |  |
| 10 | Time to convergence | 8.46 ms | 10 ms | – | – | – |  |
| 10 | Operation p95 | 158 µs | 366 µs | – | – | – |  |
| 10 | Bytes on the wire | 29.9 KiB | 29.9 KiB | – | – | – |  |
| 10 | Peak memory | 52 MiB | 52 MiB | – | – | – |  |
| 10 | Memory retained | 3.89 MiB | 4.36 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 185 ms | 211 ms | – | – | – |  |
| 50 | Throughput | 1,082 ops/s | 1,290 ops/s | – | – | – |  |
| 50 | Delivery p50 | 78.5 ms | 91.5 ms | – | – | – |  |
| 50 | Delivery p95 | 103 ms | 114 ms | – | – | – |  |
| 50 | Delivery p99 | 103 ms | 114 ms | – | – | – |  |
| 50 | Time to convergence | 103 ms | 114 ms | – | – | – |  |
| 50 | Operation p95 | 32.8 µs | 38.2 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 610 KiB | – | – | – |  |
| 50 | Peak memory | 115 MiB | 115 MiB | – | – | – |  |
| 50 | Memory retained | 25.2 MiB | 30.4 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.92 ms | 8.93 ms | 7.62 ms | 7.79 ms | 1.17× | Yjs |
| 2 | Throughput | 2,691 ops/s | 2,708 ops/s | 3,149 ops/s | 3,176 ops/s | 0.854× | Yjs |
| 2 | Delivery p50 | 693 µs | 754 µs | 612 µs | 620 µs | 1.13× | Yjs |
| 2 | Delivery p95 | 948 µs | 950 µs | 974 µs | 985 µs | 0.973× |  |
| 2 | Delivery p99 | 948 µs | 950 µs | 974 µs | 985 µs | 0.973× |  |
| 2 | Time to convergence | 711 µs | 852 µs | 974 µs | 985 µs | 0.73× | Loro |
| 2 | Operation p95 | 112 µs | 123 µs | 69.3 µs | 79.3 µs | 1.61× | Yjs |
| 2 | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.4× | Yjs |
| 2 | Peak memory | 42.4 MiB | 42.4 MiB | 39 MiB | 39 MiB | 1.09× |  |
| 2 | Memory retained | 412 KiB | 432 KiB | 356 KiB | 376 KiB | 1.16× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 79.5 ms | 80 ms | 83.7 ms | 88 ms | 0.949× |  |
| 10 | Throughput | 1,510 ops/s | 1,553 ops/s | 1,434 ops/s | 1,436 ops/s | 1.05× |  |
| 10 | Delivery p50 | 6.57 ms | 6.65 ms | 7.09 ms | 7.22 ms | 0.926× |  |
| 10 | Delivery p95 | 7.51 ms | 8.15 ms | 13.2 ms | 13.5 ms | 0.568× | Loro |
| 10 | Delivery p99 | 7.51 ms | 8.15 ms | 13.2 ms | 13.5 ms | 0.568× | Loro |
| 10 | Time to convergence | 6.67 ms | 8.15 ms | 13.2 ms | 13.5 ms | 0.505× | Loro |
| 10 | Operation p95 | 149 µs | 152 µs | 82.3 µs | 82.5 µs | 1.82× | Yjs |
| 10 | Bytes on the wire | 199 KiB | 199 KiB | 76.6 KiB | 76.6 KiB | 2.59× | Yjs |
| 10 | Peak memory | 61.8 MiB | 61.8 MiB | 49.8 MiB | 49.8 MiB | 1.24× | Yjs |
| 10 | Memory retained | 7.03 MiB | 8.18 MiB | 4.02 MiB | 4.97 MiB | 1.75× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.15 s | 1.18 s | 2.32 s | 2.4 s | 0.494× | Loro |
| 50 | Throughput | 523 ops/s | 529 ops/s | 258 ops/s | 260 ops/s | 2.02× | Loro |
| 50 | Delivery p50 | 104 ms | 105 ms | 188 ms | 195 ms | 0.555× | Loro |
| 50 | Delivery p95 | 120 ms | 121 ms | 408 ms | 458 ms | 0.295× | Loro |
| 50 | Delivery p99 | 120 ms | 121 ms | 408 ms | 458 ms | 0.295× | Loro |
| 50 | Time to convergence | 108 ms | 114 ms | 408 ms | 458 ms | 0.264× | Loro |
| 50 | Operation p95 | 129 µs | 144 µs | 74.4 µs | 75 µs | 1.73× | Yjs |
| 50 | Bytes on the wire | 4.28 MiB | 4.28 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 397 MiB | 397 MiB | 213 MiB | 213 MiB | 1.86× | Yjs |
| 50 | Memory retained | 120 MiB | 123 MiB | 57.3 MiB | 65.3 MiB | 2.1× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 12.7 ms | 12.9 ms | – | – | – |  |
| 2 | Throughput | 2,833 ops/s | 3,043 ops/s | – | – | – |  |
| 2 | Delivery p50 | 628 µs | 674 µs | – | – | – |  |
| 2 | Delivery p95 | 872 µs | 1.15 ms | – | – | – |  |
| 2 | Delivery p99 | 872 µs | 1.15 ms | – | – | – |  |
| 2 | Time to convergence | 677 µs | 711 µs | – | – | – |  |
| 2 | Operation p95 | 120 µs | 163 µs | – | – | – |  |
| 2 | Bytes on the wire | 12 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 42.6 MiB | 42.6 MiB | – | – | – |  |
| 2 | Memory retained | 464 KiB | 612 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 104 ms | 109 ms | – | – | – |  |
| 10 | Throughput | 1,738 ops/s | 1,808 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.85 ms | 6.06 ms | – | – | – |  |
| 10 | Delivery p95 | 8.4 ms | 8.93 ms | – | – | – |  |
| 10 | Delivery p99 | 8.4 ms | 8.93 ms | – | – | – |  |
| 10 | Time to convergence | 6.41 ms | 8.4 ms | – | – | – |  |
| 10 | Operation p95 | 126 µs | 133 µs | – | – | – |  |
| 10 | Bytes on the wire | 246 KiB | 246 KiB | – | – | – |  |
| 10 | Peak memory | 62.6 MiB | 62.6 MiB | – | – | – |  |
| 10 | Memory retained | 7.81 MiB | 7.83 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 1.52 s | 1.69 s | – | – | – |  |
| 50 | Throughput | 594 ops/s | 604 ops/s | – | – | – |  |
| 50 | Delivery p50 | 89.1 ms | 97.8 ms | – | – | – |  |
| 50 | Delivery p95 | 109 ms | 144 ms | – | – | – |  |
| 50 | Delivery p99 | 109 ms | 144 ms | – | – | – |  |
| 50 | Time to convergence | 102 ms | 116 ms | – | – | – |  |
| 50 | Operation p95 | 87 µs | 97.1 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.14 MiB | 5.14 MiB | – | – | – |  |
| 50 | Peak memory | 421 MiB | 421 MiB | – | – | – |  |
| 50 | Memory retained | 120 MiB | 138 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 19.5 ms | 21.6 ms | 21.3 ms | 23.2 ms | 0.916× |  |
| 2 | Throughput | 3,480 ops/s | 3,951 ops/s | 3,186 ops/s | 3,398 ops/s | 1.09× |  |
| 2 | Delivery p50 | 643 µs | 672 µs | 637 µs | 812 µs | 1.01× |  |
| 2 | Delivery p95 | 1.01 ms | 1.03 ms | 1.35 ms | 1.41 ms | 0.749× | Loro |
| 2 | Delivery p99 | 1.01 ms | 1.03 ms | 1.35 ms | 1.41 ms | 0.749× | Loro |
| 2 | Time to convergence | 643 µs | 672 µs | 983 µs | 1.23 ms | 0.653× | Loro |
| 2 | Operation p95 | 89.9 µs | 102 µs | 57.7 µs | 68.3 µs | 1.56× | Yjs |
| 2 | Bytes on the wire | 24.6 KiB | 24.6 KiB | 13.8 KiB | 13.8 KiB | 1.78× | Yjs |
| 2 | Peak memory | 43.4 MiB | 43.4 MiB | 40 MiB | 40 MiB | 1.09× |  |
| 2 | Memory retained | 1.28 MiB | 1.41 MiB | 1.07 MiB | 1.26 MiB | 1.2× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 135 ms | 135 ms | 183 ms | 185 ms | 0.738× | Loro |
| 10 | Throughput | 2,521 ops/s | 2,578 ops/s | 1,862 ops/s | 2,028 ops/s | 1.35× | Loro |
| 10 | Delivery p50 | 3.3 ms | 3.43 ms | 6.84 ms | 7.18 ms | 0.483× | Loro |
| 10 | Delivery p95 | 7.04 ms | 8.3 ms | 13.7 ms | 15.6 ms | 0.514× | Loro |
| 10 | Delivery p99 | 7.04 ms | 8.3 ms | 13.7 ms | 15.6 ms | 0.514× | Loro |
| 10 | Time to convergence | 6.22 ms | 8.3 ms | 13.7 ms | 15.6 ms | 0.455× | Loro |
| 10 | Operation p95 | 72.3 µs | 79 µs | 42.7 µs | 53.2 µs | 1.69× | Yjs |
| 10 | Bytes on the wire | 290 KiB | 290 KiB | 131 KiB | 131 KiB | 2.21× | Yjs |
| 10 | Peak memory | 69 MiB | 69 MiB | 56.4 MiB | 56.4 MiB | 1.22× | Yjs |
| 10 | Memory retained | 9.88 MiB | 12.4 MiB | 7.03 MiB | 8 MiB | 1.41× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.77 s | 3.85 s | 3.47 s | 3.58 s | 1.08× |  |
| 50 | Throughput | 451 ops/s | 455 ops/s | 490 ops/s | 501 ops/s | 0.922× |  |
| 50 | Delivery p50 | 53.2 ms | 53.7 ms | 149 ms | 151 ms | 0.356× | Loro |
| 50 | Delivery p95 | 105 ms | 113 ms | 360 ms | 387 ms | 0.292× | Loro |
| 50 | Delivery p99 | 105 ms | 113 ms | 360 ms | 387 ms | 0.292× | Loro |
| 50 | Time to convergence | 102 ms | 113 ms | 360 ms | 373 ms | 0.284× | Loro |
| 50 | Operation p95 | 67.4 µs | 70.9 µs | 43.8 µs | 45.2 µs | 1.54× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 2.64 MiB | 2.64 MiB | 1.87× | Yjs |
| 50 | Peak memory | 526 MiB | 526 MiB | 333 MiB | 333 MiB | 1.58× | Yjs |
| 50 | Memory retained | 152 MiB | 179 MiB | 98.8 MiB | 109 MiB | 1.54× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.3 ms | 41.6 ms | 28.2 ms | 42.3 ms | 1.01× |  |
| 2 | Throughput | 494 ops/s | 505 ops/s | 497 ops/s | 523 ops/s | 0.995× |  |
| 2 | Delivery p50 | 556 µs | 586 µs | 565 µs | 575 µs | 0.983× |  |
| 2 | Delivery p95 | 24.7 ms | 37.7 ms | 23.3 ms | 38.7 ms | 1.06× |  |
| 2 | Delivery p99 | 24.7 ms | 37.7 ms | 23.3 ms | 38.7 ms | 1.06× |  |
| 2 | Time to convergence | 24.7 ms | 37.7 ms | 23.3 ms | 38.7 ms | 1.06× |  |
| 2 | Operation p95 | 57.5 µs | 58.7 µs | 24.4 µs | 40.3 µs | 2.36× | Yjs |
| 2 | Bytes on the wire | 21.2 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.16× | Yjs |
| 2 | Peak memory | 40.8 MiB | 40.8 MiB | 37.9 MiB | 37.9 MiB | 1.07× |  |
| 2 | Memory retained | 164 KiB | 732 KiB | 164 KiB | 168 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 39.7 ms | 40.1 ms | 48.3 ms | 96.6 ms | 0.823× | Loro |
| 10 | Throughput | 1,762 ops/s | 1,794 ops/s | 1,450 ops/s | 1,487 ops/s | 1.22× | Loro |
| 10 | Delivery p50 | 5.17 ms | 5.27 ms | 6.6 ms | 10.1 ms | 0.783× | Loro |
| 10 | Delivery p95 | 8.2 ms | 8.83 ms | 7.54 ms | 39.3 ms | 1.09× |  |
| 10 | Delivery p99 | 8.2 ms | 8.83 ms | 7.54 ms | 39.3 ms | 1.09× |  |
| 10 | Time to convergence | 8.2 ms | 8.83 ms | 6.93 ms | 39.3 ms | 1.18× |  |
| 10 | Operation p95 | 40.8 µs | 42.7 µs | 25.9 µs | 67.2 µs | 1.58× |  |
| 10 | Bytes on the wire | 138 KiB | 139 KiB | 77.2 KiB | 77.2 KiB | 1.79× | Yjs |
| 10 | Peak memory | 47.1 MiB | 47.1 MiB | 42.1 MiB | 42.1 MiB | 1.12× | Yjs |
| 10 | Memory retained | 2.71 MiB | 3.32 MiB | 1.82 MiB | 2.45 MiB | 1.49× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 632 ms | 646 ms | 1.17 s | 1.2 s | 0.541× | Loro |
| 50 | Throughput | 554 ops/s | 557 ops/s | 300 ops/s | 305 ops/s | 1.85× | Loro |
| 50 | Delivery p50 | 89 ms | 89.5 ms | 166 ms | 167 ms | 0.538× | Loro |
| 50 | Delivery p95 | 112 ms | 116 ms | 186 ms | 190 ms | 0.601× | Loro |
| 50 | Delivery p99 | 112 ms | 116 ms | 186 ms | 190 ms | 0.601× | Loro |
| 50 | Time to convergence | 67.5 ms | 68 ms | 166 ms | 167 ms | 0.406× | Loro |
| 50 | Operation p95 | 35.3 µs | 40.7 µs | 35.9 µs | 37.3 µs | 0.983× |  |
| 50 | Bytes on the wire | 3 MiB | 3 MiB | 1.75 MiB | 1.75 MiB | 1.71× | Yjs |
| 50 | Peak memory | 152 MiB | 152 MiB | 105 MiB | 105 MiB | 1.45× | Yjs |
| 50 | Memory retained | 40 MiB | 42.5 MiB | 24.2 MiB | 28.2 MiB | 1.65× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 7.85 ms | 7.88 ms | 7.87 ms | 7.87 ms | 0.997× |  |
| 2 | Throughput | 3,313 ops/s | 3,323 ops/s | 3,304 ops/s | 3,483 ops/s | 1× |  |
| 2 | Delivery p50 | 523 µs | 526 µs | 540 µs | 548 µs | 0.97× |  |
| 2 | Delivery p95 | 743 µs | 745 µs | 923 µs | 1.18 ms | 0.805× | Loro |
| 2 | Delivery p99 | 743 µs | 745 µs | 923 µs | 1.18 ms | 0.805× | Loro |
| 2 | Time to convergence | 655 µs | 674 µs | 923 µs | 1.18 ms | 0.71× | Loro |
| 2 | Operation p95 | 96.3 µs | 97.2 µs | 53.9 µs | 56.9 µs | 1.79× | Yjs |
| 2 | Bytes on the wire | 8.53 KiB | 8.53 KiB | 3.12 KiB | 3.12 KiB | 2.73× | Yjs |
| 2 | Peak memory | 41.6 MiB | 41.6 MiB | 38.6 MiB | 38.6 MiB | 1.08× |  |
| 2 | Memory retained | 332 KiB | 400 KiB | 220 KiB | 340 KiB | 1.51× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 62.3 ms | 62.4 ms | 91 ms | 91.9 ms | 0.684× | Loro |
| 10 | Throughput | 2,087 ops/s | 2,109 ops/s | 1,428 ops/s | 1,429 ops/s | 1.46× | Loro |
| 10 | Delivery p50 | 4.6 ms | 4.72 ms | 6.82 ms | 6.83 ms | 0.674× | Loro |
| 10 | Delivery p95 | 5.57 ms | 5.66 ms | 12.9 ms | 13.6 ms | 0.43× | Loro |
| 10 | Delivery p99 | 5.57 ms | 5.66 ms | 12.9 ms | 13.6 ms | 0.43× | Loro |
| 10 | Time to convergence | 5.32 ms | 5.35 ms | 12.9 ms | 13.6 ms | 0.411× | Loro |
| 10 | Operation p95 | 110 µs | 120 µs | 64 µs | 64.3 µs | 1.72× | Yjs |
| 10 | Bytes on the wire | 173 KiB | 173 KiB | 58.9 KiB | 58.9 KiB | 2.93× | Yjs |
| 10 | Peak memory | 56.2 MiB | 56.2 MiB | 48.4 MiB | 48.4 MiB | 1.16× | Yjs |
| 10 | Memory retained | 5.48 MiB | 6.59 MiB | 3.42 MiB | 4.73 MiB | 1.6× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 918 ms | 950 ms | 2.42 s | 2.49 s | 0.379× | Loro |
| 50 | Throughput | 708 ops/s | 714 ops/s | 268 ops/s | 276 ops/s | 2.64× | Loro |
| 50 | Delivery p50 | 74 ms | 75.1 ms | 186 ms | 190 ms | 0.398× | Loro |
| 50 | Delivery p95 | 91.9 ms | 93.8 ms | 369 ms | 374 ms | 0.249× | Loro |
| 50 | Delivery p99 | 91.9 ms | 93.8 ms | 369 ms | 374 ms | 0.249× | Loro |
| 50 | Time to convergence | 91.9 ms | 93.8 ms | 369 ms | 374 ms | 0.249× | Loro |
| 50 | Operation p95 | 98.9 µs | 103 µs | 62.1 µs | 64.8 µs | 1.59× | Yjs |
| 50 | Bytes on the wire | 3.73 MiB | 3.73 MiB | 1.38 MiB | 1.38 MiB | 2.7× | Yjs |
| 50 | Peak memory | 291 MiB | 291 MiB | 196 MiB | 196 MiB | 1.48× | Yjs |
| 50 | Memory retained | 87.1 MiB | 91 MiB | 50.5 MiB | 59.6 MiB | 1.72× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 115 ms | 116 ms | 216 ms | 223 ms | 0.531× | Loro |
| 2 | Throughput | 5,217 ops/s | 5,242 ops/s | 2,772 ops/s | 2,785 ops/s | 1.88× | Loro |
| 2 | Delivery p50 | 698 µs | 704 µs | 1.31 ms | 1.32 ms | 0.532× | Loro |
| 2 | Delivery p95 | 798 µs | 809 µs | 1.66 ms | 1.79 ms | 0.481× | Loro |
| 2 | Delivery p99 | 869 µs | 953 µs | 1.93 ms | 2.13 ms | 0.449× | Loro |
| 2 | Delivery, first tenth of the rounds | 708 µs | 726 µs | 1.31 ms | 1.4 ms | 0.54× | Loro |
| 2 | Delivery, last tenth of the rounds | 676 µs | 681 µs | 1.28 ms | 1.31 ms | 0.527× | Loro |
| 2 | Time to convergence | 660 µs | 670 µs | 1.29 ms | 1.44 ms | 0.512× | Loro |
| 2 | Operation p95 | 20.9 µs | 21 µs | 22.7 µs | 25.3 µs | 0.921× |  |
| 2 | Bytes on the wire | 149 KiB | 149 KiB | 41.3 KiB | 41.3 KiB | 3.61× | Yjs |
| 2 | Peak memory | 43.1 MiB | 43.1 MiB | 45 MiB | 45 MiB | 0.96× |  |
| 2 | Memory retained | 656 KiB | 716 KiB | 1.59 MiB | 2 MiB | 0.402× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 882 ms | 951 ms | 4.18 s | 4.33 s | 0.211× | Loro |
| 10 | Throughput | 3,403 ops/s | 3,456 ops/s | 718 ops/s | 742 ops/s | 4.74× | Loro |
| 10 | Delivery p50 | 5.57 ms | 5.8 ms | 26.3 ms | 27.7 ms | 0.212× | Loro |
| 10 | Delivery p95 | 6.15 ms | 6.8 ms | 34.6 ms | 35.3 ms | 0.178× | Loro |
| 10 | Delivery p99 | 6.64 ms | 12.6 ms | 40.2 ms | 41.3 ms | 0.165× | Loro |
| 10 | Delivery, first tenth of the rounds | 5.48 ms | 5.66 ms | 20.3 ms | 21.6 ms | 0.269× | Loro |
| 10 | Delivery, last tenth of the rounds | 5.56 ms | 5.8 ms | 30.3 ms | 32.2 ms | 0.183× | Loro |
| 10 | Time to convergence | 5.44 ms | 5.56 ms | 28.1 ms | 28.5 ms | 0.193× | Loro |
| 10 | Operation p95 | 16.9 µs | 21.7 µs | 81 µs | 81.8 µs | 0.209× | Loro |
| 10 | Bytes on the wire | 2.25 MiB | 2.25 MiB | 739 KiB | 739 KiB | 3.12× | Yjs |
| 10 | Peak memory | 131 MiB | 131 MiB | 149 MiB | 149 MiB | 0.879× | Loro |
| 10 | Memory retained | 31 MiB | 32.8 MiB | 33 MiB | 40.2 MiB | 0.938× |  |
