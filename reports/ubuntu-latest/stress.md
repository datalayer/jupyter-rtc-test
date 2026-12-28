# Stress, many concurrent consumers: ubuntu-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `262a0ea`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `262a0ea` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 8 min 30 s |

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
| 2 | Measured time | 2.96 ms | 2.98 ms | 4.23 ms | 4.27 ms | 0.699× | Loro |
| 2 | Throughput | 6,759 ops/s | 6,763 ops/s | 4,725 ops/s | 4,754 ops/s | 1.43× | Loro |
| 2 | Delivery p50 | 526 µs | 538 µs | 783 µs | 784 µs | 0.672× | Loro |
| 2 | Delivery p95 | 653 µs | 656 µs | 837 µs | 848 µs | 0.78× | Loro |
| 2 | Delivery p99 | 653 µs | 656 µs | 837 µs | 848 µs | 0.78× | Loro |
| 2 | Time to convergence | 500 µs | 526 µs | 775 µs | 783 µs | 0.644× | Loro |
| 2 | Operation p95 | 28 µs | 28.5 µs | 16.9 µs | 27 µs | 1.65× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 42.4 MiB | 42.4 MiB | 39.1 MiB | 39.1 MiB | 1.08× |  |
| 2 | Memory retained | 60 KiB | 80 KiB | 92 KiB | 104 KiB | 0.652× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 34.9 ms | 35 ms | 49.4 ms | 49.6 ms | 0.705× | Loro |
| 10 | Throughput | 2,868 ops/s | 2,874 ops/s | 2,023 ops/s | 2,048 ops/s | 1.42× | Loro |
| 10 | Delivery p50 | 6.81 ms | 6.85 ms | 9.54 ms | 9.57 ms | 0.713× | Loro |
| 10 | Delivery p95 | 6.97 ms | 7.05 ms | 9.79 ms | 9.82 ms | 0.711× | Loro |
| 10 | Delivery p99 | 6.97 ms | 7.05 ms | 9.79 ms | 9.82 ms | 0.711× | Loro |
| 10 | Time to convergence | 6.97 ms | 7.05 ms | 9.53 ms | 9.57 ms | 0.731× | Loro |
| 10 | Operation p95 | 27.3 µs | 27.4 µs | 20.3 µs | 20.4 µs | 1.34× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 46.7 MiB | 46.7 MiB | 42.3 MiB | 42.3 MiB | 1.1× |  |
| 10 | Memory retained | 1.41 MiB | 1.64 MiB | 1 MiB | 1.38 MiB | 1.41× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 856 ms | 859 ms | 1.1 s | 1.1 s | 0.777× | Loro |
| 50 | Throughput | 584 ops/s | 586 ops/s | 453 ops/s | 458 ops/s | 1.29× | Loro |
| 50 | Delivery p50 | 176 ms | 176 ms | 218 ms | 219 ms | 0.807× | Loro |
| 50 | Delivery p95 | 198 ms | 199 ms | 219 ms | 220 ms | 0.907× |  |
| 50 | Delivery p99 | 198 ms | 199 ms | 219 ms | 220 ms | 0.907× |  |
| 50 | Time to convergence | 198 ms | 199 ms | 218 ms | 219 ms | 0.908× |  |
| 50 | Operation p95 | 14.1 µs | 15.2 µs | 48.4 µs | 50.3 µs | 0.291× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 123 MiB | 123 MiB | 98.1 MiB | 98.1 MiB | 1.26× | Yjs |
| 50 | Memory retained | 28.1 MiB | 28.4 MiB | 18.8 MiB | 21.3 MiB | 1.5× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 4.3 s | 4.32 s | 4.5 s | 4.54 s | 0.955× |  |
| 100 | Throughput | 232 ops/s | 233 ops/s | 222 ops/s | 224 ops/s | 1.05× |  |
| 100 | Delivery p50 | 908 ms | 912 ms | 896 ms | 905 ms | 1.01× |  |
| 100 | Delivery p95 | 1.06 s | 1.06 s | 906 ms | 911 ms | 1.17× | Yjs |
| 100 | Delivery p99 | 1.06 s | 1.06 s | 906 ms | 911 ms | 1.17× | Yjs |
| 100 | Time to convergence | 1.06 s | 1.06 s | 905 ms | 911 ms | 1.17× | Yjs |
| 100 | Operation p95 | 14.1 µs | 14.4 µs | 93.8 µs | 94.7 µs | 0.15× | Loro |
| 100 | Bytes on the wire | 9.55 MiB | 9.55 MiB | 1.48 MiB | 1.48 MiB | 6.44× | Yjs |
| 100 | Peak memory | 387 MiB | 387 MiB | 259 MiB | 259 MiB | 1.5× | Yjs |
| 100 | Memory retained | 113 MiB | 123 MiB | 71 MiB | 77.1 MiB | 1.59× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.8 ms | 4.85 ms | 5.33 ms | 5.58 ms | 0.9× | Loro |
| 2 | Throughput | 5,004 ops/s | 5,041 ops/s | 4,501 ops/s | 4,525 ops/s | 1.11× | Loro |
| 2 | Delivery p50 | 568 µs | 582 µs | 761 µs | 837 µs | 0.747× | Loro |
| 2 | Delivery p95 | 1.12 ms | 1.12 ms | 908 µs | 914 µs | 1.23× | Yjs |
| 2 | Delivery p99 | 1.12 ms | 1.12 ms | 908 µs | 914 µs | 1.23× | Yjs |
| 2 | Time to convergence | 1.12 ms | 1.12 ms | 908 µs | 914 µs | 1.23× | Yjs |
| 2 | Operation p95 | 70.7 µs | 71.3 µs | 45.9 µs | 55.4 µs | 1.54× | Yjs |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 44.2 MiB | 44.2 MiB | 40.2 MiB | 40.2 MiB | 1.1× |  |
| 2 | Memory retained | 260 KiB | 276 KiB | 232 KiB | 248 KiB | 1.12× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 52.2 ms | 52.9 ms | 62.6 ms | 63.5 ms | 0.833× | Loro |
| 10 | Throughput | 2,300 ops/s | 2,301 ops/s | 1,916 ops/s | 1,927 ops/s | 1.2× | Loro |
| 10 | Delivery p50 | 7.19 ms | 7.27 ms | 9.85 ms | 9.92 ms | 0.73× | Loro |
| 10 | Delivery p95 | 13.4 ms | 13.6 ms | 11.2 ms | 11.3 ms | 1.2× | Yjs |
| 10 | Delivery p99 | 13.4 ms | 13.6 ms | 11.2 ms | 11.3 ms | 1.2× | Yjs |
| 10 | Time to convergence | 13.4 ms | 13.6 ms | 11.2 ms | 11.3 ms | 1.2× | Yjs |
| 10 | Operation p95 | 44.6 µs | 47.7 µs | 41.3 µs | 42 µs | 1.08× |  |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 55.3 MiB | 55.3 MiB | 48 MiB | 48 MiB | 1.15× | Yjs |
| 10 | Memory retained | 3.72 MiB | 4.49 MiB | 2.5 MiB | 2.95 MiB | 1.49× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.26 s | 1.26 s | 1.37 s | 1.39 s | 0.918× |  |
| 50 | Throughput | 476 ops/s | 477 ops/s | 437 ops/s | 437 ops/s | 1.09× |  |
| 50 | Delivery p50 | 184 ms | 184 ms | 222 ms | 224 ms | 0.827× | Loro |
| 50 | Delivery p95 | 359 ms | 360 ms | 254 ms | 255 ms | 1.41× | Yjs |
| 50 | Delivery p99 | 359 ms | 360 ms | 254 ms | 255 ms | 1.41× | Yjs |
| 50 | Time to convergence | 359 ms | 360 ms | 254 ms | 255 ms | 1.41× | Yjs |
| 50 | Operation p95 | 51.5 µs | 52.1 µs | 44.7 µs | 55.5 µs | 1.15× |  |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 252 MiB | 252 MiB | 183 MiB | 183 MiB | 1.38× | Yjs |
| 50 | Memory retained | 67.5 MiB | 73.5 MiB | 44.9 MiB | 48.2 MiB | 1.5× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 6.32 s | 6.34 s | 5.61 s | 5.7 s | 1.13× | Yjs |
| 100 | Throughput | 190 ops/s | 190 ops/s | 214 ops/s | 214 ops/s | 0.887× | Yjs |
| 100 | Delivery p50 | 938 ms | 944 ms | 913 ms | 919 ms | 1.03× |  |
| 100 | Delivery p95 | 1.86 s | 1.86 s | 1.06 s | 1.09 s | 1.76× | Yjs |
| 100 | Delivery p99 | 1.86 s | 1.86 s | 1.06 s | 1.09 s | 1.76× | Yjs |
| 100 | Time to convergence | 1.86 s | 1.86 s | 1.06 s | 1.09 s | 1.76× | Yjs |
| 100 | Operation p95 | 53.5 µs | 54 µs | 47 µs | 47.6 µs | 1.14× | Yjs |
| 100 | Bytes on the wire | 15 MiB | 15 MiB | 4.87 MiB | 4.87 MiB | 3.07× | Yjs |
| 100 | Peak memory | 798 MiB | 798 MiB | 564 MiB | 564 MiB | 1.42× | Yjs |
| 100 | Memory retained | 247 MiB | 263 MiB | 168 MiB | 175 MiB | 1.46× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.26 ms | 3.29 ms | 2.32 ms | 2.33 ms | 1.4× | Yjs |
| 2 | Throughput | 2,454 ops/s | 2,456 ops/s | 3,445 ops/s | 3,559 ops/s | 0.712× | Yjs |
| 2 | Delivery p50 | 1.04 ms | 1.06 ms | 876 µs | 906 µs | 1.19× | Yjs |
| 2 | Delivery p95 | 1.57 ms | 1.57 ms | 973 µs | 1.03 ms | 1.61× | Yjs |
| 2 | Delivery p99 | 1.57 ms | 1.57 ms | 973 µs | 1.03 ms | 1.61× | Yjs |
| 2 | Time to convergence | 1.04 ms | 1.06 ms | 876 µs | 906 µs | 1.19× | Yjs |
| 2 | Operation p95 | 221 µs | 223 µs | 82.6 µs | 87.9 µs | 2.68× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 45.8 MiB | 45.8 MiB | 41.7 MiB | 41.7 MiB | 1.1× |  |
| 2 | Memory retained | 472 KiB | 492 KiB | 448 KiB | 452 KiB | 1.05× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 31.4 ms | 31.5 ms | 25.1 ms | 25.2 ms | 1.25× | Yjs |
| 10 | Throughput | 1,272 ops/s | 1,282 ops/s | 1,593 ops/s | 1,605 ops/s | 0.799× | Yjs |
| 10 | Delivery p50 | 13.4 ms | 13.4 ms | 11.6 ms | 11.6 ms | 1.16× | Yjs |
| 10 | Delivery p95 | 15.7 ms | 15.8 ms | 11.7 ms | 11.8 ms | 1.34× | Yjs |
| 10 | Delivery p99 | 15.7 ms | 15.8 ms | 11.7 ms | 11.8 ms | 1.34× | Yjs |
| 10 | Time to convergence | 13.4 ms | 13.4 ms | 11.6 ms | 11.7 ms | 1.15× | Yjs |
| 10 | Operation p95 | 94.3 µs | 109 µs | 60.9 µs | 86.7 µs | 1.55× |  |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 58.3 MiB | 58.3 MiB | 52.4 MiB | 52.4 MiB | 1.11× | Yjs |
| 10 | Memory retained | 4.31 MiB | 4.95 MiB | 3.56 MiB | 4.02 MiB | 1.21× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 616 ms | 616 ms | 504 ms | 505 ms | 1.22× | Yjs |
| 50 | Throughput | 325 ops/s | 326 ops/s | 397 ops/s | 398 ops/s | 0.819× | Yjs |
| 50 | Delivery p50 | 266 ms | 267 ms | 246 ms | 247 ms | 1.08× |  |
| 50 | Delivery p95 | 339 ms | 339 ms | 248 ms | 249 ms | 1.36× | Yjs |
| 50 | Delivery p99 | 339 ms | 339 ms | 248 ms | 249 ms | 1.36× | Yjs |
| 50 | Time to convergence | 339 ms | 339 ms | 248 ms | 249 ms | 1.36× | Yjs |
| 50 | Operation p95 | 76.8 µs | 78.1 µs | 57 µs | 57.4 µs | 1.35× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 266 MiB | 266 MiB | 207 MiB | 207 MiB | 1.29× | Yjs |
| 50 | Memory retained | 70.9 MiB | 77.4 MiB | 51.7 MiB | 55.3 MiB | 1.37× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 2.75 s | 2.76 s | 2.06 s | 2.11 s | 1.34× | Yjs |
| 100 | Throughput | 146 ops/s | 146 ops/s | 194 ops/s | 195 ops/s | 0.749× | Yjs |
| 100 | Delivery p50 | 1.09 s | 1.1 s | 990 ms | 1.01 s | 1.1× |  |
| 100 | Delivery p95 | 1.64 s | 1.64 s | 1.05 s | 1.08 s | 1.56× | Yjs |
| 100 | Delivery p99 | 1.64 s | 1.64 s | 1.05 s | 1.08 s | 1.56× | Yjs |
| 100 | Time to convergence | 1.64 s | 1.64 s | 1.05 s | 1.08 s | 1.56× | Yjs |
| 100 | Operation p95 | 78.1 µs | 78.8 µs | 72.9 µs | 73.1 µs | 1.07× |  |
| 100 | Bytes on the wire | 10.7 MiB | 10.7 MiB | 6.54 MiB | 6.54 MiB | 1.63× | Yjs |
| 100 | Peak memory | 872 MiB | 872 MiB | 634 MiB | 634 MiB | 1.37× | Yjs |
| 100 | Memory retained | 265 MiB | 284 MiB | 188 MiB | 196 MiB | 1.41× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.83 ms | 5.84 ms | 1.99 ms | 2.09 ms | 2.93× | Yjs |
| 2 | Throughput | 1,372 ops/s | 1,388 ops/s | 4,017 ops/s | 4,097 ops/s | 0.341× | Yjs |
| 2 | Delivery p50 | 1.11 ms | 1.13 ms | 903 µs | 959 µs | 1.23× | Yjs |
| 2 | Delivery p95 | 4.45 ms | 4.47 ms | 1.02 ms | 1.04 ms | 4.36× | Yjs |
| 2 | Delivery p99 | 4.45 ms | 4.47 ms | 1.02 ms | 1.04 ms | 4.36× | Yjs |
| 2 | Time to convergence | 1.11 ms | 1.13 ms | 903 µs | 959 µs | 1.23× | Yjs |
| 2 | Operation p95 | 127 µs | 140 µs | 21.9 µs | 22.4 µs | 5.8× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 67.4 MiB | 67.4 MiB | 60.7 MiB | 60.7 MiB | 1.11× |  |
| 2 | Memory retained | 3.52 MiB | 3.59 MiB | 3.71 MiB | 3.74 MiB | 0.948× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 41 ms | 41.5 ms | 22.2 ms | 22.4 ms | 1.84× | Yjs |
| 10 | Throughput | 977 ops/s | 981 ops/s | 1,800 ops/s | 1,810 ops/s | 0.543× | Yjs |
| 10 | Delivery p50 | 9.36 ms | 9.42 ms | 10.7 ms | 10.8 ms | 0.874× | Loro |
| 10 | Delivery p95 | 30.9 ms | 31.4 ms | 11.1 ms | 11.3 ms | 2.78× | Yjs |
| 10 | Delivery p99 | 30.9 ms | 31.4 ms | 11.1 ms | 11.3 ms | 2.78× | Yjs |
| 10 | Time to convergence | 9.36 ms | 9.42 ms | 10.7 ms | 10.8 ms | 0.874× | Loro |
| 10 | Operation p95 | 36.8 µs | 38.4 µs | 13.1 µs | 14.7 µs | 2.8× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 116 MiB | 116 MiB | 103 MiB | 103 MiB | 1.13× | Yjs |
| 10 | Memory retained | 18.6 MiB | 18.6 MiB | 17.9 MiB | 18.2 MiB | 1.04× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 418 ms | 420 ms | 403 ms | 407 ms | 1.04× |  |
| 50 | Throughput | 478 ops/s | 483 ops/s | 496 ops/s | 497 ops/s | 0.964× |  |
| 50 | Delivery p50 | 184 ms | 185 ms | 193 ms | 193 ms | 0.956× |  |
| 50 | Delivery p95 | 231 ms | 232 ms | 209 ms | 211 ms | 1.11× |  |
| 50 | Delivery p99 | 231 ms | 232 ms | 209 ms | 211 ms | 1.11× |  |
| 50 | Time to convergence | 184 ms | 185 ms | 193 ms | 193 ms | 0.956× |  |
| 50 | Operation p95 | 20.2 µs | 28.4 µs | 12.2 µs | 12.3 µs | 1.65× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 371 MiB | 371 MiB | 320 MiB | 320 MiB | 1.16× | Yjs |
| 50 | Memory retained | 96.7 MiB | 100 MiB | 87.2 MiB | 92.4 MiB | 1.11× |  |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.64 s | 1.64 s | 1.39 s | 1.39 s | 1.18× | Yjs |
| 100 | Throughput | 245 ops/s | 246 ops/s | 288 ops/s | 290 ops/s | 0.85× | Yjs |
| 100 | Delivery p50 | 747 ms | 754 ms | 664 ms | 664 ms | 1.13× | Yjs |
| 100 | Delivery p95 | 883 ms | 883 ms | 723 ms | 724 ms | 1.22× | Yjs |
| 100 | Delivery p99 | 883 ms | 883 ms | 723 ms | 724 ms | 1.22× | Yjs |
| 100 | Time to convergence | 883 ms | 883 ms | 664 ms | 664 ms | 1.33× | Yjs |
| 100 | Operation p95 | 20 µs | 22.3 µs | 12.2 µs | 12.2 µs | 1.64× | Yjs |
| 100 | Bytes on the wire | 4.8 MiB | 4.8 MiB | 318 KiB | 318 KiB | 15.4× | Yjs |
| 100 | Peak memory | 740 MiB | 740 MiB | 597 MiB | 597 MiB | 1.24× | Yjs |
| 100 | Memory retained | 213 MiB | 225 MiB | 179 MiB | 185 MiB | 1.19× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.97 ms | 2 ms | 2.86 ms | 2.88 ms | 0.688× | Loro |
| 2 | Throughput | 4,070 ops/s | 4,080 ops/s | 2,801 ops/s | 2,833 ops/s | 1.45× | Loro |
| 2 | Delivery p50 | 652 µs | 660 µs | 941 µs | 946 µs | 0.693× | Loro |
| 2 | Delivery p95 | 1.07 ms | 1.08 ms | 1.01 ms | 1.03 ms | 1.06× |  |
| 2 | Delivery p99 | 1.07 ms | 1.08 ms | 1.01 ms | 1.03 ms | 1.06× |  |
| 2 | Time to convergence | 652 µs | 660 µs | 941 µs | 946 µs | 0.693× | Loro |
| 2 | Operation p95 | 135 µs | 161 µs | 148 µs | 152 µs | 0.912× |  |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 44.8 MiB | 44.8 MiB | 41.7 MiB | 41.7 MiB | 1.08× |  |
| 2 | Memory retained | 424 KiB | 468 KiB | 424 KiB | 436 KiB | 1× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 16.4 ms | 16.5 ms | – | – | – |  |
| 10 | Throughput | 2,434 ops/s | 2,445 ops/s | – | – | – |  |
| 10 | Delivery p50 | 6.89 ms | 6.9 ms | – | – | – |  |
| 10 | Delivery p95 | 9 ms | 9 ms | – | – | – |  |
| 10 | Delivery p99 | 9 ms | 9 ms | – | – | – |  |
| 10 | Time to convergence | 6.89 ms | 6.9 ms | – | – | – |  |
| 10 | Operation p95 | 35.1 µs | 35.4 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 51.7 MiB | 51.7 MiB | – | – | – |  |
| 10 | Memory retained | 2.36 MiB | 2.68 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 294 ms | 295 ms | – | – | – |  |
| 50 | Throughput | 680 ops/s | 681 ops/s | – | – | – |  |
| 50 | Delivery p50 | 130 ms | 132 ms | – | – | – |  |
| 50 | Delivery p95 | 161 ms | 163 ms | – | – | – |  |
| 50 | Delivery p99 | 161 ms | 163 ms | – | – | – |  |
| 50 | Time to convergence | 161 ms | 163 ms | – | – | – |  |
| 50 | Operation p95 | 16.5 µs | 16.6 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 106 MiB | 106 MiB | – | – | – |  |
| 50 | Memory retained | 20.1 MiB | 22.7 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 10 clients did not pass | | | |
| 100 | Measured time | 1.35 s | 1.36 s | – | – | – |  |
| 100 | Throughput | 297 ops/s | 298 ops/s | – | – | – |  |
| 100 | Delivery p50 | 542 ms | 546 ms | – | – | – |  |
| 100 | Delivery p95 | 800 ms | 805 ms | – | – | – |  |
| 100 | Delivery p99 | 800 ms | 805 ms | – | – | – |  |
| 100 | Time to convergence | 800 ms | 805 ms | – | – | – |  |
| 100 | Operation p95 | 17.6 µs | 18.1 µs | – | – | – |  |
| 100 | Bytes on the wire | 4.57 MiB | 4.57 MiB | – | – | – |  |
| 100 | Peak memory | 233 MiB | 233 MiB | – | – | – |  |
| 100 | Memory retained | 60.6 MiB | 70.5 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 7.5 ms | 7.65 ms | 6.3 ms | 6.69 ms | 1.19× | Yjs |
| 2 | Throughput | 3,200 ops/s | 3,224 ops/s | 3,807 ops/s | 3,835 ops/s | 0.841× | Yjs |
| 2 | Delivery p50 | 583 µs | 590 µs | 501 µs | 537 µs | 1.16× | Yjs |
| 2 | Delivery p95 | 761 µs | 783 µs | 788 µs | 812 µs | 0.966× |  |
| 2 | Delivery p99 | 761 µs | 783 µs | 788 µs | 812 µs | 0.966× |  |
| 2 | Time to convergence | 592 µs | 595 µs | 788 µs | 812 µs | 0.752× | Loro |
| 2 | Operation p95 | 100 µs | 102 µs | 68.4 µs | 68.9 µs | 1.47× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 44.5 MiB | 44.5 MiB | 40.6 MiB | 40.6 MiB | 1.1× |  |
| 2 | Memory retained | 292 KiB | 336 KiB | 256 KiB | 268 KiB | 1.14× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 81 ms | 81 ms | 64.4 ms | 64.5 ms | 1.26× | Yjs |
| 10 | Throughput | 1,482 ops/s | 1,495 ops/s | 1,862 ops/s | 1,863 ops/s | 0.796× | Yjs |
| 10 | Delivery p50 | 6.88 ms | 6.91 ms | 5.4 ms | 5.43 ms | 1.27× | Yjs |
| 10 | Delivery p95 | 8.5 ms | 8.52 ms | 10.2 ms | 10.2 ms | 0.832× | Loro |
| 10 | Delivery p99 | 8.5 ms | 8.52 ms | 10.2 ms | 10.2 ms | 0.832× | Loro |
| 10 | Time to convergence | 8.5 ms | 8.52 ms | 10.2 ms | 10.2 ms | 0.832× | Loro |
| 10 | Operation p95 | 103 µs | 104 µs | 71.3 µs | 72.9 µs | 1.44× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 60.8 MiB | 60.8 MiB | 49.6 MiB | 49.6 MiB | 1.23× | Yjs |
| 10 | Memory retained | 5.58 MiB | 6.44 MiB | 2.84 MiB | 3.57 MiB | 1.96× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.09 s | 2.1 s | 1.31 s | 1.32 s | 1.59× | Yjs |
| 50 | Throughput | 288 ops/s | 288 ops/s | 457 ops/s | 459 ops/s | 0.629× | Yjs |
| 50 | Delivery p50 | 194 ms | 194 ms | 104 ms | 105 ms | 1.86× | Yjs |
| 50 | Delivery p95 | 259 ms | 259 ms | 230 ms | 231 ms | 1.13× | Yjs |
| 50 | Delivery p99 | 259 ms | 259 ms | 230 ms | 231 ms | 1.13× | Yjs |
| 50 | Time to convergence | 259 ms | 259 ms | 230 ms | 231 ms | 1.13× | Yjs |
| 50 | Operation p95 | 92.4 µs | 93.4 µs | 60.2 µs | 61.8 µs | 1.53× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 376 MiB | 376 MiB | 206 MiB | 206 MiB | 1.83× | Yjs |
| 50 | Memory retained | 112 MiB | 118 MiB | 52.1 MiB | 56.7 MiB | 2.15× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 11.7 s | 11.7 s | 5.52 s | 5.57 s | 2.11× | Yjs |
| 100 | Throughput | 103 ops/s | 103 ops/s | 217 ops/s | 218 ops/s | 0.473× | Yjs |
| 100 | Delivery p50 | 1.11 s | 1.12 s | 438 ms | 439 ms | 2.53× | Yjs |
| 100 | Delivery p95 | 1.66 s | 1.66 s | 1.03 s | 1.04 s | 1.61× | Yjs |
| 100 | Delivery p99 | 1.66 s | 1.66 s | 1.03 s | 1.04 s | 1.61× | Yjs |
| 100 | Time to convergence | 1.66 s | 1.66 s | 1.03 s | 1.04 s | 1.61× | Yjs |
| 100 | Operation p95 | 96.7 µs | 106 µs | 80.4 µs | 82.8 µs | 1.2× | Yjs |
| 100 | Bytes on the wire | 19.7 MiB | 19.7 MiB | 6.87 MiB | 6.87 MiB | 2.87× | Yjs |
| 100 | Peak memory | 1.32 GiB | 1.32 GiB | 656 MiB | 656 MiB | 2.06× | Yjs |
| 100 | Memory retained | 430 MiB | 446 MiB | 198 MiB | 209 MiB | 2.17× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 9.67 ms | 9.89 ms | – | – | – |  |
| 2 | Throughput | 3,724 ops/s | 3,733 ops/s | – | – | – |  |
| 2 | Delivery p50 | 451 µs | 460 µs | – | – | – |  |
| 2 | Delivery p95 | 750 µs | 757 µs | – | – | – |  |
| 2 | Delivery p99 | 750 µs | 757 µs | – | – | – |  |
| 2 | Time to convergence | 537 µs | 568 µs | – | – | – |  |
| 2 | Operation p95 | 111 µs | 128 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 44.5 MiB | 44.5 MiB | – | – | – |  |
| 2 | Memory retained | 324 KiB | 348 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 106 ms | 107 ms | – | – | – |  |
| 10 | Throughput | 1,694 ops/s | 1,695 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.87 ms | 5.89 ms | – | – | – |  |
| 10 | Delivery p95 | 9.56 ms | 9.59 ms | – | – | – |  |
| 10 | Delivery p99 | 9.56 ms | 9.59 ms | – | – | – |  |
| 10 | Time to convergence | 9.56 ms | 9.59 ms | – | – | – |  |
| 10 | Operation p95 | 82.9 µs | 86 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 60.8 MiB | 60.8 MiB | – | – | – |  |
| 10 | Memory retained | 5.98 MiB | 5.98 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 2.95 s | 2.95 s | – | – | – |  |
| 50 | Throughput | 305 ops/s | 306 ops/s | – | – | – |  |
| 50 | Delivery p50 | 162 ms | 164 ms | – | – | – |  |
| 50 | Delivery p95 | 310 ms | 311 ms | – | – | – |  |
| 50 | Delivery p99 | 310 ms | 311 ms | – | – | – |  |
| 50 | Time to convergence | 310 ms | 311 ms | – | – | – |  |
| 50 | Operation p95 | 71.3 µs | 71.3 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 367 MiB | 367 MiB | – | – | – |  |
| 50 | Memory retained | 106 MiB | 117 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 2 clients did not pass | | | |
| 100 | Measured time | 18 s | 18 s | – | – | – |  |
| 100 | Throughput | 100 ops/s | 100 ops/s | – | – | – |  |
| 100 | Delivery p50 | 954 ms | 957 ms | – | – | – |  |
| 100 | Delivery p95 | 2.13 s | 2.15 s | – | – | – |  |
| 100 | Delivery p99 | 2.13 s | 2.15 s | – | – | – |  |
| 100 | Time to convergence | 2.13 s | 2.15 s | – | – | – |  |
| 100 | Operation p95 | 73.4 µs | 74.8 µs | – | – | – |  |
| 100 | Bytes on the wire | 24.2 MiB | 24.2 MiB | – | – | – |  |
| 100 | Peak memory | 1.35 GiB | 1.35 GiB | – | – | – |  |
| 100 | Memory retained | 440 MiB | 457 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 14.7 ms | 14.7 ms | 16.2 ms | 17.1 ms | 0.91× |  |
| 2 | Throughput | 4,624 ops/s | 4,638 ops/s | 4,210 ops/s | 4,222 ops/s | 1.1× |  |
| 2 | Delivery p50 | 500 µs | 504 µs | 512 µs | 515 µs | 0.978× |  |
| 2 | Delivery p95 | 761 µs | 853 µs | 916 µs | 923 µs | 0.831× | Loro |
| 2 | Delivery p99 | 761 µs | 853 µs | 916 µs | 923 µs | 0.831× | Loro |
| 2 | Time to convergence | 504 µs | 540 µs | 779 µs | 828 µs | 0.648× | Loro |
| 2 | Operation p95 | 66.6 µs | 67.6 µs | 54.3 µs | 65 µs | 1.23× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 45 MiB | 45 MiB | 41 MiB | 41 MiB | 1.1× |  |
| 2 | Memory retained | 488 KiB | 492 KiB | 520 KiB | 524 KiB | 0.938× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 149 ms | 150 ms | 130 ms | 130 ms | 1.14× | Yjs |
| 10 | Throughput | 2,285 ops/s | 2,296 ops/s | 2,615 ops/s | 2,622 ops/s | 0.874× | Yjs |
| 10 | Delivery p50 | 4.69 ms | 4.73 ms | 5.4 ms | 5.42 ms | 0.868× | Loro |
| 10 | Delivery p95 | 10.9 ms | 10.9 ms | 10.4 ms | 10.5 ms | 1.05× |  |
| 10 | Delivery p99 | 10.9 ms | 10.9 ms | 10.4 ms | 10.5 ms | 1.05× |  |
| 10 | Time to convergence | 10.9 ms | 10.9 ms | 10.4 ms | 10.5 ms | 1.05× |  |
| 10 | Operation p95 | 50.7 µs | 51.3 µs | 42.7 µs | 43.1 µs | 1.19× | Yjs |
| 10 | Bytes on the wire | 342 KiB | 342 KiB | 131 KiB | 131 KiB | 2.61× | Yjs |
| 10 | Peak memory | 65.9 MiB | 65.9 MiB | 54.7 MiB | 54.7 MiB | 1.2× | Yjs |
| 10 | Memory retained | 7.32 MiB | 7.72 MiB | 4.7 MiB | 5.17 MiB | 1.56× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.26 s | 3.27 s | 2.38 s | 2.38 s | 1.37× | Yjs |
| 50 | Throughput | 521 ops/s | 522 ops/s | 714 ops/s | 719 ops/s | 0.73× | Yjs |
| 50 | Delivery p50 | 110 ms | 110 ms | 103 ms | 103 ms | 1.07× |  |
| 50 | Delivery p95 | 249 ms | 250 ms | 226 ms | 227 ms | 1.1× |  |
| 50 | Delivery p99 | 249 ms | 250 ms | 226 ms | 227 ms | 1.1× |  |
| 50 | Time to convergence | 249 ms | 250 ms | 226 ms | 227 ms | 1.1× |  |
| 50 | Operation p95 | 57.6 µs | 57.8 µs | 47.6 µs | 49 µs | 1.21× | Yjs |
| 50 | Bytes on the wire | 6.84 MiB | 6.84 MiB | 2.68 MiB | 2.68 MiB | 2.55× | Yjs |
| 50 | Peak memory | 507 MiB | 507 MiB | 317 MiB | 317 MiB | 1.6× | Yjs |
| 50 | Memory retained | 150 MiB | 159 MiB | 89.2 MiB | 92.6 MiB | 1.68× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 27.4 ms | 27.5 ms | 26.5 ms | 26.5 ms | 1.03× |  |
| 2 | Throughput | 511 ops/s | 512 ops/s | 529 ops/s | 530 ops/s | 0.966× |  |
| 2 | Delivery p50 | 422 µs | 423 µs | 461 µs | 482 µs | 0.916× |  |
| 2 | Delivery p95 | 24.6 ms | 24.6 ms | 23.5 ms | 23.5 ms | 1.05× |  |
| 2 | Delivery p99 | 24.6 ms | 24.6 ms | 23.5 ms | 23.5 ms | 1.05× |  |
| 2 | Time to convergence | 24.6 ms | 24.6 ms | 23.5 ms | 23.5 ms | 1.05× |  |
| 2 | Operation p95 | 47.7 µs | 48.3 µs | 24.4 µs | 32.7 µs | 1.95× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 42.8 MiB | 42.8 MiB | 39.1 MiB | 39.1 MiB | 1.09× |  |
| 2 | Memory retained | 56 KiB | 72 KiB | 92 KiB | 128 KiB | 0.609× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 46.2 ms | 46.2 ms | 37 ms | 38 ms | 1.25× | Yjs |
| 10 | Throughput | 1,516 ops/s | 1,520 ops/s | 1,894 ops/s | 1,925 ops/s | 0.8× | Yjs |
| 10 | Delivery p50 | 6.01 ms | 6.02 ms | 5.02 ms | 5.18 ms | 1.2× | Yjs |
| 10 | Delivery p95 | 10.2 ms | 10.3 ms | 5.68 ms | 5.72 ms | 1.8× | Yjs |
| 10 | Delivery p99 | 10.2 ms | 10.3 ms | 5.68 ms | 5.72 ms | 1.8× | Yjs |
| 10 | Time to convergence | 5.16 ms | 5.18 ms | 5.07 ms | 5.13 ms | 1.02× |  |
| 10 | Operation p95 | 33.1 µs | 33.5 µs | 24.4 µs | 24.5 µs | 1.36× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 47.8 MiB | 47.8 MiB | 42.4 MiB | 42.4 MiB | 1.13× | Yjs |
| 10 | Memory retained | 1.45 MiB | 1.91 MiB | 972 KiB | 1.42 MiB | 1.53× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.21 s | 2.22 s | 823 ms | 826 ms | 2.68× | Yjs |
| 50 | Throughput | 158 ops/s | 159 ops/s | 425 ops/s | 428 ops/s | 0.372× | Yjs |
| 50 | Delivery p50 | 310 ms | 340 ms | 117 ms | 117 ms | 2.66× | Yjs |
| 50 | Delivery p95 | 486 ms | 508 ms | 118 ms | 119 ms | 4.11× | Yjs |
| 50 | Delivery p99 | 486 ms | 508 ms | 118 ms | 119 ms | 4.11× | Yjs |
| 50 | Time to convergence | 454 ms | 474 ms | 116 ms | 117 ms | 3.91× | Yjs |
| 50 | Operation p95 | 25.4 µs | 28.2 µs | 32.9 µs | 32.9 µs | 0.773× | Loro |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 154 MiB | 154 MiB | 97.9 MiB | 97.9 MiB | 1.57× | Yjs |
| 50 | Memory retained | 33.1 MiB | 44.4 MiB | 18.1 MiB | 20.8 MiB | 1.83× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 11.5 s | 11.5 s | 3.31 s | 3.33 s | 3.48× | Yjs |
| 100 | Throughput | 61 ops/s | 61 ops/s | 211 ops/s | 213 ops/s | 0.287× | Yjs |
| 100 | Delivery p50 | 1.74 s | 1.75 s | 474 ms | 477 ms | 3.66× | Yjs |
| 100 | Delivery p95 | 2.51 s | 2.54 s | 477 ms | 490 ms | 5.26× | Yjs |
| 100 | Delivery p99 | 2.51 s | 2.54 s | 477 ms | 490 ms | 5.26× | Yjs |
| 100 | Time to convergence | 2.51 s | 2.54 s | 471 ms | 477 ms | 5.33× | Yjs |
| 100 | Operation p95 | 25 µs | 27 µs | 50 µs | 50.1 µs | 0.5× | Loro |
| 100 | Bytes on the wire | 13.2 MiB | 13.2 MiB | 6.93 MiB | 6.93 MiB | 1.91× | Yjs |
| 100 | Peak memory | 502 MiB | 502 MiB | 262 MiB | 262 MiB | 1.92× | Yjs |
| 100 | Memory retained | 150 MiB | 157 MiB | 69.8 MiB | 76 MiB | 2.16× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.24 ms | 6.37 ms | 6.47 ms | 6.47 ms | 0.965× |  |
| 2 | Throughput | 4,168 ops/s | 4,179 ops/s | 4,021 ops/s | 4,021 ops/s | 1.04× |  |
| 2 | Delivery p50 | 400 µs | 411 µs | 457 µs | 459 µs | 0.874× | Loro |
| 2 | Delivery p95 | 669 µs | 694 µs | 766 µs | 781 µs | 0.873× | Loro |
| 2 | Delivery p99 | 669 µs | 694 µs | 766 µs | 781 µs | 0.873× | Loro |
| 2 | Time to convergence | 548 µs | 591 µs | 766 µs | 781 µs | 0.715× | Loro |
| 2 | Operation p95 | 93.8 µs | 112 µs | 61.5 µs | 65.8 µs | 1.52× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 43.9 MiB | 43.9 MiB | 40.1 MiB | 40.1 MiB | 1.09× |  |
| 2 | Memory retained | 216 KiB | 256 KiB | 228 KiB | 228 KiB | 0.947× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 65 ms | 65.1 ms | 73.3 ms | 74 ms | 0.887× | Loro |
| 10 | Throughput | 1,999 ops/s | 2,000 ops/s | 1,773 ops/s | 1,789 ops/s | 1.13× | Loro |
| 10 | Delivery p50 | 4.62 ms | 4.65 ms | 5.4 ms | 5.43 ms | 0.855× | Loro |
| 10 | Delivery p95 | 8 ms | 8.02 ms | 10.2 ms | 10.7 ms | 0.781× | Loro |
| 10 | Delivery p99 | 8 ms | 8.02 ms | 10.2 ms | 10.7 ms | 0.781× | Loro |
| 10 | Time to convergence | 8 ms | 8.02 ms | 10.2 ms | 10.7 ms | 0.781× | Loro |
| 10 | Operation p95 | 87.9 µs | 88 µs | 66.3 µs | 66.3 µs | 1.32× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 55.1 MiB | 55.1 MiB | 48.2 MiB | 48.2 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.67 MiB | 4.33 MiB | 2.53 MiB | 3.26 MiB | 1.45× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.54 s | 1.55 s | 1.55 s | 1.56 s | 0.996× |  |
| 50 | Throughput | 421 ops/s | 422 ops/s | 420 ops/s | 420 ops/s | 1× |  |
| 50 | Delivery p50 | 108 ms | 109 ms | 119 ms | 120 ms | 0.909× |  |
| 50 | Delivery p95 | 294 ms | 294 ms | 231 ms | 232 ms | 1.27× | Yjs |
| 50 | Delivery p99 | 294 ms | 294 ms | 231 ms | 232 ms | 1.27× | Yjs |
| 50 | Time to convergence | 294 ms | 294 ms | 231 ms | 232 ms | 1.27× | Yjs |
| 50 | Operation p95 | 79.4 µs | 81.9 µs | 56.1 µs | 57.3 µs | 1.42× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 298 MiB | 298 MiB | 190 MiB | 190 MiB | 1.57× | Yjs |
| 50 | Memory retained | 82.3 MiB | 87.9 MiB | 47.4 MiB | 51.9 MiB | 1.74× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 104 ms | 104 ms | 189 ms | 191 ms | 0.55× | Loro |
| 2 | Throughput | 5,774 ops/s | 5,845 ops/s | 3,175 ops/s | 3,177 ops/s | 1.82× | Loro |
| 2 | Delivery p50 | 624 µs | 627 µs | 1.14 ms | 1.15 ms | 0.546× | Loro |
| 2 | Delivery p95 | 722 µs | 731 µs | 1.43 ms | 1.46 ms | 0.505× | Loro |
| 2 | Delivery p99 | 801 µs | 824 µs | 1.53 ms | 1.54 ms | 0.525× | Loro |
| 2 | Delivery, first tenth of the rounds | 638 µs | 642 µs | 1.13 ms | 1.14 ms | 0.566× | Loro |
| 2 | Delivery, last tenth of the rounds | 603 µs | 618 µs | 1.16 ms | 1.16 ms | 0.519× | Loro |
| 2 | Time to convergence | 652 µs | 702 µs | 1.19 ms | 1.25 ms | 0.547× | Loro |
| 2 | Operation p95 | 22.3 µs | 22.6 µs | 20.2 µs | 20.4 µs | 1.1× |  |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 45.9 MiB | 45.9 MiB | 46.3 MiB | 46.3 MiB | 0.991× |  |
| 2 | Memory retained | 652 KiB | 696 KiB | 1.6 MiB | 1.62 MiB | 0.399× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 2.92 s | 2.93 s | 2.65 s | 2.67 s | 1.1× |  |
| 10 | Throughput | 1,027 ops/s | 1,037 ops/s | 1,132 ops/s | 1,139 ops/s | 0.907× |  |
| 10 | Delivery p50 | 18.9 ms | 18.9 ms | 16.8 ms | 17 ms | 1.12× | Yjs |
| 10 | Delivery p95 | 28.9 ms | 28.9 ms | 19 ms | 19 ms | 1.52× | Yjs |
| 10 | Delivery p99 | 29.3 ms | 29.4 ms | 19.5 ms | 19.6 ms | 1.5× | Yjs |
| 10 | Delivery, first tenth of the rounds | 10.2 ms | 10.3 ms | 15.6 ms | 15.6 ms | 0.656× | Loro |
| 10 | Delivery, last tenth of the rounds | 28.9 ms | 28.9 ms | 17.4 ms | 17.4 ms | 1.66× | Yjs |
| 10 | Time to convergence | 29.5 ms | 29.6 ms | 17.5 ms | 17.7 ms | 1.69× | Yjs |
| 10 | Operation p95 | 18.5 µs | 19 µs | 59.4 µs | 59.7 µs | 0.311× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 155 MiB | 155 MiB | 152 MiB | 152 MiB | 1.02× |  |
| 10 | Memory retained | 35.6 MiB | 39.6 MiB | 34.6 MiB | 39.2 MiB | 1.03× |  |
