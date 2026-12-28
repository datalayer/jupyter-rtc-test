# Stress, many concurrent consumers: ubuntu-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `f0e6d40`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `f0e6d40` |
| OS | Linux-7.0.0-1021-aws-x86_64-with-glibc2.43 |
| CPU | Intel(R) Xeon(R) 6975P-C, 4 logical CPUs, x86_64 |
| Memory | 15.3 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.10.3, loro-sync 2.2.1 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 4 min 43 s |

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
| 2 | Measured time | 2.13 ms | 2.17 ms | 3.14 ms | 3.22 ms | 0.678× | Loro |
| 2 | Throughput | 9,390 ops/s | 9,390 ops/s | 6,368 ops/s | 6,394 ops/s | 1.47× | Loro |
| 2 | Delivery p50 | 377 µs | 378 µs | 587 µs | 607 µs | 0.642× | Loro |
| 2 | Delivery p95 | 435 µs | 451 µs | 628 µs | 649 µs | 0.694× | Loro |
| 2 | Delivery p99 | 435 µs | 451 µs | 628 µs | 649 µs | 0.694× | Loro |
| 2 | Time to convergence | 380 µs | 387 µs | 580 µs | 600 µs | 0.654× | Loro |
| 2 | Operation p95 | 26.9 µs | 40.2 µs | 13.9 µs | 14.1 µs | 1.94× | Yjs |
| 2 | Bytes on the wire | 3.43 KiB | 3.43 KiB | 963 B | 963 B | 3.65× | Yjs |
| 2 | Peak memory | 40.8 MiB | 40.8 MiB | 39.1 MiB | 39.1 MiB | 1.04× |  |
| 2 | Memory retained | 72 KiB | 108 KiB | 96 KiB | 108 KiB | 0.75× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 13 ms | 13 ms | 38.6 ms | 38.7 ms | 0.336× | Loro |
| 10 | Throughput | 7,718 ops/s | 7,765 ops/s | 2,591 ops/s | 2,592 ops/s | 2.98× | Loro |
| 10 | Delivery p50 | 2.35 ms | 2.35 ms | 7.46 ms | 7.49 ms | 0.315× | Loro |
| 10 | Delivery p95 | 2.47 ms | 2.51 ms | 7.63 ms | 7.65 ms | 0.324× | Loro |
| 10 | Delivery p99 | 2.47 ms | 2.51 ms | 7.63 ms | 7.65 ms | 0.324× | Loro |
| 10 | Time to convergence | 2.35 ms | 2.36 ms | 7.46 ms | 7.51 ms | 0.315× | Loro |
| 10 | Operation p95 | 31.3 µs | 32.4 µs | 16.5 µs | 16.7 µs | 1.89× | Yjs |
| 10 | Bytes on the wire | 58.2 KiB | 58.2 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 44.8 MiB | 44.8 MiB | 42.5 MiB | 42.5 MiB | 1.05× |  |
| 10 | Memory retained | 1.24 MiB | 1.66 MiB | 1.01 MiB | 1.38 MiB | 1.23× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 191 ms | 194 ms | 906 ms | 908 ms | 0.211× | Loro |
| 50 | Throughput | 2,621 ops/s | 2,657 ops/s | 552 ops/s | 559 ops/s | 4.75× | Loro |
| 50 | Delivery p50 | 38.4 ms | 38.9 ms | 180 ms | 180 ms | 0.214× | Loro |
| 50 | Delivery p95 | 39.5 ms | 40 ms | 180 ms | 181 ms | 0.22× | Loro |
| 50 | Delivery p99 | 39.5 ms | 40 ms | 180 ms | 181 ms | 0.22× | Loro |
| 50 | Time to convergence | 39.5 ms | 40 ms | 180 ms | 180 ms | 0.22× | Loro |
| 50 | Operation p95 | 22 µs | 23 µs | 49.9 µs | 52.1 µs | 0.441× | Loro |
| 50 | Bytes on the wire | 1.14 MiB | 1.14 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 143 MiB | 143 MiB | 98.4 MiB | 98.4 MiB | 1.46× | Yjs |
| 50 | Memory retained | 33.2 MiB | 36.4 MiB | 18.7 MiB | 21.4 MiB | 1.77× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 795 ms | 797 ms | 3.87 s | 3.89 s | 0.205× | Loro |
| 100 | Throughput | 1,258 ops/s | 1,279 ops/s | 258 ops/s | 264 ops/s | 4.87× | Loro |
| 100 | Delivery p50 | 167 ms | 167 ms | 772 ms | 778 ms | 0.216× | Loro |
| 100 | Delivery p95 | 174 ms | 175 ms | 785 ms | 786 ms | 0.222× | Loro |
| 100 | Delivery p99 | 174 ms | 175 ms | 785 ms | 786 ms | 0.222× | Loro |
| 100 | Time to convergence | 174 ms | 175 ms | 769 ms | 786 ms | 0.227× | Loro |
| 100 | Operation p95 | 25.1 µs | 25.2 µs | 99.2 µs | 101 µs | 0.253× | Loro |
| 100 | Bytes on the wire | 4.41 MiB | 4.41 MiB | 1.48 MiB | 1.48 MiB | 2.97× | Yjs |
| 100 | Peak memory | 423 MiB | 423 MiB | 259 MiB | 259 MiB | 1.64× | Yjs |
| 100 | Memory retained | 125 MiB | 133 MiB | 71 MiB | 77.1 MiB | 1.76× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.2 ms | 3.29 ms | 4 ms | 4 ms | 0.801× | Loro |
| 2 | Throughput | 7,495 ops/s | 7,640 ops/s | 6,000 ops/s | 6,104 ops/s | 1.25× | Loro |
| 2 | Delivery p50 | 368 µs | 369 µs | 573 µs | 581 µs | 0.642× | Loro |
| 2 | Delivery p95 | 712 µs | 741 µs | 670 µs | 673 µs | 1.06× |  |
| 2 | Delivery p99 | 712 µs | 741 µs | 670 µs | 673 µs | 1.06× |  |
| 2 | Time to convergence | 712 µs | 741 µs | 670 µs | 673 µs | 1.06× |  |
| 2 | Operation p95 | 54.4 µs | 56.1 µs | 36.4 µs | 41.4 µs | 1.49× | Yjs |
| 2 | Bytes on the wire | 6.04 KiB | 6.04 KiB | 3.04 KiB | 3.04 KiB | 1.99× | Yjs |
| 2 | Peak memory | 42.9 MiB | 42.9 MiB | 40.5 MiB | 40.5 MiB | 1.06× |  |
| 2 | Memory retained | 248 KiB | 316 KiB | 236 KiB | 240 KiB | 1.05× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 22.1 ms | 22.2 ms | 50.4 ms | 50.5 ms | 0.439× | Loro |
| 10 | Throughput | 5,423 ops/s | 5,506 ops/s | 2,381 ops/s | 2,400 ops/s | 2.28× | Loro |
| 10 | Delivery p50 | 2.61 ms | 2.65 ms | 7.91 ms | 7.93 ms | 0.33× | Loro |
| 10 | Delivery p95 | 6.51 ms | 6.56 ms | 8.95 ms | 9.05 ms | 0.728× | Loro |
| 10 | Delivery p99 | 6.51 ms | 6.56 ms | 8.95 ms | 9.05 ms | 0.728× | Loro |
| 10 | Time to convergence | 6.51 ms | 6.56 ms | 8.95 ms | 9.05 ms | 0.728× | Loro |
| 10 | Operation p95 | 37.5 µs | 38.7 µs | 32.5 µs | 32.5 µs | 1.15× | Yjs |
| 10 | Bytes on the wire | 104 KiB | 104 KiB | 54.5 KiB | 54.5 KiB | 1.91× | Yjs |
| 10 | Peak memory | 54.9 MiB | 54.9 MiB | 48.2 MiB | 48.2 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.65 MiB | 4.64 MiB | 2.49 MiB | 2.95 MiB | 1.47× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 363 ms | 365 ms | 1.12 s | 1.12 s | 0.323× | Loro |
| 50 | Throughput | 1,653 ops/s | 1,667 ops/s | 534 ops/s | 537 ops/s | 3.1× | Loro |
| 50 | Delivery p50 | 41.7 ms | 42.8 ms | 182 ms | 182 ms | 0.229× | Loro |
| 50 | Delivery p95 | 149 ms | 149 ms | 206 ms | 206 ms | 0.723× | Loro |
| 50 | Delivery p99 | 149 ms | 149 ms | 206 ms | 206 ms | 0.723× | Loro |
| 50 | Time to convergence | 149 ms | 149 ms | 206 ms | 206 ms | 0.723× | Loro |
| 50 | Operation p95 | 42.9 µs | 46.6 µs | 34.3 µs | 34.6 µs | 1.25× | Yjs |
| 50 | Bytes on the wire | 2.13 MiB | 2.13 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 261 MiB | 261 MiB | 183 MiB | 183 MiB | 1.43× | Yjs |
| 50 | Memory retained | 70.3 MiB | 76.6 MiB | 44.9 MiB | 48.3 MiB | 1.57× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.6 s | 1.6 s | 4.63 s | 4.63 s | 0.346× | Loro |
| 100 | Throughput | 751 ops/s | 754 ops/s | 259 ops/s | 260 ops/s | 2.89× | Loro |
| 100 | Delivery p50 | 195 ms | 196 ms | 752 ms | 758 ms | 0.26× | Loro |
| 100 | Delivery p95 | 666 ms | 666 ms | 867 ms | 870 ms | 0.768× | Loro |
| 100 | Delivery p99 | 666 ms | 666 ms | 867 ms | 870 ms | 0.768× | Loro |
| 100 | Time to convergence | 666 ms | 666 ms | 867 ms | 870 ms | 0.768× | Loro |
| 100 | Operation p95 | 53 µs | 53.6 µs | 36.8 µs | 37 µs | 1.44× | Yjs |
| 100 | Bytes on the wire | 8.32 MiB | 8.32 MiB | 4.87 MiB | 4.87 MiB | 1.71× | Yjs |
| 100 | Peak memory | 913 MiB | 913 MiB | 564 MiB | 564 MiB | 1.62× | Yjs |
| 100 | Memory retained | 270 MiB | 282 MiB | 168 MiB | 175 MiB | 1.6× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.12 ms | 2.16 ms | 1.74 ms | 1.75 ms | 1.22× | Yjs |
| 2 | Throughput | 3,766 ops/s | 3,829 ops/s | 4,596 ops/s | 4,637 ops/s | 0.819× | Yjs |
| 2 | Delivery p50 | 740 µs | 742 µs | 677 µs | 685 µs | 1.09× |  |
| 2 | Delivery p95 | 902 µs | 906 µs | 749 µs | 764 µs | 1.2× | Yjs |
| 2 | Delivery p99 | 902 µs | 906 µs | 749 µs | 764 µs | 1.2× | Yjs |
| 2 | Time to convergence | 740 µs | 742 µs | 677 µs | 685 µs | 1.09× |  |
| 2 | Operation p95 | 115 µs | 117 µs | 63.1 µs | 67.6 µs | 1.81× | Yjs |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 45.2 MiB | 45.2 MiB | 42 MiB | 42 MiB | 1.08× |  |
| 2 | Memory retained | 544 KiB | 568 KiB | 444 KiB | 448 KiB | 1.23× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 15.9 ms | 15.9 ms | 19.4 ms | 19.4 ms | 0.82× | Loro |
| 10 | Throughput | 2,520 ops/s | 2,538 ops/s | 2,065 ops/s | 2,073 ops/s | 1.22× | Loro |
| 10 | Delivery p50 | 6.57 ms | 6.71 ms | 8.93 ms | 8.97 ms | 0.736× | Loro |
| 10 | Delivery p95 | 7.42 ms | 7.5 ms | 9.05 ms | 9.13 ms | 0.82× | Loro |
| 10 | Delivery p99 | 7.42 ms | 7.5 ms | 9.05 ms | 9.13 ms | 0.82× | Loro |
| 10 | Time to convergence | 6.57 ms | 6.71 ms | 9.05 ms | 9.13 ms | 0.726× | Loro |
| 10 | Operation p95 | 83.8 µs | 89.7 µs | 49.5 µs | 57.8 µs | 1.69× | Yjs |
| 10 | Bytes on the wire | 84.2 KiB | 84.2 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 60.8 MiB | 60.8 MiB | 52.6 MiB | 52.6 MiB | 1.16× | Yjs |
| 10 | Memory retained | 4.64 MiB | 5.02 MiB | 3.57 MiB | 4.02 MiB | 1.3× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 291 ms | 291 ms | 409 ms | 415 ms | 0.711× | Loro |
| 50 | Throughput | 688 ops/s | 690 ops/s | 489 ops/s | 490 ops/s | 1.41× | Loro |
| 50 | Delivery p50 | 130 ms | 131 ms | 200 ms | 200 ms | 0.653× | Loro |
| 50 | Delivery p95 | 151 ms | 152 ms | 202 ms | 207 ms | 0.749× | Loro |
| 50 | Delivery p99 | 151 ms | 152 ms | 202 ms | 207 ms | 0.749× | Loro |
| 50 | Time to convergence | 151 ms | 152 ms | 202 ms | 207 ms | 0.749× | Loro |
| 50 | Operation p95 | 67.1 µs | 70.6 µs | 49.1 µs | 49.8 µs | 1.37× | Yjs |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 304 MiB | 304 MiB | 207 MiB | 207 MiB | 1.47× | Yjs |
| 50 | Memory retained | 75.7 MiB | 82.1 MiB | 51.7 MiB | 55.3 MiB | 1.46× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.22 s | 1.23 s | 1.67 s | 1.7 s | 0.73× | Loro |
| 100 | Throughput | 329 ops/s | 329 ops/s | 240 ops/s | 241 ops/s | 1.37× | Loro |
| 100 | Delivery p50 | 522 ms | 526 ms | 804 ms | 808 ms | 0.65× | Loro |
| 100 | Delivery p95 | 678 ms | 682 ms | 850 ms | 876 ms | 0.797× | Loro |
| 100 | Delivery p99 | 678 ms | 682 ms | 850 ms | 876 ms | 0.797× | Loro |
| 100 | Time to convergence | 678 ms | 682 ms | 850 ms | 876 ms | 0.797× | Loro |
| 100 | Operation p95 | 64.8 µs | 65.1 µs | 66.4 µs | 66.9 µs | 0.975× |  |
| 100 | Bytes on the wire | 7.15 MiB | 7.15 MiB | 6.54 MiB | 6.54 MiB | 1.09× |  |
| 100 | Peak memory | 1.01 GiB | 1.01 GiB | 634 MiB | 634 MiB | 1.63× | Yjs |
| 100 | Memory retained | 289 MiB | 313 MiB | 188 MiB | 196 MiB | 1.53× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.78 ms | 3.81 ms | 1.61 ms | 1.64 ms | 2.35× | Yjs |
| 2 | Throughput | 2,116 ops/s | 2,120 ops/s | 4,971 ops/s | 5,021 ops/s | 0.426× | Yjs |
| 2 | Delivery p50 | 752 µs | 769 µs | 730 µs | 745 µs | 1.03× |  |
| 2 | Delivery p95 | 2.8 ms | 2.83 ms | 806 µs | 810 µs | 3.48× | Yjs |
| 2 | Delivery p99 | 2.8 ms | 2.83 ms | 806 µs | 810 µs | 3.48× | Yjs |
| 2 | Time to convergence | 752 µs | 769 µs | 730 µs | 745 µs | 1.03× |  |
| 2 | Operation p95 | 76.7 µs | 77.9 µs | 21.6 µs | 31.4 µs | 3.56× | Yjs |
| 2 | Bytes on the wire | 1.84 KiB | 1.84 KiB | 243 B | 243 B | 7.75× | Yjs |
| 2 | Peak memory | 73.4 MiB | 73.4 MiB | 61 MiB | 61 MiB | 1.2× | Yjs |
| 2 | Memory retained | 4.71 MiB | 5.28 MiB | 3.71 MiB | 3.73 MiB | 1.27× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 23.1 ms | 23.8 ms | 18.2 ms | 18.3 ms | 1.27× | Yjs |
| 10 | Throughput | 1,728 ops/s | 1,732 ops/s | 2,199 ops/s | 2,205 ops/s | 0.786× | Yjs |
| 10 | Delivery p50 | 4.22 ms | 4.48 ms | 8.79 ms | 8.87 ms | 0.48× | Loro |
| 10 | Delivery p95 | 18.2 ms | 18.5 ms | 9.05 ms | 9.1 ms | 2.01× | Yjs |
| 10 | Delivery p99 | 18.2 ms | 18.5 ms | 9.05 ms | 9.1 ms | 2.01× | Yjs |
| 10 | Time to convergence | 4.22 ms | 4.48 ms | 8.79 ms | 8.87 ms | 0.48× | Loro |
| 10 | Operation p95 | 39.7 µs | 39.7 µs | 13.8 µs | 14.5 µs | 2.87× | Yjs |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 135 MiB | 135 MiB | 103 MiB | 103 MiB | 1.31× | Yjs |
| 10 | Memory retained | 17.8 MiB | 18.7 MiB | 17.9 MiB | 18.2 MiB | 0.995× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 160 ms | 163 ms | 339 ms | 339 ms | 0.471× | Loro |
| 50 | Throughput | 1,253 ops/s | 1,253 ops/s | 591 ops/s | 593 ops/s | 2.12× | Loro |
| 50 | Delivery p50 | 46.6 ms | 47.8 ms | 161 ms | 163 ms | 0.289× | Loro |
| 50 | Delivery p95 | 109 ms | 112 ms | 176 ms | 176 ms | 0.622× | Loro |
| 50 | Delivery p99 | 109 ms | 112 ms | 176 ms | 176 ms | 0.622× | Loro |
| 50 | Time to convergence | 46.6 ms | 47.8 ms | 161 ms | 163 ms | 0.289× | Loro |
| 50 | Operation p95 | 37.1 µs | 37.7 µs | 11 µs | 11.5 µs | 3.37× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 438 MiB | 438 MiB | 320 MiB | 320 MiB | 1.37× | Yjs |
| 50 | Memory retained | 92.3 MiB | 94.8 MiB | 87.6 MiB | 92.4 MiB | 1.05× |  |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 452 ms | 455 ms | 1.16 s | 1.18 s | 0.389× | Loro |
| 100 | Throughput | 885 ops/s | 886 ops/s | 345 ops/s | 354 ops/s | 2.57× | Loro |
| 100 | Delivery p50 | 182 ms | 184 ms | 565 ms | 574 ms | 0.323× | Loro |
| 100 | Delivery p95 | 263 ms | 265 ms | 593 ms | 603 ms | 0.443× | Loro |
| 100 | Delivery p99 | 263 ms | 265 ms | 593 ms | 603 ms | 0.443× | Loro |
| 100 | Time to convergence | 182 ms | 184 ms | 565 ms | 574 ms | 0.323× | Loro |
| 100 | Operation p95 | 36.1 µs | 36.4 µs | 10.5 µs | 10.8 µs | 3.42× | Yjs |
| 100 | Bytes on the wire | 2.39 MiB | 2.39 MiB | 318 KiB | 318 KiB | 7.69× | Yjs |
| 100 | Peak memory | 821 MiB | 821 MiB | 597 MiB | 597 MiB | 1.37× | Yjs |
| 100 | Memory retained | 216 MiB | 216 MiB | 180 MiB | 185 MiB | 1.2× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.24 ms | 1.24 ms | 2.21 ms | 2.22 ms | 0.56× | Loro |
| 2 | Throughput | 6,472 ops/s | 6,639 ops/s | 3,626 ops/s | 3,632 ops/s | 1.78× | Loro |
| 2 | Delivery p50 | 439 µs | 446 µs | 708 µs | 728 µs | 0.621× | Loro |
| 2 | Delivery p95 | 596 µs | 603 µs | 805 µs | 818 µs | 0.74× | Loro |
| 2 | Delivery p99 | 596 µs | 603 µs | 805 µs | 818 µs | 0.74× | Loro |
| 2 | Time to convergence | 439 µs | 446 µs | 708 µs | 728 µs | 0.621× | Loro |
| 2 | Operation p95 | 76.5 µs | 81.8 µs | 120 µs | 147 µs | 0.637× | Loro |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 44.1 MiB | 44.1 MiB | 41.8 MiB | 41.8 MiB | 1.06× |  |
| 2 | Memory retained | 560 KiB | 568 KiB | 428 KiB | 432 KiB | 1.31× | Yjs |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 6.36 ms | 6.4 ms | – | – | – |  |
| 10 | Throughput | 6,293 ops/s | 6,313 ops/s | – | – | – |  |
| 10 | Delivery p50 | 2.48 ms | 2.5 ms | – | – | – |  |
| 10 | Delivery p95 | 3.21 ms | 3.25 ms | – | – | – |  |
| 10 | Delivery p99 | 3.21 ms | 3.25 ms | – | – | – |  |
| 10 | Time to convergence | 2.48 ms | 2.5 ms | – | – | – |  |
| 10 | Operation p95 | 32.4 µs | 38.3 µs | – | – | – |  |
| 10 | Bytes on the wire | 29.9 KiB | 29.9 KiB | – | – | – |  |
| 10 | Peak memory | 52.6 MiB | 52.6 MiB | – | – | – |  |
| 10 | Memory retained | 2.35 MiB | 2.67 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 70.4 ms | 71 ms | – | – | – |  |
| 50 | Throughput | 2,842 ops/s | 2,854 ops/s | – | – | – |  |
| 50 | Delivery p50 | 30.9 ms | 31.1 ms | – | – | – |  |
| 50 | Delivery p95 | 36.5 ms | 36.8 ms | – | – | – |  |
| 50 | Delivery p99 | 36.5 ms | 36.8 ms | – | – | – |  |
| 50 | Time to convergence | 36.5 ms | 36.8 ms | – | – | – |  |
| 50 | Operation p95 | 23.2 µs | 23.6 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 610 KiB | – | – | – |  |
| 50 | Peak memory | 123 MiB | 123 MiB | – | – | – |  |
| 50 | Memory retained | 22.3 MiB | 24.3 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 10 clients did not pass | | | |
| 100 | Measured time | 261 ms | 266 ms | – | – | – |  |
| 100 | Throughput | 1,532 ops/s | 1,536 ops/s | – | – | – |  |
| 100 | Delivery p50 | 102 ms | 102 ms | – | – | – |  |
| 100 | Delivery p95 | 153 ms | 158 ms | – | – | – |  |
| 100 | Delivery p99 | 153 ms | 158 ms | – | – | – |  |
| 100 | Time to convergence | 153 ms | 158 ms | – | – | – |  |
| 100 | Operation p95 | 23.1 µs | 23.7 µs | – | – | – |  |
| 100 | Bytes on the wire | 2.31 MiB | 2.31 MiB | – | – | – |  |
| 100 | Peak memory | 290 MiB | 290 MiB | – | – | – |  |
| 100 | Memory retained | 69.6 MiB | 81.9 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.75 ms | 5.75 ms | 4.71 ms | 4.79 ms | 1.22× | Yjs |
| 2 | Throughput | 4,176 ops/s | 4,194 ops/s | 5,095 ops/s | 5,197 ops/s | 0.82× | Yjs |
| 2 | Delivery p50 | 468 µs | 475 µs | 378 µs | 386 µs | 1.24× | Yjs |
| 2 | Delivery p95 | 522 µs | 536 µs | 601 µs | 604 µs | 0.869× | Loro |
| 2 | Delivery p99 | 522 µs | 536 µs | 601 µs | 604 µs | 0.869× | Loro |
| 2 | Time to convergence | 398 µs | 433 µs | 601 µs | 604 µs | 0.663× | Loro |
| 2 | Operation p95 | 87.2 µs | 90.8 µs | 50.3 µs | 53.3 µs | 1.73× | Yjs |
| 2 | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.4× | Yjs |
| 2 | Peak memory | 43.4 MiB | 43.4 MiB | 40.8 MiB | 40.8 MiB | 1.07× |  |
| 2 | Memory retained | 384 KiB | 408 KiB | 256 KiB | 268 KiB | 1.5× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 37.9 ms | 38.1 ms | 50.7 ms | 51 ms | 0.748× | Loro |
| 10 | Throughput | 3,164 ops/s | 3,230 ops/s | 2,365 ops/s | 2,366 ops/s | 1.34× | Loro |
| 10 | Delivery p50 | 3.11 ms | 3.13 ms | 4.27 ms | 4.27 ms | 0.729× | Loro |
| 10 | Delivery p95 | 3.29 ms | 3.35 ms | 8.07 ms | 8.17 ms | 0.407× | Loro |
| 10 | Delivery p99 | 3.29 ms | 3.35 ms | 8.07 ms | 8.17 ms | 0.407× | Loro |
| 10 | Time to convergence | 2.79 ms | 2.8 ms | 8.07 ms | 8.17 ms | 0.346× | Loro |
| 10 | Operation p95 | 86.1 µs | 86.1 µs | 56.3 µs | 56.8 µs | 1.53× | Yjs |
| 10 | Bytes on the wire | 199 KiB | 199 KiB | 76.6 KiB | 76.6 KiB | 2.59× | Yjs |
| 10 | Peak memory | 60.7 MiB | 60.7 MiB | 49.7 MiB | 49.7 MiB | 1.22× | Yjs |
| 10 | Memory retained | 5.76 MiB | 5.96 MiB | 2.83 MiB | 3.59 MiB | 2.03× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 627 ms | 632 ms | 1.05 s | 1.05 s | 0.597× | Loro |
| 50 | Throughput | 957 ops/s | 967 ops/s | 572 ops/s | 575 ops/s | 1.67× | Loro |
| 50 | Delivery p50 | 55.3 ms | 56.1 ms | 83.6 ms | 84.1 ms | 0.661× | Loro |
| 50 | Delivery p95 | 61.2 ms | 61.9 ms | 185 ms | 187 ms | 0.33× | Loro |
| 50 | Delivery p99 | 61.2 ms | 61.9 ms | 185 ms | 187 ms | 0.33× | Loro |
| 50 | Time to convergence | 49.8 ms | 51.3 ms | 185 ms | 187 ms | 0.269× | Loro |
| 50 | Operation p95 | 81.3 µs | 85.7 µs | 50.4 µs | 50.8 µs | 1.61× | Yjs |
| 50 | Bytes on the wire | 4.28 MiB | 4.28 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 369 MiB | 369 MiB | 206 MiB | 206 MiB | 1.79× | Yjs |
| 50 | Memory retained | 100 MiB | 124 MiB | 52.1 MiB | 56.7 MiB | 1.93× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 2.84 s | 2.85 s | 4.3 s | 4.33 s | 0.66× | Loro |
| 100 | Throughput | 423 ops/s | 425 ops/s | 279 ops/s | 280 ops/s | 1.52× | Loro |
| 100 | Delivery p50 | 257 ms | 257 ms | 339 ms | 341 ms | 0.757× | Loro |
| 100 | Delivery p95 | 280 ms | 281 ms | 797 ms | 801 ms | 0.351× | Loro |
| 100 | Delivery p99 | 280 ms | 281 ms | 797 ms | 801 ms | 0.351× | Loro |
| 100 | Time to convergence | 252 ms | 252 ms | 797 ms | 801 ms | 0.316× | Loro |
| 100 | Operation p95 | 83.9 µs | 85.6 µs | 67.1 µs | 69.4 µs | 1.25× | Yjs |
| 100 | Bytes on the wire | 16.8 MiB | 16.8 MiB | 6.87 MiB | 6.87 MiB | 2.45× | Yjs |
| 100 | Peak memory | 1.42 GiB | 1.42 GiB | 656 MiB | 656 MiB | 2.21× | Yjs |
| 100 | Memory retained | 468 MiB | 471 MiB | 199 MiB | 209 MiB | 2.35× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 7.7 ms | 7.76 ms | – | – | – |  |
| 2 | Throughput | 4,677 ops/s | 4,794 ops/s | – | – | – |  |
| 2 | Delivery p50 | 363 µs | 378 µs | – | – | – |  |
| 2 | Delivery p95 | 542 µs | 542 µs | – | – | – |  |
| 2 | Delivery p99 | 542 µs | 542 µs | – | – | – |  |
| 2 | Time to convergence | 406 µs | 427 µs | – | – | – |  |
| 2 | Operation p95 | 92.8 µs | 94.4 µs | – | – | – |  |
| 2 | Bytes on the wire | 12 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 43.4 MiB | 43.4 MiB | – | – | – |  |
| 2 | Memory retained | 368 KiB | 468 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 47.7 ms | 47.8 ms | – | – | – |  |
| 10 | Throughput | 3,776 ops/s | 3,776 ops/s | – | – | – |  |
| 10 | Delivery p50 | 2.71 ms | 2.73 ms | – | – | – |  |
| 10 | Delivery p95 | 3.1 ms | 3.15 ms | – | – | – |  |
| 10 | Delivery p99 | 3.1 ms | 3.15 ms | – | – | – |  |
| 10 | Time to convergence | 2.85 ms | 2.93 ms | – | – | – |  |
| 10 | Operation p95 | 71.3 µs | 72.5 µs | – | – | – |  |
| 10 | Bytes on the wire | 246 KiB | 246 KiB | – | – | – |  |
| 10 | Peak memory | 60.1 MiB | 60.1 MiB | – | – | – |  |
| 10 | Memory retained | 5.42 MiB | 6.05 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 784 ms | 786 ms | – | – | – |  |
| 50 | Throughput | 1,148 ops/s | 1,182 ops/s | – | – | – |  |
| 50 | Delivery p50 | 49.9 ms | 50.6 ms | – | – | – |  |
| 50 | Delivery p95 | 61.6 ms | 62.2 ms | – | – | – |  |
| 50 | Delivery p99 | 61.6 ms | 62.2 ms | – | – | – |  |
| 50 | Time to convergence | 54.2 ms | 55.1 ms | – | – | – |  |
| 50 | Operation p95 | 63 µs | 64.3 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.14 MiB | 5.14 MiB | – | – | – |  |
| 50 | Peak memory | 445 MiB | 445 MiB | – | – | – |  |
| 50 | Memory retained | 142 MiB | 147 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 2 clients did not pass | | | |
| 100 | Measured time | 3.42 s | 3.42 s | – | – | – |  |
| 100 | Throughput | 527 ops/s | 527 ops/s | – | – | – |  |
| 100 | Delivery p50 | 224 ms | 224 ms | – | – | – |  |
| 100 | Delivery p95 | 285 ms | 285 ms | – | – | – |  |
| 100 | Delivery p99 | 285 ms | 285 ms | – | – | – |  |
| 100 | Time to convergence | 251 ms | 257 ms | – | – | – |  |
| 100 | Operation p95 | 68 µs | 68.4 µs | – | – | – |  |
| 100 | Bytes on the wire | 20.1 MiB | 20.1 MiB | – | – | – |  |
| 100 | Peak memory | 1.64 GiB | 1.64 GiB | – | – | – |  |
| 100 | Memory retained | 538 MiB | 548 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 11.2 ms | 11.2 ms | 12.1 ms | 12.2 ms | 0.921× |  |
| 2 | Throughput | 6,093 ops/s | 6,145 ops/s | 5,612 ops/s | 5,625 ops/s | 1.09× |  |
| 2 | Delivery p50 | 351 µs | 360 µs | 375 µs | 382 µs | 0.935× |  |
| 2 | Delivery p95 | 576 µs | 584 µs | 721 µs | 722 µs | 0.798× | Loro |
| 2 | Delivery p99 | 576 µs | 584 µs | 721 µs | 722 µs | 0.798× | Loro |
| 2 | Time to convergence | 349 µs | 410 µs | 576 µs | 584 µs | 0.605× | Loro |
| 2 | Operation p95 | 60.6 µs | 63.3 µs | 44.3 µs | 44.7 µs | 1.37× | Yjs |
| 2 | Bytes on the wire | 24.4 KiB | 24.4 KiB | 13.8 KiB | 13.8 KiB | 1.77× | Yjs |
| 2 | Peak memory | 43.8 MiB | 43.8 MiB | 41.2 MiB | 41.2 MiB | 1.06× |  |
| 2 | Memory retained | 580 KiB | 616 KiB | 520 KiB | 524 KiB | 1.12× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 72 ms | 72.4 ms | 101 ms | 101 ms | 0.711× | Loro |
| 10 | Throughput | 4,721 ops/s | 4,728 ops/s | 3,356 ops/s | 3,390 ops/s | 1.41× | Loro |
| 10 | Delivery p50 | 1.68 ms | 1.71 ms | 4.2 ms | 4.27 ms | 0.401× | Loro |
| 10 | Delivery p95 | 2.75 ms | 2.82 ms | 8.31 ms | 8.33 ms | 0.331× | Loro |
| 10 | Delivery p99 | 2.75 ms | 2.82 ms | 8.31 ms | 8.33 ms | 0.331× | Loro |
| 10 | Time to convergence | 2.74 ms | 2.75 ms | 8.31 ms | 8.33 ms | 0.33× | Loro |
| 10 | Operation p95 | 40.9 µs | 43.1 µs | 33.4 µs | 33.5 µs | 1.22× | Yjs |
| 10 | Bytes on the wire | 288 KiB | 288 KiB | 131 KiB | 131 KiB | 2.2× | Yjs |
| 10 | Peak memory | 64 MiB | 64 MiB | 54.9 MiB | 54.9 MiB | 1.17× | Yjs |
| 10 | Memory retained | 6.57 MiB | 7.63 MiB | 4.68 MiB | 5.18 MiB | 1.4× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.33 s | 1.34 s | 1.93 s | 1.95 s | 0.685× | Loro |
| 50 | Throughput | 1,282 ops/s | 1,292 ops/s | 879 ops/s | 889 ops/s | 1.46× | Loro |
| 50 | Delivery p50 | 28.4 ms | 28.7 ms | 83.2 ms | 83.3 ms | 0.341× | Loro |
| 50 | Delivery p95 | 58.8 ms | 59 ms | 183 ms | 185 ms | 0.322× | Loro |
| 50 | Delivery p99 | 58.8 ms | 59 ms | 183 ms | 185 ms | 0.322× | Loro |
| 50 | Time to convergence | 58.8 ms | 59 ms | 183 ms | 185 ms | 0.322× | Loro |
| 50 | Operation p95 | 46.1 µs | 46.8 µs | 37.7 µs | 38.1 µs | 1.22× | Yjs |
| 50 | Bytes on the wire | 4.9 MiB | 4.9 MiB | 2.68 MiB | 2.68 MiB | 1.83× | Yjs |
| 50 | Peak memory | 525 MiB | 525 MiB | 317 MiB | 317 MiB | 1.66× | Yjs |
| 50 | Memory retained | 160 MiB | 168 MiB | 89.1 MiB | 92.6 MiB | 1.79× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.1 ms | 28.1 ms | 28.1 ms | 28.3 ms | 0.997× |  |
| 2 | Throughput | 499 ops/s | 502 ops/s | 498 ops/s | 500 ops/s | 1× |  |
| 2 | Delivery p50 | 341 µs | 348 µs | 350 µs | 352 µs | 0.974× |  |
| 2 | Delivery p95 | 25.5 ms | 25.8 ms | 25.9 ms | 26 ms | 0.984× |  |
| 2 | Delivery p99 | 25.5 ms | 25.8 ms | 25.9 ms | 26 ms | 0.984× |  |
| 2 | Time to convergence | 25.5 ms | 25.8 ms | 25.9 ms | 26 ms | 0.984× |  |
| 2 | Operation p95 | 51.9 µs | 60.2 µs | 20.8 µs | 29.6 µs | 2.49× | Yjs |
| 2 | Bytes on the wire | 21.2 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.16× | Yjs |
| 2 | Peak memory | 41.6 MiB | 41.6 MiB | 39.5 MiB | 39.5 MiB | 1.05× |  |
| 2 | Memory retained | 40 KiB | 100 KiB | 100 KiB | 124 KiB | 0.4× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 28.4 ms | 29.2 ms | 28.5 ms | 28.6 ms | 0.997× |  |
| 10 | Throughput | 2,467 ops/s | 2,486 ops/s | 2,459 ops/s | 2,464 ops/s | 1× |  |
| 10 | Delivery p50 | 2.86 ms | 2.86 ms | 3.85 ms | 3.85 ms | 0.743× | Loro |
| 10 | Delivery p95 | 11 ms | 11.9 ms | 4.57 ms | 4.61 ms | 2.41× | Yjs |
| 10 | Delivery p99 | 11 ms | 11.9 ms | 4.57 ms | 4.61 ms | 2.41× | Yjs |
| 10 | Time to convergence | 11 ms | 11.9 ms | 4.57 ms | 4.61 ms | 2.41× | Yjs |
| 10 | Operation p95 | 42 µs | 42.1 µs | 18 µs | 18.9 µs | 2.33× | Yjs |
| 10 | Bytes on the wire | 138 KiB | 138 KiB | 77.2 KiB | 77.2 KiB | 1.79× | Yjs |
| 10 | Peak memory | 46.8 MiB | 46.8 MiB | 42.7 MiB | 42.7 MiB | 1.1× |  |
| 10 | Memory retained | 1.58 MiB | 2.05 MiB | 984 KiB | 1.4 MiB | 1.64× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 373 ms | 374 ms | 651 ms | 652 ms | 0.573× | Loro |
| 50 | Throughput | 937 ops/s | 957 ops/s | 538 ops/s | 541 ops/s | 1.74× | Loro |
| 50 | Delivery p50 | 45.1 ms | 45.4 ms | 92.5 ms | 92.7 ms | 0.488× | Loro |
| 50 | Delivery p95 | 72.8 ms | 73 ms | 93.5 ms | 93.7 ms | 0.778× | Loro |
| 50 | Delivery p99 | 72.8 ms | 73 ms | 93.5 ms | 93.7 ms | 0.778× | Loro |
| 50 | Time to convergence | 31.6 ms | 32.4 ms | 92.1 ms | 92.5 ms | 0.343× | Loro |
| 50 | Operation p95 | 25.5 µs | 26.2 µs | 23.5 µs | 24 µs | 1.08× |  |
| 50 | Bytes on the wire | 3 MiB | 3 MiB | 1.75 MiB | 1.75 MiB | 1.71× | Yjs |
| 50 | Peak memory | 176 MiB | 176 MiB | 98.4 MiB | 98.4 MiB | 1.79× | Yjs |
| 50 | Memory retained | 45.9 MiB | 49.9 MiB | 18.2 MiB | 20.8 MiB | 2.51× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.79 s | 1.8 s | 2.62 s | 2.63 s | 0.684× | Loro |
| 100 | Throughput | 391 ops/s | 395 ops/s | 267 ops/s | 270 ops/s | 1.46× | Loro |
| 100 | Delivery p50 | 222 ms | 222 ms | 375 ms | 375 ms | 0.591× | Loro |
| 100 | Delivery p95 | 364 ms | 367 ms | 379 ms | 380 ms | 0.96× |  |
| 100 | Delivery p99 | 364 ms | 367 ms | 379 ms | 380 ms | 0.96× |  |
| 100 | Time to convergence | 154 ms | 156 ms | 371 ms | 375 ms | 0.415× | Loro |
| 100 | Operation p95 | 30.2 µs | 30.7 µs | 48.2 µs | 48.3 µs | 0.626× | Loro |
| 100 | Bytes on the wire | 11.8 MiB | 11.8 MiB | 6.93 MiB | 6.93 MiB | 1.71× | Yjs |
| 100 | Peak memory | 683 MiB | 683 MiB | 262 MiB | 262 MiB | 2.61× | Yjs |
| 100 | Memory retained | 220 MiB | 232 MiB | 69.7 MiB | 75.9 MiB | 3.16× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.66 ms | 4.73 ms | 4.8 ms | 4.8 ms | 0.972× |  |
| 2 | Throughput | 5,578 ops/s | 5,580 ops/s | 5,421 ops/s | 5,447 ops/s | 1.03× |  |
| 2 | Delivery p50 | 298 µs | 312 µs | 333 µs | 333 µs | 0.895× | Loro |
| 2 | Delivery p95 | 442 µs | 446 µs | 574 µs | 581 µs | 0.771× | Loro |
| 2 | Delivery p99 | 442 µs | 446 µs | 574 µs | 581 µs | 0.771× | Loro |
| 2 | Time to convergence | 380 µs | 397 µs | 574 µs | 581 µs | 0.663× | Loro |
| 2 | Operation p95 | 67.1 µs | 67.3 µs | 48.8 µs | 49.1 µs | 1.37× | Yjs |
| 2 | Bytes on the wire | 8.53 KiB | 8.53 KiB | 3.12 KiB | 3.12 KiB | 2.73× | Yjs |
| 2 | Peak memory | 42.8 MiB | 42.8 MiB | 40.4 MiB | 40.4 MiB | 1.06× |  |
| 2 | Memory retained | 280 KiB | 296 KiB | 228 KiB | 236 KiB | 1.23× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 34.7 ms | 34.7 ms | 57.4 ms | 57.5 ms | 0.604× | Loro |
| 10 | Throughput | 3,749 ops/s | 3,751 ops/s | 2,265 ops/s | 2,270 ops/s | 1.66× | Loro |
| 10 | Delivery p50 | 2.56 ms | 2.6 ms | 4.24 ms | 4.28 ms | 0.604× | Loro |
| 10 | Delivery p95 | 3 ms | 3.08 ms | 8.1 ms | 8.14 ms | 0.37× | Loro |
| 10 | Delivery p99 | 3 ms | 3.08 ms | 8.1 ms | 8.14 ms | 0.37× | Loro |
| 10 | Time to convergence | 2.78 ms | 2.79 ms | 8.1 ms | 8.14 ms | 0.343× | Loro |
| 10 | Operation p95 | 73.8 µs | 75.1 µs | 50.5 µs | 52.5 µs | 1.46× | Yjs |
| 10 | Bytes on the wire | 173 KiB | 173 KiB | 58.9 KiB | 58.9 KiB | 2.93× | Yjs |
| 10 | Peak memory | 57.5 MiB | 57.5 MiB | 48.4 MiB | 48.4 MiB | 1.19× | Yjs |
| 10 | Memory retained | 4.92 MiB | 5.61 MiB | 2.51 MiB | 3.26 MiB | 1.96× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 570 ms | 571 ms | 1.24 s | 1.25 s | 0.458× | Loro |
| 50 | Throughput | 1,141 ops/s | 1,154 ops/s | 522 ops/s | 526 ops/s | 2.18× | Loro |
| 50 | Delivery p50 | 47.1 ms | 47.2 ms | 95 ms | 95.3 ms | 0.496× | Loro |
| 50 | Delivery p95 | 52 ms | 52.4 ms | 184 ms | 186 ms | 0.282× | Loro |
| 50 | Delivery p99 | 52 ms | 52.4 ms | 184 ms | 186 ms | 0.282× | Loro |
| 50 | Time to convergence | 48.1 ms | 48.2 ms | 184 ms | 186 ms | 0.261× | Loro |
| 50 | Operation p95 | 61.6 µs | 64.9 µs | 43.4 µs | 43.6 µs | 1.42× | Yjs |
| 50 | Bytes on the wire | 3.73 MiB | 3.73 MiB | 1.38 MiB | 1.38 MiB | 2.7× | Yjs |
| 50 | Peak memory | 358 MiB | 358 MiB | 190 MiB | 190 MiB | 1.88× | Yjs |
| 50 | Memory retained | 103 MiB | 107 MiB | 47.4 MiB | 52 MiB | 2.17× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 74.5 ms | 75.7 ms | 140 ms | 141 ms | 0.532× | Loro |
| 2 | Throughput | 8,052 ops/s | 8,073 ops/s | 4,286 ops/s | 4,290 ops/s | 1.88× | Loro |
| 2 | Delivery p50 | 420 µs | 425 µs | 843 µs | 845 µs | 0.498× | Loro |
| 2 | Delivery p95 | 477 µs | 484 µs | 1.05 ms | 1.08 ms | 0.453× | Loro |
| 2 | Delivery p99 | 509 µs | 546 µs | 1.14 ms | 1.14 ms | 0.447× | Loro |
| 2 | Delivery, first tenth of the rounds | 425 µs | 429 µs | 824 µs | 844 µs | 0.515× | Loro |
| 2 | Delivery, last tenth of the rounds | 417 µs | 419 µs | 855 µs | 859 µs | 0.487× | Loro |
| 2 | Time to convergence | 429 µs | 441 µs | 872 µs | 912 µs | 0.492× | Loro |
| 2 | Operation p95 | 23.5 µs | 24.3 µs | 15.5 µs | 15.5 µs | 1.52× | Yjs |
| 2 | Bytes on the wire | 149 KiB | 149 KiB | 41.3 KiB | 41.3 KiB | 3.61× | Yjs |
| 2 | Peak memory | 47.3 MiB | 47.3 MiB | 46.7 MiB | 46.7 MiB | 1.01× |  |
| 2 | Memory retained | 1.09 MiB | 1.73 MiB | 1.61 MiB | 1.61 MiB | 0.676× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 530 ms | 535 ms | 2.1 s | 2.1 s | 0.253× | Loro |
| 10 | Throughput | 5,660 ops/s | 5,685 ops/s | 1,429 ops/s | 1,442 ops/s | 3.96× | Loro |
| 10 | Delivery p50 | 3.13 ms | 3.16 ms | 13.4 ms | 13.4 ms | 0.234× | Loro |
| 10 | Delivery p95 | 3.3 ms | 3.33 ms | 15.1 ms | 15.2 ms | 0.219× | Loro |
| 10 | Delivery p99 | 3.51 ms | 3.53 ms | 15.5 ms | 15.6 ms | 0.226× | Loro |
| 10 | Delivery, first tenth of the rounds | 3.04 ms | 3.08 ms | 12.3 ms | 12.4 ms | 0.248× | Loro |
| 10 | Delivery, last tenth of the rounds | 3.18 ms | 3.18 ms | 13.6 ms | 13.6 ms | 0.234× | Loro |
| 10 | Time to convergence | 3.17 ms | 3.21 ms | 13.9 ms | 13.9 ms | 0.228× | Loro |
| 10 | Operation p95 | 27.9 µs | 28.7 µs | 42 µs | 43.8 µs | 0.665× | Loro |
| 10 | Bytes on the wire | 2.25 MiB | 2.25 MiB | 739 KiB | 739 KiB | 3.12× | Yjs |
| 10 | Peak memory | 139 MiB | 139 MiB | 152 MiB | 152 MiB | 0.913× |  |
| 10 | Memory retained | 26.7 MiB | 43.2 MiB | 34.4 MiB | 39.5 MiB | 0.774× |  |
