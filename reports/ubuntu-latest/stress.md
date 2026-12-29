# Stress, many concurrent consumers: ubuntu-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-29, commit `13ff81f`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-29, commit `13ff81f` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 5 min 50 s |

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
| 2 | Measured time | 2.9 ms | 2.9 ms | 4.02 ms | 4.06 ms | 0.721× | Loro |
| 2 | Throughput | 6,908 ops/s | 6,947 ops/s | 4,978 ops/s | 5,012 ops/s | 1.39× | Loro |
| 2 | Delivery p50 | 534 µs | 535 µs | 733 µs | 736 µs | 0.729× | Loro |
| 2 | Delivery p95 | 574 µs | 626 µs | 799 µs | 884 µs | 0.718× | Loro |
| 2 | Delivery p99 | 574 µs | 626 µs | 799 µs | 884 µs | 0.718× | Loro |
| 2 | Time to convergence | 534 µs | 551 µs | 706 µs | 725 µs | 0.756× | Loro |
| 2 | Operation p95 | 22.9 µs | 24.6 µs | 17.9 µs | 32.8 µs | 1.28× |  |
| 2 | Bytes on the wire | 3.43 KiB | 3.43 KiB | 963 B | 963 B | 3.65× | Yjs |
| 2 | Peak memory | 42.5 MiB | 42.5 MiB | 39 MiB | 39 MiB | 1.09× |  |
| 2 | Memory retained | 88 KiB | 128 KiB | 84 KiB | 108 KiB | 1.05× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 16.8 ms | 18.7 ms | 51.7 ms | 52.4 ms | 0.324× | Loro |
| 10 | Throughput | 5,967 ops/s | 5,972 ops/s | 1,934 ops/s | 1,980 ops/s | 3.08× | Loro |
| 10 | Delivery p50 | 3.18 ms | 3.26 ms | 9.82 ms | 9.83 ms | 0.324× | Loro |
| 10 | Delivery p95 | 3.3 ms | 4.37 ms | 11.3 ms | 11.9 ms | 0.291× | Loro |
| 10 | Delivery p99 | 3.3 ms | 4.37 ms | 11.3 ms | 11.9 ms | 0.291× | Loro |
| 10 | Time to convergence | 3.19 ms | 3.26 ms | 9.69 ms | 9.69 ms | 0.329× | Loro |
| 10 | Operation p95 | 20.2 µs | 20.6 µs | 18 µs | 18.4 µs | 1.12× | Yjs |
| 10 | Bytes on the wire | 58.2 KiB | 58.2 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 45.8 MiB | 45.8 MiB | 42.2 MiB | 42.2 MiB | 1.09× |  |
| 10 | Memory retained | 1.01 MiB | 1.6 MiB | 1016 KiB | 1.39 MiB | 1.02× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 271 ms | 273 ms | 1.13 s | 1.15 s | 0.239× | Loro |
| 50 | Throughput | 1,843 ops/s | 1,856 ops/s | 441 ops/s | 450 ops/s | 4.18× | Loro |
| 50 | Delivery p50 | 57.9 ms | 57.9 ms | 224 ms | 227 ms | 0.258× | Loro |
| 50 | Delivery p95 | 60.5 ms | 60.7 ms | 226 ms | 228 ms | 0.268× | Loro |
| 50 | Delivery p99 | 60.5 ms | 60.7 ms | 226 ms | 228 ms | 0.268× | Loro |
| 50 | Time to convergence | 60.5 ms | 60.7 ms | 226 ms | 228 ms | 0.268× | Loro |
| 50 | Operation p95 | 16.5 µs | 17.2 µs | 45.8 µs | 54.5 µs | 0.359× | Loro |
| 50 | Bytes on the wire | 1.14 MiB | 1.14 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 115 MiB | 115 MiB | 98.1 MiB | 98.1 MiB | 1.17× | Yjs |
| 50 | Memory retained | 24.8 MiB | 27.3 MiB | 18.7 MiB | 21.3 MiB | 1.32× |  |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.18 s | 1.19 s | 4.51 s | 4.63 s | 0.262× | Loro |
| 100 | Throughput | 847 ops/s | 848 ops/s | 221 ops/s | 223 ops/s | 3.82× | Loro |
| 100 | Delivery p50 | 265 ms | 267 ms | 904 ms | 904 ms | 0.293× | Loro |
| 100 | Delivery p95 | 274 ms | 275 ms | 909 ms | 960 ms | 0.301× | Loro |
| 100 | Delivery p99 | 274 ms | 275 ms | 909 ms | 960 ms | 0.301× | Loro |
| 100 | Time to convergence | 274 ms | 275 ms | 907 ms | 952 ms | 0.302× | Loro |
| 100 | Operation p95 | 16.4 µs | 16.9 µs | 91.7 µs | 92.6 µs | 0.179× | Loro |
| 100 | Bytes on the wire | 4.41 MiB | 4.41 MiB | 1.48 MiB | 1.48 MiB | 2.97× | Yjs |
| 100 | Peak memory | 331 MiB | 331 MiB | 258 MiB | 258 MiB | 1.28× | Yjs |
| 100 | Memory retained | 94.4 MiB | 99.8 MiB | 71 MiB | 77.1 MiB | 1.33× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.42 ms | 4.49 ms | 5.02 ms | 5.06 ms | 0.88× | Loro |
| 2 | Throughput | 5,435 ops/s | 5,652 ops/s | 4,784 ops/s | 4,805 ops/s | 1.14× | Loro |
| 2 | Delivery p50 | 558 µs | 582 µs | 737 µs | 741 µs | 0.757× | Loro |
| 2 | Delivery p95 | 969 µs | 997 µs | 844 µs | 871 µs | 1.15× | Yjs |
| 2 | Delivery p99 | 969 µs | 997 µs | 844 µs | 871 µs | 1.15× | Yjs |
| 2 | Time to convergence | 969 µs | 997 µs | 844 µs | 871 µs | 1.15× | Yjs |
| 2 | Operation p95 | 60.9 µs | 66 µs | 40.6 µs | 41.6 µs | 1.5× | Yjs |
| 2 | Bytes on the wire | 6.04 KiB | 6.04 KiB | 3.04 KiB | 3.04 KiB | 1.99× | Yjs |
| 2 | Peak memory | 44.1 MiB | 44.1 MiB | 40.2 MiB | 40.2 MiB | 1.1× |  |
| 2 | Memory retained | 336 KiB | 360 KiB | 236 KiB | 244 KiB | 1.42× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 29.4 ms | 29.5 ms | 61.9 ms | 62.6 ms | 0.475× | Loro |
| 10 | Throughput | 4,083 ops/s | 4,145 ops/s | 1,938 ops/s | 1,944 ops/s | 2.11× | Loro |
| 10 | Delivery p50 | 3.62 ms | 3.67 ms | 9.77 ms | 9.86 ms | 0.371× | Loro |
| 10 | Delivery p95 | 8.16 ms | 8.19 ms | 10.9 ms | 11.2 ms | 0.748× | Loro |
| 10 | Delivery p99 | 8.16 ms | 8.19 ms | 10.9 ms | 11.2 ms | 0.748× | Loro |
| 10 | Time to convergence | 8.16 ms | 8.19 ms | 10.9 ms | 11.2 ms | 0.748× | Loro |
| 10 | Operation p95 | 52.8 µs | 55.9 µs | 36.1 µs | 36.4 µs | 1.46× | Yjs |
| 10 | Bytes on the wire | 104 KiB | 104 KiB | 54.5 KiB | 54.5 KiB | 1.91× | Yjs |
| 10 | Peak memory | 55.4 MiB | 55.4 MiB | 47.9 MiB | 47.9 MiB | 1.16× | Yjs |
| 10 | Memory retained | 3.92 MiB | 4.24 MiB | 2.49 MiB | 2.95 MiB | 1.57× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 472 ms | 473 ms | 1.34 s | 1.37 s | 0.352× | Loro |
| 50 | Throughput | 1,271 ops/s | 1,282 ops/s | 447 ops/s | 450 ops/s | 2.84× | Loro |
| 50 | Delivery p50 | 64.4 ms | 64.6 ms | 217 ms | 220 ms | 0.297× | Loro |
| 50 | Delivery p95 | 160 ms | 160 ms | 246 ms | 249 ms | 0.649× | Loro |
| 50 | Delivery p99 | 160 ms | 160 ms | 246 ms | 249 ms | 0.649× | Loro |
| 50 | Time to convergence | 160 ms | 160 ms | 246 ms | 249 ms | 0.649× | Loro |
| 50 | Operation p95 | 55.3 µs | 55.7 µs | 36.7 µs | 37.6 µs | 1.51× | Yjs |
| 50 | Bytes on the wire | 2.13 MiB | 2.13 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 233 MiB | 233 MiB | 182 MiB | 182 MiB | 1.28× | Yjs |
| 50 | Memory retained | 62.8 MiB | 66.6 MiB | 44.9 MiB | 48.3 MiB | 1.4× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 2.02 s | 2.04 s | 5.78 s | 5.83 s | 0.349× | Loro |
| 100 | Throughput | 595 ops/s | 598 ops/s | 208 ops/s | 209 ops/s | 2.87× | Loro |
| 100 | Delivery p50 | 294 ms | 295 ms | 938 ms | 950 ms | 0.314× | Loro |
| 100 | Delivery p95 | 684 ms | 684 ms | 1.11 s | 1.12 s | 0.615× | Loro |
| 100 | Delivery p99 | 684 ms | 684 ms | 1.11 s | 1.12 s | 0.615× | Loro |
| 100 | Time to convergence | 684 ms | 684 ms | 1.11 s | 1.12 s | 0.615× | Loro |
| 100 | Operation p95 | 56.8 µs | 58.3 µs | 39.9 µs | 40.2 µs | 1.42× | Yjs |
| 100 | Bytes on the wire | 8.32 MiB | 8.32 MiB | 4.87 MiB | 4.87 MiB | 1.71× | Yjs |
| 100 | Peak memory | 725 MiB | 725 MiB | 564 MiB | 564 MiB | 1.28× | Yjs |
| 100 | Memory retained | 221 MiB | 229 MiB | 169 MiB | 176 MiB | 1.31× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.74 ms | 2.77 ms | 2.11 ms | 2.18 ms | 1.3× | Yjs |
| 2 | Throughput | 2,917 ops/s | 2,952 ops/s | 3,793 ops/s | 3,839 ops/s | 0.769× | Yjs |
| 2 | Delivery p50 | 857 µs | 866 µs | 857 µs | 870 µs | 1× |  |
| 2 | Delivery p95 | 1.22 ms | 1.25 ms | 899 µs | 935 µs | 1.36× | Yjs |
| 2 | Delivery p99 | 1.22 ms | 1.25 ms | 899 µs | 935 µs | 1.36× | Yjs |
| 2 | Time to convergence | 857 µs | 866 µs | 857 µs | 870 µs | 1× |  |
| 2 | Operation p95 | 191 µs | 200 µs | 66 µs | 88.7 µs | 2.9× | Yjs |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 45.6 MiB | 45.6 MiB | 41.8 MiB | 41.8 MiB | 1.09× |  |
| 2 | Memory retained | 580 KiB | 596 KiB | 444 KiB | 456 KiB | 1.31× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 19.2 ms | 19.3 ms | 23.6 ms | 24.4 ms | 0.816× | Loro |
| 10 | Throughput | 2,081 ops/s | 2,091 ops/s | 1,698 ops/s | 1,700 ops/s | 1.23× | Loro |
| 10 | Delivery p50 | 7.47 ms | 7.51 ms | 11 ms | 11.4 ms | 0.68× | Loro |
| 10 | Delivery p95 | 9.48 ms | 9.58 ms | 11.1 ms | 11.5 ms | 0.857× | Loro |
| 10 | Delivery p99 | 9.48 ms | 9.58 ms | 11.1 ms | 11.5 ms | 0.857× | Loro |
| 10 | Time to convergence | 7.47 ms | 7.51 ms | 11.1 ms | 11.4 ms | 0.676× | Loro |
| 10 | Operation p95 | 82.5 µs | 84.3 µs | 53.1 µs | 54.1 µs | 1.55× | Yjs |
| 10 | Bytes on the wire | 84.2 KiB | 84.2 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 58.7 MiB | 58.7 MiB | 52.3 MiB | 52.3 MiB | 1.12× | Yjs |
| 10 | Memory retained | 4.55 MiB | 5 MiB | 3.56 MiB | 4.03 MiB | 1.28× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 302 ms | 305 ms | 495 ms | 495 ms | 0.609× | Loro |
| 50 | Throughput | 663 ops/s | 664 ops/s | 404 ops/s | 404 ops/s | 1.64× | Loro |
| 50 | Delivery p50 | 133 ms | 134 ms | 242 ms | 243 ms | 0.55× | Loro |
| 50 | Delivery p95 | 158 ms | 160 ms | 245 ms | 246 ms | 0.643× | Loro |
| 50 | Delivery p99 | 158 ms | 160 ms | 245 ms | 246 ms | 0.643× | Loro |
| 50 | Time to convergence | 158 ms | 160 ms | 245 ms | 246 ms | 0.643× | Loro |
| 50 | Operation p95 | 68.6 µs | 70.8 µs | 51.6 µs | 53 µs | 1.33× | Yjs |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 265 MiB | 265 MiB | 207 MiB | 207 MiB | 1.28× | Yjs |
| 50 | Memory retained | 70 MiB | 74.1 MiB | 51.7 MiB | 55.3 MiB | 1.35× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.2 s | 1.2 s | 2.1 s | 2.11 s | 0.572× | Loro |
| 100 | Throughput | 334 ops/s | 335 ops/s | 191 ops/s | 192 ops/s | 1.75× | Loro |
| 100 | Delivery p50 | 487 ms | 488 ms | 981 ms | 1 s | 0.497× | Loro |
| 100 | Delivery p95 | 690 ms | 691 ms | 1.09 s | 1.1 s | 0.634× | Loro |
| 100 | Delivery p99 | 690 ms | 691 ms | 1.09 s | 1.1 s | 0.634× | Loro |
| 100 | Time to convergence | 690 ms | 691 ms | 1.09 s | 1.1 s | 0.634× | Loro |
| 100 | Operation p95 | 72.4 µs | 73.6 µs | 66.7 µs | 70.9 µs | 1.09× |  |
| 100 | Bytes on the wire | 7.15 MiB | 7.15 MiB | 6.54 MiB | 6.54 MiB | 1.09× |  |
| 100 | Peak memory | 853 MiB | 853 MiB | 634 MiB | 634 MiB | 1.34× | Yjs |
| 100 | Memory retained | 259 MiB | 268 MiB | 188 MiB | 196 MiB | 1.37× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.19 ms | 5.3 ms | 1.71 ms | 1.73 ms | 3.03× | Yjs |
| 2 | Throughput | 1,542 ops/s | 1,565 ops/s | 4,674 ops/s | 4,737 ops/s | 0.33× | Yjs |
| 2 | Delivery p50 | 1.22 ms | 1.23 ms | 773 µs | 808 µs | 1.58× | Yjs |
| 2 | Delivery p95 | 3.77 ms | 3.87 ms | 853 µs | 867 µs | 4.42× | Yjs |
| 2 | Delivery p99 | 3.77 ms | 3.87 ms | 853 µs | 867 µs | 4.42× | Yjs |
| 2 | Time to convergence | 1.22 ms | 1.23 ms | 773 µs | 808 µs | 1.58× | Yjs |
| 2 | Operation p95 | 104 µs | 115 µs | 15.3 µs | 15.6 µs | 6.79× | Yjs |
| 2 | Bytes on the wire | 1.84 KiB | 1.84 KiB | 243 B | 243 B | 7.75× | Yjs |
| 2 | Peak memory | 66.4 MiB | 66.4 MiB | 60.9 MiB | 60.9 MiB | 1.09× |  |
| 2 | Memory retained | 3.48 MiB | 3.54 MiB | 3.7 MiB | 3.72 MiB | 0.939× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 28.5 ms | 28.7 ms | 20.6 ms | 20.7 ms | 1.38× | Yjs |
| 10 | Throughput | 1,405 ops/s | 1,412 ops/s | 1,938 ops/s | 1,951 ops/s | 0.725× | Yjs |
| 10 | Delivery p50 | 5.59 ms | 5.6 ms | 9.97 ms | 9.97 ms | 0.56× | Loro |
| 10 | Delivery p95 | 22.3 ms | 22.5 ms | 10.3 ms | 10.4 ms | 2.16× | Yjs |
| 10 | Delivery p99 | 22.3 ms | 22.5 ms | 10.3 ms | 10.4 ms | 2.16× | Yjs |
| 10 | Time to convergence | 5.59 ms | 5.6 ms | 9.97 ms | 9.97 ms | 0.56× | Loro |
| 10 | Operation p95 | 25.5 µs | 26.2 µs | 10.3 µs | 10.5 µs | 2.48× | Yjs |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 118 MiB | 118 MiB | 103 MiB | 103 MiB | 1.15× | Yjs |
| 10 | Memory retained | 19.2 MiB | 19.4 MiB | 17.9 MiB | 18.2 MiB | 1.07× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 192 ms | 193 ms | 407 ms | 410 ms | 0.472× | Loro |
| 50 | Throughput | 1,041 ops/s | 1,051 ops/s | 491 ops/s | 491 ops/s | 2.12× | Loro |
| 50 | Delivery p50 | 59.8 ms | 59.8 ms | 196 ms | 197 ms | 0.305× | Loro |
| 50 | Delivery p95 | 130 ms | 131 ms | 211 ms | 211 ms | 0.615× | Loro |
| 50 | Delivery p99 | 130 ms | 131 ms | 211 ms | 211 ms | 0.615× | Loro |
| 50 | Time to convergence | 59.8 ms | 59.8 ms | 196 ms | 197 ms | 0.305× | Loro |
| 50 | Operation p95 | 21.5 µs | 21.8 µs | 10.6 µs | 10.7 µs | 2.02× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 383 MiB | 383 MiB | 320 MiB | 320 MiB | 1.2× | Yjs |
| 50 | Memory retained | 101 MiB | 103 MiB | 87.1 MiB | 92.4 MiB | 1.16× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 572 ms | 575 ms | 1.45 s | 1.46 s | 0.395× | Loro |
| 100 | Throughput | 699 ops/s | 703 ops/s | 276 ops/s | 277 ops/s | 2.53× | Loro |
| 100 | Delivery p50 | 258 ms | 260 ms | 694 ms | 696 ms | 0.372× | Loro |
| 100 | Delivery p95 | 307 ms | 312 ms | 751 ms | 760 ms | 0.409× | Loro |
| 100 | Delivery p99 | 307 ms | 312 ms | 751 ms | 760 ms | 0.409× | Loro |
| 100 | Time to convergence | 258 ms | 260 ms | 694 ms | 696 ms | 0.372× | Loro |
| 100 | Operation p95 | 19.8 µs | 20 µs | 10.7 µs | 10.8 µs | 1.86× | Yjs |
| 100 | Bytes on the wire | 2.39 MiB | 2.39 MiB | 318 KiB | 318 KiB | 7.69× | Yjs |
| 100 | Peak memory | 761 MiB | 761 MiB | 597 MiB | 597 MiB | 1.27× | Yjs |
| 100 | Memory retained | 220 MiB | 226 MiB | 180 MiB | 185 MiB | 1.23× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.73 ms | 1.75 ms | 2.66 ms | 2.67 ms | 0.648× | Loro |
| 2 | Throughput | 4,636 ops/s | 4,674 ops/s | 3,004 ops/s | 3,096 ops/s | 1.54× | Loro |
| 2 | Delivery p50 | 580 µs | 591 µs | 888 µs | 900 µs | 0.653× | Loro |
| 2 | Delivery p95 | 944 µs | 944 µs | 952 µs | 954 µs | 0.992× |  |
| 2 | Delivery p99 | 944 µs | 944 µs | 952 µs | 954 µs | 0.992× |  |
| 2 | Time to convergence | 580 µs | 591 µs | 888 µs | 900 µs | 0.653× | Loro |
| 2 | Operation p95 | 110 µs | 116 µs | 130 µs | 145 µs | 0.846× | Loro |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 44.9 MiB | 44.9 MiB | 41.5 MiB | 41.5 MiB | 1.08× |  |
| 2 | Memory retained | 452 KiB | 468 KiB | 428 KiB | 436 KiB | 1.06× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 9.14 ms | 9.32 ms | – | – | – |  |
| 10 | Throughput | 4,378 ops/s | 4,393 ops/s | – | – | – |  |
| 10 | Delivery p50 | 3.3 ms | 3.39 ms | – | – | – |  |
| 10 | Delivery p95 | 5.31 ms | 5.37 ms | – | – | – |  |
| 10 | Delivery p99 | 5.31 ms | 5.37 ms | – | – | – |  |
| 10 | Time to convergence | 3.3 ms | 3.39 ms | – | – | – |  |
| 10 | Operation p95 | 28 µs | 28 µs | – | – | – |  |
| 10 | Bytes on the wire | 29.9 KiB | 29.9 KiB | – | – | – |  |
| 10 | Peak memory | 51.9 MiB | 51.9 MiB | – | – | – |  |
| 10 | Memory retained | 2.56 MiB | 2.79 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 113 ms | 114 ms | – | – | – |  |
| 50 | Throughput | 1,762 ops/s | 1,774 ops/s | – | – | – |  |
| 50 | Delivery p50 | 48.1 ms | 48.4 ms | – | – | – |  |
| 50 | Delivery p95 | 62.8 ms | 62.9 ms | – | – | – |  |
| 50 | Delivery p99 | 62.8 ms | 62.9 ms | – | – | – |  |
| 50 | Time to convergence | 62.8 ms | 62.9 ms | – | – | – |  |
| 50 | Operation p95 | 17.1 µs | 17.5 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 610 KiB | – | – | – |  |
| 50 | Peak memory | 108 MiB | 108 MiB | – | – | – |  |
| 50 | Memory retained | 20.5 MiB | 22.4 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 10 clients did not pass | | | |
| 100 | Measured time | 471 ms | 474 ms | – | – | – |  |
| 100 | Throughput | 849 ops/s | 849 ops/s | – | – | – |  |
| 100 | Delivery p50 | 161 ms | 162 ms | – | – | – |  |
| 100 | Delivery p95 | 305 ms | 308 ms | – | – | – |  |
| 100 | Delivery p99 | 305 ms | 308 ms | – | – | – |  |
| 100 | Time to convergence | 305 ms | 308 ms | – | – | – |  |
| 100 | Operation p95 | 17.9 µs | 19 µs | – | – | – |  |
| 100 | Bytes on the wire | 2.31 MiB | 2.31 MiB | – | – | – |  |
| 100 | Peak memory | 230 MiB | 230 MiB | – | – | – |  |
| 100 | Memory retained | 60 MiB | 64.3 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 7.11 ms | 7.12 ms | 6.06 ms | 6.12 ms | 1.17× | Yjs |
| 2 | Throughput | 3,376 ops/s | 3,386 ops/s | 3,962 ops/s | 4,022 ops/s | 0.852× | Yjs |
| 2 | Delivery p50 | 562 µs | 563 µs | 490 µs | 498 µs | 1.15× | Yjs |
| 2 | Delivery p95 | 749 µs | 752 µs | 760 µs | 785 µs | 0.985× |  |
| 2 | Delivery p99 | 749 µs | 752 µs | 760 µs | 785 µs | 0.985× |  |
| 2 | Time to convergence | 546 µs | 547 µs | 760 µs | 785 µs | 0.718× | Loro |
| 2 | Operation p95 | 91.7 µs | 94.7 µs | 56.2 µs | 65.6 µs | 1.63× | Yjs |
| 2 | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.4× | Yjs |
| 2 | Peak memory | 44.4 MiB | 44.4 MiB | 40.5 MiB | 40.5 MiB | 1.1× |  |
| 2 | Memory retained | 404 KiB | 432 KiB | 256 KiB | 260 KiB | 1.58× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 49.7 ms | 50.2 ms | 65.4 ms | 65.7 ms | 0.759× | Loro |
| 10 | Throughput | 2,416 ops/s | 2,430 ops/s | 1,834 ops/s | 1,846 ops/s | 1.32× | Loro |
| 10 | Delivery p50 | 4.08 ms | 4.15 ms | 5.55 ms | 5.55 ms | 0.736× | Loro |
| 10 | Delivery p95 | 5 ms | 5.1 ms | 10.5 ms | 10.5 ms | 0.479× | Loro |
| 10 | Delivery p99 | 5 ms | 5.1 ms | 10.5 ms | 10.5 ms | 0.479× | Loro |
| 10 | Time to convergence | 3.92 ms | 3.94 ms | 10.5 ms | 10.5 ms | 0.375× | Loro |
| 10 | Operation p95 | 81.7 µs | 83.1 µs | 64.3 µs | 64.9 µs | 1.27× | Yjs |
| 10 | Bytes on the wire | 199 KiB | 199 KiB | 76.6 KiB | 76.6 KiB | 2.59× | Yjs |
| 10 | Peak memory | 61.4 MiB | 61.4 MiB | 49.5 MiB | 49.5 MiB | 1.24× | Yjs |
| 10 | Memory retained | 6.08 MiB | 6.26 MiB | 2.84 MiB | 3.61 MiB | 2.14× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 860 ms | 876 ms | 1.29 s | 1.29 s | 0.667× | Loro |
| 50 | Throughput | 698 ops/s | 701 ops/s | 465 ops/s | 473 ops/s | 1.5× | Loro |
| 50 | Delivery p50 | 77.4 ms | 80.8 ms | 102 ms | 102 ms | 0.759× | Loro |
| 50 | Delivery p95 | 82.7 ms | 84.2 ms | 229 ms | 237 ms | 0.362× | Loro |
| 50 | Delivery p99 | 82.7 ms | 84.2 ms | 229 ms | 237 ms | 0.362× | Loro |
| 50 | Time to convergence | 77.2 ms | 82.1 ms | 229 ms | 237 ms | 0.338× | Loro |
| 50 | Operation p95 | 89 µs | 92 µs | 54.5 µs | 55.1 µs | 1.63× | Yjs |
| 50 | Bytes on the wire | 4.28 MiB | 4.28 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 386 MiB | 386 MiB | 206 MiB | 206 MiB | 1.88× | Yjs |
| 50 | Memory retained | 108 MiB | 124 MiB | 52.1 MiB | 56.8 MiB | 2.08× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 3.82 s | 3.85 s | 5.71 s | 5.72 s | 0.668× | Loro |
| 100 | Throughput | 315 ops/s | 317 ops/s | 210 ops/s | 212 ops/s | 1.5× | Loro |
| 100 | Delivery p50 | 364 ms | 366 ms | 452 ms | 460 ms | 0.806× | Loro |
| 100 | Delivery p95 | 373 ms | 390 ms | 1.07 s | 1.1 s | 0.348× | Loro |
| 100 | Delivery p99 | 373 ms | 390 ms | 1.07 s | 1.1 s | 0.348× | Loro |
| 100 | Time to convergence | 368 ms | 370 ms | 1.07 s | 1.1 s | 0.343× | Loro |
| 100 | Operation p95 | 94.8 µs | 97.2 µs | 75.2 µs | 75.4 µs | 1.26× | Yjs |
| 100 | Bytes on the wire | 16.8 MiB | 16.8 MiB | 6.87 MiB | 6.87 MiB | 2.45× | Yjs |
| 100 | Peak memory | 1.4 GiB | 1.4 GiB | 656 MiB | 656 MiB | 2.18× | Yjs |
| 100 | Memory retained | 455 MiB | 466 MiB | 199 MiB | 210 MiB | 2.28× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 9.45 ms | 9.48 ms | – | – | – |  |
| 2 | Throughput | 3,809 ops/s | 3,834 ops/s | – | – | – |  |
| 2 | Delivery p50 | 459 µs | 463 µs | – | – | – |  |
| 2 | Delivery p95 | 609 µs | 616 µs | – | – | – |  |
| 2 | Delivery p99 | 609 µs | 616 µs | – | – | – |  |
| 2 | Time to convergence | 527 µs | 530 µs | – | – | – |  |
| 2 | Operation p95 | 84.1 µs | 85 µs | – | – | – |  |
| 2 | Bytes on the wire | 12 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 44.2 MiB | 44.2 MiB | – | – | – |  |
| 2 | Memory retained | 404 KiB | 416 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 62.7 ms | 62.9 ms | – | – | – |  |
| 10 | Throughput | 2,872 ops/s | 2,884 ops/s | – | – | – |  |
| 10 | Delivery p50 | 3.48 ms | 3.48 ms | – | – | – |  |
| 10 | Delivery p95 | 4.1 ms | 4.19 ms | – | – | – |  |
| 10 | Delivery p99 | 4.1 ms | 4.19 ms | – | – | – |  |
| 10 | Time to convergence | 3.85 ms | 3.93 ms | – | – | – |  |
| 10 | Operation p95 | 73.7 µs | 76.7 µs | – | – | – |  |
| 10 | Bytes on the wire | 246 KiB | 246 KiB | – | – | – |  |
| 10 | Peak memory | 60.6 MiB | 60.6 MiB | – | – | – |  |
| 10 | Memory retained | 5.5 MiB | 6.2 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 1.11 s | 1.12 s | – | – | – |  |
| 50 | Throughput | 812 ops/s | 822 ops/s | – | – | – |  |
| 50 | Delivery p50 | 66.3 ms | 67 ms | – | – | – |  |
| 50 | Delivery p95 | 80 ms | 80.2 ms | – | – | – |  |
| 50 | Delivery p99 | 80 ms | 80.2 ms | – | – | – |  |
| 50 | Time to convergence | 80 ms | 80.2 ms | – | – | – |  |
| 50 | Operation p95 | 68.1 µs | 68.2 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.14 MiB | 5.14 MiB | – | – | – |  |
| 50 | Peak memory | 391 MiB | 391 MiB | – | – | – |  |
| 50 | Memory retained | 119 MiB | 119 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 2 clients did not pass | | | |
| 100 | Measured time | 5.06 s | 5.15 s | – | – | – |  |
| 100 | Throughput | 355 ops/s | 362 ops/s | – | – | – |  |
| 100 | Delivery p50 | 307 ms | 314 ms | – | – | – |  |
| 100 | Delivery p95 | 372 ms | 377 ms | – | – | – |  |
| 100 | Delivery p99 | 372 ms | 377 ms | – | – | – |  |
| 100 | Time to convergence | 372 ms | 374 ms | – | – | – |  |
| 100 | Operation p95 | 74.8 µs | 74.9 µs | – | – | – |  |
| 100 | Bytes on the wire | 20.1 MiB | 20.1 MiB | – | – | – |  |
| 100 | Peak memory | 1.37 GiB | 1.37 GiB | – | – | – |  |
| 100 | Memory retained | 447 MiB | 457 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 13.4 ms | 13.5 ms | 14.7 ms | 14.8 ms | 0.908× |  |
| 2 | Throughput | 5,087 ops/s | 5,135 ops/s | 4,621 ops/s | 4,673 ops/s | 1.1× |  |
| 2 | Delivery p50 | 495 µs | 501 µs | 472 µs | 486 µs | 1.05× |  |
| 2 | Delivery p95 | 659 µs | 669 µs | 803 µs | 824 µs | 0.821× | Loro |
| 2 | Delivery p99 | 659 µs | 669 µs | 803 µs | 824 µs | 0.821× | Loro |
| 2 | Time to convergence | 533 µs | 541 µs | 718 µs | 723 µs | 0.742× | Loro |
| 2 | Operation p95 | 75.6 µs | 79.3 µs | 52.5 µs | 55 µs | 1.44× | Yjs |
| 2 | Bytes on the wire | 24.6 KiB | 24.6 KiB | 13.8 KiB | 13.8 KiB | 1.78× | Yjs |
| 2 | Peak memory | 44.9 MiB | 44.9 MiB | 41 MiB | 41 MiB | 1.09× |  |
| 2 | Memory retained | 524 KiB | 544 KiB | 516 KiB | 528 KiB | 1.02× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 84.7 ms | 85.1 ms | 124 ms | 125 ms | 0.685× | Loro |
| 10 | Throughput | 4,012 ops/s | 4,060 ops/s | 2,747 ops/s | 2,747 ops/s | 1.46× | Loro |
| 10 | Delivery p50 | 2.18 ms | 2.22 ms | 5.23 ms | 5.24 ms | 0.416× | Loro |
| 10 | Delivery p95 | 3.9 ms | 4.18 ms | 10 ms | 10.1 ms | 0.39× | Loro |
| 10 | Delivery p99 | 3.9 ms | 4.18 ms | 10 ms | 10.1 ms | 0.39× | Loro |
| 10 | Time to convergence | 3.61 ms | 3.67 ms | 9.89 ms | 10 ms | 0.365× | Loro |
| 10 | Operation p95 | 54 µs | 54 µs | 37.6 µs | 38.4 µs | 1.44× | Yjs |
| 10 | Bytes on the wire | 289 KiB | 289 KiB | 131 KiB | 131 KiB | 2.2× | Yjs |
| 10 | Peak memory | 65.9 MiB | 65.9 MiB | 54.4 MiB | 54.4 MiB | 1.21× | Yjs |
| 10 | Memory retained | 7.24 MiB | 8.15 MiB | 4.69 MiB | 5.18 MiB | 1.54× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.48 s | 1.49 s | 2.32 s | 2.33 s | 0.639× | Loro |
| 50 | Throughput | 1,146 ops/s | 1,148 ops/s | 732 ops/s | 735 ops/s | 1.57× | Loro |
| 50 | Delivery p50 | 39.3 ms | 39.5 ms | 101 ms | 102 ms | 0.387× | Loro |
| 50 | Delivery p95 | 78.9 ms | 79.5 ms | 227 ms | 229 ms | 0.347× | Loro |
| 50 | Delivery p99 | 78.9 ms | 79.5 ms | 227 ms | 229 ms | 0.347× | Loro |
| 50 | Time to convergence | 78.9 ms | 79.5 ms | 227 ms | 229 ms | 0.347× | Loro |
| 50 | Operation p95 | 59.3 µs | 61.4 µs | 42 µs | 42.2 µs | 1.41× | Yjs |
| 50 | Bytes on the wire | 4.9 MiB | 4.9 MiB | 2.68 MiB | 2.68 MiB | 1.83× | Yjs |
| 50 | Peak memory | 494 MiB | 494 MiB | 317 MiB | 317 MiB | 1.56× | Yjs |
| 50 | Memory retained | 148 MiB | 162 MiB | 89.2 MiB | 92.7 MiB | 1.66× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 27.5 ms | 27.9 ms | 27.6 ms | 27.6 ms | 0.997× |  |
| 2 | Throughput | 509 ops/s | 533 ops/s | 508 ops/s | 527 ops/s | 1× |  |
| 2 | Delivery p50 | 445 µs | 654 µs | 471 µs | 478 µs | 0.946× |  |
| 2 | Delivery p95 | 24.6 ms | 24.8 ms | 24.5 ms | 24.6 ms | 1× |  |
| 2 | Delivery p99 | 24.6 ms | 24.8 ms | 24.5 ms | 24.6 ms | 1× |  |
| 2 | Time to convergence | 24.6 ms | 24.8 ms | 24.5 ms | 24.6 ms | 1× |  |
| 2 | Operation p95 | 70.7 µs | 176 µs | 22.4 µs | 31.2 µs | 3.16× | Yjs |
| 2 | Bytes on the wire | 21.2 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.16× | Yjs |
| 2 | Peak memory | 42.7 MiB | 42.7 MiB | 39.2 MiB | 39.2 MiB | 1.09× |  |
| 2 | Memory retained | 80 KiB | 112 KiB | 96 KiB | 128 KiB | 0.833× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 29.4 ms | 29.9 ms | 36.5 ms | 36.7 ms | 0.806× | Loro |
| 10 | Throughput | 2,380 ops/s | 2,411 ops/s | 1,918 ops/s | 1,932 ops/s | 1.24× | Loro |
| 10 | Delivery p50 | 3.98 ms | 4.08 ms | 4.96 ms | 5.03 ms | 0.802× | Loro |
| 10 | Delivery p95 | 5.97 ms | 6.18 ms | 5.66 ms | 5.69 ms | 1.05× |  |
| 10 | Delivery p99 | 5.97 ms | 6.18 ms | 5.66 ms | 5.69 ms | 1.05× |  |
| 10 | Time to convergence | 5.97 ms | 6.18 ms | 5.03 ms | 5.06 ms | 1.19× | Yjs |
| 10 | Operation p95 | 28.4 µs | 29.1 µs | 20.9 µs | 21.4 µs | 1.36× | Yjs |
| 10 | Bytes on the wire | 138 KiB | 138 KiB | 77.2 KiB | 77.2 KiB | 1.79× | Yjs |
| 10 | Peak memory | 48 MiB | 48 MiB | 42.2 MiB | 42.2 MiB | 1.14× | Yjs |
| 10 | Memory retained | 1.73 MiB | 2.24 MiB | 972 KiB | 1.41 MiB | 1.83× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 519 ms | 520 ms | 776 ms | 793 ms | 0.668× | Loro |
| 50 | Throughput | 674 ops/s | 680 ops/s | 451 ops/s | 454 ops/s | 1.5× | Loro |
| 50 | Delivery p50 | 73.2 ms | 74.1 ms | 110 ms | 113 ms | 0.667× | Loro |
| 50 | Delivery p95 | 93 ms | 93.1 ms | 112 ms | 116 ms | 0.83× | Loro |
| 50 | Delivery p99 | 93 ms | 93.1 ms | 112 ms | 116 ms | 0.83× | Loro |
| 50 | Time to convergence | 55 ms | 55.5 ms | 109 ms | 111 ms | 0.506× | Loro |
| 50 | Operation p95 | 21.5 µs | 21.9 µs | 27.6 µs | 28 µs | 0.779× | Loro |
| 50 | Bytes on the wire | 3 MiB | 3 MiB | 1.75 MiB | 1.75 MiB | 1.71× | Yjs |
| 50 | Peak memory | 150 MiB | 150 MiB | 98.1 MiB | 98.1 MiB | 1.53× | Yjs |
| 50 | Memory retained | 36.1 MiB | 39.2 MiB | 18.2 MiB | 20.8 MiB | 1.98× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 2.32 s | 2.34 s | 3.26 s | 3.31 s | 0.714× | Loro |
| 100 | Throughput | 301 ops/s | 302 ops/s | 215 ops/s | 216 ops/s | 1.4× | Loro |
| 100 | Delivery p50 | 336 ms | 343 ms | 466 ms | 470 ms | 0.72× | Loro |
| 100 | Delivery p95 | 433 ms | 434 ms | 477 ms | 491 ms | 0.908× |  |
| 100 | Delivery p99 | 433 ms | 434 ms | 477 ms | 491 ms | 0.908× |  |
| 100 | Time to convergence | 257 ms | 259 ms | 471 ms | 483 ms | 0.546× | Loro |
| 100 | Operation p95 | 22 µs | 23 µs | 47 µs | 47.2 µs | 0.469× | Loro |
| 100 | Bytes on the wire | 11.8 MiB | 11.8 MiB | 6.93 MiB | 6.93 MiB | 1.71× | Yjs |
| 100 | Peak memory | 473 MiB | 473 MiB | 262 MiB | 262 MiB | 1.81× | Yjs |
| 100 | Memory retained | 139 MiB | 145 MiB | 69.8 MiB | 75.8 MiB | 1.99× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.45 ms | 6.47 ms | 6.11 ms | 6.14 ms | 1.06× |  |
| 2 | Throughput | 4,029 ops/s | 4,049 ops/s | 4,257 ops/s | 4,260 ops/s | 0.946× |  |
| 2 | Delivery p50 | 445 µs | 446 µs | 439 µs | 444 µs | 1.02× |  |
| 2 | Delivery p95 | 608 µs | 611 µs | 737 µs | 744 µs | 0.825× | Loro |
| 2 | Delivery p99 | 608 µs | 611 µs | 737 µs | 744 µs | 0.825× | Loro |
| 2 | Time to convergence | 526 µs | 535 µs | 737 µs | 744 µs | 0.713× | Loro |
| 2 | Operation p95 | 74.1 µs | 76 µs | 49.8 µs | 54.1 µs | 1.49× | Yjs |
| 2 | Bytes on the wire | 8.53 KiB | 8.53 KiB | 3.12 KiB | 3.12 KiB | 2.73× | Yjs |
| 2 | Peak memory | 43.6 MiB | 43.6 MiB | 40.1 MiB | 40.1 MiB | 1.09× |  |
| 2 | Memory retained | 264 KiB | 312 KiB | 212 KiB | 232 KiB | 1.25× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 43 ms | 43.2 ms | 70.4 ms | 71.5 ms | 0.611× | Loro |
| 10 | Throughput | 3,023 ops/s | 3,082 ops/s | 1,847 ops/s | 1,857 ops/s | 1.64× | Loro |
| 10 | Delivery p50 | 3.2 ms | 3.21 ms | 5.24 ms | 5.3 ms | 0.611× | Loro |
| 10 | Delivery p95 | 3.96 ms | 3.96 ms | 9.92 ms | 9.97 ms | 0.399× | Loro |
| 10 | Delivery p99 | 3.96 ms | 3.96 ms | 9.92 ms | 9.97 ms | 0.399× | Loro |
| 10 | Time to convergence | 3.66 ms | 3.68 ms | 9.92 ms | 9.97 ms | 0.369× | Loro |
| 10 | Operation p95 | 72.2 µs | 74.7 µs | 58.7 µs | 60.5 µs | 1.23× | Yjs |
| 10 | Bytes on the wire | 173 KiB | 173 KiB | 58.9 KiB | 58.9 KiB | 2.93× | Yjs |
| 10 | Peak memory | 56.8 MiB | 56.8 MiB | 48.2 MiB | 48.2 MiB | 1.18× | Yjs |
| 10 | Memory retained | 4.54 MiB | 5.18 MiB | 2.53 MiB | 3.28 MiB | 1.79× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 723 ms | 730 ms | 1.52 s | 1.55 s | 0.476× | Loro |
| 50 | Throughput | 900 ops/s | 909 ops/s | 428 ops/s | 429 ops/s | 2.1× | Loro |
| 50 | Delivery p50 | 57.7 ms | 59 ms | 116 ms | 118 ms | 0.498× | Loro |
| 50 | Delivery p95 | 73.4 ms | 74.6 ms | 228 ms | 234 ms | 0.322× | Loro |
| 50 | Delivery p99 | 73.4 ms | 74.6 ms | 228 ms | 234 ms | 0.322× | Loro |
| 50 | Time to convergence | 73.4 ms | 74.6 ms | 228 ms | 234 ms | 0.322× | Loro |
| 50 | Operation p95 | 73.1 µs | 77.8 µs | 48.2 µs | 50.2 µs | 1.52× | Yjs |
| 50 | Bytes on the wire | 3.73 MiB | 3.73 MiB | 1.38 MiB | 1.38 MiB | 2.7× | Yjs |
| 50 | Peak memory | 282 MiB | 282 MiB | 190 MiB | 190 MiB | 1.49× | Yjs |
| 50 | Memory retained | 77.3 MiB | 85.4 MiB | 47.6 MiB | 52 MiB | 1.62× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 91.2 ms | 91.5 ms | 180 ms | 184 ms | 0.505× | Loro |
| 2 | Throughput | 6,582 ops/s | 6,592 ops/s | 3,325 ops/s | 3,464 ops/s | 1.98× | Loro |
| 2 | Delivery p50 | 552 µs | 553 µs | 1.1 ms | 1.11 ms | 0.503× | Loro |
| 2 | Delivery p95 | 621 µs | 622 µs | 1.4 ms | 1.43 ms | 0.445× | Loro |
| 2 | Delivery p99 | 644 µs | 651 µs | 1.45 ms | 1.49 ms | 0.443× | Loro |
| 2 | Delivery, first tenth of the rounds | 575 µs | 580 µs | 1.08 ms | 1.1 ms | 0.533× | Loro |
| 2 | Delivery, last tenth of the rounds | 539 µs | 547 µs | 1.11 ms | 1.11 ms | 0.488× | Loro |
| 2 | Time to convergence | 539 µs | 548 µs | 1.11 ms | 1.13 ms | 0.485× | Loro |
| 2 | Operation p95 | 18.7 µs | 18.9 µs | 17.8 µs | 17.8 µs | 1.06× |  |
| 2 | Bytes on the wire | 149 KiB | 149 KiB | 41.3 KiB | 41.3 KiB | 3.61× | Yjs |
| 2 | Peak memory | 44.8 MiB | 44.8 MiB | 46.4 MiB | 46.4 MiB | 0.966× |  |
| 2 | Memory retained | 552 KiB | 564 KiB | 1.61 MiB | 1.61 MiB | 0.336× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 652 ms | 667 ms | 2.47 s | 2.48 s | 0.264× | Loro |
| 10 | Throughput | 4,598 ops/s | 4,641 ops/s | 1,216 ops/s | 1,219 ops/s | 3.78× | Loro |
| 10 | Delivery p50 | 4.13 ms | 4.23 ms | 15.7 ms | 15.9 ms | 0.262× | Loro |
| 10 | Delivery p95 | 4.35 ms | 4.44 ms | 17.7 ms | 17.8 ms | 0.246× | Loro |
| 10 | Delivery p99 | 4.79 ms | 4.97 ms | 18.5 ms | 19.6 ms | 0.258× | Loro |
| 10 | Delivery, first tenth of the rounds | 4 ms | 4.06 ms | 15.3 ms | 16 ms | 0.262× | Loro |
| 10 | Delivery, last tenth of the rounds | 4.16 ms | 4.27 ms | 16.2 ms | 16.5 ms | 0.258× | Loro |
| 10 | Time to convergence | 4.17 ms | 4.26 ms | 16.5 ms | 16.7 ms | 0.252× | Loro |
| 10 | Operation p95 | 13.2 µs | 13.5 µs | 49.8 µs | 49.9 µs | 0.265× | Loro |
| 10 | Bytes on the wire | 2.25 MiB | 2.25 MiB | 739 KiB | 739 KiB | 3.12× | Yjs |
| 10 | Peak memory | 131 MiB | 131 MiB | 152 MiB | 152 MiB | 0.863× | Loro |
| 10 | Memory retained | 28.8 MiB | 33.1 MiB | 34.9 MiB | 39.2 MiB | 0.827× | Loro |
