# Stress, many concurrent consumers: windows-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-27, commit `bf68664`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `bf68664` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.1.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 4 min 40 s |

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
| 2 | Measured time | 6.15 ms | 6.16 ms | 8.53 ms | 8.55 ms | 0.721× | Loro |
| 2 | Throughput | 3,250 ops/s | 3,317 ops/s | 2,343 ops/s | 2,352 ops/s | 1.39× | Loro |
| 2 | Delivery p50 | 1.08 ms | 1.13 ms | 1.6 ms | 1.61 ms | 0.679× | Loro |
| 2 | Delivery p95 | 1.15 ms | 1.15 ms | 1.66 ms | 1.7 ms | 0.692× | Loro |
| 2 | Delivery p99 | 1.15 ms | 1.15 ms | 1.66 ms | 1.7 ms | 0.692× | Loro |
| 2 | Time to convergence | 1.08 ms | 1.08 ms | 1.59 ms | 1.6 ms | 0.682× | Loro |
| 2 | Operation p95 | 47.4 µs | 52 µs | 29.7 µs | 35 µs | 1.6× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 39.9 MiB | 39.9 MiB | 37.5 MiB | 37.5 MiB | 1.06× |  |
| 2 | Memory retained | 76 KiB | 100 KiB | 68 KiB | 80 KiB | 1.12× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 58.3 ms | 58.7 ms | 119 ms | 120 ms | 0.491× | Loro |
| 10 | Throughput | 1,715 ops/s | 1,763 ops/s | 842 ops/s | 869 ops/s | 2.04× | Loro |
| 10 | Delivery p50 | 11.1 ms | 11.3 ms | 22.9 ms | 23.3 ms | 0.486× | Loro |
| 10 | Delivery p95 | 11.2 ms | 11.7 ms | 24.2 ms | 26.5 ms | 0.463× | Loro |
| 10 | Delivery p99 | 11.2 ms | 11.7 ms | 24.2 ms | 26.5 ms | 0.463× | Loro |
| 10 | Time to convergence | 11 ms | 11.2 ms | 23.7 ms | 26.5 ms | 0.463× | Loro |
| 10 | Operation p95 | 55.9 µs | 56.7 µs | 33.9 µs | 34.2 µs | 1.65× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 45.8 MiB | 45.8 MiB | 42.1 MiB | 42.1 MiB | 1.09× |  |
| 10 | Memory retained | 2.88 MiB | 3.13 MiB | 2.07 MiB | 2.45 MiB | 1.39× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.05 s | 1.08 s | 2.71 s | 2.78 s | 0.39× | Loro |
| 50 | Throughput | 474 ops/s | 475 ops/s | 185 ops/s | 189 ops/s | 2.57× | Loro |
| 50 | Delivery p50 | 220 ms | 222 ms | 535 ms | 555 ms | 0.41× | Loro |
| 50 | Delivery p95 | 233 ms | 237 ms | 554 ms | 559 ms | 0.421× | Loro |
| 50 | Delivery p99 | 233 ms | 237 ms | 554 ms | 559 ms | 0.421× | Loro |
| 50 | Time to convergence | 233 ms | 237 ms | 552 ms | 555 ms | 0.423× | Loro |
| 50 | Operation p95 | 42.9 µs | 45.8 µs | 68.4 µs | 69.7 µs | 0.627× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 147 MiB | 147 MiB | 104 MiB | 104 MiB | 1.42× | Yjs |
| 50 | Memory retained | 38.8 MiB | 45.1 MiB | 25.8 MiB | 28.4 MiB | 1.51× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.59 ms | 8.66 ms | 11 ms | 11.1 ms | 0.779× | Loro |
| 2 | Throughput | 2,793 ops/s | 2,840 ops/s | 2,176 ops/s | 2,273 ops/s | 1.28× | Loro |
| 2 | Delivery p50 | 1.15 ms | 1.16 ms | 1.63 ms | 1.69 ms | 0.71× | Loro |
| 2 | Delivery p95 | 1.72 ms | 1.72 ms | 1.86 ms | 2.07 ms | 0.921× |  |
| 2 | Delivery p99 | 1.72 ms | 1.72 ms | 1.86 ms | 2.07 ms | 0.921× |  |
| 2 | Time to convergence | 1.72 ms | 1.72 ms | 1.79 ms | 1.86 ms | 0.959× |  |
| 2 | Operation p95 | 88 µs | 98.3 µs | 64.6 µs | 94 µs | 1.36× |  |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 42.1 MiB | 42.1 MiB | 38.9 MiB | 38.9 MiB | 1.08× |  |
| 2 | Memory retained | 372 KiB | 376 KiB | 344 KiB | 408 KiB | 1.08× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 83 ms | 94.2 ms | 144 ms | 148 ms | 0.577× | Loro |
| 10 | Throughput | 1,445 ops/s | 1,491 ops/s | 833 ops/s | 859 ops/s | 1.73× | Loro |
| 10 | Delivery p50 | 11.6 ms | 11.7 ms | 22.7 ms | 22.7 ms | 0.512× | Loro |
| 10 | Delivery p95 | 19.5 ms | 22.2 ms | 26.7 ms | 27.1 ms | 0.731× | Loro |
| 10 | Delivery p99 | 19.5 ms | 22.2 ms | 26.7 ms | 27.1 ms | 0.731× | Loro |
| 10 | Time to convergence | 19.5 ms | 22.2 ms | 26.7 ms | 26.9 ms | 0.731× | Loro |
| 10 | Operation p95 | 93.8 µs | 104 µs | 61.6 µs | 67.8 µs | 1.52× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 55.5 MiB | 55.5 MiB | 48.6 MiB | 48.6 MiB | 1.14× | Yjs |
| 10 | Memory retained | 5.65 MiB | 6.06 MiB | 4.11 MiB | 4.38 MiB | 1.37× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.55 s | 1.6 s | 3.33 s | 3.35 s | 0.467× | Loro |
| 50 | Throughput | 386 ops/s | 387 ops/s | 180 ops/s | 183 ops/s | 2.14× | Loro |
| 50 | Delivery p50 | 228 ms | 234 ms | 544 ms | 547 ms | 0.419× | Loro |
| 50 | Delivery p95 | 446 ms | 453 ms | 614 ms | 622 ms | 0.726× | Loro |
| 50 | Delivery p99 | 446 ms | 453 ms | 614 ms | 622 ms | 0.726× | Loro |
| 50 | Time to convergence | 446 ms | 453 ms | 614 ms | 622 ms | 0.726× | Loro |
| 50 | Operation p95 | 86.7 µs | 87.5 µs | 60.9 µs | 67.8 µs | 1.42× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 262 MiB | 262 MiB | 189 MiB | 189 MiB | 1.39× | Yjs |
| 50 | Memory retained | 74.6 MiB | 83.4 MiB | 50.1 MiB | 56.2 MiB | 1.49× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.52 ms | 4.54 ms | 4.18 ms | 4.26 ms | 1.08× |  |
| 2 | Throughput | 1,768 ops/s | 1,860 ops/s | 1,916 ops/s | 1,921 ops/s | 0.923× |  |
| 2 | Delivery p50 | 1.62 ms | 1.64 ms | 1.8 ms | 1.81 ms | 0.897× | Loro |
| 2 | Delivery p95 | 1.95 ms | 1.97 ms | 1.84 ms | 1.85 ms | 1.06× |  |
| 2 | Delivery p99 | 1.95 ms | 1.97 ms | 1.84 ms | 1.85 ms | 1.06× |  |
| 2 | Time to convergence | 1.62 ms | 1.64 ms | 1.81 ms | 1.83 ms | 0.895× | Loro |
| 2 | Operation p95 | 210 µs | 258 µs | 94.7 µs | 114 µs | 2.21× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 43.6 MiB | 43.6 MiB | 40.9 MiB | 40.9 MiB | 1.07× |  |
| 2 | Memory retained | 680 KiB | 1.24 MiB | 716 KiB | 752 KiB | 0.95× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 42.4 ms | 42.6 ms | 53.1 ms | 53.5 ms | 0.798× | Loro |
| 10 | Throughput | 944 ops/s | 951 ops/s | 754 ops/s | 758 ops/s | 1.25× | Loro |
| 10 | Delivery p50 | 19 ms | 19.2 ms | 24.6 ms | 25.2 ms | 0.773× | Loro |
| 10 | Delivery p95 | 19.3 ms | 19.4 ms | 25.7 ms | 25.7 ms | 0.753× | Loro |
| 10 | Delivery p99 | 19.3 ms | 19.4 ms | 25.7 ms | 25.7 ms | 0.753× | Loro |
| 10 | Time to convergence | 19.3 ms | 19.4 ms | 24.6 ms | 25.2 ms | 0.785× | Loro |
| 10 | Operation p95 | 154 µs | 158 µs | 106 µs | 107 µs | 1.45× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.52× | Yjs |
| 10 | Peak memory | 58.6 MiB | 58.6 MiB | 52.8 MiB | 52.8 MiB | 1.11× |  |
| 10 | Memory retained | 6.34 MiB | 6.55 MiB | 5.05 MiB | 5.54 MiB | 1.26× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 823 ms | 825 ms | 1.21 s | 1.23 s | 0.683× | Loro |
| 50 | Throughput | 243 ops/s | 250 ops/s | 166 ops/s | 169 ops/s | 1.46× | Loro |
| 50 | Delivery p50 | 358 ms | 358 ms | 584 ms | 591 ms | 0.613× | Loro |
| 50 | Delivery p95 | 444 ms | 446 ms | 608 ms | 622 ms | 0.731× | Loro |
| 50 | Delivery p99 | 444 ms | 446 ms | 608 ms | 622 ms | 0.731× | Loro |
| 50 | Time to convergence | 444 ms | 446 ms | 608 ms | 622 ms | 0.731× | Loro |
| 50 | Operation p95 | 165 µs | 170 µs | 112 µs | 114 µs | 1.47× | Yjs |
| 50 | Bytes on the wire | 2.72 MiB | 2.72 MiB | 1.65 MiB | 1.65 MiB | 1.65× | Yjs |
| 50 | Peak memory | 278 MiB | 278 MiB | 213 MiB | 213 MiB | 1.31× | Yjs |
| 50 | Memory retained | 78.4 MiB | 88.7 MiB | 56.5 MiB | 62.9 MiB | 1.39× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.43 ms | 8.53 ms | 3.63 ms | 3.66 ms | 2.32× | Yjs |
| 2 | Throughput | 949 ops/s | 970 ops/s | 2,203 ops/s | 2,221 ops/s | 0.431× | Yjs |
| 2 | Delivery p50 | 1.46 ms | 1.51 ms | 1.62 ms | 1.67 ms | 0.901× |  |
| 2 | Delivery p95 | 6.53 ms | 6.73 ms | 1.86 ms | 1.9 ms | 3.51× | Yjs |
| 2 | Delivery p99 | 6.53 ms | 6.73 ms | 1.86 ms | 1.9 ms | 3.51× | Yjs |
| 2 | Time to convergence | 1.46 ms | 1.51 ms | 1.62 ms | 1.67 ms | 0.901× |  |
| 2 | Operation p95 | 112 µs | 127 µs | 26.2 µs | 28.9 µs | 4.27× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 66.3 MiB | 66.3 MiB | 60.7 MiB | 60.7 MiB | 1.09× |  |
| 2 | Memory retained | 6.56 MiB | 6.95 MiB | 5.5 MiB | 5.68 MiB | 1.19× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 49.8 ms | 54.4 ms | 47.2 ms | 47.5 ms | 1.05× |  |
| 10 | Throughput | 804 ops/s | 810 ops/s | 847 ops/s | 849 ops/s | 0.949× |  |
| 10 | Delivery p50 | 12.6 ms | 12.6 ms | 22.9 ms | 22.9 ms | 0.55× | Loro |
| 10 | Delivery p95 | 35.7 ms | 40.4 ms | 23.9 ms | 24 ms | 1.49× | Yjs |
| 10 | Delivery p99 | 35.7 ms | 40.4 ms | 23.9 ms | 24 ms | 1.49× | Yjs |
| 10 | Time to convergence | 12.6 ms | 12.6 ms | 22.9 ms | 22.9 ms | 0.55× | Loro |
| 10 | Operation p95 | 56.7 µs | 56.8 µs | 20 µs | 24.6 µs | 2.83× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 116 MiB | 116 MiB | 105 MiB | 105 MiB | 1.1× |  |
| 10 | Memory retained | 20.5 MiB | 21.3 MiB | 20.6 MiB | 21.4 MiB | 0.994× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 498 ms | 501 ms | 985 ms | 996 ms | 0.505× | Loro |
| 50 | Throughput | 402 ops/s | 404 ops/s | 203 ops/s | 208 ops/s | 1.98× | Loro |
| 50 | Delivery p50 | 210 ms | 214 ms | 475 ms | 476 ms | 0.441× | Loro |
| 50 | Delivery p95 | 280 ms | 282 ms | 506 ms | 517 ms | 0.552× | Loro |
| 50 | Delivery p99 | 280 ms | 282 ms | 506 ms | 517 ms | 0.552× | Loro |
| 50 | Time to convergence | 210 ms | 214 ms | 475 ms | 476 ms | 0.441× | Loro |
| 50 | Operation p95 | 51.8 µs | 55.2 µs | 22 µs | 28.5 µs | 2.35× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 377 MiB | 377 MiB | 332 MiB | 332 MiB | 1.14× | Yjs |
| 50 | Memory retained | 106 MiB | 109 MiB | 97.8 MiB | 102 MiB | 1.09× |  |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.78 ms | 2.88 ms | 4.81 ms | 5.04 ms | 0.579× | Loro |
| 2 | Throughput | 2,876 ops/s | 2,917 ops/s | 1,664 ops/s | 1,674 ops/s | 1.73× | Loro |
| 2 | Delivery p50 | 1.18 ms | 1.23 ms | 1.8 ms | 1.83 ms | 0.654× | Loro |
| 2 | Delivery p95 | 1.3 ms | 1.34 ms | 1.83 ms | 1.94 ms | 0.712× | Loro |
| 2 | Delivery p99 | 1.3 ms | 1.34 ms | 1.83 ms | 1.94 ms | 0.712× | Loro |
| 2 | Time to convergence | 1.18 ms | 1.23 ms | 1.83 ms | 1.83 ms | 0.644× | Loro |
| 2 | Operation p95 | 84.8 µs | 89.5 µs | 174 µs | 208 µs | 0.487× | Loro |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 42.9 MiB | 42.9 MiB | 40.8 MiB | 40.8 MiB | 1.05× |  |
| 2 | Memory retained | 732 KiB | 1.2 MiB | 656 KiB | 800 KiB | 1.12× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 22.6 ms | 22.9 ms | – | – | – |  |
| 10 | Throughput | 1,770 ops/s | 1,784 ops/s | – | – | – |  |
| 10 | Delivery p50 | 10.6 ms | 10.7 ms | – | – | – |  |
| 10 | Delivery p95 | 10.8 ms | 10.9 ms | – | – | – |  |
| 10 | Delivery p99 | 10.8 ms | 10.9 ms | – | – | – |  |
| 10 | Time to convergence | 10.6 ms | 10.9 ms | – | – | – |  |
| 10 | Operation p95 | 55.3 µs | 79.8 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.8 KiB | 48.8 KiB | – | – | – |  |
| 10 | Peak memory | 51.3 MiB | 51.3 MiB | – | – | – |  |
| 10 | Memory retained | 3.79 MiB | 4.09 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 369 ms | 373 ms | – | – | – |  |
| 50 | Throughput | 543 ops/s | 545 ops/s | – | – | – |  |
| 50 | Delivery p50 | 162 ms | 163 ms | – | – | – |  |
| 50 | Delivery p95 | 200 ms | 203 ms | – | – | – |  |
| 50 | Delivery p99 | 200 ms | 203 ms | – | – | – |  |
| 50 | Time to convergence | 200 ms | 203 ms | – | – | – |  |
| 50 | Operation p95 | 48.4 µs | 54.1 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.16 MiB | 1.16 MiB | – | – | – |  |
| 50 | Peak memory | 119 MiB | 119 MiB | – | – | – |  |
| 50 | Memory retained | 26.6 MiB | 33.4 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 11.4 ms | 11.5 ms | 11.6 ms | 11.7 ms | 0.987× |  |
| 2 | Throughput | 2,101 ops/s | 2,101 ops/s | 2,074 ops/s | 2,088 ops/s | 1.01× |  |
| 2 | Delivery p50 | 908 µs | 927 µs | 942 µs | 968 µs | 0.964× |  |
| 2 | Delivery p95 | 1.14 ms | 1.16 ms | 1.59 ms | 1.6 ms | 0.715× | Loro |
| 2 | Delivery p99 | 1.14 ms | 1.16 ms | 1.59 ms | 1.6 ms | 0.715× | Loro |
| 2 | Time to convergence | 1.14 ms | 1.16 ms | 1.59 ms | 1.6 ms | 0.715× | Loro |
| 2 | Operation p95 | 121 µs | 135 µs | 79.4 µs | 80 µs | 1.53× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 42.4 MiB | 42.4 MiB | 39.4 MiB | 39.4 MiB | 1.08× |  |
| 2 | Memory retained | 392 KiB | 612 KiB | 328 KiB | 396 KiB | 1.2× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 125 ms | 126 ms | 141 ms | 141 ms | 0.89× | Loro |
| 10 | Throughput | 960 ops/s | 973 ops/s | 854 ops/s | 894 ops/s | 1.12× | Loro |
| 10 | Delivery p50 | 10.4 ms | 10.4 ms | 12 ms | 12 ms | 0.869× | Loro |
| 10 | Delivery p95 | 12.9 ms | 13 ms | 22.1 ms | 23.8 ms | 0.582× | Loro |
| 10 | Delivery p99 | 12.9 ms | 13 ms | 22.1 ms | 23.8 ms | 0.582× | Loro |
| 10 | Time to convergence | 12.9 ms | 13 ms | 22.1 ms | 23.8 ms | 0.582× | Loro |
| 10 | Operation p95 | 159 µs | 168 µs | 90.6 µs | 111 µs | 1.76× | Yjs |
| 10 | Bytes on the wire | 210 KiB | 210 KiB | 76.6 KiB | 76.6 KiB | 2.74× | Yjs |
| 10 | Peak memory | 59.4 MiB | 59.4 MiB | 49.7 MiB | 49.7 MiB | 1.19× | Yjs |
| 10 | Memory retained | 6.1 MiB | 7.97 MiB | 4.01 MiB | 5.05 MiB | 1.52× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.47 s | 2.48 s | 3.01 s | 3.09 s | 0.82× | Loro |
| 50 | Throughput | 243 ops/s | 245 ops/s | 199 ops/s | 201 ops/s | 1.22× | Loro |
| 50 | Delivery p50 | 219 ms | 225 ms | 249 ms | 249 ms | 0.879× | Loro |
| 50 | Delivery p95 | 311 ms | 312 ms | 537 ms | 562 ms | 0.578× | Loro |
| 50 | Delivery p99 | 311 ms | 312 ms | 537 ms | 562 ms | 0.578× | Loro |
| 50 | Time to convergence | 311 ms | 312 ms | 537 ms | 562 ms | 0.578× | Loro |
| 50 | Operation p95 | 154 µs | 157 µs | 89.9 µs | 92.1 µs | 1.71× | Yjs |
| 50 | Bytes on the wire | 4.97 MiB | 4.97 MiB | 1.74 MiB | 1.74 MiB | 2.86× | Yjs |
| 50 | Peak memory | 383 MiB | 383 MiB | 213 MiB | 213 MiB | 1.79× | Yjs |
| 50 | Memory retained | 112 MiB | 116 MiB | 57 MiB | 65.4 MiB | 1.97× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 16.5 ms | 16.6 ms | – | – | – |  |
| 2 | Throughput | 2,182 ops/s | 2,187 ops/s | – | – | – |  |
| 2 | Delivery p50 | 820 µs | 820 µs | – | – | – |  |
| 2 | Delivery p95 | 1.21 ms | 1.24 ms | – | – | – |  |
| 2 | Delivery p99 | 1.21 ms | 1.24 ms | – | – | – |  |
| 2 | Time to convergence | 1.21 ms | 1.24 ms | – | – | – |  |
| 2 | Operation p95 | 130 µs | 134 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 42.7 MiB | 42.7 MiB | – | – | – |  |
| 2 | Memory retained | 384 KiB | 588 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 169 ms | 172 ms | – | – | – |  |
| 10 | Throughput | 1,065 ops/s | 1,085 ops/s | – | – | – |  |
| 10 | Delivery p50 | 9.24 ms | 9.54 ms | – | – | – |  |
| 10 | Delivery p95 | 14.4 ms | 14.7 ms | – | – | – |  |
| 10 | Delivery p99 | 14.4 ms | 14.7 ms | – | – | – |  |
| 10 | Time to convergence | 14.4 ms | 14.7 ms | – | – | – |  |
| 10 | Operation p95 | 129 µs | 141 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 62 MiB | 62 MiB | – | – | – |  |
| 10 | Memory retained | 7.02 MiB | 8.54 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 3.42 s | 3.43 s | – | – | – |  |
| 50 | Throughput | 263 ops/s | 267 ops/s | – | – | – |  |
| 50 | Delivery p50 | 193 ms | 193 ms | – | – | – |  |
| 50 | Delivery p95 | 350 ms | 352 ms | – | – | – |  |
| 50 | Delivery p99 | 350 ms | 352 ms | – | – | – |  |
| 50 | Time to convergence | 350 ms | 352 ms | – | – | – |  |
| 50 | Operation p95 | 117 µs | 122 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.13 MiB | 6.13 MiB | – | – | – |  |
| 50 | Peak memory | 400 MiB | 400 MiB | – | – | – |  |
| 50 | Memory retained | 117 MiB | 138 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 25.9 ms | 26.7 ms | 29.7 ms | 30 ms | 0.871× | Loro |
| 2 | Throughput | 2,629 ops/s | 2,642 ops/s | 2,289 ops/s | 2,301 ops/s | 1.15× | Loro |
| 2 | Delivery p50 | 1.03 ms | 1.05 ms | 962 µs | 975 µs | 1.07× |  |
| 2 | Delivery p95 | 1.29 ms | 1.29 ms | 1.75 ms | 1.79 ms | 0.736× | Loro |
| 2 | Delivery p99 | 1.29 ms | 1.29 ms | 1.75 ms | 1.79 ms | 0.736× | Loro |
| 2 | Time to convergence | 1.16 ms | 1.18 ms | 1.58 ms | 1.61 ms | 0.736× | Loro |
| 2 | Operation p95 | 103 µs | 104 µs | 75.8 µs | 78.9 µs | 1.35× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 43.2 MiB | 43.2 MiB | 40 MiB | 40 MiB | 1.08× |  |
| 2 | Memory retained | 1.26 MiB | 1.45 MiB | 1.16 MiB | 1.17 MiB | 1.08× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 237 ms | 283 ms | 272 ms | 275 ms | 0.873× |  |
| 10 | Throughput | 1,434 ops/s | 1,546 ops/s | 1,252 ops/s | 1,269 ops/s | 1.15× |  |
| 10 | Delivery p50 | 6.8 ms | 8.62 ms | 11.6 ms | 11.7 ms | 0.586× | Loro |
| 10 | Delivery p95 | 16.1 ms | 20.1 ms | 22.6 ms | 24.6 ms | 0.713× | Loro |
| 10 | Delivery p99 | 16.1 ms | 20.1 ms | 22.6 ms | 24.6 ms | 0.713× | Loro |
| 10 | Time to convergence | 14.9 ms | 16.1 ms | 22.2 ms | 24.6 ms | 0.672× | Loro |
| 10 | Operation p95 | 93.3 µs | 139 µs | 59.9 µs | 61.3 µs | 1.56× | Yjs |
| 10 | Bytes on the wire | 345 KiB | 345 KiB | 131 KiB | 131 KiB | 2.63× | Yjs |
| 10 | Peak memory | 68.7 MiB | 68.7 MiB | 56.4 MiB | 56.4 MiB | 1.22× | Yjs |
| 10 | Memory retained | 9.3 MiB | 12.1 MiB | 7.15 MiB | 8.11 MiB | 1.3× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 6.78 s | 6.83 s | 5.74 s | 5.97 s | 1.18× | Yjs |
| 50 | Throughput | 251 ops/s | 253 ops/s | 296 ops/s | 311 ops/s | 0.847× | Yjs |
| 50 | Delivery p50 | 138 ms | 138 ms | 248 ms | 255 ms | 0.556× | Loro |
| 50 | Delivery p95 | 299 ms | 328 ms | 575 ms | 770 ms | 0.52× | Loro |
| 50 | Delivery p99 | 299 ms | 328 ms | 575 ms | 770 ms | 0.52× | Loro |
| 50 | Time to convergence | 299 ms | 315 ms | 548 ms | 575 ms | 0.546× | Loro |
| 50 | Operation p95 | 95.5 µs | 96.8 µs | 71.6 µs | 74.3 µs | 1.33× | Yjs |
| 50 | Bytes on the wire | 6.99 MiB | 6.99 MiB | 2.64 MiB | 2.64 MiB | 2.65× | Yjs |
| 50 | Peak memory | 525 MiB | 525 MiB | 333 MiB | 333 MiB | 1.57× | Yjs |
| 50 | Memory retained | 158 MiB | 167 MiB | 100 MiB | 109 MiB | 1.57× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 39.5 ms | 42.5 ms | 41.1 ms | 41.5 ms | 0.959× |  |
| 2 | Throughput | 355 ops/s | 361 ops/s | 340 ops/s | 388 ops/s | 1.04× |  |
| 2 | Delivery p50 | 808 µs | 850 µs | 960 µs | 968 µs | 0.842× |  |
| 2 | Delivery p95 | 33.8 ms | 37.5 ms | 35 ms | 35.5 ms | 0.966× |  |
| 2 | Delivery p99 | 33.8 ms | 37.5 ms | 35 ms | 35.5 ms | 0.966× |  |
| 2 | Time to convergence | 33.8 ms | 37.5 ms | 35 ms | 35.5 ms | 0.966× |  |
| 2 | Operation p95 | 75.2 µs | 76.6 µs | 59.8 µs | 80.2 µs | 1.26× |  |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 40.4 MiB | 40.4 MiB | 37.9 MiB | 37.9 MiB | 1.06× |  |
| 2 | Memory retained | 128 KiB | 156 KiB | 108 KiB | 140 KiB | 1.19× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 62.8 ms | 70 ms | 89.9 ms | 96.9 ms | 0.698× | Loro |
| 10 | Throughput | 1,115 ops/s | 1,138 ops/s | 778 ops/s | 788 ops/s | 1.43× | Loro |
| 10 | Delivery p50 | 8.08 ms | 8.44 ms | 12.4 ms | 12.9 ms | 0.65× | Loro |
| 10 | Delivery p95 | 11.7 ms | 13.7 ms | 13 ms | 16.9 ms | 0.899× |  |
| 10 | Delivery p99 | 11.7 ms | 13.7 ms | 13 ms | 16.9 ms | 0.899× |  |
| 10 | Time to convergence | 7.92 ms | 7.97 ms | 12.4 ms | 16.3 ms | 0.638× | Loro |
| 10 | Operation p95 | 54.8 µs | 83.2 µs | 52.5 µs | 54.7 µs | 1.04× |  |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 47.2 MiB | 47.2 MiB | 42.1 MiB | 42.1 MiB | 1.12× | Yjs |
| 10 | Memory retained | 3.4 MiB | 3.41 MiB | 2.23 MiB | 2.44 MiB | 1.52× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.5 s | 2.58 s | 1.93 s | 2.08 s | 1.29× | Yjs |
| 50 | Throughput | 140 ops/s | 144 ops/s | 181 ops/s | 186 ops/s | 0.772× | Yjs |
| 50 | Delivery p50 | 341 ms | 372 ms | 273 ms | 299 ms | 1.25× | Yjs |
| 50 | Delivery p95 | 527 ms | 532 ms | 287 ms | 308 ms | 1.84× | Yjs |
| 50 | Delivery p99 | 527 ms | 532 ms | 287 ms | 308 ms | 1.84× | Yjs |
| 50 | Time to convergence | 527 ms | 532 ms | 265 ms | 284 ms | 1.99× | Yjs |
| 50 | Operation p95 | 66.2 µs | 69 µs | 54.4 µs | 61.5 µs | 1.22× |  |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 166 MiB | 166 MiB | 105 MiB | 105 MiB | 1.58× | Yjs |
| 50 | Memory retained | 39.7 MiB | 55.2 MiB | 24.3 MiB | 28 MiB | 1.63× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 10.7 ms | 11 ms | 12.6 ms | 13.2 ms | 0.855× | Loro |
| 2 | Throughput | 2,421 ops/s | 2,451 ops/s | 2,070 ops/s | 2,116 ops/s | 1.17× | Loro |
| 2 | Delivery p50 | 721 µs | 732 µs | 903 µs | 926 µs | 0.799× | Loro |
| 2 | Delivery p95 | 1.09 ms | 1.11 ms | 1.6 ms | 1.64 ms | 0.679× | Loro |
| 2 | Delivery p99 | 1.09 ms | 1.11 ms | 1.6 ms | 1.64 ms | 0.679× | Loro |
| 2 | Time to convergence | 1.09 ms | 1.11 ms | 1.6 ms | 1.64 ms | 0.679× | Loro |
| 2 | Operation p95 | 112 µs | 117 µs | 78.2 µs | 78.4 µs | 1.44× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 41.7 MiB | 41.7 MiB | 38.9 MiB | 38.9 MiB | 1.07× |  |
| 2 | Memory retained | 256 KiB | 508 KiB | 252 KiB | 288 KiB | 1.02× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 113 ms | 119 ms | 181 ms | 181 ms | 0.627× | Loro |
| 10 | Throughput | 1,148 ops/s | 1,273 ops/s | 720 ops/s | 748 ops/s | 1.59× | Loro |
| 10 | Delivery p50 | 8.04 ms | 8.6 ms | 13.2 ms | 13.3 ms | 0.608× | Loro |
| 10 | Delivery p95 | 12.6 ms | 13.6 ms | 24.9 ms | 25.9 ms | 0.508× | Loro |
| 10 | Delivery p99 | 12.6 ms | 13.6 ms | 24.9 ms | 25.9 ms | 0.508× | Loro |
| 10 | Time to convergence | 12.6 ms | 13.6 ms | 24.9 ms | 25.9 ms | 0.508× | Loro |
| 10 | Operation p95 | 124 µs | 145 µs | 84.4 µs | 87.9 µs | 1.47× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 54.7 MiB | 54.7 MiB | 48.6 MiB | 48.6 MiB | 1.12× | Yjs |
| 10 | Memory retained | 5.11 MiB | 5.64 MiB | 3.54 MiB | 4.83 MiB | 1.45× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.96 s | 1.96 s | 3.71 s | 3.82 s | 0.528× | Loro |
| 50 | Throughput | 332 ops/s | 338 ops/s | 175 ops/s | 179 ops/s | 1.89× | Loro |
| 50 | Delivery p50 | 144 ms | 146 ms | 283 ms | 287 ms | 0.509× | Loro |
| 50 | Delivery p95 | 335 ms | 343 ms | 552 ms | 557 ms | 0.607× | Loro |
| 50 | Delivery p99 | 335 ms | 343 ms | 552 ms | 557 ms | 0.607× | Loro |
| 50 | Time to convergence | 335 ms | 343 ms | 552 ms | 557 ms | 0.607× | Loro |
| 50 | Operation p95 | 127 µs | 129 µs | 90.6 µs | 96.5 µs | 1.4× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 290 MiB | 290 MiB | 197 MiB | 197 MiB | 1.48× | Yjs |
| 50 | Memory retained | 87.9 MiB | 96.4 MiB | 51 MiB | 59.4 MiB | 1.72× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 211 ms | 214 ms | 355 ms | 363 ms | 0.595× | Loro |
| 2 | Throughput | 2,842 ops/s | 2,851 ops/s | 1,690 ops/s | 1,706 ops/s | 1.68× | Loro |
| 2 | Delivery p50 | 1.22 ms | 1.25 ms | 2.17 ms | 2.23 ms | 0.563× | Loro |
| 2 | Delivery p95 | 1.4 ms | 1.41 ms | 2.72 ms | 2.76 ms | 0.516× | Loro |
| 2 | Delivery p99 | 1.6 ms | 1.69 ms | 2.82 ms | 2.9 ms | 0.566× | Loro |
| 2 | Delivery, first tenth of the rounds | 1.28 ms | 1.29 ms | 2.18 ms | 2.22 ms | 0.587× | Loro |
| 2 | Delivery, last tenth of the rounds | 1.23 ms | 1.26 ms | 2.14 ms | 2.18 ms | 0.574× | Loro |
| 2 | Time to convergence | 1.21 ms | 1.33 ms | 2.14 ms | 2.23 ms | 0.567× | Loro |
| 2 | Operation p95 | 40 µs | 40.3 µs | 34.4 µs | 35.8 µs | 1.16× | Yjs |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 47.5 MiB | 47.5 MiB | 45.3 MiB | 45.3 MiB | 1.05× |  |
| 2 | Memory retained | 1.18 MiB | 2.55 MiB | 1.56 MiB | 1.64 MiB | 0.755× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 3.73 s | 3.74 s | 5.36 s | 5.4 s | 0.696× | Loro |
| 10 | Throughput | 805 ops/s | 812 ops/s | 560 ops/s | 565 ops/s | 1.44× | Loro |
| 10 | Delivery p50 | 23.9 ms | 25.1 ms | 34.5 ms | 34.7 ms | 0.692× | Loro |
| 10 | Delivery p95 | 33.7 ms | 34.4 ms | 39.7 ms | 40.1 ms | 0.85× | Loro |
| 10 | Delivery p99 | 36.5 ms | 39.2 ms | 42.8 ms | 43.5 ms | 0.853× | Loro |
| 10 | Delivery, first tenth of the rounds | 13.9 ms | 14.1 ms | 34.1 ms | 34.6 ms | 0.407× | Loro |
| 10 | Delivery, last tenth of the rounds | 33.7 ms | 34.2 ms | 35.1 ms | 35.7 ms | 0.961× |  |
| 10 | Time to convergence | 34.6 ms | 34.7 ms | 36.4 ms | 37.4 ms | 0.951× |  |
| 10 | Operation p95 | 41.1 µs | 41.3 µs | 65 µs | 65.3 µs | 0.632× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 146 MiB | 146 MiB | 149 MiB | 149 MiB | 0.981× |  |
| 10 | Memory retained | 35.7 MiB | 38.5 MiB | 33.4 MiB | 39.3 MiB | 1.07× |  |
