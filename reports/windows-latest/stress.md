# Stress, many concurrent consumers: windows-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `bdffdad`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `bdffdad` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.10.3, loro-sync 2.2.1 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 3 min 29 s |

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
| 2 | Measured time | 4.45 ms | 4.46 ms | 6.35 ms | 6.48 ms | 0.702× | Loro |
| 2 | Throughput | 4,490 ops/s | 4,565 ops/s | 3,150 ops/s | 3,218 ops/s | 1.43× | Loro |
| 2 | Delivery p50 | 798 µs | 800 µs | 1.19 ms | 1.22 ms | 0.671× | Loro |
| 2 | Delivery p95 | 838 µs | 896 µs | 1.29 ms | 1.32 ms | 0.65× | Loro |
| 2 | Delivery p99 | 838 µs | 896 µs | 1.29 ms | 1.32 ms | 0.65× | Loro |
| 2 | Time to convergence | 787 µs | 819 µs | 1.19 ms | 1.22 ms | 0.66× | Loro |
| 2 | Operation p95 | 37.5 µs | 38.2 µs | 24.4 µs | 26.9 µs | 1.54× | Yjs |
| 2 | Bytes on the wire | 3.43 KiB | 3.43 KiB | 963 B | 963 B | 3.65× | Yjs |
| 2 | Peak memory | 39.2 MiB | 39.2 MiB | 37.5 MiB | 37.5 MiB | 1.05× |  |
| 2 | Memory retained | 100 KiB | 216 KiB | 56 KiB | 68 KiB | 1.79× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 27.5 ms | 27.7 ms | 86.2 ms | 87.6 ms | 0.318× | Loro |
| 10 | Throughput | 3,642 ops/s | 3,856 ops/s | 1,160 ops/s | 1,195 ops/s | 3.14× | Loro |
| 10 | Delivery p50 | 4.75 ms | 4.96 ms | 16.5 ms | 16.9 ms | 0.287× | Loro |
| 10 | Delivery p95 | 5.47 ms | 6.64 ms | 18.4 ms | 18.7 ms | 0.297× | Loro |
| 10 | Delivery p99 | 5.47 ms | 6.64 ms | 18.4 ms | 18.7 ms | 0.297× | Loro |
| 10 | Time to convergence | 4.61 ms | 4.84 ms | 16.4 ms | 18.7 ms | 0.282× | Loro |
| 10 | Operation p95 | 41.5 µs | 44.6 µs | 25.5 µs | 31.2 µs | 1.63× | Yjs |
| 10 | Bytes on the wire | 58.2 KiB | 58.2 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 45.6 MiB | 45.6 MiB | 42.4 MiB | 42.4 MiB | 1.08× |  |
| 10 | Memory retained | 3.01 MiB | 3.02 MiB | 2.03 MiB | 2.46 MiB | 1.48× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 331 ms | 339 ms | 1.74 s | 1.74 s | 0.191× | Loro |
| 50 | Throughput | 1,510 ops/s | 1,519 ops/s | 288 ops/s | 289 ops/s | 5.24× | Loro |
| 50 | Delivery p50 | 66.8 ms | 67.2 ms | 344 ms | 347 ms | 0.194× | Loro |
| 50 | Delivery p95 | 68.2 ms | 73.4 ms | 348 ms | 351 ms | 0.196× | Loro |
| 50 | Delivery p99 | 68.2 ms | 73.4 ms | 348 ms | 351 ms | 0.196× | Loro |
| 50 | Time to convergence | 67.7 ms | 68.2 ms | 344 ms | 344 ms | 0.197× | Loro |
| 50 | Operation p95 | 23.7 µs | 24 µs | 50.5 µs | 53 µs | 0.469× | Loro |
| 50 | Bytes on the wire | 1.14 MiB | 1.14 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 152 MiB | 152 MiB | 104 MiB | 104 MiB | 1.46× | Yjs |
| 50 | Memory retained | 41.3 MiB | 45.9 MiB | 25.6 MiB | 28.2 MiB | 1.62× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.26 ms | 6.31 ms | 7.99 ms | 8 ms | 0.783× | Loro |
| 2 | Throughput | 3,836 ops/s | 3,846 ops/s | 3,002 ops/s | 3,029 ops/s | 1.28× | Loro |
| 2 | Delivery p50 | 822 µs | 850 µs | 1.21 ms | 1.24 ms | 0.68× | Loro |
| 2 | Delivery p95 | 1.32 ms | 1.36 ms | 1.32 ms | 1.35 ms | 1× |  |
| 2 | Delivery p99 | 1.32 ms | 1.36 ms | 1.32 ms | 1.35 ms | 1× |  |
| 2 | Time to convergence | 1.32 ms | 1.36 ms | 1.3 ms | 1.32 ms | 1.02× |  |
| 2 | Operation p95 | 68.4 µs | 79.2 µs | 52.6 µs | 56.9 µs | 1.3× | Yjs |
| 2 | Bytes on the wire | 6.04 KiB | 6.04 KiB | 3.04 KiB | 3.04 KiB | 1.99× | Yjs |
| 2 | Peak memory | 41.8 MiB | 41.8 MiB | 38.9 MiB | 38.9 MiB | 1.08× |  |
| 2 | Memory retained | 352 KiB | 412 KiB | 296 KiB | 384 KiB | 1.19× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 41.6 ms | 41.8 ms | 102 ms | 104 ms | 0.407× | Loro |
| 10 | Throughput | 2,884 ops/s | 2,962 ops/s | 1,173 ops/s | 1,186 ops/s | 2.46× | Loro |
| 10 | Delivery p50 | 5.08 ms | 5.29 ms | 16.2 ms | 16.2 ms | 0.314× | Loro |
| 10 | Delivery p95 | 11.4 ms | 11.5 ms | 18.3 ms | 19.6 ms | 0.621× | Loro |
| 10 | Delivery p99 | 11.4 ms | 11.5 ms | 18.3 ms | 19.6 ms | 0.621× | Loro |
| 10 | Time to convergence | 11.4 ms | 11.5 ms | 18.3 ms | 19.6 ms | 0.621× | Loro |
| 10 | Operation p95 | 68.7 µs | 68.9 µs | 53.1 µs | 54.4 µs | 1.29× | Yjs |
| 10 | Bytes on the wire | 104 KiB | 104 KiB | 54.5 KiB | 54.5 KiB | 1.91× | Yjs |
| 10 | Peak memory | 56.1 MiB | 56.1 MiB | 48.8 MiB | 48.8 MiB | 1.15× | Yjs |
| 10 | Memory retained | 5.34 MiB | 6.08 MiB | 4.21 MiB | 4.34 MiB | 1.27× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 615 ms | 632 ms | 2.16 s | 2.17 s | 0.285× | Loro |
| 50 | Throughput | 976 ops/s | 989 ops/s | 278 ops/s | 279 ops/s | 3.51× | Loro |
| 50 | Delivery p50 | 75.8 ms | 79.5 ms | 351 ms | 352 ms | 0.216× | Loro |
| 50 | Delivery p95 | 230 ms | 231 ms | 392 ms | 397 ms | 0.586× | Loro |
| 50 | Delivery p99 | 230 ms | 231 ms | 392 ms | 397 ms | 0.586× | Loro |
| 50 | Time to convergence | 230 ms | 231 ms | 392 ms | 397 ms | 0.586× | Loro |
| 50 | Operation p95 | 65.4 µs | 65.5 µs | 44.7 µs | 46.1 µs | 1.46× | Yjs |
| 50 | Bytes on the wire | 2.13 MiB | 2.13 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 290 MiB | 290 MiB | 189 MiB | 189 MiB | 1.53× | Yjs |
| 50 | Memory retained | 90.6 MiB | 92.1 MiB | 49.9 MiB | 56.1 MiB | 1.82× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.41 ms | 3.46 ms | 3.28 ms | 3.95 ms | 1.04× |  |
| 2 | Throughput | 2,345 ops/s | 2,367 ops/s | 2,436 ops/s | 2,499 ops/s | 0.963× |  |
| 2 | Delivery p50 | 1.25 ms | 1.26 ms | 1.38 ms | 1.62 ms | 0.905× |  |
| 2 | Delivery p95 | 1.46 ms | 1.51 ms | 1.42 ms | 1.68 ms | 1.03× |  |
| 2 | Delivery p99 | 1.46 ms | 1.51 ms | 1.42 ms | 1.68 ms | 1.03× |  |
| 2 | Time to convergence | 1.25 ms | 1.26 ms | 1.38 ms | 1.62 ms | 0.905× |  |
| 2 | Operation p95 | 148 µs | 160 µs | 97.2 µs | 122 µs | 1.52× | Yjs |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 44.6 MiB | 44.6 MiB | 40.6 MiB | 40.6 MiB | 1.1× |  |
| 2 | Memory retained | 920 KiB | 1.23 MiB | 668 KiB | 864 KiB | 1.38× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 26.8 ms | 27 ms | 38.2 ms | 38.2 ms | 0.701× | Loro |
| 10 | Throughput | 1,494 ops/s | 1,503 ops/s | 1,048 ops/s | 1,065 ops/s | 1.43× | Loro |
| 10 | Delivery p50 | 11.2 ms | 11.3 ms | 17.8 ms | 18 ms | 0.627× | Loro |
| 10 | Delivery p95 | 12.7 ms | 12.7 ms | 18.3 ms | 18.4 ms | 0.695× | Loro |
| 10 | Delivery p99 | 12.7 ms | 12.7 ms | 18.3 ms | 18.4 ms | 0.695× | Loro |
| 10 | Time to convergence | 11.2 ms | 11.3 ms | 17.8 ms | 18 ms | 0.627× | Loro |
| 10 | Operation p95 | 116 µs | 125 µs | 84 µs | 88.3 µs | 1.38× | Yjs |
| 10 | Bytes on the wire | 84.2 KiB | 84.2 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 62.2 MiB | 62.2 MiB | 52.9 MiB | 52.9 MiB | 1.18× | Yjs |
| 10 | Memory retained | 6.33 MiB | 7.4 MiB | 4.96 MiB | 5.62 MiB | 1.28× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 460 ms | 470 ms | 797 ms | 819 ms | 0.577× | Loro |
| 50 | Throughput | 435 ops/s | 438 ops/s | 251 ops/s | 252 ops/s | 1.73× | Loro |
| 50 | Delivery p50 | 207 ms | 220 ms | 391 ms | 398 ms | 0.531× | Loro |
| 50 | Delivery p95 | 235 ms | 239 ms | 400 ms | 411 ms | 0.586× | Loro |
| 50 | Delivery p99 | 235 ms | 239 ms | 400 ms | 411 ms | 0.586× | Loro |
| 50 | Time to convergence | 235 ms | 239 ms | 400 ms | 411 ms | 0.586× | Loro |
| 50 | Operation p95 | 127 µs | 130 µs | 92.8 µs | 93.4 µs | 1.37× | Yjs |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 318 MiB | 318 MiB | 212 MiB | 212 MiB | 1.5× | Yjs |
| 50 | Memory retained | 84.5 MiB | 93.3 MiB | 56.1 MiB | 62.7 MiB | 1.5× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.67 ms | 7.86 ms | 2.84 ms | 2.87 ms | 2× | Yjs |
| 2 | Throughput | 1,410 ops/s | 1,424 ops/s | 2,813 ops/s | 2,827 ops/s | 0.501× | Yjs |
| 2 | Delivery p50 | 1.16 ms | 1.75 ms | 1.26 ms | 1.31 ms | 0.922× |  |
| 2 | Delivery p95 | 4.2 ms | 5.75 ms | 1.43 ms | 1.51 ms | 2.94× | Yjs |
| 2 | Delivery p99 | 4.2 ms | 5.75 ms | 1.43 ms | 1.51 ms | 2.94× | Yjs |
| 2 | Time to convergence | 1.16 ms | 1.75 ms | 1.26 ms | 1.31 ms | 0.922× |  |
| 2 | Operation p95 | 93.4 µs | 105 µs | 25.6 µs | 61.6 µs | 3.65× | Yjs |
| 2 | Bytes on the wire | 1.84 KiB | 1.84 KiB | 243 B | 243 B | 7.75× | Yjs |
| 2 | Peak memory | 74.3 MiB | 74.3 MiB | 60.7 MiB | 60.7 MiB | 1.22× | Yjs |
| 2 | Memory retained | 8.78 MiB | 9.28 MiB | 5.75 MiB | 6.15 MiB | 1.53× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 34.7 ms | 36.1 ms | 34.1 ms | 35.5 ms | 1.02× |  |
| 10 | Throughput | 1,151 ops/s | 1,174 ops/s | 1,172 ops/s | 1,182 ops/s | 0.983× |  |
| 10 | Delivery p50 | 6 ms | 6.46 ms | 16.5 ms | 17.1 ms | 0.363× | Loro |
| 10 | Delivery p95 | 27.6 ms | 28.4 ms | 17.1 ms | 17.9 ms | 1.62× | Yjs |
| 10 | Delivery p99 | 27.6 ms | 28.4 ms | 17.1 ms | 17.9 ms | 1.62× | Yjs |
| 10 | Time to convergence | 6 ms | 6.46 ms | 16.5 ms | 17.1 ms | 0.363× | Loro |
| 10 | Operation p95 | 50.6 µs | 57 µs | 15.9 µs | 23.8 µs | 3.18× | Yjs |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 136 MiB | 136 MiB | 106 MiB | 106 MiB | 1.29× | Yjs |
| 10 | Memory retained | 21.6 MiB | 23.3 MiB | 20.6 MiB | 22.1 MiB | 1.05× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 259 ms | 261 ms | 725 ms | 727 ms | 0.357× | Loro |
| 50 | Throughput | 773 ops/s | 781 ops/s | 276 ops/s | 290 ops/s | 2.8× | Loro |
| 50 | Delivery p50 | 79.4 ms | 80.4 ms | 354 ms | 359 ms | 0.224× | Loro |
| 50 | Delivery p95 | 175 ms | 175 ms | 365 ms | 368 ms | 0.478× | Loro |
| 50 | Delivery p99 | 175 ms | 175 ms | 365 ms | 368 ms | 0.478× | Loro |
| 50 | Time to convergence | 79.4 ms | 80.4 ms | 359 ms | 368 ms | 0.221× | Loro |
| 50 | Operation p95 | 50.9 µs | 56.7 µs | 22.6 µs | 26.4 µs | 2.25× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 447 MiB | 447 MiB | 332 MiB | 332 MiB | 1.35× | Yjs |
| 50 | Memory retained | 94.2 MiB | 104 MiB | 94.3 MiB | 97.7 MiB | 1× |  |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.14 ms | 2.72 ms | 5.47 ms | 6.05 ms | 0.391× | Loro |
| 2 | Throughput | 3,738 ops/s | 3,884 ops/s | 1,462 ops/s | 2,025 ops/s | 2.56× | Loro |
| 2 | Delivery p50 | 854 µs | 1.08 ms | 1.51 ms | 2.23 ms | 0.565× | Loro |
| 2 | Delivery p95 | 954 µs | 1.2 ms | 2.28 ms | 2.5 ms | 0.419× | Loro |
| 2 | Delivery p99 | 954 µs | 1.2 ms | 2.28 ms | 2.5 ms | 0.419× | Loro |
| 2 | Time to convergence | 854 µs | 1.08 ms | 1.51 ms | 2.28 ms | 0.565× | Loro |
| 2 | Operation p95 | 102 µs | 122 µs | 233 µs | 250 µs | 0.44× | Loro |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 43.4 MiB | 43.4 MiB | 41 MiB | 41 MiB | 1.06× |  |
| 2 | Memory retained | 768 KiB | 784 KiB | 572 KiB | 848 KiB | 1.34× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 18 ms | 19.7 ms | – | – | – |  |
| 10 | Throughput | 2,228 ops/s | 2,469 ops/s | – | – | – |  |
| 10 | Delivery p50 | 7.09 ms | 8.13 ms | – | – | – |  |
| 10 | Delivery p95 | 9.64 ms | 9.98 ms | – | – | – |  |
| 10 | Delivery p99 | 9.64 ms | 9.98 ms | – | – | – |  |
| 10 | Time to convergence | 9.64 ms | 9.98 ms | – | – | – |  |
| 10 | Operation p95 | 68.9 µs | 77.3 µs | – | – | – |  |
| 10 | Bytes on the wire | 29.9 KiB | 29.9 KiB | – | – | – |  |
| 10 | Peak memory | 52.6 MiB | 52.6 MiB | – | – | – |  |
| 10 | Memory retained | 3.49 MiB | 4.72 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 141 ms | 146 ms | – | – | – |  |
| 50 | Throughput | 1,414 ops/s | 1,546 ops/s | – | – | – |  |
| 50 | Delivery p50 | 64.1 ms | 65.4 ms | – | – | – |  |
| 50 | Delivery p95 | 70.3 ms | 75.9 ms | – | – | – |  |
| 50 | Delivery p99 | 70.3 ms | 75.9 ms | – | – | – |  |
| 50 | Time to convergence | 70.3 ms | 75.9 ms | – | – | – |  |
| 50 | Operation p95 | 39 µs | 67.8 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 610 KiB | – | – | – |  |
| 50 | Peak memory | 132 MiB | 132 MiB | – | – | – |  |
| 50 | Memory retained | 27.6 MiB | 33.3 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 13 ms | 13.3 ms | 9.11 ms | 10.7 ms | 1.43× |  |
| 2 | Throughput | 1,846 ops/s | 2,360 ops/s | 2,635 ops/s | 2,640 ops/s | 0.701× |  |
| 2 | Delivery p50 | 930 µs | 1.02 ms | 738 µs | 858 µs | 1.26× |  |
| 2 | Delivery p95 | 1.61 ms | 1.93 ms | 1.24 ms | 1.76 ms | 1.3× |  |
| 2 | Delivery p99 | 1.61 ms | 1.93 ms | 1.24 ms | 1.76 ms | 1.3× |  |
| 2 | Time to convergence | 991 µs | 1.28 ms | 1.24 ms | 1.76 ms | 0.801× |  |
| 2 | Operation p95 | 154 µs | 202 µs | 72.5 µs | 94.7 µs | 2.13× | Yjs |
| 2 | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.4× | Yjs |
| 2 | Peak memory | 42.3 MiB | 42.3 MiB | 39 MiB | 39 MiB | 1.08× |  |
| 2 | Memory retained | 444 KiB | 484 KiB | 344 KiB | 364 KiB | 1.29× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 68.1 ms | 79.2 ms | 120 ms | 124 ms | 0.568× | Loro |
| 10 | Throughput | 1,763 ops/s | 1,781 ops/s | 1,001 ops/s | 1,030 ops/s | 1.76× | Loro |
| 10 | Delivery p50 | 5.53 ms | 6.09 ms | 9.9 ms | 10.3 ms | 0.559× | Loro |
| 10 | Delivery p95 | 6.35 ms | 9.06 ms | 17.6 ms | 18.3 ms | 0.36× | Loro |
| 10 | Delivery p99 | 6.35 ms | 9.06 ms | 17.6 ms | 18.3 ms | 0.36× | Loro |
| 10 | Time to convergence | 5.43 ms | 5.5 ms | 17.6 ms | 18.3 ms | 0.307× | Loro |
| 10 | Operation p95 | 124 µs | 154 µs | 104 µs | 110 µs | 1.19× | Yjs |
| 10 | Bytes on the wire | 199 KiB | 199 KiB | 76.6 KiB | 76.6 KiB | 2.59× | Yjs |
| 10 | Peak memory | 61.6 MiB | 61.6 MiB | 49.8 MiB | 49.8 MiB | 1.24× | Yjs |
| 10 | Memory retained | 7.59 MiB | 8.07 MiB | 3.91 MiB | 5.07 MiB | 1.94× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.07 s | 1.07 s | 2.17 s | 2.35 s | 0.491× | Loro |
| 50 | Throughput | 562 ops/s | 565 ops/s | 276 ops/s | 291 ops/s | 2.04× | Loro |
| 50 | Delivery p50 | 95.7 ms | 96.2 ms | 176 ms | 182 ms | 0.544× | Loro |
| 50 | Delivery p95 | 103 ms | 103 ms | 388 ms | 398 ms | 0.265× | Loro |
| 50 | Delivery p99 | 103 ms | 103 ms | 388 ms | 398 ms | 0.265× | Loro |
| 50 | Time to convergence | 88.4 ms | 89.2 ms | 388 ms | 398 ms | 0.228× | Loro |
| 50 | Operation p95 | 133 µs | 134 µs | 84.1 µs | 96.9 µs | 1.58× | Yjs |
| 50 | Bytes on the wire | 4.28 MiB | 4.28 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 418 MiB | 418 MiB | 213 MiB | 213 MiB | 1.96× | Yjs |
| 50 | Memory retained | 119 MiB | 135 MiB | 57.6 MiB | 64.9 MiB | 2.07× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 14.4 ms | 14.4 ms | – | – | – |  |
| 2 | Throughput | 2,499 ops/s | 2,519 ops/s | – | – | – |  |
| 2 | Delivery p50 | 709 µs | 735 µs | – | – | – |  |
| 2 | Delivery p95 | 932 µs | 1.01 ms | – | – | – |  |
| 2 | Delivery p99 | 932 µs | 1.01 ms | – | – | – |  |
| 2 | Time to convergence | 879 µs | 888 µs | – | – | – |  |
| 2 | Operation p95 | 116 µs | 127 µs | – | – | – |  |
| 2 | Bytes on the wire | 12 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 42.2 MiB | 42.2 MiB | – | – | – |  |
| 2 | Memory retained | 428 KiB | 540 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 89.2 ms | 89.6 ms | – | – | – |  |
| 10 | Throughput | 2,018 ops/s | 2,027 ops/s | – | – | – |  |
| 10 | Delivery p50 | 4.98 ms | 5.03 ms | – | – | – |  |
| 10 | Delivery p95 | 5.84 ms | 5.89 ms | – | – | – |  |
| 10 | Delivery p99 | 5.84 ms | 5.89 ms | – | – | – |  |
| 10 | Time to convergence | 5.56 ms | 5.69 ms | – | – | – |  |
| 10 | Operation p95 | 99.1 µs | 102 µs | – | – | – |  |
| 10 | Bytes on the wire | 246 KiB | 246 KiB | – | – | – |  |
| 10 | Peak memory | 61.7 MiB | 61.7 MiB | – | – | – |  |
| 10 | Memory retained | 6.97 MiB | 7.65 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 1.39 s | 1.41 s | – | – | – |  |
| 50 | Throughput | 648 ops/s | 668 ops/s | – | – | – |  |
| 50 | Delivery p50 | 83.8 ms | 86.3 ms | – | – | – |  |
| 50 | Delivery p95 | 103 ms | 122 ms | – | – | – |  |
| 50 | Delivery p99 | 103 ms | 122 ms | – | – | – |  |
| 50 | Time to convergence | 94.4 ms | 110 ms | – | – | – |  |
| 50 | Operation p95 | 114 µs | 121 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.14 MiB | 5.14 MiB | – | – | – |  |
| 50 | Peak memory | 491 MiB | 491 MiB | – | – | – |  |
| 50 | Memory retained | 142 MiB | 162 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 21.3 ms | 21.3 ms | 24.2 ms | 24.3 ms | 0.882× | Loro |
| 2 | Throughput | 3,192 ops/s | 3,207 ops/s | 2,816 ops/s | 2,842 ops/s | 1.13× | Loro |
| 2 | Delivery p50 | 767 µs | 783 µs | 749 µs | 779 µs | 1.02× |  |
| 2 | Delivery p95 | 1 ms | 1.02 ms | 1.35 ms | 1.36 ms | 0.743× | Loro |
| 2 | Delivery p99 | 1 ms | 1.02 ms | 1.35 ms | 1.36 ms | 0.743× | Loro |
| 2 | Time to convergence | 773 µs | 862 µs | 1.2 ms | 1.29 ms | 0.645× | Loro |
| 2 | Operation p95 | 92.1 µs | 97.6 µs | 67.6 µs | 68.8 µs | 1.36× | Yjs |
| 2 | Bytes on the wire | 24.4 KiB | 24.4 KiB | 13.8 KiB | 13.8 KiB | 1.77× | Yjs |
| 2 | Peak memory | 42.9 MiB | 42.9 MiB | 40.2 MiB | 40.2 MiB | 1.07× |  |
| 2 | Memory retained | 1.43 MiB | 1.45 MiB | 1.14 MiB | 1.2 MiB | 1.25× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 142 ms | 150 ms | 218 ms | 232 ms | 0.65× | Loro |
| 10 | Throughput | 2,402 ops/s | 2,609 ops/s | 1,563 ops/s | 1,624 ops/s | 1.54× | Loro |
| 10 | Delivery p50 | 3.37 ms | 3.73 ms | 8.98 ms | 9.42 ms | 0.376× | Loro |
| 10 | Delivery p95 | 6.18 ms | 8.4 ms | 18.3 ms | 21.5 ms | 0.338× | Loro |
| 10 | Delivery p99 | 6.18 ms | 8.4 ms | 18.3 ms | 21.5 ms | 0.338× | Loro |
| 10 | Time to convergence | 5.65 ms | 6.32 ms | 17 ms | 18.3 ms | 0.332× | Loro |
| 10 | Operation p95 | 72.4 µs | 83.2 µs | 51.7 µs | 52.9 µs | 1.4× | Yjs |
| 10 | Bytes on the wire | 290 KiB | 290 KiB | 131 KiB | 131 KiB | 2.21× | Yjs |
| 10 | Peak memory | 66.4 MiB | 66.4 MiB | 56.6 MiB | 56.6 MiB | 1.17× | Yjs |
| 10 | Memory retained | 9.64 MiB | 11.1 MiB | 7.31 MiB | 8.04 MiB | 1.32× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 6.39 s | 6.45 s | 4.2 s | 4.28 s | 1.52× | Yjs |
| 50 | Throughput | 266 ops/s | 270 ops/s | 405 ops/s | 410 ops/s | 0.658× | Yjs |
| 50 | Delivery p50 | 56.6 ms | 58.1 ms | 181 ms | 181 ms | 0.313× | Loro |
| 50 | Delivery p95 | 132 ms | 133 ms | 419 ms | 428 ms | 0.315× | Loro |
| 50 | Delivery p99 | 132 ms | 133 ms | 419 ms | 428 ms | 0.315× | Loro |
| 50 | Time to convergence | 108 ms | 133 ms | 415 ms | 419 ms | 0.261× | Loro |
| 50 | Operation p95 | 80.9 µs | 92.9 µs | 56.3 µs | 72.2 µs | 1.44× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 2.64 MiB | 2.64 MiB | 1.87× | Yjs |
| 50 | Peak memory | 646 MiB | 646 MiB | 334 MiB | 334 MiB | 1.93× | Yjs |
| 50 | Memory retained | 196 MiB | 197 MiB | 99.4 MiB | 109 MiB | 1.97× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 26.3 ms | 42 ms | 26.2 ms | 39 ms | 1.01× |  |
| 2 | Throughput | 532 ops/s | 533 ops/s | 535 ops/s | 572 ops/s | 0.994× |  |
| 2 | Delivery p50 | 726 µs | 850 µs | 733 µs | 1.01 ms | 0.99× |  |
| 2 | Delivery p95 | 21.5 ms | 37.4 ms | 21.5 ms | 34.4 ms | 0.999× |  |
| 2 | Delivery p99 | 21.5 ms | 37.4 ms | 21.5 ms | 34.4 ms | 0.999× |  |
| 2 | Time to convergence | 21.5 ms | 37.4 ms | 21.5 ms | 34.4 ms | 0.999× |  |
| 2 | Operation p95 | 66.6 µs | 102 µs | 41.8 µs | 44.9 µs | 1.59× | Yjs |
| 2 | Bytes on the wire | 21.2 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.16× | Yjs |
| 2 | Peak memory | 40.4 MiB | 40.4 MiB | 38 MiB | 38 MiB | 1.06× |  |
| 2 | Memory retained | 160 KiB | 472 KiB | 168 KiB | 204 KiB | 0.952× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 36.8 ms | 37.9 ms | 59.6 ms | 86.8 ms | 0.617× | Loro |
| 10 | Throughput | 1,902 ops/s | 1,904 ops/s | 1,174 ops/s | 1,189 ops/s | 1.62× | Loro |
| 10 | Delivery p50 | 4.66 ms | 4.8 ms | 8.31 ms | 8.92 ms | 0.561× | Loro |
| 10 | Delivery p95 | 7.71 ms | 7.78 ms | 8.65 ms | 30.5 ms | 0.891× | Loro |
| 10 | Delivery p99 | 7.71 ms | 7.78 ms | 8.65 ms | 30.5 ms | 0.891× | Loro |
| 10 | Time to convergence | 3.81 ms | 3.88 ms | 8.31 ms | 30.5 ms | 0.458× | Loro |
| 10 | Operation p95 | 53.2 µs | 57.9 µs | 32.5 µs | 37.6 µs | 1.64× | Yjs |
| 10 | Bytes on the wire | 139 KiB | 139 KiB | 77.2 KiB | 77.2 KiB | 1.79× | Yjs |
| 10 | Peak memory | 47.3 MiB | 47.3 MiB | 42.2 MiB | 42.2 MiB | 1.12× | Yjs |
| 10 | Memory retained | 2.76 MiB | 3.55 MiB | 2.26 MiB | 2.64 MiB | 1.22× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 664 ms | 664 ms | 1.25 s | 1.32 s | 0.529× | Loro |
| 50 | Throughput | 527 ops/s | 532 ops/s | 279 ops/s | 279 ops/s | 1.89× | Loro |
| 50 | Delivery p50 | 81.4 ms | 81.4 ms | 178 ms | 182 ms | 0.456× | Loro |
| 50 | Delivery p95 | 128 ms | 129 ms | 183 ms | 230 ms | 0.699× | Loro |
| 50 | Delivery p99 | 128 ms | 129 ms | 183 ms | 230 ms | 0.699× | Loro |
| 50 | Time to convergence | 57.3 ms | 57.4 ms | 176 ms | 179 ms | 0.325× | Loro |
| 50 | Operation p95 | 43.1 µs | 47.1 µs | 38.8 µs | 39.6 µs | 1.11× |  |
| 50 | Bytes on the wire | 3 MiB | 3 MiB | 1.75 MiB | 1.75 MiB | 1.71× | Yjs |
| 50 | Peak memory | 187 MiB | 187 MiB | 105 MiB | 105 MiB | 1.77× | Yjs |
| 50 | Memory retained | 54.1 MiB | 54.7 MiB | 24.5 MiB | 28 MiB | 2.2× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 10.1 ms | 11.1 ms | 9.88 ms | 9.88 ms | 1.02× |  |
| 2 | Throughput | 2,582 ops/s | 2,723 ops/s | 2,631 ops/s | 2,670 ops/s | 0.981× |  |
| 2 | Delivery p50 | 657 µs | 783 µs | 713 µs | 715 µs | 0.921× |  |
| 2 | Delivery p95 | 1.02 ms | 1.14 ms | 1.17 ms | 1.32 ms | 0.865× | Loro |
| 2 | Delivery p99 | 1.02 ms | 1.14 ms | 1.17 ms | 1.32 ms | 0.865× | Loro |
| 2 | Time to convergence | 924 µs | 979 µs | 1.17 ms | 1.32 ms | 0.787× | Loro |
| 2 | Operation p95 | 109 µs | 136 µs | 66.2 µs | 73.9 µs | 1.65× | Yjs |
| 2 | Bytes on the wire | 8.53 KiB | 8.53 KiB | 3.12 KiB | 3.12 KiB | 2.73× | Yjs |
| 2 | Peak memory | 41.6 MiB | 41.6 MiB | 38.8 MiB | 38.8 MiB | 1.07× |  |
| 2 | Memory retained | 284 KiB | 512 KiB | 244 KiB | 268 KiB | 1.16× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 63.7 ms | 65.1 ms | 116 ms | 116 ms | 0.549× | Loro |
| 10 | Throughput | 2,040 ops/s | 2,050 ops/s | 1,121 ops/s | 1,129 ops/s | 1.82× | Loro |
| 10 | Delivery p50 | 4.86 ms | 4.94 ms | 8.64 ms | 8.65 ms | 0.563× | Loro |
| 10 | Delivery p95 | 5.47 ms | 5.67 ms | 16.5 ms | 16.7 ms | 0.331× | Loro |
| 10 | Delivery p99 | 5.47 ms | 5.67 ms | 16.5 ms | 16.7 ms | 0.331× | Loro |
| 10 | Time to convergence | 5.33 ms | 5.39 ms | 16.5 ms | 16.7 ms | 0.322× | Loro |
| 10 | Operation p95 | 107 µs | 112 µs | 71.1 µs | 71.3 µs | 1.5× | Yjs |
| 10 | Bytes on the wire | 173 KiB | 173 KiB | 58.9 KiB | 58.9 KiB | 2.93× | Yjs |
| 10 | Peak memory | 57.5 MiB | 57.5 MiB | 48.6 MiB | 48.6 MiB | 1.18× | Yjs |
| 10 | Memory retained | 6.03 MiB | 7.26 MiB | 3.5 MiB | 4.77 MiB | 1.72× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.02 s | 1.04 s | 2.43 s | 2.44 s | 0.421× | Loro |
| 50 | Throughput | 636 ops/s | 637 ops/s | 268 ops/s | 268 ops/s | 2.38× | Loro |
| 50 | Delivery p50 | 84.4 ms | 84.5 ms | 186 ms | 186 ms | 0.454× | Loro |
| 50 | Delivery p95 | 92.5 ms | 94.8 ms | 362 ms | 367 ms | 0.256× | Loro |
| 50 | Delivery p99 | 92.5 ms | 94.8 ms | 362 ms | 367 ms | 0.256× | Loro |
| 50 | Time to convergence | 87.1 ms | 88.4 ms | 362 ms | 367 ms | 0.241× | Loro |
| 50 | Operation p95 | 107 µs | 118 µs | 64.2 µs | 65.1 µs | 1.67× | Yjs |
| 50 | Bytes on the wire | 3.73 MiB | 3.73 MiB | 1.38 MiB | 1.38 MiB | 2.7× | Yjs |
| 50 | Peak memory | 391 MiB | 391 MiB | 196 MiB | 196 MiB | 1.99× | Yjs |
| 50 | Memory retained | 119 MiB | 126 MiB | 51.2 MiB | 59.4 MiB | 2.33× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 154 ms | 154 ms | 279 ms | 280 ms | 0.55× | Loro |
| 2 | Throughput | 3,908 ops/s | 3,927 ops/s | 2,150 ops/s | 2,151 ops/s | 1.82× | Loro |
| 2 | Delivery p50 | 875 µs | 880 µs | 1.7 ms | 1.71 ms | 0.513× | Loro |
| 2 | Delivery p95 | 971 µs | 1.02 ms | 2.17 ms | 2.18 ms | 0.449× | Loro |
| 2 | Delivery p99 | 1.06 ms | 1.15 ms | 2.26 ms | 2.5 ms | 0.469× | Loro |
| 2 | Delivery, first tenth of the rounds | 892 µs | 896 µs | 1.76 ms | 1.76 ms | 0.507× | Loro |
| 2 | Delivery, last tenth of the rounds | 887 µs | 891 µs | 1.69 ms | 1.71 ms | 0.526× | Loro |
| 2 | Time to convergence | 864 µs | 1.09 ms | 1.76 ms | 1.79 ms | 0.49× | Loro |
| 2 | Operation p95 | 38.7 µs | 39 µs | 25.9 µs | 29.4 µs | 1.49× | Yjs |
| 2 | Bytes on the wire | 149 KiB | 149 KiB | 41.3 KiB | 41.3 KiB | 3.61× | Yjs |
| 2 | Peak memory | 45.7 MiB | 45.7 MiB | 44.8 MiB | 44.8 MiB | 1.02× |  |
| 2 | Memory retained | 1.06 MiB | 1.17 MiB | 1.44 MiB | 1.81 MiB | 0.737× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 974 ms | 974 ms | 4.11 s | 4.12 s | 0.237× | Loro |
| 10 | Throughput | 3,081 ops/s | 3,121 ops/s | 731 ops/s | 734 ops/s | 4.22× | Loro |
| 10 | Delivery p50 | 5.81 ms | 5.84 ms | 26.5 ms | 26.6 ms | 0.219× | Loro |
| 10 | Delivery p95 | 6.54 ms | 6.64 ms | 30 ms | 30.3 ms | 0.218× | Loro |
| 10 | Delivery p99 | 7.78 ms | 7.93 ms | 31.3 ms | 31.8 ms | 0.249× | Loro |
| 10 | Delivery, first tenth of the rounds | 5.87 ms | 5.89 ms | 25.7 ms | 25.7 ms | 0.229× | Loro |
| 10 | Delivery, last tenth of the rounds | 5.75 ms | 6.03 ms | 28.6 ms | 29 ms | 0.201× | Loro |
| 10 | Time to convergence | 5.81 ms | 5.94 ms | 28.8 ms | 30 ms | 0.202× | Loro |
| 10 | Operation p95 | 36.9 µs | 39.2 µs | 59.1 µs | 63.2 µs | 0.624× | Loro |
| 10 | Bytes on the wire | 2.25 MiB | 2.25 MiB | 739 KiB | 739 KiB | 3.12× | Yjs |
| 10 | Peak memory | 129 MiB | 129 MiB | 149 MiB | 149 MiB | 0.869× | Loro |
| 10 | Memory retained | 27.8 MiB | 31.9 MiB | 33.5 MiB | 39.9 MiB | 0.83× | Loro |
