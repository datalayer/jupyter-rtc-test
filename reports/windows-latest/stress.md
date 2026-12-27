# Stress, many concurrent consumers: windows-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-27, commit `9a0e4a3`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `9a0e4a3` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 2 min 31 s |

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
| 2 | Measured time | 2.8 ms | 2.85 ms | 3.48 ms | 3.5 ms | 0.803× | Loro |
| 2 | Throughput | 7,153 ops/s | 7,262 ops/s | 5,744 ops/s | 5,819 ops/s | 1.25× | Loro |
| 2 | Delivery p50 | 486 µs | 489 µs | 651 µs | 657 µs | 0.747× | Loro |
| 2 | Delivery p95 | 594 µs | 668 µs | 684 µs | 702 µs | 0.868× | Loro |
| 2 | Delivery p99 | 594 µs | 668 µs | 684 µs | 702 µs | 0.868× | Loro |
| 2 | Time to convergence | 451 µs | 454 µs | 618 µs | 631 µs | 0.73× | Loro |
| 2 | Operation p95 | 28.1 µs | 28.8 µs | 12.7 µs | 16.7 µs | 2.21× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 39.8 MiB | 39.8 MiB | 37.6 MiB | 37.6 MiB | 1.06× |  |
| 2 | Memory retained | 32 KiB | 104 KiB | 84 KiB | 88 KiB | 0.381× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 30.9 ms | 34.2 ms | 51 ms | 51.7 ms | 0.605× | Loro |
| 10 | Throughput | 3,240 ops/s | 3,283 ops/s | 1,959 ops/s | 1,982 ops/s | 1.65× | Loro |
| 10 | Delivery p50 | 5.9 ms | 6.15 ms | 9.89 ms | 10 ms | 0.596× | Loro |
| 10 | Delivery p95 | 6.12 ms | 7.79 ms | 10.2 ms | 10.2 ms | 0.601× | Loro |
| 10 | Delivery p99 | 6.12 ms | 7.79 ms | 10.2 ms | 10.2 ms | 0.601× | Loro |
| 10 | Time to convergence | 5.91 ms | 6.87 ms | 9.89 ms | 9.91 ms | 0.597× | Loro |
| 10 | Operation p95 | 35.9 µs | 36.4 µs | 19.8 µs | 20.6 µs | 1.81× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 46 MiB | 46 MiB | 42.4 MiB | 42.4 MiB | 1.09× |  |
| 10 | Memory retained | 2.85 MiB | 3.14 MiB | 2.02 MiB | 2.49 MiB | 1.41× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 633 ms | 689 ms | 1.19 s | 1.21 s | 0.534× | Loro |
| 50 | Throughput | 789 ops/s | 807 ops/s | 421 ops/s | 452 ops/s | 1.87× | Loro |
| 50 | Delivery p50 | 129 ms | 131 ms | 217 ms | 246 ms | 0.594× | Loro |
| 50 | Delivery p95 | 139 ms | 197 ms | 251 ms | 291 ms | 0.553× | Loro |
| 50 | Delivery p99 | 139 ms | 197 ms | 251 ms | 291 ms | 0.553× | Loro |
| 50 | Time to convergence | 139 ms | 197 ms | 247 ms | 247 ms | 0.563× | Loro |
| 50 | Operation p95 | 17.1 µs | 19.4 µs | 60.1 µs | 61.6 µs | 0.285× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 140 MiB | 140 MiB | 104 MiB | 104 MiB | 1.34× | Yjs |
| 50 | Memory retained | 38.8 MiB | 41.6 MiB | 26 MiB | 27.9 MiB | 1.49× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.1 ms | 4.21 ms | 4.44 ms | 4.44 ms | 0.924× |  |
| 2 | Throughput | 5,853 ops/s | 5,952 ops/s | 5,410 ops/s | 5,459 ops/s | 1.08× |  |
| 2 | Delivery p50 | 506 µs | 509 µs | 655 µs | 656 µs | 0.773× | Loro |
| 2 | Delivery p95 | 919 µs | 940 µs | 750 µs | 755 µs | 1.23× | Yjs |
| 2 | Delivery p99 | 919 µs | 940 µs | 750 µs | 755 µs | 1.23× | Yjs |
| 2 | Time to convergence | 919 µs | 940 µs | 721 µs | 755 µs | 1.28× | Yjs |
| 2 | Operation p95 | 42.9 µs | 48.1 µs | 37.8 µs | 48.2 µs | 1.13× |  |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 42 MiB | 42 MiB | 39.2 MiB | 39.2 MiB | 1.07× |  |
| 2 | Memory retained | 408 KiB | 528 KiB | 368 KiB | 452 KiB | 1.11× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 41.5 ms | 41.6 ms | 58.5 ms | 59.1 ms | 0.709× | Loro |
| 10 | Throughput | 2,893 ops/s | 2,917 ops/s | 2,052 ops/s | 2,060 ops/s | 1.41× | Loro |
| 10 | Delivery p50 | 5.72 ms | 5.72 ms | 9.24 ms | 9.31 ms | 0.619× | Loro |
| 10 | Delivery p95 | 10.7 ms | 10.7 ms | 10.6 ms | 10.7 ms | 1.01× |  |
| 10 | Delivery p99 | 10.7 ms | 10.7 ms | 10.6 ms | 10.7 ms | 1.01× |  |
| 10 | Time to convergence | 10.7 ms | 10.7 ms | 10.6 ms | 10.7 ms | 1.01× |  |
| 10 | Operation p95 | 33.1 µs | 41.5 µs | 28.1 µs | 28.6 µs | 1.18× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 54.6 MiB | 54.6 MiB | 48.5 MiB | 48.5 MiB | 1.13× | Yjs |
| 10 | Memory retained | 5.46 MiB | 5.78 MiB | 3.88 MiB | 4.36 MiB | 1.41× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 928 ms | 955 ms | 1.27 s | 1.28 s | 0.729× | Loro |
| 50 | Throughput | 646 ops/s | 647 ops/s | 471 ops/s | 501 ops/s | 1.37× | Loro |
| 50 | Delivery p50 | 134 ms | 135 ms | 195 ms | 208 ms | 0.688× | Loro |
| 50 | Delivery p95 | 268 ms | 302 ms | 233 ms | 288 ms | 1.15× |  |
| 50 | Delivery p99 | 268 ms | 302 ms | 233 ms | 288 ms | 1.15× |  |
| 50 | Time to convergence | 268 ms | 302 ms | 233 ms | 288 ms | 1.15× |  |
| 50 | Operation p95 | 42.9 µs | 43.4 µs | 28.6 µs | 29.2 µs | 1.5× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 261 MiB | 261 MiB | 189 MiB | 189 MiB | 1.38× | Yjs |
| 50 | Memory retained | 73.5 MiB | 84.5 MiB | 50.3 MiB | 56 MiB | 1.46× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.33 ms | 2.41 ms | 1.77 ms | 1.77 ms | 1.32× | Yjs |
| 2 | Throughput | 3,431 ops/s | 3,483 ops/s | 4,528 ops/s | 4,542 ops/s | 0.758× | Yjs |
| 2 | Delivery p50 | 826 µs | 874 µs | 740 µs | 744 µs | 1.12× | Yjs |
| 2 | Delivery p95 | 1.03 ms | 1.06 ms | 753 µs | 769 µs | 1.37× | Yjs |
| 2 | Delivery p99 | 1.03 ms | 1.06 ms | 753 µs | 769 µs | 1.37× | Yjs |
| 2 | Time to convergence | 826 µs | 874 µs | 740 µs | 744 µs | 1.12× | Yjs |
| 2 | Operation p95 | 123 µs | 144 µs | 54.9 µs | 99.2 µs | 2.23× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 43.9 MiB | 43.9 MiB | 40.8 MiB | 40.8 MiB | 1.08× |  |
| 2 | Memory retained | 600 KiB | 712 KiB | 584 KiB | 832 KiB | 1.03× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 22.7 ms | 23.9 ms | 21.7 ms | 22.7 ms | 1.05× |  |
| 10 | Throughput | 1,760 ops/s | 1,781 ops/s | 1,840 ops/s | 1,843 ops/s | 0.957× |  |
| 10 | Delivery p50 | 10.3 ms | 10.7 ms | 10.2 ms | 10.5 ms | 1.01× |  |
| 10 | Delivery p95 | 10.7 ms | 11.2 ms | 10.4 ms | 11 ms | 1.03× |  |
| 10 | Delivery p99 | 10.7 ms | 11.2 ms | 10.4 ms | 11 ms | 1.03× |  |
| 10 | Time to convergence | 10.3 ms | 10.7 ms | 10.3 ms | 10.5 ms | 0.996× |  |
| 10 | Operation p95 | 73.3 µs | 98.3 µs | 46.3 µs | 54.9 µs | 1.58× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 58.6 MiB | 58.6 MiB | 53.1 MiB | 53.1 MiB | 1.1× |  |
| 10 | Memory retained | 6.32 MiB | 7.13 MiB | 4.82 MiB | 5.52 MiB | 1.31× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 480 ms | 495 ms | 438 ms | 456 ms | 1.1× |  |
| 50 | Throughput | 417 ops/s | 419 ops/s | 457 ops/s | 457 ops/s | 0.912× |  |
| 50 | Delivery p50 | 212 ms | 221 ms | 213 ms | 220 ms | 0.998× |  |
| 50 | Delivery p95 | 260 ms | 265 ms | 220 ms | 229 ms | 1.19× | Yjs |
| 50 | Delivery p99 | 260 ms | 265 ms | 220 ms | 229 ms | 1.19× | Yjs |
| 50 | Time to convergence | 260 ms | 265 ms | 220 ms | 229 ms | 1.19× | Yjs |
| 50 | Operation p95 | 78.1 µs | 82.9 µs | 45.4 µs | 50.3 µs | 1.72× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 275 MiB | 275 MiB | 213 MiB | 213 MiB | 1.29× | Yjs |
| 50 | Memory retained | 77.9 MiB | 87.2 MiB | 56.1 MiB | 63.1 MiB | 1.39× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.09 ms | 5.67 ms | 1.63 ms | 1.77 ms | 3.13× | Yjs |
| 2 | Throughput | 1,573 ops/s | 1,689 ops/s | 4,920 ops/s | 4,977 ops/s | 0.32× | Yjs |
| 2 | Delivery p50 | 825 µs | 894 µs | 727 µs | 763 µs | 1.14× | Yjs |
| 2 | Delivery p95 | 4.05 ms | 4.49 ms | 840 µs | 922 µs | 4.82× | Yjs |
| 2 | Delivery p99 | 4.05 ms | 4.49 ms | 840 µs | 922 µs | 4.82× | Yjs |
| 2 | Time to convergence | 825 µs | 894 µs | 727 µs | 763 µs | 1.14× | Yjs |
| 2 | Operation p95 | 84.3 µs | 102 µs | 23.9 µs | 24 µs | 3.53× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 65.7 MiB | 65.7 MiB | 60.7 MiB | 60.7 MiB | 1.08× |  |
| 2 | Memory retained | 6.75 MiB | 6.78 MiB | 5.91 MiB | 6.07 MiB | 1.14× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 33 ms | 33.6 ms | 20.4 ms | 21 ms | 1.62× | Yjs |
| 10 | Throughput | 1,211 ops/s | 1,249 ops/s | 1,958 ops/s | 1,988 ops/s | 0.619× | Yjs |
| 10 | Delivery p50 | 8.53 ms | 9.14 ms | 9.77 ms | 9.84 ms | 0.874× | Loro |
| 10 | Delivery p95 | 23.6 ms | 23.7 ms | 10.3 ms | 10.8 ms | 2.29× | Yjs |
| 10 | Delivery p99 | 23.6 ms | 23.7 ms | 10.3 ms | 10.8 ms | 2.29× | Yjs |
| 10 | Time to convergence | 8.53 ms | 9.14 ms | 9.77 ms | 9.84 ms | 0.874× | Loro |
| 10 | Operation p95 | 43 µs | 50.2 µs | 12.5 µs | 13 µs | 3.44× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 116 MiB | 116 MiB | 105 MiB | 105 MiB | 1.1× |  |
| 10 | Memory retained | 22.5 MiB | 22.6 MiB | 20.9 MiB | 22 MiB | 1.08× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 331 ms | 333 ms | 396 ms | 402 ms | 0.835× | Loro |
| 50 | Throughput | 605 ops/s | 614 ops/s | 505 ops/s | 512 ops/s | 1.2× | Loro |
| 50 | Delivery p50 | 138 ms | 143 ms | 193 ms | 194 ms | 0.714× | Loro |
| 50 | Delivery p95 | 187 ms | 189 ms | 200 ms | 207 ms | 0.932× |  |
| 50 | Delivery p99 | 187 ms | 189 ms | 200 ms | 207 ms | 0.932× |  |
| 50 | Time to convergence | 138 ms | 143 ms | 193 ms | 194 ms | 0.714× | Loro |
| 50 | Operation p95 | 25.3 µs | 30.5 µs | 11.9 µs | 12.1 µs | 2.13× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 380 MiB | 380 MiB | 333 MiB | 333 MiB | 1.14× | Yjs |
| 50 | Memory retained | 107 MiB | 111 MiB | 94.6 MiB | 98.7 MiB | 1.13× |  |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.39 ms | 1.44 ms | 2.25 ms | 2.3 ms | 0.616× | Loro |
| 2 | Throughput | 5,763 ops/s | 5,776 ops/s | 3,549 ops/s | 3,678 ops/s | 1.62× | Loro |
| 2 | Delivery p50 | 541 µs | 543 µs | 787 µs | 800 µs | 0.688× | Loro |
| 2 | Delivery p95 | 698 µs | 720 µs | 820 µs | 848 µs | 0.851× | Loro |
| 2 | Delivery p99 | 698 µs | 720 µs | 820 µs | 848 µs | 0.851× | Loro |
| 2 | Time to convergence | 541 µs | 543 µs | 787 µs | 800 µs | 0.688× | Loro |
| 2 | Operation p95 | 64.5 µs | 67.8 µs | 113 µs | 136 µs | 0.57× | Loro |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 42.5 MiB | 42.5 MiB | 41 MiB | 41 MiB | 1.04× |  |
| 2 | Memory retained | 616 KiB | 968 KiB | 756 KiB | 808 KiB | 0.815× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 13.4 ms | 13.6 ms | – | – | – |  |
| 10 | Throughput | 2,980 ops/s | 3,059 ops/s | – | – | – |  |
| 10 | Delivery p50 | 6.24 ms | 6.36 ms | – | – | – |  |
| 10 | Delivery p95 | 6.47 ms | 6.47 ms | – | – | – |  |
| 10 | Delivery p99 | 6.47 ms | 6.47 ms | – | – | – |  |
| 10 | Time to convergence | 6.24 ms | 6.36 ms | – | – | – |  |
| 10 | Operation p95 | 45.2 µs | 48 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 51.5 MiB | 51.5 MiB | – | – | – |  |
| 10 | Memory retained | 3.75 MiB | 3.94 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 222 ms | 229 ms | – | – | – |  |
| 50 | Throughput | 903 ops/s | 905 ops/s | – | – | – |  |
| 50 | Delivery p50 | 97.6 ms | 97.9 ms | – | – | – |  |
| 50 | Delivery p95 | 121 ms | 128 ms | – | – | – |  |
| 50 | Delivery p99 | 121 ms | 128 ms | – | – | – |  |
| 50 | Time to convergence | 121 ms | 128 ms | – | – | – |  |
| 50 | Operation p95 | 21.9 µs | 22.4 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 118 MiB | 118 MiB | – | – | – |  |
| 50 | Memory retained | 26.8 MiB | 33.7 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6 ms | 6.16 ms | 5.09 ms | 6.43 ms | 1.18× |  |
| 2 | Throughput | 3,997 ops/s | 4,130 ops/s | 4,713 ops/s | 4,731 ops/s | 0.848× |  |
| 2 | Delivery p50 | 459 µs | 463 µs | 404 µs | 421 µs | 1.13× | Yjs |
| 2 | Delivery p95 | 597 µs | 599 µs | 730 µs | 1.4 ms | 0.818× | Loro |
| 2 | Delivery p99 | 597 µs | 599 µs | 730 µs | 1.4 ms | 0.818× | Loro |
| 2 | Time to convergence | 553 µs | 556 µs | 730 µs | 1.11 ms | 0.758× | Loro |
| 2 | Operation p95 | 82.5 µs | 99 µs | 51.9 µs | 53.8 µs | 1.59× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 42.7 MiB | 42.7 MiB | 39.2 MiB | 39.2 MiB | 1.09× |  |
| 2 | Memory retained | 512 KiB | 712 KiB | 344 KiB | 380 KiB | 1.49× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 69.6 ms | 75.8 ms | 58 ms | 59.1 ms | 1.2× | Yjs |
| 10 | Throughput | 1,725 ops/s | 1,735 ops/s | 2,068 ops/s | 2,093 ops/s | 0.834× | Yjs |
| 10 | Delivery p50 | 5.97 ms | 6.15 ms | 4.93 ms | 5.05 ms | 1.21× | Yjs |
| 10 | Delivery p95 | 7.54 ms | 7.84 ms | 9.26 ms | 9.49 ms | 0.815× | Loro |
| 10 | Delivery p99 | 7.54 ms | 7.84 ms | 9.26 ms | 9.49 ms | 0.815× | Loro |
| 10 | Time to convergence | 7.54 ms | 7.66 ms | 9.26 ms | 9.49 ms | 0.815× | Loro |
| 10 | Operation p95 | 105 µs | 113 µs | 50 µs | 54.2 µs | 2.1× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 60.2 MiB | 60.2 MiB | 50 MiB | 50 MiB | 1.2× | Yjs |
| 10 | Memory retained | 7.12 MiB | 7.8 MiB | 3.84 MiB | 4.88 MiB | 1.86× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.6 s | 1.65 s | 1.5 s | 1.55 s | 1.06× |  |
| 50 | Throughput | 376 ops/s | 386 ops/s | 399 ops/s | 435 ops/s | 0.942× |  |
| 50 | Delivery p50 | 149 ms | 157 ms | 119 ms | 124 ms | 1.25× | Yjs |
| 50 | Delivery p95 | 191 ms | 209 ms | 278 ms | 291 ms | 0.688× | Loro |
| 50 | Delivery p99 | 191 ms | 209 ms | 278 ms | 291 ms | 0.688× | Loro |
| 50 | Time to convergence | 190 ms | 191 ms | 278 ms | 291 ms | 0.683× | Loro |
| 50 | Operation p95 | 95 µs | 135 µs | 56 µs | 58.6 µs | 1.7× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 383 MiB | 383 MiB | 213 MiB | 213 MiB | 1.8× | Yjs |
| 50 | Memory retained | 112 MiB | 128 MiB | 57.1 MiB | 65.2 MiB | 1.96× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 7.97 ms | 8.72 ms | – | – | – |  |
| 2 | Throughput | 4,516 ops/s | 4,602 ops/s | – | – | – |  |
| 2 | Delivery p50 | 363 µs | 374 µs | – | – | – |  |
| 2 | Delivery p95 | 583 µs | 1.36 ms | – | – | – |  |
| 2 | Delivery p99 | 583 µs | 1.36 ms | – | – | – |  |
| 2 | Time to convergence | 553 µs | 558 µs | – | – | – |  |
| 2 | Operation p95 | 86.5 µs | 97.4 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 42.6 MiB | 42.6 MiB | – | – | – |  |
| 2 | Memory retained | 404 KiB | 488 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 91.1 ms | 97.1 ms | – | – | – |  |
| 10 | Throughput | 1,975 ops/s | 2,021 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.11 ms | 5.51 ms | – | – | – |  |
| 10 | Delivery p95 | 8.37 ms | 8.37 ms | – | – | – |  |
| 10 | Delivery p99 | 8.37 ms | 8.37 ms | – | – | – |  |
| 10 | Time to convergence | 8.37 ms | 8.37 ms | – | – | – |  |
| 10 | Operation p95 | 73.9 µs | 94.4 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 60.7 MiB | 60.7 MiB | – | – | – |  |
| 10 | Memory retained | 7.71 MiB | 7.75 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 2.12 s | 2.16 s | – | – | – |  |
| 50 | Throughput | 424 ops/s | 426 ops/s | – | – | – |  |
| 50 | Delivery p50 | 124 ms | 124 ms | – | – | – |  |
| 50 | Delivery p95 | 218 ms | 219 ms | – | – | – |  |
| 50 | Delivery p99 | 218 ms | 219 ms | – | – | – |  |
| 50 | Time to convergence | 218 ms | 219 ms | – | – | – |  |
| 50 | Operation p95 | 72.7 µs | 75.3 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 414 MiB | 414 MiB | – | – | – |  |
| 50 | Memory retained | 116 MiB | 138 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 13.6 ms | 14.7 ms | 13.6 ms | 13.6 ms | 1× |  |
| 2 | Throughput | 4,991 ops/s | 5,312 ops/s | 5,001 ops/s | 5,047 ops/s | 0.998× |  |
| 2 | Delivery p50 | 454 µs | 468 µs | 427 µs | 430 µs | 1.06× |  |
| 2 | Delivery p95 | 644 µs | 681 µs | 758 µs | 792 µs | 0.85× | Loro |
| 2 | Delivery p99 | 644 µs | 681 µs | 758 µs | 792 µs | 0.85× | Loro |
| 2 | Time to convergence | 461 µs | 468 µs | 644 µs | 649 µs | 0.715× | Loro |
| 2 | Operation p95 | 64.5 µs | 65.1 µs | 38.8 µs | 41 µs | 1.66× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 43.4 MiB | 43.4 MiB | 40.2 MiB | 40.2 MiB | 1.08× |  |
| 2 | Memory retained | 1.25 MiB | 1.3 MiB | 1.14 MiB | 1.15 MiB | 1.1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 127 ms | 130 ms | 121 ms | 124 ms | 1.05× |  |
| 10 | Throughput | 2,674 ops/s | 2,744 ops/s | 2,811 ops/s | 2,879 ops/s | 0.951× |  |
| 10 | Delivery p50 | 3.77 ms | 3.88 ms | 4.97 ms | 5.01 ms | 0.759× | Loro |
| 10 | Delivery p95 | 8.02 ms | 8.11 ms | 9.6 ms | 11.9 ms | 0.835× | Loro |
| 10 | Delivery p99 | 8.02 ms | 8.11 ms | 9.6 ms | 11.9 ms | 0.835× | Loro |
| 10 | Time to convergence | 8.02 ms | 8.11 ms | 9.44 ms | 9.6 ms | 0.849× | Loro |
| 10 | Operation p95 | 46 µs | 47.7 µs | 29.5 µs | 31.7 µs | 1.56× | Yjs |
| 10 | Bytes on the wire | 344 KiB | 344 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 68.3 MiB | 68.3 MiB | 56.7 MiB | 56.7 MiB | 1.2× | Yjs |
| 10 | Memory retained | 9.5 MiB | 11.9 MiB | 7.13 MiB | 7.91 MiB | 1.33× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 4.22 s | 4.3 s | 2.39 s | 2.39 s | 1.77× | Yjs |
| 50 | Throughput | 402 ops/s | 403 ops/s | 711 ops/s | 750 ops/s | 0.566× | Yjs |
| 50 | Delivery p50 | 84.5 ms | 87.2 ms | 95.1 ms | 98.1 ms | 0.889× | Loro |
| 50 | Delivery p95 | 190 ms | 191 ms | 263 ms | 285 ms | 0.724× | Loro |
| 50 | Delivery p99 | 190 ms | 191 ms | 263 ms | 285 ms | 0.724× | Loro |
| 50 | Time to convergence | 190 ms | 191 ms | 230 ms | 285 ms | 0.825× | Loro |
| 50 | Operation p95 | 50.5 µs | 51.7 µs | 36.8 µs | 36.9 µs | 1.37× | Yjs |
| 50 | Bytes on the wire | 6.87 MiB | 6.87 MiB | 2.64 MiB | 2.64 MiB | 2.6× | Yjs |
| 50 | Peak memory | 516 MiB | 516 MiB | 334 MiB | 334 MiB | 1.55× | Yjs |
| 50 | Memory retained | 165 MiB | 166 MiB | 100 MiB | 109 MiB | 1.65× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 36.1 ms | 36.2 ms | 34.9 ms | 35.6 ms | 1.03× |  |
| 2 | Throughput | 388 ops/s | 406 ops/s | 401 ops/s | 417 ops/s | 0.968× |  |
| 2 | Delivery p50 | 339 µs | 343 µs | 396 µs | 398 µs | 0.856× | Loro |
| 2 | Delivery p95 | 33.8 ms | 33.9 ms | 32.4 ms | 33.2 ms | 1.04× |  |
| 2 | Delivery p99 | 33.8 ms | 33.9 ms | 32.4 ms | 33.2 ms | 1.04× |  |
| 2 | Time to convergence | 33.8 ms | 33.9 ms | 32.4 ms | 33.2 ms | 1.04× |  |
| 2 | Operation p95 | 37.7 µs | 43.2 µs | 17.1 µs | 19.6 µs | 2.2× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 40.5 MiB | 40.5 MiB | 37.8 MiB | 37.8 MiB | 1.07× |  |
| 2 | Memory retained | 92 KiB | 160 KiB | 148 KiB | 192 KiB | 0.622× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 35.7 ms | 35.8 ms | 34.4 ms | 34.7 ms | 1.04× |  |
| 10 | Throughput | 1,958 ops/s | 1,983 ops/s | 2,036 ops/s | 2,059 ops/s | 0.962× |  |
| 10 | Delivery p50 | 4.78 ms | 4.79 ms | 4.77 ms | 4.81 ms | 1× |  |
| 10 | Delivery p95 | 7.54 ms | 7.62 ms | 5.18 ms | 5.24 ms | 1.46× | Yjs |
| 10 | Delivery p99 | 7.54 ms | 7.62 ms | 5.18 ms | 5.24 ms | 1.46× | Yjs |
| 10 | Time to convergence | 7.54 ms | 7.62 ms | 4.76 ms | 4.79 ms | 1.58× | Yjs |
| 10 | Operation p95 | 30 µs | 31 µs | 16.6 µs | 16.8 µs | 1.81× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 47.7 MiB | 47.7 MiB | 42.3 MiB | 42.3 MiB | 1.13× | Yjs |
| 10 | Memory retained | 2.61 MiB | 3.89 MiB | 2.27 MiB | 2.43 MiB | 1.15× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.11 s | 1.11 s | 710 ms | 717 ms | 1.56× | Yjs |
| 50 | Throughput | 317 ops/s | 320 ops/s | 493 ops/s | 524 ops/s | 0.642× | Yjs |
| 50 | Delivery p50 | 173 ms | 179 ms | 99.5 ms | 101 ms | 1.73× | Yjs |
| 50 | Delivery p95 | 215 ms | 220 ms | 105 ms | 108 ms | 2.03× | Yjs |
| 50 | Delivery p99 | 215 ms | 220 ms | 105 ms | 108 ms | 2.03× | Yjs |
| 50 | Time to convergence | 199 ms | 203 ms | 99.3 ms | 108 ms | 2.01× | Yjs |
| 50 | Operation p95 | 32.8 µs | 33.9 µs | 27.6 µs | 29 µs | 1.19× | Yjs |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 169 MiB | 169 MiB | 105 MiB | 105 MiB | 1.61× | Yjs |
| 50 | Memory retained | 44.9 MiB | 54.1 MiB | 24.2 MiB | 27.9 MiB | 1.86× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.04 ms | 5.12 ms | 5.2 ms | 5.21 ms | 0.97× |  |
| 2 | Throughput | 5,156 ops/s | 5,170 ops/s | 5,003 ops/s | 5,077 ops/s | 1.03× |  |
| 2 | Delivery p50 | 319 µs | 325 µs | 367 µs | 371 µs | 0.869× | Loro |
| 2 | Delivery p95 | 505 µs | 551 µs | 642 µs | 658 µs | 0.786× | Loro |
| 2 | Delivery p99 | 505 µs | 551 µs | 642 µs | 658 µs | 0.786× | Loro |
| 2 | Time to convergence | 502 µs | 505 µs | 642 µs | 658 µs | 0.781× | Loro |
| 2 | Operation p95 | 73.3 µs | 75.6 µs | 38.6 µs | 41.7 µs | 1.9× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 41.7 MiB | 41.7 MiB | 38.9 MiB | 38.9 MiB | 1.07× |  |
| 2 | Memory retained | 292 KiB | 536 KiB | 248 KiB | 260 KiB | 1.18× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 53.7 ms | 54.2 ms | 65.5 ms | 66.9 ms | 0.82× | Loro |
| 10 | Throughput | 2,421 ops/s | 2,437 ops/s | 1,985 ops/s | 1,997 ops/s | 1.22× | Loro |
| 10 | Delivery p50 | 3.94 ms | 3.98 ms | 4.88 ms | 4.94 ms | 0.808× | Loro |
| 10 | Delivery p95 | 6.5 ms | 6.57 ms | 9.4 ms | 9.44 ms | 0.692× | Loro |
| 10 | Delivery p99 | 6.5 ms | 6.57 ms | 9.4 ms | 9.44 ms | 0.692× | Loro |
| 10 | Time to convergence | 6.5 ms | 6.57 ms | 9.4 ms | 9.44 ms | 0.692× | Loro |
| 10 | Operation p95 | 76 µs | 78.6 µs | 44.5 µs | 46.6 µs | 1.71× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 55.3 MiB | 55.3 MiB | 48.6 MiB | 48.6 MiB | 1.14× | Yjs |
| 10 | Memory retained | 5.23 MiB | 5.95 MiB | 3.48 MiB | 4.76 MiB | 1.5× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.21 s | 1.24 s | 1.35 s | 1.5 s | 0.896× | Loro |
| 50 | Throughput | 536 ops/s | 539 ops/s | 480 ops/s | 483 ops/s | 1.12× | Loro |
| 50 | Delivery p50 | 87.7 ms | 95.1 ms | 102 ms | 104 ms | 0.856× | Loro |
| 50 | Delivery p95 | 205 ms | 206 ms | 210 ms | 279 ms | 0.976× |  |
| 50 | Delivery p99 | 205 ms | 206 ms | 210 ms | 279 ms | 0.976× |  |
| 50 | Time to convergence | 205 ms | 206 ms | 210 ms | 279 ms | 0.976× |  |
| 50 | Operation p95 | 84.4 µs | 90.2 µs | 39.6 µs | 40.2 µs | 2.13× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 279 MiB | 279 MiB | 196 MiB | 196 MiB | 1.42× | Yjs |
| 50 | Memory retained | 76.8 MiB | 95.6 MiB | 51.1 MiB | 59.7 MiB | 1.5× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 98.7 ms | 110 ms | 155 ms | 156 ms | 0.636× | Loro |
| 2 | Throughput | 6,079 ops/s | 6,173 ops/s | 3,867 ops/s | 3,905 ops/s | 1.57× | Loro |
| 2 | Delivery p50 | 574 µs | 578 µs | 929 µs | 938 µs | 0.618× | Loro |
| 2 | Delivery p95 | 712 µs | 1.17 ms | 1.18 ms | 1.21 ms | 0.602× | Loro |
| 2 | Delivery p99 | 948 µs | 1.49 ms | 1.42 ms | 2.44 ms | 0.668× |  |
| 2 | Delivery, first tenth of the rounds | 580 µs | 623 µs | 951 µs | 976 µs | 0.61× | Loro |
| 2 | Delivery, last tenth of the rounds | 568 µs | 872 µs | 900 µs | 938 µs | 0.632× | Loro |
| 2 | Time to convergence | 578 µs | 1.76 ms | 927 µs | 938 µs | 0.624× |  |
| 2 | Operation p95 | 20.7 µs | 24.2 µs | 15.9 µs | 16 µs | 1.3× | Yjs |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 47.5 MiB | 47.5 MiB | 44.9 MiB | 44.9 MiB | 1.06× |  |
| 2 | Memory retained | 1.27 MiB | 1.41 MiB | 1.45 MiB | 1.74 MiB | 0.881× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 2.6 s | 2.64 s | 2.41 s | 2.41 s | 1.08× |  |
| 10 | Throughput | 1,155 ops/s | 1,212 ops/s | 1,247 ops/s | 1,269 ops/s | 0.926× |  |
| 10 | Delivery p50 | 16.8 ms | 17.2 ms | 15.1 ms | 15.3 ms | 1.11× | Yjs |
| 10 | Delivery p95 | 25.6 ms | 26.4 ms | 18.2 ms | 19.4 ms | 1.41× | Yjs |
| 10 | Delivery p99 | 31 ms | 31.5 ms | 19.2 ms | 21.3 ms | 1.61× | Yjs |
| 10 | Delivery, first tenth of the rounds | 8.4 ms | 8.58 ms | 14.2 ms | 14.4 ms | 0.591× | Loro |
| 10 | Delivery, last tenth of the rounds | 25.5 ms | 26 ms | 16.4 ms | 17.7 ms | 1.55× | Yjs |
| 10 | Time to convergence | 24.7 ms | 26.6 ms | 15.9 ms | 16.5 ms | 1.55× | Yjs |
| 10 | Operation p95 | 25.1 µs | 25.6 µs | 61.6 µs | 64.7 µs | 0.407× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 138 MiB | 138 MiB | 150 MiB | 150 MiB | 0.92× |  |
| 10 | Memory retained | 30.1 MiB | 35.6 MiB | 33.5 MiB | 39.8 MiB | 0.899× |  |
