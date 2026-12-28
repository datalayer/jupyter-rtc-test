# Stress, many concurrent consumers: windows-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `262a0ea`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `262a0ea` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 3 min 44 s |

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
| 2 | Measured time | 4.74 ms | 4.83 ms | 5.58 ms | 5.66 ms | 0.849× | Loro |
| 2 | Throughput | 4,221 ops/s | 4,255 ops/s | 3,582 ops/s | 3,661 ops/s | 1.18× | Loro |
| 2 | Delivery p50 | 865 µs | 879 µs | 1.06 ms | 1.08 ms | 0.817× | Loro |
| 2 | Delivery p95 | 933 µs | 970 µs | 1.12 ms | 1.14 ms | 0.833× | Loro |
| 2 | Delivery p99 | 933 µs | 970 µs | 1.12 ms | 1.14 ms | 0.833× | Loro |
| 2 | Time to convergence | 826 µs | 880 µs | 1.03 ms | 1.1 ms | 0.802× | Loro |
| 2 | Operation p95 | 33.4 µs | 40.5 µs | 22.1 µs | 27 µs | 1.51× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 39.5 MiB | 39.5 MiB | 37.5 MiB | 37.5 MiB | 1.05× |  |
| 2 | Memory retained | 48 KiB | 72 KiB | 80 KiB | 84 KiB | 0.6× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 43.5 ms | 53.3 ms | 72.9 ms | 80.3 ms | 0.597× | Loro |
| 10 | Throughput | 2,297 ops/s | 2,325 ops/s | 1,371 ops/s | 1,378 ops/s | 1.68× | Loro |
| 10 | Delivery p50 | 8.45 ms | 10.2 ms | 14.2 ms | 15.1 ms | 0.595× | Loro |
| 10 | Delivery p95 | 8.65 ms | 12.4 ms | 14.5 ms | 18.4 ms | 0.595× | Loro |
| 10 | Delivery p99 | 8.65 ms | 12.4 ms | 14.5 ms | 18.4 ms | 0.595× | Loro |
| 10 | Time to convergence | 8.65 ms | 9.28 ms | 14 ms | 18.4 ms | 0.617× | Loro |
| 10 | Operation p95 | 36.9 µs | 46.1 µs | 20.7 µs | 31.6 µs | 1.78× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 45.5 MiB | 45.5 MiB | 42.2 MiB | 42.2 MiB | 1.08× |  |
| 10 | Memory retained | 2.85 MiB | 3.18 MiB | 2.06 MiB | 2.43 MiB | 1.38× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 907 ms | 927 ms | 1.57 s | 1.58 s | 0.579× | Loro |
| 50 | Throughput | 551 ops/s | 553 ops/s | 319 ops/s | 325 ops/s | 1.73× | Loro |
| 50 | Delivery p50 | 186 ms | 188 ms | 312 ms | 313 ms | 0.596× | Loro |
| 50 | Delivery p95 | 203 ms | 204 ms | 316 ms | 320 ms | 0.642× | Loro |
| 50 | Delivery p99 | 203 ms | 204 ms | 316 ms | 320 ms | 0.642× | Loro |
| 50 | Time to convergence | 203 ms | 204 ms | 313 ms | 313 ms | 0.65× | Loro |
| 50 | Operation p95 | 28.2 µs | 45.2 µs | 50.4 µs | 57.6 µs | 0.56× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 142 MiB | 142 MiB | 104 MiB | 104 MiB | 1.36× | Yjs |
| 50 | Memory retained | 38.1 MiB | 39.9 MiB | 25.3 MiB | 28.2 MiB | 1.5× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.27 ms | 6.44 ms | 6.93 ms | 7.21 ms | 0.904× |  |
| 2 | Throughput | 3,830 ops/s | 3,912 ops/s | 3,461 ops/s | 3,536 ops/s | 1.11× |  |
| 2 | Delivery p50 | 801 µs | 831 µs | 1.05 ms | 1.08 ms | 0.762× | Loro |
| 2 | Delivery p95 | 1.34 ms | 1.41 ms | 1.18 ms | 1.2 ms | 1.14× | Yjs |
| 2 | Delivery p99 | 1.34 ms | 1.41 ms | 1.18 ms | 1.2 ms | 1.14× | Yjs |
| 2 | Time to convergence | 1.34 ms | 1.41 ms | 1.18 ms | 1.2 ms | 1.14× | Yjs |
| 2 | Operation p95 | 63.5 µs | 94.6 µs | 68.2 µs | 70.4 µs | 0.931× |  |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 42.2 MiB | 42.2 MiB | 38.9 MiB | 38.9 MiB | 1.08× |  |
| 2 | Memory retained | 492 KiB | 620 KiB | 300 KiB | 344 KiB | 1.64× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 61.4 ms | 66 ms | 89.9 ms | 90 ms | 0.683× | Loro |
| 10 | Throughput | 1,955 ops/s | 1,959 ops/s | 1,335 ops/s | 1,366 ops/s | 1.46× | Loro |
| 10 | Delivery p50 | 8.58 ms | 8.79 ms | 14.1 ms | 14.2 ms | 0.607× | Loro |
| 10 | Delivery p95 | 15.7 ms | 15.8 ms | 16.4 ms | 16.6 ms | 0.96× |  |
| 10 | Delivery p99 | 15.7 ms | 15.8 ms | 16.4 ms | 16.6 ms | 0.96× |  |
| 10 | Time to convergence | 15.7 ms | 15.8 ms | 16.4 ms | 16.6 ms | 0.96× |  |
| 10 | Operation p95 | 63.5 µs | 64 µs | 40 µs | 42.3 µs | 1.59× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 54.7 MiB | 54.7 MiB | 48.2 MiB | 48.2 MiB | 1.13× | Yjs |
| 10 | Memory retained | 5.08 MiB | 6.05 MiB | 3.84 MiB | 4.6 MiB | 1.32× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.35 s | 1.38 s | 1.93 s | 1.95 s | 0.701× | Loro |
| 50 | Throughput | 443 ops/s | 444 ops/s | 310 ops/s | 311 ops/s | 1.43× | Loro |
| 50 | Delivery p50 | 196 ms | 196 ms | 313 ms | 317 ms | 0.626× | Loro |
| 50 | Delivery p95 | 393 ms | 403 ms | 358 ms | 358 ms | 1.1× |  |
| 50 | Delivery p99 | 393 ms | 403 ms | 358 ms | 358 ms | 1.1× |  |
| 50 | Time to convergence | 393 ms | 403 ms | 358 ms | 358 ms | 1.1× |  |
| 50 | Operation p95 | 64.3 µs | 65.3 µs | 44.1 µs | 59.6 µs | 1.46× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 256 MiB | 256 MiB | 189 MiB | 189 MiB | 1.35× | Yjs |
| 50 | Memory retained | 68.7 MiB | 82.9 MiB | 49.8 MiB | 56.1 MiB | 1.38× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.61 ms | 3.65 ms | 2.98 ms | 3.6 ms | 1.21× |  |
| 2 | Throughput | 2,219 ops/s | 2,332 ops/s | 2,681 ops/s | 2,822 ops/s | 0.827× |  |
| 2 | Delivery p50 | 1.29 ms | 1.34 ms | 1.2 ms | 1.48 ms | 1.08× |  |
| 2 | Delivery p95 | 1.59 ms | 1.64 ms | 1.29 ms | 1.52 ms | 1.23× | Yjs |
| 2 | Delivery p99 | 1.59 ms | 1.64 ms | 1.29 ms | 1.52 ms | 1.23× | Yjs |
| 2 | Time to convergence | 1.29 ms | 1.34 ms | 1.2 ms | 1.52 ms | 1.08× |  |
| 2 | Operation p95 | 134 µs | 136 µs | 106 µs | 125 µs | 1.27× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 44.1 MiB | 44.1 MiB | 41 MiB | 41 MiB | 1.08× |  |
| 2 | Memory retained | 576 KiB | 716 KiB | 772 KiB | 856 KiB | 0.746× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 33.9 ms | 34.6 ms | 33 ms | 34.3 ms | 1.03× |  |
| 10 | Throughput | 1,181 ops/s | 1,230 ops/s | 1,210 ops/s | 1,222 ops/s | 0.975× |  |
| 10 | Delivery p50 | 15.4 ms | 15.7 ms | 15.5 ms | 16.1 ms | 0.993× |  |
| 10 | Delivery p95 | 15.5 ms | 16.1 ms | 15.9 ms | 16.3 ms | 0.974× |  |
| 10 | Delivery p99 | 15.5 ms | 16.1 ms | 15.9 ms | 16.3 ms | 0.974× |  |
| 10 | Time to convergence | 15.4 ms | 15.7 ms | 15.6 ms | 16.1 ms | 0.991× |  |
| 10 | Operation p95 | 122 µs | 130 µs | 79.7 µs | 82.4 µs | 1.53× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 58.4 MiB | 58.4 MiB | 52.9 MiB | 52.9 MiB | 1.1× |  |
| 10 | Memory retained | 6.04 MiB | 7.13 MiB | 5.63 MiB | 5.65 MiB | 1.07× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 715 ms | 717 ms | 716 ms | 719 ms | 0.999× |  |
| 50 | Throughput | 280 ops/s | 282 ops/s | 280 ops/s | 280 ops/s | 1× |  |
| 50 | Delivery p50 | 314 ms | 319 ms | 349 ms | 353 ms | 0.9× | Loro |
| 50 | Delivery p95 | 386 ms | 388 ms | 360 ms | 361 ms | 1.07× |  |
| 50 | Delivery p99 | 386 ms | 388 ms | 360 ms | 361 ms | 1.07× |  |
| 50 | Time to convergence | 386 ms | 388 ms | 360 ms | 361 ms | 1.07× |  |
| 50 | Operation p95 | 127 µs | 129 µs | 82.7 µs | 83.9 µs | 1.53× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 275 MiB | 275 MiB | 212 MiB | 212 MiB | 1.3× | Yjs |
| 50 | Memory retained | 78.5 MiB | 86.3 MiB | 56.3 MiB | 62.9 MiB | 1.39× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.96 ms | 7.04 ms | 2.5 ms | 2.64 ms | 2.78× | Yjs |
| 2 | Throughput | 1,150 ops/s | 1,161 ops/s | 3,194 ops/s | 3,270 ops/s | 0.36× | Yjs |
| 2 | Delivery p50 | 1.14 ms | 1.14 ms | 1.14 ms | 1.19 ms | 0.994× |  |
| 2 | Delivery p95 | 5.56 ms | 5.69 ms | 1.28 ms | 1.35 ms | 4.36× | Yjs |
| 2 | Delivery p99 | 5.56 ms | 5.69 ms | 1.28 ms | 1.35 ms | 4.36× | Yjs |
| 2 | Time to convergence | 1.14 ms | 1.14 ms | 1.14 ms | 1.19 ms | 0.994× |  |
| 2 | Operation p95 | 75.5 µs | 78 µs | 20 µs | 20.5 µs | 3.77× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 66.2 MiB | 66.2 MiB | 60.7 MiB | 60.7 MiB | 1.09× |  |
| 2 | Memory retained | 6.42 MiB | 6.84 MiB | 5.29 MiB | 5.41 MiB | 1.21× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 43.3 ms | 44.6 ms | 31.2 ms | 31.4 ms | 1.39× | Yjs |
| 10 | Throughput | 923 ops/s | 948 ops/s | 1,283 ops/s | 1,292 ops/s | 0.719× | Yjs |
| 10 | Delivery p50 | 9.9 ms | 10.6 ms | 15.2 ms | 15.3 ms | 0.65× | Loro |
| 10 | Delivery p95 | 32.4 ms | 32.9 ms | 15.5 ms | 15.6 ms | 2.09× | Yjs |
| 10 | Delivery p99 | 32.4 ms | 32.9 ms | 15.5 ms | 15.6 ms | 2.09× | Yjs |
| 10 | Time to convergence | 9.9 ms | 10.6 ms | 15.2 ms | 15.3 ms | 0.65× | Loro |
| 10 | Operation p95 | 53.1 µs | 53.4 µs | 15 µs | 15 µs | 3.54× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 116 MiB | 116 MiB | 105 MiB | 105 MiB | 1.1× |  |
| 10 | Memory retained | 21 MiB | 22.5 MiB | 20.6 MiB | 21.3 MiB | 1.02× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 460 ms | 471 ms | 596 ms | 650 ms | 0.772× | Loro |
| 50 | Throughput | 435 ops/s | 439 ops/s | 336 ops/s | 339 ops/s | 1.3× | Loro |
| 50 | Delivery p50 | 191 ms | 193 ms | 285 ms | 296 ms | 0.672× | Loro |
| 50 | Delivery p95 | 263 ms | 273 ms | 308 ms | 352 ms | 0.854× | Loro |
| 50 | Delivery p99 | 263 ms | 273 ms | 308 ms | 352 ms | 0.854× | Loro |
| 50 | Time to convergence | 191 ms | 193 ms | 285 ms | 296 ms | 0.672× | Loro |
| 50 | Operation p95 | 44.8 µs | 51.5 µs | 15.4 µs | 19 µs | 2.91× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 379 MiB | 379 MiB | 333 MiB | 333 MiB | 1.14× | Yjs |
| 50 | Memory retained | 106 MiB | 109 MiB | 95.1 MiB | 97.4 MiB | 1.12× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.2 ms | 2.21 ms | 3.4 ms | 3.46 ms | 0.646× | Loro |
| 2 | Throughput | 3,637 ops/s | 3,699 ops/s | 2,350 ops/s | 2,399 ops/s | 1.55× | Loro |
| 2 | Delivery p50 | 886 µs | 893 µs | 1.21 ms | 1.24 ms | 0.729× | Loro |
| 2 | Delivery p95 | 1.06 ms | 1.08 ms | 1.23 ms | 1.29 ms | 0.865× | Loro |
| 2 | Delivery p99 | 1.06 ms | 1.08 ms | 1.23 ms | 1.29 ms | 0.865× | Loro |
| 2 | Time to convergence | 886 µs | 893 µs | 1.21 ms | 1.24 ms | 0.729× | Loro |
| 2 | Operation p95 | 74.7 µs | 78.5 µs | 165 µs | 168 µs | 0.452× | Loro |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 43 MiB | 43 MiB | 40.8 MiB | 40.8 MiB | 1.05× |  |
| 2 | Memory retained | 816 KiB | 1.12 MiB | 596 KiB | 788 KiB | 1.37× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 18 ms | 18.1 ms | – | – | – |  |
| 10 | Throughput | 2,218 ops/s | 2,222 ops/s | – | – | – |  |
| 10 | Delivery p50 | 8.37 ms | 8.4 ms | – | – | – |  |
| 10 | Delivery p95 | 8.75 ms | 8.76 ms | – | – | – |  |
| 10 | Delivery p99 | 8.75 ms | 8.76 ms | – | – | – |  |
| 10 | Time to convergence | 8.37 ms | 8.4 ms | – | – | – |  |
| 10 | Operation p95 | 33.2 µs | 44.6 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 51.3 MiB | 51.3 MiB | – | – | – |  |
| 10 | Memory retained | 3.89 MiB | 4.97 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 324 ms | 324 ms | – | – | – |  |
| 50 | Throughput | 617 ops/s | 628 ops/s | – | – | – |  |
| 50 | Delivery p50 | 143 ms | 144 ms | – | – | – |  |
| 50 | Delivery p95 | 177 ms | 177 ms | – | – | – |  |
| 50 | Delivery p99 | 177 ms | 177 ms | – | – | – |  |
| 50 | Time to convergence | 177 ms | 177 ms | – | – | – |  |
| 50 | Operation p95 | 32.7 µs | 33.3 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 119 MiB | 119 MiB | – | – | – |  |
| 50 | Memory retained | 26.6 MiB | 33.9 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 9.34 ms | 9.89 ms | 8.38 ms | 8.48 ms | 1.11× | Yjs |
| 2 | Throughput | 2,570 ops/s | 2,606 ops/s | 2,865 ops/s | 2,939 ops/s | 0.897× | Yjs |
| 2 | Delivery p50 | 702 µs | 725 µs | 682 µs | 714 µs | 1.03× |  |
| 2 | Delivery p95 | 906 µs | 1.06 ms | 1.09 ms | 1.14 ms | 0.834× |  |
| 2 | Delivery p99 | 906 µs | 1.06 ms | 1.09 ms | 1.14 ms | 0.834× |  |
| 2 | Time to convergence | 892 µs | 906 µs | 1.09 ms | 1.14 ms | 0.821× | Loro |
| 2 | Operation p95 | 123 µs | 125 µs | 66.2 µs | 69.9 µs | 1.86× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 42.5 MiB | 42.5 MiB | 39.1 MiB | 39.1 MiB | 1.09× |  |
| 2 | Memory retained | 328 KiB | 608 KiB | 356 KiB | 452 KiB | 0.921× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 100 ms | 105 ms | 91.1 ms | 115 ms | 1.1× |  |
| 10 | Throughput | 1,196 ops/s | 1,242 ops/s | 1,317 ops/s | 1,350 ops/s | 0.908× |  |
| 10 | Delivery p50 | 8.89 ms | 9.07 ms | 7.67 ms | 8.88 ms | 1.16× |  |
| 10 | Delivery p95 | 10.3 ms | 10.7 ms | 13.8 ms | 14.3 ms | 0.75× | Loro |
| 10 | Delivery p99 | 10.3 ms | 10.7 ms | 13.8 ms | 14.3 ms | 0.75× | Loro |
| 10 | Time to convergence | 10 ms | 10.1 ms | 13.8 ms | 14.3 ms | 0.727× | Loro |
| 10 | Operation p95 | 128 µs | 130 µs | 70.8 µs | 103 µs | 1.8× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 59.7 MiB | 59.7 MiB | 49.7 MiB | 49.7 MiB | 1.2× | Yjs |
| 10 | Memory retained | 7.11 MiB | 8.03 MiB | 4.14 MiB | 5.01 MiB | 1.72× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.2 s | 2.29 s | 2.08 s | 2.27 s | 1.06× |  |
| 50 | Throughput | 273 ops/s | 273 ops/s | 289 ops/s | 294 ops/s | 0.946× |  |
| 50 | Delivery p50 | 205 ms | 206 ms | 169 ms | 177 ms | 1.21× | Yjs |
| 50 | Delivery p95 | 276 ms | 279 ms | 386 ms | 406 ms | 0.716× | Loro |
| 50 | Delivery p99 | 276 ms | 279 ms | 386 ms | 406 ms | 0.716× | Loro |
| 50 | Time to convergence | 276 ms | 279 ms | 386 ms | 406 ms | 0.716× | Loro |
| 50 | Operation p95 | 137 µs | 144 µs | 84.7 µs | 90.4 µs | 1.62× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 372 MiB | 372 MiB | 213 MiB | 213 MiB | 1.75× | Yjs |
| 50 | Memory retained | 101 MiB | 127 MiB | 57.2 MiB | 65.1 MiB | 1.77× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 12.9 ms | 13.7 ms | – | – | – |  |
| 2 | Throughput | 2,786 ops/s | 2,833 ops/s | – | – | – |  |
| 2 | Delivery p50 | 636 µs | 663 µs | – | – | – |  |
| 2 | Delivery p95 | 896 µs | 983 µs | – | – | – |  |
| 2 | Delivery p99 | 896 µs | 983 µs | – | – | – |  |
| 2 | Time to convergence | 865 µs | 983 µs | – | – | – |  |
| 2 | Operation p95 | 106 µs | 122 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 42.5 MiB | 42.5 MiB | – | – | – |  |
| 2 | Memory retained | 368 KiB | 640 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 134 ms | 138 ms | – | – | – |  |
| 10 | Throughput | 1,343 ops/s | 1,354 ops/s | – | – | – |  |
| 10 | Delivery p50 | 7.45 ms | 7.47 ms | – | – | – |  |
| 10 | Delivery p95 | 11.7 ms | 12.4 ms | – | – | – |  |
| 10 | Delivery p99 | 11.7 ms | 12.4 ms | – | – | – |  |
| 10 | Time to convergence | 11.7 ms | 12.4 ms | – | – | – |  |
| 10 | Operation p95 | 103 µs | 111 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 60.7 MiB | 60.7 MiB | – | – | – |  |
| 10 | Memory retained | 6.89 MiB | 7.71 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 3.07 s | 3.1 s | – | – | – |  |
| 50 | Throughput | 293 ops/s | 296 ops/s | – | – | – |  |
| 50 | Delivery p50 | 175 ms | 180 ms | – | – | – |  |
| 50 | Delivery p95 | 320 ms | 322 ms | – | – | – |  |
| 50 | Delivery p99 | 320 ms | 322 ms | – | – | – |  |
| 50 | Time to convergence | 320 ms | 322 ms | – | – | – |  |
| 50 | Operation p95 | 98 µs | 98.7 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 396 MiB | 396 MiB | – | – | – |  |
| 50 | Memory retained | 117 MiB | 121 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 21.7 ms | 22 ms | 21.7 ms | 21.8 ms | 1× |  |
| 2 | Throughput | 3,131 ops/s | 3,213 ops/s | 3,137 ops/s | 3,186 ops/s | 0.998× |  |
| 2 | Delivery p50 | 809 µs | 827 µs | 693 µs | 704 µs | 1.17× | Yjs |
| 2 | Delivery p95 | 1.26 ms | 1.4 ms | 1.23 ms | 1.46 ms | 1.03× |  |
| 2 | Delivery p99 | 1.26 ms | 1.4 ms | 1.23 ms | 1.46 ms | 1.03× |  |
| 2 | Time to convergence | 859 µs | 1.08 ms | 1.03 ms | 1.08 ms | 0.831× |  |
| 2 | Operation p95 | 89.3 µs | 93.8 µs | 60.2 µs | 61.1 µs | 1.48× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 43.5 MiB | 43.5 MiB | 39.9 MiB | 39.9 MiB | 1.09× |  |
| 2 | Memory retained | 1.23 MiB | 1.3 MiB | 1.12 MiB | 1.21 MiB | 1.1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 183 ms | 186 ms | 186 ms | 194 ms | 0.986× |  |
| 10 | Throughput | 1,856 ops/s | 1,861 ops/s | 1,831 ops/s | 1,861 ops/s | 1.01× |  |
| 10 | Delivery p50 | 5.64 ms | 5.72 ms | 7.74 ms | 7.79 ms | 0.73× | Loro |
| 10 | Delivery p95 | 11.8 ms | 12.1 ms | 14.8 ms | 15.5 ms | 0.797× | Loro |
| 10 | Delivery p99 | 11.8 ms | 12.1 ms | 14.8 ms | 15.5 ms | 0.797× | Loro |
| 10 | Time to convergence | 11.8 ms | 12.1 ms | 14.8 ms | 15.5 ms | 0.797× | Loro |
| 10 | Operation p95 | 69.2 µs | 72.1 µs | 43.2 µs | 63.8 µs | 1.6× | Yjs |
| 10 | Bytes on the wire | 344 KiB | 344 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 67 MiB | 67 MiB | 56.3 MiB | 56.3 MiB | 1.19× | Yjs |
| 10 | Memory retained | 8.66 MiB | 11.4 MiB | 7 MiB | 8.02 MiB | 1.24× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 6.06 s | 6.09 s | 3.43 s | 3.55 s | 1.77× | Yjs |
| 50 | Throughput | 281 ops/s | 284 ops/s | 496 ops/s | 498 ops/s | 0.566× | Yjs |
| 50 | Delivery p50 | 122 ms | 122 ms | 150 ms | 157 ms | 0.814× | Loro |
| 50 | Delivery p95 | 277 ms | 284 ms | 340 ms | 341 ms | 0.813× | Loro |
| 50 | Delivery p99 | 277 ms | 284 ms | 340 ms | 341 ms | 0.813× | Loro |
| 50 | Time to convergence | 277 ms | 284 ms | 340 ms | 341 ms | 0.813× | Loro |
| 50 | Operation p95 | 92.6 µs | 102 µs | 48 µs | 51.5 µs | 1.93× | Yjs |
| 50 | Bytes on the wire | 6.87 MiB | 6.87 MiB | 2.64 MiB | 2.64 MiB | 2.6× | Yjs |
| 50 | Peak memory | 517 MiB | 517 MiB | 334 MiB | 334 MiB | 1.55× | Yjs |
| 50 | Memory retained | 153 MiB | 180 MiB | 100 MiB | 109 MiB | 1.52× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 26.9 ms | 42.7 ms | 26.5 ms | 38.4 ms | 1.02× |  |
| 2 | Throughput | 520 ops/s | 525 ops/s | 529 ops/s | 555 ops/s | 0.983× |  |
| 2 | Delivery p50 | 605 µs | 653 µs | 642 µs | 875 µs | 0.943× |  |
| 2 | Delivery p95 | 22.8 ms | 38.5 ms | 22.3 ms | 34.3 ms | 1.02× |  |
| 2 | Delivery p99 | 22.8 ms | 38.5 ms | 22.3 ms | 34.3 ms | 1.02× |  |
| 2 | Time to convergence | 22.8 ms | 38.5 ms | 22.3 ms | 34.3 ms | 1.02× |  |
| 2 | Operation p95 | 55 µs | 67.7 µs | 51.8 µs | 90.6 µs | 1.06× |  |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 40.6 MiB | 40.6 MiB | 38 MiB | 38 MiB | 1.07× |  |
| 2 | Memory retained | 92 KiB | 120 KiB | 104 KiB | 136 KiB | 0.885× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 56.6 ms | 64.2 ms | 57.5 ms | 60.4 ms | 0.984× |  |
| 10 | Throughput | 1,236 ops/s | 1,254 ops/s | 1,217 ops/s | 1,253 ops/s | 1.02× |  |
| 10 | Delivery p50 | 7.27 ms | 8.63 ms | 7.53 ms | 7.64 ms | 0.965× |  |
| 10 | Delivery p95 | 10.8 ms | 11.8 ms | 9.92 ms | 10.9 ms | 1.09× |  |
| 10 | Delivery p99 | 10.8 ms | 11.8 ms | 9.92 ms | 10.9 ms | 1.09× |  |
| 10 | Time to convergence | 7.26 ms | 7.27 ms | 7.34 ms | 7.41 ms | 0.989× |  |
| 10 | Operation p95 | 55.3 µs | 61.7 µs | 31.5 µs | 32.2 µs | 1.76× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 48 MiB | 48 MiB | 42.1 MiB | 42.1 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.04 MiB | 3.34 MiB | 2.29 MiB | 2.33 MiB | 1.33× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.15 s | 2.18 s | 1.22 s | 1.24 s | 1.75× | Yjs |
| 50 | Throughput | 163 ops/s | 169 ops/s | 286 ops/s | 300 ops/s | 0.57× | Yjs |
| 50 | Delivery p50 | 331 ms | 352 ms | 171 ms | 171 ms | 1.94× | Yjs |
| 50 | Delivery p95 | 458 ms | 464 ms | 183 ms | 198 ms | 2.49× | Yjs |
| 50 | Delivery p99 | 458 ms | 464 ms | 183 ms | 198 ms | 2.49× | Yjs |
| 50 | Time to convergence | 458 ms | 464 ms | 183 ms | 183 ms | 2.5× | Yjs |
| 50 | Operation p95 | 51.8 µs | 51.8 µs | 41.3 µs | 42.9 µs | 1.25× |  |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 172 MiB | 172 MiB | 105 MiB | 105 MiB | 1.64× | Yjs |
| 50 | Memory retained | 47.4 MiB | 48 MiB | 24.7 MiB | 27.9 MiB | 1.92× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.19 ms | 8.24 ms | 8.38 ms | 8.55 ms | 0.977× |  |
| 2 | Throughput | 3,176 ops/s | 3,180 ops/s | 3,104 ops/s | 3,159 ops/s | 1.02× |  |
| 2 | Delivery p50 | 552 µs | 553 µs | 594 µs | 625 µs | 0.929× |  |
| 2 | Delivery p95 | 831 µs | 855 µs | 1.04 ms | 1.17 ms | 0.799× | Loro |
| 2 | Delivery p99 | 831 µs | 855 µs | 1.04 ms | 1.17 ms | 0.799× | Loro |
| 2 | Time to convergence | 831 µs | 855 µs | 1.04 ms | 1.17 ms | 0.799× | Loro |
| 2 | Operation p95 | 90.4 µs | 91.5 µs | 59.5 µs | 59.6 µs | 1.52× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 41.9 MiB | 41.9 MiB | 38.8 MiB | 38.8 MiB | 1.08× |  |
| 2 | Memory retained | 444 KiB | 480 KiB | 236 KiB | 332 KiB | 1.88× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 85.6 ms | 85.7 ms | 103 ms | 110 ms | 0.834× | Loro |
| 10 | Throughput | 1,519 ops/s | 1,556 ops/s | 1,267 ops/s | 1,308 ops/s | 1.2× | Loro |
| 10 | Delivery p50 | 6.21 ms | 6.21 ms | 7.43 ms | 8.04 ms | 0.835× | Loro |
| 10 | Delivery p95 | 9.85 ms | 10.2 ms | 14.7 ms | 15.8 ms | 0.671× | Loro |
| 10 | Delivery p99 | 9.85 ms | 10.2 ms | 14.7 ms | 15.8 ms | 0.671× | Loro |
| 10 | Time to convergence | 9.85 ms | 10.2 ms | 14.7 ms | 15.8 ms | 0.671× | Loro |
| 10 | Operation p95 | 106 µs | 126 µs | 62.3 µs | 71.1 µs | 1.7× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 55.1 MiB | 55.1 MiB | 48.2 MiB | 48.2 MiB | 1.14× | Yjs |
| 10 | Memory retained | 5.56 MiB | 5.93 MiB | 3.79 MiB | 4.74 MiB | 1.47× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.74 s | 1.84 s | 2.34 s | 2.39 s | 0.742× | Loro |
| 50 | Throughput | 374 ops/s | 379 ops/s | 278 ops/s | 283 ops/s | 1.35× | Loro |
| 50 | Delivery p50 | 131 ms | 135 ms | 180 ms | 182 ms | 0.726× | Loro |
| 50 | Delivery p95 | 300 ms | 306 ms | 352 ms | 370 ms | 0.854× | Loro |
| 50 | Delivery p99 | 300 ms | 306 ms | 352 ms | 370 ms | 0.854× | Loro |
| 50 | Time to convergence | 300 ms | 306 ms | 352 ms | 370 ms | 0.854× | Loro |
| 50 | Operation p95 | 112 µs | 120 µs | 65.1 µs | 70.3 µs | 1.72× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 290 MiB | 290 MiB | 196 MiB | 196 MiB | 1.48× | Yjs |
| 50 | Memory retained | 83.3 MiB | 88.1 MiB | 51.5 MiB | 59 MiB | 1.62× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 160 ms | 162 ms | 246 ms | 255 ms | 0.65× | Loro |
| 2 | Throughput | 3,747 ops/s | 3,782 ops/s | 2,435 ops/s | 2,447 ops/s | 1.54× | Loro |
| 2 | Delivery p50 | 939 µs | 948 µs | 1.49 ms | 1.54 ms | 0.632× | Loro |
| 2 | Delivery p95 | 1.08 ms | 1.17 ms | 1.92 ms | 2.01 ms | 0.563× | Loro |
| 2 | Delivery p99 | 1.12 ms | 1.37 ms | 2.28 ms | 2.29 ms | 0.491× | Loro |
| 2 | Delivery, first tenth of the rounds | 954 µs | 961 µs | 1.47 ms | 1.53 ms | 0.651× | Loro |
| 2 | Delivery, last tenth of the rounds | 906 µs | 989 µs | 1.53 ms | 1.62 ms | 0.593× | Loro |
| 2 | Time to convergence | 997 µs | 1.06 ms | 1.55 ms | 1.61 ms | 0.645× | Loro |
| 2 | Operation p95 | 32.8 µs | 32.9 µs | 25.6 µs | 26.5 µs | 1.28× | Yjs |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 47.2 MiB | 47.2 MiB | 45.1 MiB | 45.1 MiB | 1.05× |  |
| 2 | Memory retained | 1.43 MiB | 2.23 MiB | 1.62 MiB | 1.82 MiB | 0.886× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 3.56 s | 3.59 s | 3.66 s | 3.84 s | 0.973× |  |
| 10 | Throughput | 842 ops/s | 852 ops/s | 819 ops/s | 826 ops/s | 1.03× |  |
| 10 | Delivery p50 | 22.4 ms | 23.1 ms | 23.6 ms | 24.6 ms | 0.949× |  |
| 10 | Delivery p95 | 33.9 ms | 34 ms | 27.5 ms | 29.4 ms | 1.23× | Yjs |
| 10 | Delivery p99 | 35.4 ms | 38.4 ms | 28.9 ms | 30.8 ms | 1.23× | Yjs |
| 10 | Delivery, first tenth of the rounds | 12.8 ms | 12.9 ms | 22.4 ms | 22.4 ms | 0.57× | Loro |
| 10 | Delivery, last tenth of the rounds | 33.4 ms | 34 ms | 24.8 ms | 26.5 ms | 1.34× | Yjs |
| 10 | Time to convergence | 35.4 ms | 40.2 ms | 25.7 ms | 28.1 ms | 1.38× | Yjs |
| 10 | Operation p95 | 39.4 µs | 39.4 µs | 60.5 µs | 71.7 µs | 0.651× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 153 MiB | 153 MiB | 150 MiB | 150 MiB | 1.02× |  |
| 10 | Memory retained | 36.7 MiB | 44.2 MiB | 33.8 MiB | 39.8 MiB | 1.08× |  |
