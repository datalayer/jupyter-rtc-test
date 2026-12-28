# Stress, many concurrent consumers: ubuntu-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `7b5f0f2`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `7b5f0f2` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 10 min 33 s |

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
| 2 | Measured time | 4.44 ms | 4.55 ms | 6.74 ms | 6.84 ms | 0.658× | Loro |
| 2 | Throughput | 4,509 ops/s | 4,566 ops/s | 2,968 ops/s | 2,973 ops/s | 1.52× | Loro |
| 2 | Delivery p50 | 788 µs | 823 µs | 1.27 ms | 1.28 ms | 0.621× | Loro |
| 2 | Delivery p95 | 903 µs | 942 µs | 1.3 ms | 1.32 ms | 0.697× | Loro |
| 2 | Delivery p99 | 903 µs | 942 µs | 1.3 ms | 1.32 ms | 0.697× | Loro |
| 2 | Time to convergence | 788 µs | 793 µs | 1.23 ms | 1.26 ms | 0.642× | Loro |
| 2 | Operation p95 | 32.4 µs | 37.4 µs | 25.6 µs | 41.3 µs | 1.26× |  |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 42.5 MiB | 42.5 MiB | 39 MiB | 39 MiB | 1.09× |  |
| 2 | Memory retained | 76 KiB | 76 KiB | 100 KiB | 104 KiB | 0.76× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 48.8 ms | 49 ms | 82.6 ms | 83 ms | 0.591× | Loro |
| 10 | Throughput | 2,048 ops/s | 2,062 ops/s | 1,211 ops/s | 1,211 ops/s | 1.69× | Loro |
| 10 | Delivery p50 | 9.51 ms | 9.57 ms | 15.9 ms | 16 ms | 0.597× | Loro |
| 10 | Delivery p95 | 9.59 ms | 9.86 ms | 16.6 ms | 17.3 ms | 0.578× | Loro |
| 10 | Delivery p99 | 9.59 ms | 9.86 ms | 16.6 ms | 17.3 ms | 0.578× | Loro |
| 10 | Time to convergence | 9.57 ms | 9.86 ms | 16.2 ms | 16.4 ms | 0.592× | Loro |
| 10 | Operation p95 | 26.9 µs | 26.9 µs | 26.9 µs | 28.1 µs | 1× |  |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 46.4 MiB | 46.4 MiB | 42.3 MiB | 42.3 MiB | 1.1× |  |
| 10 | Memory retained | 1.2 MiB | 1.64 MiB | 1 MiB | 1.39 MiB | 1.2× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.04 s | 1.04 s | 1.69 s | 1.69 s | 0.614× | Loro |
| 50 | Throughput | 482 ops/s | 484 ops/s | 296 ops/s | 299 ops/s | 1.63× | Loro |
| 50 | Delivery p50 | 216 ms | 216 ms | 330 ms | 332 ms | 0.655× | Loro |
| 50 | Delivery p95 | 235 ms | 238 ms | 348 ms | 358 ms | 0.676× | Loro |
| 50 | Delivery p99 | 235 ms | 238 ms | 348 ms | 358 ms | 0.676× | Loro |
| 50 | Time to convergence | 235 ms | 238 ms | 331 ms | 336 ms | 0.711× | Loro |
| 50 | Operation p95 | 27.3 µs | 28.3 µs | 54 µs | 56.7 µs | 0.505× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 132 MiB | 132 MiB | 98.1 MiB | 98.1 MiB | 1.35× | Yjs |
| 50 | Memory retained | 28.9 MiB | 32.5 MiB | 18.7 MiB | 21.3 MiB | 1.54× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 4.81 s | 4.82 s | 7.02 s | 7.18 s | 0.685× | Loro |
| 100 | Throughput | 208 ops/s | 208 ops/s | 142 ops/s | 147 ops/s | 1.46× | Loro |
| 100 | Delivery p50 | 1.02 s | 1.03 s | 1.4 s | 1.43 s | 0.728× | Loro |
| 100 | Delivery p95 | 1.16 s | 1.16 s | 1.43 s | 1.48 s | 0.809× | Loro |
| 100 | Delivery p99 | 1.16 s | 1.16 s | 1.43 s | 1.48 s | 0.809× | Loro |
| 100 | Time to convergence | 1.16 s | 1.16 s | 1.4 s | 1.43 s | 0.828× | Loro |
| 100 | Operation p95 | 25.5 µs | 27.7 µs | 93.1 µs | 98.9 µs | 0.274× | Loro |
| 100 | Bytes on the wire | 9.55 MiB | 9.55 MiB | 1.48 MiB | 1.48 MiB | 6.44× | Yjs |
| 100 | Peak memory | 387 MiB | 387 MiB | 258 MiB | 258 MiB | 1.5× | Yjs |
| 100 | Memory retained | 113 MiB | 123 MiB | 71.1 MiB | 77 MiB | 1.58× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.43 ms | 6.47 ms | 8.16 ms | 8.18 ms | 0.788× | Loro |
| 2 | Throughput | 3,734 ops/s | 3,760 ops/s | 2,941 ops/s | 2,966 ops/s | 1.27× | Loro |
| 2 | Delivery p50 | 819 µs | 825 µs | 1.21 ms | 1.23 ms | 0.677× | Loro |
| 2 | Delivery p95 | 1.31 ms | 1.35 ms | 1.33 ms | 1.34 ms | 0.984× |  |
| 2 | Delivery p99 | 1.31 ms | 1.35 ms | 1.33 ms | 1.34 ms | 0.984× |  |
| 2 | Time to convergence | 1.31 ms | 1.35 ms | 1.33 ms | 1.34 ms | 0.984× |  |
| 2 | Operation p95 | 117 µs | 118 µs | 66.7 µs | 68.5 µs | 1.75× | Yjs |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 44.2 MiB | 44.2 MiB | 40.2 MiB | 40.2 MiB | 1.1× |  |
| 2 | Memory retained | 256 KiB | 284 KiB | 236 KiB | 240 KiB | 1.08× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 68.8 ms | 69 ms | 99.6 ms | 100 ms | 0.691× | Loro |
| 10 | Throughput | 1,744 ops/s | 1,751 ops/s | 1,205 ops/s | 1,217 ops/s | 1.45× | Loro |
| 10 | Delivery p50 | 9.7 ms | 9.74 ms | 15.8 ms | 15.8 ms | 0.615× | Loro |
| 10 | Delivery p95 | 15.8 ms | 16 ms | 17.4 ms | 17.5 ms | 0.912× |  |
| 10 | Delivery p99 | 15.8 ms | 16 ms | 17.4 ms | 17.5 ms | 0.912× |  |
| 10 | Time to convergence | 15.8 ms | 16 ms | 17.4 ms | 17.5 ms | 0.912× |  |
| 10 | Operation p95 | 80.8 µs | 81.9 µs | 65 µs | 65.3 µs | 1.24× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 55.2 MiB | 55.2 MiB | 47.9 MiB | 47.9 MiB | 1.15× | Yjs |
| 10 | Memory retained | 3.74 MiB | 4.21 MiB | 2.49 MiB | 2.93 MiB | 1.5× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.49 s | 1.49 s | 2.13 s | 2.14 s | 0.699× | Loro |
| 50 | Throughput | 404 ops/s | 405 ops/s | 282 ops/s | 287 ops/s | 1.43× | Loro |
| 50 | Delivery p50 | 220 ms | 222 ms | 339 ms | 344 ms | 0.651× | Loro |
| 50 | Delivery p95 | 406 ms | 409 ms | 399 ms | 425 ms | 1.02× |  |
| 50 | Delivery p99 | 406 ms | 409 ms | 399 ms | 425 ms | 1.02× |  |
| 50 | Time to convergence | 406 ms | 409 ms | 399 ms | 425 ms | 1.02× |  |
| 50 | Operation p95 | 79.1 µs | 80 µs | 65.2 µs | 72.3 µs | 1.21× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 241 MiB | 241 MiB | 182 MiB | 182 MiB | 1.32× | Yjs |
| 50 | Memory retained | 62 MiB | 73.2 MiB | 45 MiB | 48.2 MiB | 1.38× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 6.93 s | 6.95 s | 8.66 s | 8.77 s | 0.8× | Loro |
| 100 | Throughput | 173 ops/s | 174 ops/s | 139 ops/s | 139 ops/s | 1.25× | Loro |
| 100 | Delivery p50 | 1.03 s | 1.04 s | 1.4 s | 1.41 s | 0.74× | Loro |
| 100 | Delivery p95 | 1.97 s | 1.98 s | 1.64 s | 1.74 s | 1.2× | Yjs |
| 100 | Delivery p99 | 1.97 s | 1.98 s | 1.64 s | 1.74 s | 1.2× | Yjs |
| 100 | Time to convergence | 1.97 s | 1.98 s | 1.64 s | 1.74 s | 1.2× | Yjs |
| 100 | Operation p95 | 82.5 µs | 82.6 µs | 68.3 µs | 68.5 µs | 1.21× | Yjs |
| 100 | Bytes on the wire | 15 MiB | 15 MiB | 4.87 MiB | 4.87 MiB | 3.07× | Yjs |
| 100 | Peak memory | 798 MiB | 798 MiB | 564 MiB | 564 MiB | 1.42× | Yjs |
| 100 | Memory retained | 247 MiB | 263 MiB | 169 MiB | 175 MiB | 1.46× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.8 ms | 3.8 ms | 3.24 ms | 3.25 ms | 1.17× | Yjs |
| 2 | Throughput | 2,107 ops/s | 2,154 ops/s | 2,472 ops/s | 2,497 ops/s | 0.852× | Yjs |
| 2 | Delivery p50 | 1.22 ms | 1.23 ms | 1.3 ms | 1.3 ms | 0.941× |  |
| 2 | Delivery p95 | 1.7 ms | 1.7 ms | 1.41 ms | 1.44 ms | 1.21× | Yjs |
| 2 | Delivery p99 | 1.7 ms | 1.7 ms | 1.41 ms | 1.44 ms | 1.21× | Yjs |
| 2 | Time to convergence | 1.22 ms | 1.23 ms | 1.3 ms | 1.3 ms | 0.941× |  |
| 2 | Operation p95 | 224 µs | 259 µs | 85.2 µs | 94.4 µs | 2.63× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 45.7 MiB | 45.7 MiB | 41.8 MiB | 41.8 MiB | 1.1× |  |
| 2 | Memory retained | 480 KiB | 492 KiB | 444 KiB | 452 KiB | 1.08× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 37.9 ms | 38.2 ms | 38.5 ms | 38.5 ms | 0.986× |  |
| 10 | Throughput | 1,054 ops/s | 1,055 ops/s | 1,040 ops/s | 1,049 ops/s | 1.01× |  |
| 10 | Delivery p50 | 16.1 ms | 16.5 ms | 17.8 ms | 17.8 ms | 0.908× |  |
| 10 | Delivery p95 | 18.1 ms | 18.3 ms | 18.2 ms | 18.2 ms | 0.998× |  |
| 10 | Delivery p99 | 18.1 ms | 18.3 ms | 18.2 ms | 18.2 ms | 0.998× |  |
| 10 | Time to convergence | 16.1 ms | 16.5 ms | 17.8 ms | 17.8 ms | 0.908× |  |
| 10 | Operation p95 | 118 µs | 120 µs | 79.5 µs | 85.5 µs | 1.49× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 58.4 MiB | 58.4 MiB | 52.5 MiB | 52.5 MiB | 1.11× | Yjs |
| 10 | Memory retained | 4.35 MiB | 4.98 MiB | 3.56 MiB | 4.03 MiB | 1.22× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 692 ms | 693 ms | 776 ms | 778 ms | 0.891× | Loro |
| 50 | Throughput | 289 ops/s | 290 ops/s | 258 ops/s | 258 ops/s | 1.12× | Loro |
| 50 | Delivery p50 | 297 ms | 298 ms | 380 ms | 382 ms | 0.782× | Loro |
| 50 | Delivery p95 | 376 ms | 378 ms | 383 ms | 384 ms | 0.984× |  |
| 50 | Delivery p99 | 376 ms | 378 ms | 383 ms | 384 ms | 0.984× |  |
| 50 | Time to convergence | 376 ms | 378 ms | 383 ms | 384 ms | 0.984× |  |
| 50 | Operation p95 | 116 µs | 117 µs | 87.3 µs | 89.9 µs | 1.33× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 265 MiB | 265 MiB | 207 MiB | 207 MiB | 1.28× | Yjs |
| 50 | Memory retained | 69.7 MiB | 77.4 MiB | 51.7 MiB | 55.3 MiB | 1.35× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 2.99 s | 3.07 s | 3.17 s | 3.31 s | 0.942× |  |
| 100 | Throughput | 134 ops/s | 135 ops/s | 126 ops/s | 127 ops/s | 1.06× |  |
| 100 | Delivery p50 | 1.19 s | 1.2 s | 1.53 s | 1.55 s | 0.778× | Loro |
| 100 | Delivery p95 | 1.75 s | 1.85 s | 1.62 s | 1.73 s | 1.08× |  |
| 100 | Delivery p99 | 1.75 s | 1.85 s | 1.62 s | 1.73 s | 1.08× |  |
| 100 | Time to convergence | 1.75 s | 1.85 s | 1.62 s | 1.73 s | 1.08× |  |
| 100 | Operation p95 | 116 µs | 117 µs | 95.2 µs | 95.7 µs | 1.22× | Yjs |
| 100 | Bytes on the wire | 10.7 MiB | 10.7 MiB | 6.54 MiB | 6.54 MiB | 1.63× | Yjs |
| 100 | Peak memory | 871 MiB | 871 MiB | 634 MiB | 634 MiB | 1.37× | Yjs |
| 100 | Memory retained | 265 MiB | 284 MiB | 188 MiB | 196 MiB | 1.41× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.59 ms | 6.72 ms | 2.76 ms | 2.85 ms | 2.39× | Yjs |
| 2 | Throughput | 1,214 ops/s | 1,241 ops/s | 2,903 ops/s | 3,020 ops/s | 0.418× | Yjs |
| 2 | Delivery p50 | 1.16 ms | 1.19 ms | 1.26 ms | 1.27 ms | 0.921× |  |
| 2 | Delivery p95 | 5.1 ms | 5.25 ms | 1.39 ms | 1.47 ms | 3.68× | Yjs |
| 2 | Delivery p99 | 5.1 ms | 5.25 ms | 1.39 ms | 1.47 ms | 3.68× | Yjs |
| 2 | Time to convergence | 1.16 ms | 1.19 ms | 1.26 ms | 1.27 ms | 0.921× |  |
| 2 | Operation p95 | 166 µs | 175 µs | 22.7 µs | 24.2 µs | 7.3× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 67.2 MiB | 67.2 MiB | 61 MiB | 61 MiB | 1.1× |  |
| 2 | Memory retained | 3.5 MiB | 3.59 MiB | 3.71 MiB | 3.73 MiB | 0.945× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 45.6 ms | 46.5 ms | 33 ms | 33.1 ms | 1.38× | Yjs |
| 10 | Throughput | 877 ops/s | 880 ops/s | 1,210 ops/s | 1,222 ops/s | 0.724× | Yjs |
| 10 | Delivery p50 | 11.4 ms | 11.5 ms | 16 ms | 16.1 ms | 0.71× | Loro |
| 10 | Delivery p95 | 33.5 ms | 34.2 ms | 16.4 ms | 16.6 ms | 2.04× | Yjs |
| 10 | Delivery p99 | 33.5 ms | 34.2 ms | 16.4 ms | 16.6 ms | 2.04× | Yjs |
| 10 | Time to convergence | 11.4 ms | 11.5 ms | 16 ms | 16.1 ms | 0.71× | Loro |
| 10 | Operation p95 | 34.3 µs | 37.5 µs | 17.2 µs | 17.7 µs | 1.99× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 116 MiB | 116 MiB | 103 MiB | 103 MiB | 1.13× | Yjs |
| 10 | Memory retained | 18.5 MiB | 18.6 MiB | 17.9 MiB | 18.2 MiB | 1.04× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 471 ms | 474 ms | 619 ms | 630 ms | 0.76× | Loro |
| 50 | Throughput | 425 ops/s | 426 ops/s | 323 ops/s | 325 ops/s | 1.32× | Loro |
| 50 | Delivery p50 | 209 ms | 210 ms | 295 ms | 308 ms | 0.707× | Loro |
| 50 | Delivery p95 | 259 ms | 260 ms | 319 ms | 322 ms | 0.811× | Loro |
| 50 | Delivery p99 | 259 ms | 260 ms | 319 ms | 322 ms | 0.811× | Loro |
| 50 | Time to convergence | 209 ms | 210 ms | 295 ms | 308 ms | 0.707× | Loro |
| 50 | Operation p95 | 28.9 µs | 36.9 µs | 14.5 µs | 14.6 µs | 2× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 372 MiB | 372 MiB | 320 MiB | 320 MiB | 1.16× | Yjs |
| 50 | Memory retained | 96.7 MiB | 100 MiB | 87.7 MiB | 92.4 MiB | 1.1× |  |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.81 s | 1.82 s | 2.17 s | 2.22 s | 0.833× | Loro |
| 100 | Throughput | 221 ops/s | 222 ops/s | 184 ops/s | 184 ops/s | 1.2× | Loro |
| 100 | Delivery p50 | 830 ms | 834 ms | 1.03 s | 1.07 s | 0.803× | Loro |
| 100 | Delivery p95 | 971 ms | 981 ms | 1.13 s | 1.15 s | 0.856× | Loro |
| 100 | Delivery p99 | 971 ms | 981 ms | 1.13 s | 1.15 s | 0.856× | Loro |
| 100 | Time to convergence | 971 ms | 981 ms | 1.03 s | 1.07 s | 0.94× |  |
| 100 | Operation p95 | 27.4 µs | 31.6 µs | 15.2 µs | 16.9 µs | 1.8× | Yjs |
| 100 | Bytes on the wire | 4.8 MiB | 4.8 MiB | 318 KiB | 318 KiB | 15.4× | Yjs |
| 100 | Peak memory | 740 MiB | 740 MiB | 597 MiB | 597 MiB | 1.24× | Yjs |
| 100 | Memory retained | 213 MiB | 225 MiB | 179 MiB | 185 MiB | 1.19× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.37 ms | 2.37 ms | 4.1 ms | 4.1 ms | 0.579× | Loro |
| 2 | Throughput | 3,373 ops/s | 3,380 ops/s | 1,953 ops/s | 1,953 ops/s | 1.73× | Loro |
| 2 | Delivery p50 | 846 µs | 847 µs | 1.41 ms | 1.41 ms | 0.599× | Loro |
| 2 | Delivery p95 | 1.24 ms | 1.24 ms | 1.5 ms | 1.5 ms | 0.828× | Loro |
| 2 | Delivery p99 | 1.24 ms | 1.24 ms | 1.5 ms | 1.5 ms | 0.828× | Loro |
| 2 | Time to convergence | 846 µs | 847 µs | 1.41 ms | 1.41 ms | 0.599× | Loro |
| 2 | Operation p95 | 135 µs | 158 µs | 172 µs | 177 µs | 0.786× | Loro |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 44.8 MiB | 44.8 MiB | 41.7 MiB | 41.7 MiB | 1.08× |  |
| 2 | Memory retained | 408 KiB | 452 KiB | 424 KiB | 432 KiB | 0.962× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 22.1 ms | 22.1 ms | – | – | – |  |
| 10 | Throughput | 1,813 ops/s | 1,825 ops/s | – | – | – |  |
| 10 | Delivery p50 | 9.51 ms | 9.53 ms | – | – | – |  |
| 10 | Delivery p95 | 11.7 ms | 11.7 ms | – | – | – |  |
| 10 | Delivery p99 | 11.7 ms | 11.7 ms | – | – | – |  |
| 10 | Time to convergence | 9.51 ms | 9.53 ms | – | – | – |  |
| 10 | Operation p95 | 34.3 µs | 34.9 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 51.7 MiB | 51.7 MiB | – | – | – |  |
| 10 | Memory retained | 2.39 MiB | 2.62 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 355 ms | 358 ms | – | – | – |  |
| 50 | Throughput | 564 ops/s | 564 ops/s | – | – | – |  |
| 50 | Delivery p50 | 157 ms | 158 ms | – | – | – |  |
| 50 | Delivery p95 | 194 ms | 196 ms | – | – | – |  |
| 50 | Delivery p99 | 194 ms | 196 ms | – | – | – |  |
| 50 | Time to convergence | 194 ms | 196 ms | – | – | – |  |
| 50 | Operation p95 | 28.8 µs | 44.2 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 107 MiB | 107 MiB | – | – | – |  |
| 50 | Memory retained | 20.1 MiB | 23.8 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 10 clients did not pass | | | |
| 100 | Measured time | 1.52 s | 1.55 s | – | – | – |  |
| 100 | Throughput | 263 ops/s | 264 ops/s | – | – | – |  |
| 100 | Delivery p50 | 620 ms | 641 ms | – | – | – |  |
| 100 | Delivery p95 | 892 ms | 897 ms | – | – | – |  |
| 100 | Delivery p99 | 892 ms | 897 ms | – | – | – |  |
| 100 | Time to convergence | 892 ms | 897 ms | – | – | – |  |
| 100 | Operation p95 | 25.8 µs | 28.3 µs | – | – | – |  |
| 100 | Bytes on the wire | 4.57 MiB | 4.57 MiB | – | – | – |  |
| 100 | Peak memory | 233 MiB | 233 MiB | – | – | – |  |
| 100 | Memory retained | 60.6 MiB | 70.5 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 9.31 ms | 9.32 ms | 9.02 ms | 9.17 ms | 1.03× |  |
| 2 | Throughput | 2,578 ops/s | 2,595 ops/s | 2,661 ops/s | 2,673 ops/s | 0.969× |  |
| 2 | Delivery p50 | 733 µs | 737 µs | 731 µs | 736 µs | 1× |  |
| 2 | Delivery p95 | 885 µs | 933 µs | 1.22 ms | 1.27 ms | 0.728× | Loro |
| 2 | Delivery p99 | 885 µs | 933 µs | 1.22 ms | 1.27 ms | 0.728× | Loro |
| 2 | Time to convergence | 833 µs | 882 µs | 1.22 ms | 1.27 ms | 0.685× | Loro |
| 2 | Operation p95 | 102 µs | 107 µs | 75.8 µs | 75.8 µs | 1.35× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 44.2 MiB | 44.2 MiB | 40.4 MiB | 40.4 MiB | 1.09× |  |
| 2 | Memory retained | 304 KiB | 332 KiB | 268 KiB | 268 KiB | 1.13× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 104 ms | 104 ms | 99.6 ms | 101 ms | 1.04× |  |
| 10 | Throughput | 1,157 ops/s | 1,173 ops/s | 1,204 ops/s | 1,211 ops/s | 0.961× |  |
| 10 | Delivery p50 | 8.67 ms | 8.78 ms | 8.48 ms | 8.64 ms | 1.02× |  |
| 10 | Delivery p95 | 11.5 ms | 11.6 ms | 15.8 ms | 16.1 ms | 0.727× | Loro |
| 10 | Delivery p99 | 11.5 ms | 11.6 ms | 15.8 ms | 16.1 ms | 0.727× | Loro |
| 10 | Time to convergence | 11.5 ms | 11.6 ms | 15.8 ms | 16.1 ms | 0.727× | Loro |
| 10 | Operation p95 | 115 µs | 115 µs | 83.6 µs | 84.2 µs | 1.37× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 60.3 MiB | 60.3 MiB | 49.4 MiB | 49.4 MiB | 1.22× | Yjs |
| 10 | Memory retained | 5.61 MiB | 5.92 MiB | 2.85 MiB | 3.62 MiB | 1.97× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.4 s | 2.4 s | 2.11 s | 2.13 s | 1.14× | Yjs |
| 50 | Throughput | 250 ops/s | 250 ops/s | 285 ops/s | 291 ops/s | 0.876× | Yjs |
| 50 | Delivery p50 | 223 ms | 223 ms | 167 ms | 168 ms | 1.34× | Yjs |
| 50 | Delivery p95 | 297 ms | 298 ms | 365 ms | 416 ms | 0.815× | Loro |
| 50 | Delivery p99 | 297 ms | 298 ms | 365 ms | 416 ms | 0.815× | Loro |
| 50 | Time to convergence | 297 ms | 298 ms | 365 ms | 416 ms | 0.815× | Loro |
| 50 | Operation p95 | 123 µs | 128 µs | 89.1 µs | 90.9 µs | 1.39× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 387 MiB | 387 MiB | 206 MiB | 206 MiB | 1.88× | Yjs |
| 50 | Memory retained | 112 MiB | 118 MiB | 52 MiB | 56.8 MiB | 2.15× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 12.1 s | 12.2 s | 8.78 s | 8.8 s | 1.38× | Yjs |
| 100 | Throughput | 99 ops/s | 100 ops/s | 137 ops/s | 138 ops/s | 0.724× | Yjs |
| 100 | Delivery p50 | 1.12 s | 1.13 s | 700 ms | 710 ms | 1.59× | Yjs |
| 100 | Delivery p95 | 1.71 s | 1.71 s | 1.58 s | 1.6 s | 1.08× |  |
| 100 | Delivery p99 | 1.71 s | 1.71 s | 1.58 s | 1.6 s | 1.08× |  |
| 100 | Time to convergence | 1.71 s | 1.71 s | 1.58 s | 1.6 s | 1.08× |  |
| 100 | Operation p95 | 126 µs | 127 µs | 104 µs | 104 µs | 1.21× | Yjs |
| 100 | Bytes on the wire | 19.7 MiB | 19.7 MiB | 6.87 MiB | 6.87 MiB | 2.87× | Yjs |
| 100 | Peak memory | 1.32 GiB | 1.32 GiB | 656 MiB | 656 MiB | 2.06× | Yjs |
| 100 | Memory retained | 430 MiB | 446 MiB | 199 MiB | 209 MiB | 2.16× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 12.4 ms | 12.5 ms | – | – | – |  |
| 2 | Throughput | 2,893 ops/s | 2,936 ops/s | – | – | – |  |
| 2 | Delivery p50 | 614 µs | 616 µs | – | – | – |  |
| 2 | Delivery p95 | 837 µs | 845 µs | – | – | – |  |
| 2 | Delivery p99 | 837 µs | 845 µs | – | – | – |  |
| 2 | Time to convergence | 777 µs | 784 µs | – | – | – |  |
| 2 | Operation p95 | 105 µs | 118 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 44.4 MiB | 44.4 MiB | – | – | – |  |
| 2 | Memory retained | 324 KiB | 348 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 136 ms | 137 ms | – | – | – |  |
| 10 | Throughput | 1,319 ops/s | 1,339 ops/s | – | – | – |  |
| 10 | Delivery p50 | 7.36 ms | 7.4 ms | – | – | – |  |
| 10 | Delivery p95 | 12.3 ms | 12.5 ms | – | – | – |  |
| 10 | Delivery p99 | 12.3 ms | 12.5 ms | – | – | – |  |
| 10 | Time to convergence | 12.3 ms | 12.5 ms | – | – | – |  |
| 10 | Operation p95 | 92.7 µs | 93.1 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 61.5 MiB | 61.5 MiB | – | – | – |  |
| 10 | Memory retained | 5.94 MiB | 6.8 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 3.44 s | 3.44 s | – | – | – |  |
| 50 | Throughput | 262 ops/s | 262 ops/s | – | – | – |  |
| 50 | Delivery p50 | 193 ms | 194 ms | – | – | – |  |
| 50 | Delivery p95 | 350 ms | 365 ms | – | – | – |  |
| 50 | Delivery p99 | 350 ms | 365 ms | – | – | – |  |
| 50 | Time to convergence | 350 ms | 365 ms | – | – | – |  |
| 50 | Operation p95 | 98 µs | 99 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 401 MiB | 401 MiB | – | – | – |  |
| 50 | Memory retained | 117 MiB | 123 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 2 clients did not pass | | | |
| 100 | Measured time | 18.4 s | 18.5 s | – | – | – |  |
| 100 | Throughput | 98 ops/s | 98 ops/s | – | – | – |  |
| 100 | Delivery p50 | 989 ms | 993 ms | – | – | – |  |
| 100 | Delivery p95 | 2.11 s | 2.15 s | – | – | – |  |
| 100 | Delivery p99 | 2.11 s | 2.15 s | – | – | – |  |
| 100 | Time to convergence | 2.11 s | 2.15 s | – | – | – |  |
| 100 | Operation p95 | 101 µs | 103 µs | – | – | – |  |
| 100 | Bytes on the wire | 24.2 MiB | 24.2 MiB | – | – | – |  |
| 100 | Peak memory | 1.35 GiB | 1.35 GiB | – | – | – |  |
| 100 | Memory retained | 440 MiB | 457 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 18.3 ms | 18.3 ms | 23.3 ms | 23.3 ms | 0.784× | Loro |
| 2 | Throughput | 3,724 ops/s | 3,750 ops/s | 2,919 ops/s | 2,938 ops/s | 1.28× | Loro |
| 2 | Delivery p50 | 766 µs | 774 µs | 751 µs | 813 µs | 1.02× |  |
| 2 | Delivery p95 | 933 µs | 955 µs | 1.31 ms | 1.32 ms | 0.711× | Loro |
| 2 | Delivery p99 | 933 µs | 955 µs | 1.31 ms | 1.32 ms | 0.711× | Loro |
| 2 | Time to convergence | 764 µs | 780 µs | 1.18 ms | 1.19 ms | 0.645× | Loro |
| 2 | Operation p95 | 87.3 µs | 88.4 µs | 74.5 µs | 74.8 µs | 1.17× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 44.9 MiB | 44.9 MiB | 41.1 MiB | 41.1 MiB | 1.09× |  |
| 2 | Memory retained | 480 KiB | 504 KiB | 516 KiB | 524 KiB | 0.93× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 181 ms | 183 ms | 205 ms | 205 ms | 0.882× | Loro |
| 10 | Throughput | 1,880 ops/s | 1,885 ops/s | 1,658 ops/s | 1,678 ops/s | 1.13× | Loro |
| 10 | Delivery p50 | 5.88 ms | 6 ms | 8.81 ms | 8.81 ms | 0.667× | Loro |
| 10 | Delivery p95 | 13.3 ms | 13.8 ms | 16.5 ms | 16.7 ms | 0.807× | Loro |
| 10 | Delivery p99 | 13.3 ms | 13.8 ms | 16.5 ms | 16.7 ms | 0.807× | Loro |
| 10 | Time to convergence | 13.3 ms | 13.8 ms | 16.3 ms | 16.7 ms | 0.815× | Loro |
| 10 | Operation p95 | 86.5 µs | 86.6 µs | 63.3 µs | 63.4 µs | 1.37× | Yjs |
| 10 | Bytes on the wire | 342 KiB | 342 KiB | 131 KiB | 131 KiB | 2.61× | Yjs |
| 10 | Peak memory | 65.1 MiB | 65.1 MiB | 54.6 MiB | 54.6 MiB | 1.19× | Yjs |
| 10 | Memory retained | 6.59 MiB | 7.73 MiB | 4.68 MiB | 5.16 MiB | 1.41× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.79 s | 3.79 s | 3.66 s | 3.67 s | 1.03× |  |
| 50 | Throughput | 449 ops/s | 454 ops/s | 464 ops/s | 467 ops/s | 0.967× |  |
| 50 | Delivery p50 | 134 ms | 134 ms | 157 ms | 157 ms | 0.854× | Loro |
| 50 | Delivery p95 | 290 ms | 291 ms | 356 ms | 365 ms | 0.812× | Loro |
| 50 | Delivery p99 | 290 ms | 291 ms | 356 ms | 365 ms | 0.812× | Loro |
| 50 | Time to convergence | 290 ms | 291 ms | 356 ms | 365 ms | 0.812× | Loro |
| 50 | Operation p95 | 93.3 µs | 94.1 µs | 69.8 µs | 70 µs | 1.34× | Yjs |
| 50 | Bytes on the wire | 6.84 MiB | 6.84 MiB | 2.68 MiB | 2.68 MiB | 2.55× | Yjs |
| 50 | Peak memory | 493 MiB | 493 MiB | 316 MiB | 316 MiB | 1.56× | Yjs |
| 50 | Memory retained | 150 MiB | 150 MiB | 89.2 MiB | 92.6 MiB | 1.68× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 26.5 ms | 26.6 ms | 26.4 ms | 26.4 ms | 1× |  |
| 2 | Throughput | 528 ops/s | 529 ops/s | 530 ops/s | 530 ops/s | 0.996× |  |
| 2 | Delivery p50 | 564 µs | 584 µs | 704 µs | 707 µs | 0.801× | Loro |
| 2 | Delivery p95 | 22.8 ms | 22.8 ms | 21.8 ms | 21.9 ms | 1.05× |  |
| 2 | Delivery p99 | 22.8 ms | 22.8 ms | 21.8 ms | 21.9 ms | 1.05× |  |
| 2 | Time to convergence | 22.8 ms | 22.8 ms | 21.8 ms | 21.9 ms | 1.05× |  |
| 2 | Operation p95 | 50.5 µs | 50.9 µs | 31.9 µs | 36.4 µs | 1.58× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 42.9 MiB | 42.9 MiB | 39.2 MiB | 39.2 MiB | 1.09× |  |
| 2 | Memory retained | 68 KiB | 72 KiB | 104 KiB | 112 KiB | 0.654× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 54.4 ms | 54.4 ms | 60.7 ms | 62.3 ms | 0.896× | Loro |
| 10 | Throughput | 1,286 ops/s | 1,291 ops/s | 1,152 ops/s | 1,161 ops/s | 1.12× | Loro |
| 10 | Delivery p50 | 6.87 ms | 6.93 ms | 8.43 ms | 8.51 ms | 0.814× | Loro |
| 10 | Delivery p95 | 10.8 ms | 10.9 ms | 9.15 ms | 9.43 ms | 1.18× | Yjs |
| 10 | Delivery p99 | 10.8 ms | 10.9 ms | 9.15 ms | 9.43 ms | 1.18× | Yjs |
| 10 | Time to convergence | 6.65 ms | 6.87 ms | 8.39 ms | 8.44 ms | 0.793× | Loro |
| 10 | Operation p95 | 32.3 µs | 38 µs | 32.6 µs | 34.5 µs | 0.988× |  |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 48.3 MiB | 48.3 MiB | 42.3 MiB | 42.3 MiB | 1.14× | Yjs |
| 10 | Memory retained | 1.74 MiB | 2.21 MiB | 964 KiB | 1.4 MiB | 1.85× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.47 s | 2.48 s | 1.24 s | 1.27 s | 1.99× | Yjs |
| 50 | Throughput | 142 ops/s | 143 ops/s | 283 ops/s | 285 ops/s | 0.501× | Yjs |
| 50 | Delivery p50 | 343 ms | 344 ms | 175 ms | 179 ms | 1.96× | Yjs |
| 50 | Delivery p95 | 555 ms | 562 ms | 177 ms | 184 ms | 3.13× | Yjs |
| 50 | Delivery p99 | 555 ms | 562 ms | 177 ms | 184 ms | 3.13× | Yjs |
| 50 | Time to convergence | 555 ms | 562 ms | 174 ms | 179 ms | 3.18× | Yjs |
| 50 | Operation p95 | 34.5 µs | 35.3 µs | 39 µs | 40.9 µs | 0.885× | Loro |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 159 MiB | 159 MiB | 98.3 MiB | 98.3 MiB | 1.61× | Yjs |
| 50 | Memory retained | 38 MiB | 39.7 MiB | 18.2 MiB | 20.8 MiB | 2.09× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 12.3 s | 12.4 s | 5.25 s | 5.37 s | 2.34× | Yjs |
| 100 | Throughput | 57 ops/s | 57 ops/s | 133 ops/s | 134 ops/s | 0.427× | Yjs |
| 100 | Delivery p50 | 1.84 s | 1.87 s | 756 ms | 765 ms | 2.44× | Yjs |
| 100 | Delivery p95 | 2.69 s | 2.71 s | 765 ms | 797 ms | 3.52× | Yjs |
| 100 | Delivery p99 | 2.69 s | 2.71 s | 765 ms | 797 ms | 3.52× | Yjs |
| 100 | Time to convergence | 2.69 s | 2.71 s | 750 ms | 772 ms | 3.59× | Yjs |
| 100 | Operation p95 | 34.6 µs | 35.3 µs | 55.6 µs | 55.9 µs | 0.622× | Loro |
| 100 | Bytes on the wire | 13.2 MiB | 13.2 MiB | 6.93 MiB | 6.93 MiB | 1.91× | Yjs |
| 100 | Peak memory | 508 MiB | 508 MiB | 262 MiB | 262 MiB | 1.94× | Yjs |
| 100 | Memory retained | 151 MiB | 163 MiB | 69.9 MiB | 75.8 MiB | 2.17× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.45 ms | 8.53 ms | 9.83 ms | 10.3 ms | 0.86× | Loro |
| 2 | Throughput | 3,075 ops/s | 3,141 ops/s | 2,646 ops/s | 2,648 ops/s | 1.16× | Loro |
| 2 | Delivery p50 | 565 µs | 571 µs | 711 µs | 734 µs | 0.795× | Loro |
| 2 | Delivery p95 | 807 µs | 833 µs | 1.21 ms | 1.22 ms | 0.665× | Loro |
| 2 | Delivery p99 | 807 µs | 833 µs | 1.21 ms | 1.22 ms | 0.665× | Loro |
| 2 | Time to convergence | 807 µs | 833 µs | 1.21 ms | 1.22 ms | 0.665× | Loro |
| 2 | Operation p95 | 95.8 µs | 112 µs | 73.9 µs | 76.6 µs | 1.3× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 43.9 MiB | 43.9 MiB | 40.1 MiB | 40.1 MiB | 1.1× |  |
| 2 | Memory retained | 212 KiB | 248 KiB | 228 KiB | 232 KiB | 0.93× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 87.1 ms | 87.2 ms | 114 ms | 115 ms | 0.763× | Loro |
| 10 | Throughput | 1,493 ops/s | 1,510 ops/s | 1,140 ops/s | 1,143 ops/s | 1.31× | Loro |
| 10 | Delivery p50 | 6.32 ms | 6.4 ms | 8.52 ms | 8.56 ms | 0.742× | Loro |
| 10 | Delivery p95 | 10.5 ms | 10.8 ms | 16.2 ms | 16.4 ms | 0.648× | Loro |
| 10 | Delivery p99 | 10.5 ms | 10.8 ms | 16.2 ms | 16.4 ms | 0.648× | Loro |
| 10 | Time to convergence | 10.5 ms | 10.8 ms | 16.2 ms | 16.4 ms | 0.648× | Loro |
| 10 | Operation p95 | 97.8 µs | 103 µs | 78.9 µs | 82.3 µs | 1.24× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 56.1 MiB | 56.1 MiB | 48.2 MiB | 48.2 MiB | 1.16× | Yjs |
| 10 | Memory retained | 4.18 MiB | 4.89 MiB | 2.49 MiB | 3.26 MiB | 1.68× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.9 s | 1.91 s | 2.36 s | 2.39 s | 0.808× | Loro |
| 50 | Throughput | 341 ops/s | 342 ops/s | 276 ops/s | 282 ops/s | 1.24× | Loro |
| 50 | Delivery p50 | 136 ms | 144 ms | 181 ms | 185 ms | 0.75× | Loro |
| 50 | Delivery p95 | 344 ms | 346 ms | 341 ms | 359 ms | 1.01× |  |
| 50 | Delivery p99 | 344 ms | 346 ms | 341 ms | 359 ms | 1.01× |  |
| 50 | Time to convergence | 344 ms | 346 ms | 341 ms | 359 ms | 1.01× |  |
| 50 | Operation p95 | 104 µs | 109 µs | 74.7 µs | 74.8 µs | 1.4× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 274 MiB | 274 MiB | 190 MiB | 190 MiB | 1.44× | Yjs |
| 50 | Memory retained | 75.9 MiB | 82.2 MiB | 47.5 MiB | 51.9 MiB | 1.6× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 150 ms | 150 ms | 285 ms | 285 ms | 0.526× | Loro |
| 2 | Throughput | 4,001 ops/s | 4,025 ops/s | 2,107 ops/s | 2,133 ops/s | 1.9× | Loro |
| 2 | Delivery p50 | 908 µs | 911 µs | 1.73 ms | 1.73 ms | 0.526× | Loro |
| 2 | Delivery p95 | 1.03 ms | 1.04 ms | 2.19 ms | 2.19 ms | 0.473× | Loro |
| 2 | Delivery p99 | 1.06 ms | 1.09 ms | 2.27 ms | 2.33 ms | 0.466× | Loro |
| 2 | Delivery, first tenth of the rounds | 958 µs | 960 µs | 1.73 ms | 1.8 ms | 0.555× | Loro |
| 2 | Delivery, last tenth of the rounds | 883 µs | 893 µs | 1.72 ms | 1.73 ms | 0.514× | Loro |
| 2 | Time to convergence | 916 µs | 925 µs | 1.74 ms | 1.8 ms | 0.525× | Loro |
| 2 | Operation p95 | 24 µs | 24.2 µs | 27.4 µs | 27.7 µs | 0.875× | Loro |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 46 MiB | 46 MiB | 46.4 MiB | 46.4 MiB | 0.992× |  |
| 2 | Memory retained | 672 KiB | 712 KiB | 1.61 MiB | 1.61 MiB | 0.409× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 3.38 s | 3.4 s | 3.83 s | 3.86 s | 0.882× | Loro |
| 10 | Throughput | 889 ops/s | 901 ops/s | 784 ops/s | 786 ops/s | 1.13× | Loro |
| 10 | Delivery p50 | 21.7 ms | 22 ms | 24.6 ms | 24.7 ms | 0.884× | Loro |
| 10 | Delivery p95 | 30.9 ms | 31.7 ms | 27.5 ms | 27.9 ms | 1.12× | Yjs |
| 10 | Delivery p99 | 32 ms | 34.8 ms | 29.5 ms | 29.5 ms | 1.09× |  |
| 10 | Delivery, first tenth of the rounds | 13.4 ms | 13.4 ms | 24.3 ms | 24.4 ms | 0.553× | Loro |
| 10 | Delivery, last tenth of the rounds | 30.8 ms | 31.5 ms | 25.3 ms | 25.4 ms | 1.22× | Yjs |
| 10 | Time to convergence | 32.4 ms | 32.6 ms | 25.7 ms | 25.7 ms | 1.26× | Yjs |
| 10 | Operation p95 | 25.1 µs | 25.1 µs | 52.4 µs | 55 µs | 0.479× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 133 MiB | 133 MiB | 152 MiB | 152 MiB | 0.878× | Loro |
| 10 | Memory retained | 28.6 MiB | 32.1 MiB | 34.2 MiB | 39.5 MiB | 0.836× | Loro |
