# Stress, many concurrent consumers: windows-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-29, commit `13ff81f`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-29, commit `13ff81f` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 2 min 12 s |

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
| 2 | Measured time | 2.38 ms | 2.47 ms | 3.63 ms | 3.72 ms | 0.654× | Loro |
| 2 | Throughput | 8,414 ops/s | 8,489 ops/s | 5,506 ops/s | 5,573 ops/s | 1.53× | Loro |
| 2 | Delivery p50 | 425 µs | 437 µs | 686 µs | 686 µs | 0.619× | Loro |
| 2 | Delivery p95 | 542 µs | 560 µs | 728 µs | 730 µs | 0.744× | Loro |
| 2 | Delivery p99 | 542 µs | 560 µs | 728 µs | 730 µs | 0.744× | Loro |
| 2 | Time to convergence | 425 µs | 436 µs | 664 µs | 704 µs | 0.639× | Loro |
| 2 | Operation p95 | 21.8 µs | 26.2 µs | 18.8 µs | 23.2 µs | 1.16× |  |
| 2 | Bytes on the wire | 3.43 KiB | 3.43 KiB | 963 B | 963 B | 3.65× | Yjs |
| 2 | Peak memory | 39.8 MiB | 39.8 MiB | 37.6 MiB | 37.6 MiB | 1.06× |  |
| 2 | Memory retained | 80 KiB | 96 KiB | 76 KiB | 88 KiB | 1.05× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 16.3 ms | 17 ms | 52.8 ms | 53.6 ms | 0.309× | Loro |
| 10 | Throughput | 6,131 ops/s | 6,160 ops/s | 1,894 ops/s | 2,058 ops/s | 3.24× | Loro |
| 10 | Delivery p50 | 3.09 ms | 3.26 ms | 9.66 ms | 10.2 ms | 0.32× | Loro |
| 10 | Delivery p95 | 3.36 ms | 3.41 ms | 11.4 ms | 12.3 ms | 0.295× | Loro |
| 10 | Delivery p99 | 3.36 ms | 3.41 ms | 11.4 ms | 12.3 ms | 0.295× | Loro |
| 10 | Time to convergence | 3.07 ms | 3.09 ms | 10.7 ms | 10.9 ms | 0.288× | Loro |
| 10 | Operation p95 | 19 µs | 20.8 µs | 19.6 µs | 20.1 µs | 0.969× |  |
| 10 | Bytes on the wire | 58.2 KiB | 58.2 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 45.1 MiB | 45.1 MiB | 42.1 MiB | 42.1 MiB | 1.07× |  |
| 10 | Memory retained | 2.09 MiB | 2.76 MiB | 1.95 MiB | 2.41 MiB | 1.07× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 241 ms | 249 ms | 960 ms | 984 ms | 0.251× | Loro |
| 50 | Throughput | 2,074 ops/s | 2,111 ops/s | 521 ops/s | 522 ops/s | 3.98× | Loro |
| 50 | Delivery p50 | 50.9 ms | 51 ms | 191 ms | 198 ms | 0.266× | Loro |
| 50 | Delivery p95 | 52.6 ms | 59.1 ms | 193 ms | 199 ms | 0.273× | Loro |
| 50 | Delivery p99 | 52.6 ms | 59.1 ms | 193 ms | 199 ms | 0.273× | Loro |
| 50 | Time to convergence | 52.1 ms | 53.3 ms | 191 ms | 191 ms | 0.273× | Loro |
| 50 | Operation p95 | 12.6 µs | 13.2 µs | 36.3 µs | 45 µs | 0.347× | Loro |
| 50 | Bytes on the wire | 1.14 MiB | 1.14 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 122 MiB | 122 MiB | 104 MiB | 104 MiB | 1.18× | Yjs |
| 50 | Memory retained | 30.1 MiB | 32.4 MiB | 25.4 MiB | 28.3 MiB | 1.18× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.7 ms | 3.82 ms | 4.36 ms | 4.39 ms | 0.849× | Loro |
| 2 | Throughput | 6,481 ops/s | 6,526 ops/s | 5,502 ops/s | 5,503 ops/s | 1.18× | Loro |
| 2 | Delivery p50 | 456 µs | 457 µs | 662 µs | 666 µs | 0.689× | Loro |
| 2 | Delivery p95 | 903 µs | 940 µs | 734 µs | 740 µs | 1.23× | Yjs |
| 2 | Delivery p99 | 903 µs | 940 µs | 734 µs | 740 µs | 1.23× | Yjs |
| 2 | Time to convergence | 903 µs | 940 µs | 734 µs | 740 µs | 1.23× | Yjs |
| 2 | Operation p95 | 52.4 µs | 63 µs | 31 µs | 47.2 µs | 1.69× | Yjs |
| 2 | Bytes on the wire | 6.04 KiB | 6.04 KiB | 3.04 KiB | 3.04 KiB | 1.99× | Yjs |
| 2 | Peak memory | 42 MiB | 42 MiB | 38.8 MiB | 38.8 MiB | 1.08× |  |
| 2 | Memory retained | 436 KiB | 436 KiB | 324 KiB | 332 KiB | 1.35× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 27.4 ms | 28 ms | 60.8 ms | 63.5 ms | 0.451× | Loro |
| 10 | Throughput | 4,381 ops/s | 4,424 ops/s | 1,974 ops/s | 2,021 ops/s | 2.22× | Loro |
| 10 | Delivery p50 | 3.42 ms | 3.52 ms | 9.56 ms | 9.65 ms | 0.358× | Loro |
| 10 | Delivery p95 | 7.79 ms | 7.88 ms | 10.6 ms | 12.6 ms | 0.737× | Loro |
| 10 | Delivery p99 | 7.79 ms | 7.88 ms | 10.6 ms | 12.6 ms | 0.737× | Loro |
| 10 | Time to convergence | 7.79 ms | 7.88 ms | 10.3 ms | 10.6 ms | 0.758× | Loro |
| 10 | Operation p95 | 35.5 µs | 43.6 µs | 26.9 µs | 28 µs | 1.32× | Yjs |
| 10 | Bytes on the wire | 104 KiB | 104 KiB | 54.5 KiB | 54.5 KiB | 1.91× | Yjs |
| 10 | Peak memory | 55.5 MiB | 55.5 MiB | 48.2 MiB | 48.2 MiB | 1.15× | Yjs |
| 10 | Memory retained | 5.54 MiB | 5.89 MiB | 3.58 MiB | 4.46 MiB | 1.55× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 451 ms | 455 ms | 1.26 s | 1.27 s | 0.358× | Loro |
| 50 | Throughput | 1,329 ops/s | 1,341 ops/s | 476 ops/s | 506 ops/s | 2.79× | Loro |
| 50 | Delivery p50 | 59.3 ms | 61.2 ms | 198 ms | 204 ms | 0.3× | Loro |
| 50 | Delivery p95 | 155 ms | 163 ms | 242 ms | 246 ms | 0.643× | Loro |
| 50 | Delivery p99 | 155 ms | 163 ms | 242 ms | 246 ms | 0.643× | Loro |
| 50 | Time to convergence | 155 ms | 163 ms | 242 ms | 246 ms | 0.643× | Loro |
| 50 | Operation p95 | 41.8 µs | 41.9 µs | 29 µs | 29 µs | 1.44× | Yjs |
| 50 | Bytes on the wire | 2.13 MiB | 2.13 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 242 MiB | 242 MiB | 189 MiB | 189 MiB | 1.28× | Yjs |
| 50 | Memory retained | 63.3 MiB | 77.3 MiB | 50.2 MiB | 56.2 MiB | 1.26× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.49 ms | 2.5 ms | 1.84 ms | 1.85 ms | 1.36× | Yjs |
| 2 | Throughput | 3,209 ops/s | 3,292 ops/s | 4,354 ops/s | 4,430 ops/s | 0.737× | Yjs |
| 2 | Delivery p50 | 763 µs | 802 µs | 752 µs | 764 µs | 1.01× |  |
| 2 | Delivery p95 | 1.19 ms | 1.23 ms | 777 µs | 801 µs | 1.53× | Yjs |
| 2 | Delivery p99 | 1.19 ms | 1.23 ms | 777 µs | 801 µs | 1.53× | Yjs |
| 2 | Time to convergence | 763 µs | 802 µs | 752 µs | 764 µs | 1.01× |  |
| 2 | Operation p95 | 178 µs | 178 µs | 75.5 µs | 87.6 µs | 2.35× | Yjs |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 43.8 MiB | 43.8 MiB | 40.8 MiB | 40.8 MiB | 1.08× |  |
| 2 | Memory retained | 616 KiB | 1.37 MiB | 740 KiB | 800 KiB | 0.832× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 17.8 ms | 18.6 ms | 22 ms | 22.5 ms | 0.809× | Loro |
| 10 | Throughput | 2,243 ops/s | 2,270 ops/s | 1,815 ops/s | 1,831 ops/s | 1.24× | Loro |
| 10 | Delivery p50 | 7.1 ms | 7.17 ms | 10.4 ms | 10.5 ms | 0.685× | Loro |
| 10 | Delivery p95 | 9.1 ms | 9.57 ms | 10.5 ms | 10.8 ms | 0.868× | Loro |
| 10 | Delivery p99 | 9.1 ms | 9.57 ms | 10.5 ms | 10.8 ms | 0.868× | Loro |
| 10 | Time to convergence | 7.1 ms | 7.17 ms | 10.5 ms | 10.5 ms | 0.677× | Loro |
| 10 | Operation p95 | 79.8 µs | 83.2 µs | 52 µs | 53.8 µs | 1.53× | Yjs |
| 10 | Bytes on the wire | 84.2 KiB | 84.2 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 59.6 MiB | 59.6 MiB | 53 MiB | 53 MiB | 1.12× | Yjs |
| 10 | Memory retained | 6.38 MiB | 6.89 MiB | 4.76 MiB | 5.45 MiB | 1.34× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 321 ms | 323 ms | 512 ms | 542 ms | 0.627× | Loro |
| 50 | Throughput | 623 ops/s | 647 ops/s | 391 ops/s | 412 ops/s | 1.59× | Loro |
| 50 | Delivery p50 | 143 ms | 145 ms | 246 ms | 247 ms | 0.582× | Loro |
| 50 | Delivery p95 | 170 ms | 170 ms | 259 ms | 289 ms | 0.654× | Loro |
| 50 | Delivery p99 | 170 ms | 170 ms | 259 ms | 289 ms | 0.654× | Loro |
| 50 | Time to convergence | 170 ms | 170 ms | 259 ms | 289 ms | 0.654× | Loro |
| 50 | Operation p95 | 63.7 µs | 71.3 µs | 50 µs | 62.1 µs | 1.27× | Yjs |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 273 MiB | 273 MiB | 212 MiB | 212 MiB | 1.28× | Yjs |
| 50 | Memory retained | 75.5 MiB | 84.5 MiB | 56.3 MiB | 63.1 MiB | 1.34× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.41 ms | 6.66 ms | 1.64 ms | 2.05 ms | 3.91× | Yjs |
| 2 | Throughput | 1,248 ops/s | 1,306 ops/s | 4,882 ops/s | 4,927 ops/s | 0.256× | Yjs |
| 2 | Delivery p50 | 1.35 ms | 1.37 ms | 750 µs | 809 µs | 1.79× | Yjs |
| 2 | Delivery p95 | 4.78 ms | 4.96 ms | 825 µs | 1.08 ms | 5.79× | Yjs |
| 2 | Delivery p99 | 4.78 ms | 4.96 ms | 825 µs | 1.08 ms | 5.79× | Yjs |
| 2 | Time to convergence | 1.35 ms | 1.37 ms | 750 µs | 809 µs | 1.79× | Yjs |
| 2 | Operation p95 | 187 µs | 223 µs | 19.5 µs | 97.7 µs | 9.58× | Yjs |
| 2 | Bytes on the wire | 1.84 KiB | 1.84 KiB | 243 B | 243 B | 7.75× | Yjs |
| 2 | Peak memory | 66.5 MiB | 66.5 MiB | 61 MiB | 61 MiB | 1.09× |  |
| 2 | Memory retained | 5.99 MiB | 6.81 MiB | 5.36 MiB | 5.63 MiB | 1.12× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 31.5 ms | 31.6 ms | 21.5 ms | 21.6 ms | 1.46× | Yjs |
| 10 | Throughput | 1,271 ops/s | 1,287 ops/s | 1,861 ops/s | 1,882 ops/s | 0.683× | Yjs |
| 10 | Delivery p50 | 6.88 ms | 7.01 ms | 10.2 ms | 10.3 ms | 0.672× | Loro |
| 10 | Delivery p95 | 23.9 ms | 24 ms | 10.8 ms | 11 ms | 2.22× | Yjs |
| 10 | Delivery p99 | 23.9 ms | 24 ms | 10.8 ms | 11 ms | 2.22× | Yjs |
| 10 | Time to convergence | 6.88 ms | 7.01 ms | 10.2 ms | 10.3 ms | 0.672× | Loro |
| 10 | Operation p95 | 35.6 µs | 37.2 µs | 11.7 µs | 12.9 µs | 3.04× | Yjs |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 120 MiB | 120 MiB | 105 MiB | 105 MiB | 1.13× | Yjs |
| 10 | Memory retained | 21.7 MiB | 24.2 MiB | 21 MiB | 22.1 MiB | 1.04× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 194 ms | 216 ms | 505 ms | 513 ms | 0.384× | Loro |
| 50 | Throughput | 1,031 ops/s | 1,070 ops/s | 396 ops/s | 427 ops/s | 2.6× | Loro |
| 50 | Delivery p50 | 58.2 ms | 62.3 ms | 250 ms | 254 ms | 0.233× | Loro |
| 50 | Delivery p95 | 134 ms | 151 ms | 253 ms | 257 ms | 0.531× | Loro |
| 50 | Delivery p99 | 134 ms | 151 ms | 253 ms | 257 ms | 0.531× | Loro |
| 50 | Time to convergence | 58.2 ms | 62.3 ms | 253 ms | 254 ms | 0.23× | Loro |
| 50 | Operation p95 | 18.6 µs | 20 µs | 12.7 µs | 13.2 µs | 1.46× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 389 MiB | 389 MiB | 333 MiB | 333 MiB | 1.17× | Yjs |
| 50 | Memory retained | 102 MiB | 113 MiB | 95.3 MiB | 98.5 MiB | 1.07× |  |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.77 ms | 2.19 ms | 2.4 ms | 2.79 ms | 0.738× | Loro |
| 2 | Throughput | 4,520 ops/s | 4,611 ops/s | 3,334 ops/s | 3,392 ops/s | 1.36× | Loro |
| 2 | Delivery p50 | 493 µs | 546 µs | 857 µs | 881 µs | 0.575× | Loro |
| 2 | Delivery p95 | 1.05 ms | 1.41 ms | 895 µs | 1.12 ms | 1.17× |  |
| 2 | Delivery p99 | 1.05 ms | 1.41 ms | 895 µs | 1.12 ms | 1.17× |  |
| 2 | Time to convergence | 493 µs | 546 µs | 857 µs | 1.12 ms | 0.575× | Loro |
| 2 | Operation p95 | 139 µs | 141 µs | 126 µs | 160 µs | 1.1× |  |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 42.9 MiB | 42.9 MiB | 40.9 MiB | 40.9 MiB | 1.05× |  |
| 2 | Memory retained | 532 KiB | 796 KiB | 676 KiB | 788 KiB | 0.787× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 9.34 ms | 9.4 ms | – | – | – |  |
| 10 | Throughput | 4,282 ops/s | 4,352 ops/s | – | – | – |  |
| 10 | Delivery p50 | 3.37 ms | 3.38 ms | – | – | – |  |
| 10 | Delivery p95 | 5.43 ms | 5.48 ms | – | – | – |  |
| 10 | Delivery p99 | 5.43 ms | 5.48 ms | – | – | – |  |
| 10 | Time to convergence | 3.37 ms | 3.38 ms | – | – | – |  |
| 10 | Operation p95 | 15.8 µs | 28.7 µs | – | – | – |  |
| 10 | Bytes on the wire | 29.9 KiB | 29.9 KiB | – | – | – |  |
| 10 | Peak memory | 52 MiB | 52 MiB | – | – | – |  |
| 10 | Memory retained | 3.77 MiB | 4.08 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 117 ms | 118 ms | – | – | – |  |
| 50 | Throughput | 1,707 ops/s | 1,741 ops/s | – | – | – |  |
| 50 | Delivery p50 | 52.3 ms | 53.7 ms | – | – | – |  |
| 50 | Delivery p95 | 61.9 ms | 62.3 ms | – | – | – |  |
| 50 | Delivery p99 | 61.9 ms | 62.3 ms | – | – | – |  |
| 50 | Time to convergence | 61.9 ms | 62.3 ms | – | – | – |  |
| 50 | Operation p95 | 16.5 µs | 16.8 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 610 KiB | – | – | – |  |
| 50 | Peak memory | 113 MiB | 113 MiB | – | – | – |  |
| 50 | Memory retained | 24.9 MiB | 31.1 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.03 ms | 6.08 ms | 5.04 ms | 5.08 ms | 1.2× | Yjs |
| 2 | Throughput | 3,979 ops/s | 4,014 ops/s | 4,762 ops/s | 4,791 ops/s | 0.836× | Yjs |
| 2 | Delivery p50 | 489 µs | 502 µs | 407 µs | 410 µs | 1.2× | Yjs |
| 2 | Delivery p95 | 634 µs | 666 µs | 651 µs | 654 µs | 0.974× |  |
| 2 | Delivery p99 | 634 µs | 666 µs | 651 µs | 654 µs | 0.974× |  |
| 2 | Time to convergence | 459 µs | 478 µs | 651 µs | 654 µs | 0.705× | Loro |
| 2 | Operation p95 | 79.6 µs | 82.9 µs | 41.6 µs | 44 µs | 1.91× | Yjs |
| 2 | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.4× | Yjs |
| 2 | Peak memory | 42.4 MiB | 42.4 MiB | 39 MiB | 39 MiB | 1.09× |  |
| 2 | Memory retained | 412 KiB | 608 KiB | 440 KiB | 456 KiB | 0.936× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 47.1 ms | 48.1 ms | 57.6 ms | 60 ms | 0.817× | Loro |
| 10 | Throughput | 2,549 ops/s | 2,565 ops/s | 2,082 ops/s | 2,095 ops/s | 1.22× | Loro |
| 10 | Delivery p50 | 3.88 ms | 3.93 ms | 5 ms | 5.16 ms | 0.776× | Loro |
| 10 | Delivery p95 | 5.03 ms | 5.11 ms | 9.26 ms | 9.67 ms | 0.543× | Loro |
| 10 | Delivery p99 | 5.03 ms | 5.11 ms | 9.26 ms | 9.67 ms | 0.543× | Loro |
| 10 | Time to convergence | 3.75 ms | 3.82 ms | 9.26 ms | 9.67 ms | 0.405× | Loro |
| 10 | Operation p95 | 81.5 µs | 87.3 µs | 46.3 µs | 51.2 µs | 1.76× | Yjs |
| 10 | Bytes on the wire | 199 KiB | 199 KiB | 76.6 KiB | 76.6 KiB | 2.59× | Yjs |
| 10 | Peak memory | 62.8 MiB | 62.8 MiB | 50 MiB | 50 MiB | 1.26× | Yjs |
| 10 | Memory retained | 6.95 MiB | 8.55 MiB | 3.88 MiB | 4.78 MiB | 1.79× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 856 ms | 864 ms | 1.38 s | 1.4 s | 0.621× | Loro |
| 50 | Throughput | 701 ops/s | 721 ops/s | 435 ops/s | 505 ops/s | 1.61× | Loro |
| 50 | Delivery p50 | 76.4 ms | 78.8 ms | 110 ms | 116 ms | 0.694× | Loro |
| 50 | Delivery p95 | 83.5 ms | 85 ms | 255 ms | 273 ms | 0.327× | Loro |
| 50 | Delivery p99 | 83.5 ms | 85 ms | 255 ms | 273 ms | 0.327× | Loro |
| 50 | Time to convergence | 75.3 ms | 76.3 ms | 255 ms | 273 ms | 0.295× | Loro |
| 50 | Operation p95 | 90.9 µs | 97.4 µs | 48.8 µs | 53.2 µs | 1.86× | Yjs |
| 50 | Bytes on the wire | 4.28 MiB | 4.28 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 405 MiB | 405 MiB | 213 MiB | 213 MiB | 1.9× | Yjs |
| 50 | Memory retained | 118 MiB | 134 MiB | 57.3 MiB | 64.7 MiB | 2.06× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 7.82 ms | 7.88 ms | – | – | – |  |
| 2 | Throughput | 4,602 ops/s | 4,604 ops/s | – | – | – |  |
| 2 | Delivery p50 | 399 µs | 408 µs | – | – | – |  |
| 2 | Delivery p95 | 558 µs | 588 µs | – | – | – |  |
| 2 | Delivery p99 | 558 µs | 588 µs | – | – | – |  |
| 2 | Time to convergence | 441 µs | 460 µs | – | – | – |  |
| 2 | Operation p95 | 79.8 µs | 91.2 µs | – | – | – |  |
| 2 | Bytes on the wire | 12 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 42.4 MiB | 42.4 MiB | – | – | – |  |
| 2 | Memory retained | 448 KiB | 592 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 66.6 ms | 70.8 ms | – | – | – |  |
| 10 | Throughput | 2,701 ops/s | 2,989 ops/s | – | – | – |  |
| 10 | Delivery p50 | 3.61 ms | 3.86 ms | – | – | – |  |
| 10 | Delivery p95 | 4.88 ms | 5.38 ms | – | – | – |  |
| 10 | Delivery p99 | 4.88 ms | 5.38 ms | – | – | – |  |
| 10 | Time to convergence | 4.07 ms | 4.57 ms | – | – | – |  |
| 10 | Operation p95 | 82.8 µs | 90.4 µs | – | – | – |  |
| 10 | Bytes on the wire | 246 KiB | 246 KiB | – | – | – |  |
| 10 | Peak memory | 61.7 MiB | 61.7 MiB | – | – | – |  |
| 10 | Memory retained | 6.97 MiB | 7.95 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 1.11 s | 1.12 s | – | – | – |  |
| 50 | Throughput | 812 ops/s | 816 ops/s | – | – | – |  |
| 50 | Delivery p50 | 66.1 ms | 66.1 ms | – | – | – |  |
| 50 | Delivery p95 | 77.4 ms | 81.5 ms | – | – | – |  |
| 50 | Delivery p99 | 77.4 ms | 81.5 ms | – | – | – |  |
| 50 | Time to convergence | 77.4 ms | 81.5 ms | – | – | – |  |
| 50 | Operation p95 | 64.8 µs | 68.1 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.14 MiB | 5.14 MiB | – | – | – |  |
| 50 | Peak memory | 420 MiB | 420 MiB | – | – | – |  |
| 50 | Memory retained | 119 MiB | 138 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 15.8 ms | 17.5 ms | 14.3 ms | 14.4 ms | 1.11× |  |
| 2 | Throughput | 4,300 ops/s | 4,650 ops/s | 4,767 ops/s | 4,872 ops/s | 0.902× |  |
| 2 | Delivery p50 | 420 µs | 458 µs | 438 µs | 466 µs | 0.96× |  |
| 2 | Delivery p95 | 1.19 ms | 1.32 ms | 771 µs | 772 µs | 1.54× | Yjs |
| 2 | Delivery p99 | 1.19 ms | 1.32 ms | 771 µs | 772 µs | 1.54× | Yjs |
| 2 | Time to convergence | 627 µs | 1.19 ms | 671 µs | 682 µs | 0.935× |  |
| 2 | Operation p95 | 86.8 µs | 94.6 µs | 39.4 µs | 52.7 µs | 2.2× | Yjs |
| 2 | Bytes on the wire | 24.6 KiB | 24.6 KiB | 13.8 KiB | 13.8 KiB | 1.78× | Yjs |
| 2 | Peak memory | 43.6 MiB | 43.6 MiB | 40.1 MiB | 40.1 MiB | 1.09× |  |
| 2 | Memory retained | 1.22 MiB | 1.39 MiB | 1.14 MiB | 1.14 MiB | 1.08× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 89.3 ms | 89.7 ms | 128 ms | 129 ms | 0.697× | Loro |
| 10 | Throughput | 3,806 ops/s | 3,823 ops/s | 2,653 ops/s | 2,669 ops/s | 1.43× | Loro |
| 10 | Delivery p50 | 2.2 ms | 2.33 ms | 5.26 ms | 5.27 ms | 0.418× | Loro |
| 10 | Delivery p95 | 4.14 ms | 4.2 ms | 10.4 ms | 10.5 ms | 0.397× | Loro |
| 10 | Delivery p99 | 4.14 ms | 4.2 ms | 10.4 ms | 10.5 ms | 0.397× | Loro |
| 10 | Time to convergence | 4.01 ms | 4.14 ms | 10.4 ms | 10.5 ms | 0.385× | Loro |
| 10 | Operation p95 | 43.9 µs | 45 µs | 31.2 µs | 31.2 µs | 1.41× | Yjs |
| 10 | Bytes on the wire | 290 KiB | 290 KiB | 131 KiB | 131 KiB | 2.21× | Yjs |
| 10 | Peak memory | 67.9 MiB | 67.9 MiB | 56.7 MiB | 56.7 MiB | 1.2× | Yjs |
| 10 | Memory retained | 8.91 MiB | 11.8 MiB | 7.46 MiB | 7.94 MiB | 1.19× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3 s | 3.04 s | 2.39 s | 2.41 s | 1.25× | Yjs |
| 50 | Throughput | 568 ops/s | 571 ops/s | 712 ops/s | 723 ops/s | 0.797× | Yjs |
| 50 | Delivery p50 | 40.3 ms | 40.7 ms | 94 ms | 96.8 ms | 0.429× | Loro |
| 50 | Delivery p95 | 82.7 ms | 87.1 ms | 262 ms | 323 ms | 0.316× | Loro |
| 50 | Delivery p99 | 82.7 ms | 87.1 ms | 262 ms | 323 ms | 0.316× | Loro |
| 50 | Time to convergence | 79.7 ms | 80.2 ms | 259 ms | 262 ms | 0.308× | Loro |
| 50 | Operation p95 | 51.3 µs | 52.3 µs | 36.4 µs | 39.3 µs | 1.41× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 2.64 MiB | 2.64 MiB | 1.87× | Yjs |
| 50 | Peak memory | 512 MiB | 512 MiB | 333 MiB | 333 MiB | 1.54× | Yjs |
| 50 | Memory retained | 153 MiB | 180 MiB | 100 MiB | 109 MiB | 1.53× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 29.1 ms | 30.8 ms | 40.2 ms | 42.5 ms | 0.724× |  |
| 2 | Throughput | 481 ops/s | 484 ops/s | 349 ops/s | 502 ops/s | 1.38× |  |
| 2 | Delivery p50 | 370 µs | 454 µs | 377 µs | 391 µs | 0.98× |  |
| 2 | Delivery p95 | 26.5 ms | 28.3 ms | 37.6 ms | 39.9 ms | 0.704× |  |
| 2 | Delivery p99 | 26.5 ms | 28.3 ms | 37.6 ms | 39.9 ms | 0.704× |  |
| 2 | Time to convergence | 26.5 ms | 28.3 ms | 37.6 ms | 39.9 ms | 0.704× |  |
| 2 | Operation p95 | 75.3 µs | 81.8 µs | 23.4 µs | 27.4 µs | 3.22× | Yjs |
| 2 | Bytes on the wire | 21.2 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.16× | Yjs |
| 2 | Peak memory | 40.8 MiB | 40.8 MiB | 37.8 MiB | 37.8 MiB | 1.08× |  |
| 2 | Memory retained | 92 KiB | 252 KiB | 108 KiB | 156 KiB | 0.852× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 35.9 ms | 37.1 ms | 35 ms | 35.5 ms | 1.03× |  |
| 10 | Throughput | 1,949 ops/s | 2,019 ops/s | 1,999 ops/s | 2,015 ops/s | 0.975× |  |
| 10 | Delivery p50 | 3.61 ms | 3.73 ms | 4.87 ms | 4.87 ms | 0.743× | Loro |
| 10 | Delivery p95 | 14.2 ms | 15.1 ms | 5.27 ms | 5.38 ms | 2.69× | Yjs |
| 10 | Delivery p99 | 14.2 ms | 15.1 ms | 5.27 ms | 5.38 ms | 2.69× | Yjs |
| 10 | Time to convergence | 14.2 ms | 15.1 ms | 4.97 ms | 5.07 ms | 2.85× | Yjs |
| 10 | Operation p95 | 33.1 µs | 36.7 µs | 18.7 µs | 19 µs | 1.77× | Yjs |
| 10 | Bytes on the wire | 138 KiB | 138 KiB | 77.2 KiB | 77.2 KiB | 1.79× | Yjs |
| 10 | Peak memory | 47.1 MiB | 47.1 MiB | 42.2 MiB | 42.2 MiB | 1.11× | Yjs |
| 10 | Memory retained | 2.61 MiB | 3.38 MiB | 2.39 MiB | 2.49 MiB | 1.09× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 454 ms | 482 ms | 722 ms | 775 ms | 0.629× | Loro |
| 50 | Throughput | 771 ops/s | 774 ops/s | 484 ops/s | 492 ops/s | 1.59× | Loro |
| 50 | Delivery p50 | 63.1 ms | 73.3 ms | 102 ms | 107 ms | 0.619× | Loro |
| 50 | Delivery p95 | 79.9 ms | 84.9 ms | 104 ms | 124 ms | 0.766× | Loro |
| 50 | Delivery p99 | 79.9 ms | 84.9 ms | 104 ms | 124 ms | 0.766× | Loro |
| 50 | Time to convergence | 50.6 ms | 51.4 ms | 102 ms | 105 ms | 0.497× | Loro |
| 50 | Operation p95 | 25.7 µs | 57.3 µs | 28.3 µs | 28.9 µs | 0.908× |  |
| 50 | Bytes on the wire | 3 MiB | 3 MiB | 1.75 MiB | 1.75 MiB | 1.71× | Yjs |
| 50 | Peak memory | 146 MiB | 146 MiB | 105 MiB | 105 MiB | 1.39× | Yjs |
| 50 | Memory retained | 36.4 MiB | 42 MiB | 24 MiB | 28.4 MiB | 1.52× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.49 ms | 5.5 ms | 5.26 ms | 5.33 ms | 1.04× |  |
| 2 | Throughput | 4,735 ops/s | 4,741 ops/s | 4,947 ops/s | 4,962 ops/s | 0.957× |  |
| 2 | Delivery p50 | 348 µs | 369 µs | 375 µs | 377 µs | 0.93× |  |
| 2 | Delivery p95 | 556 µs | 587 µs | 632 µs | 658 µs | 0.88× | Loro |
| 2 | Delivery p99 | 556 µs | 587 µs | 632 µs | 658 µs | 0.88× | Loro |
| 2 | Time to convergence | 458 µs | 483 µs | 632 µs | 658 µs | 0.725× | Loro |
| 2 | Operation p95 | 91 µs | 107 µs | 40.6 µs | 41.2 µs | 2.24× | Yjs |
| 2 | Bytes on the wire | 8.53 KiB | 8.53 KiB | 3.12 KiB | 3.12 KiB | 2.73× | Yjs |
| 2 | Peak memory | 41.8 MiB | 41.8 MiB | 38.5 MiB | 38.5 MiB | 1.09× |  |
| 2 | Memory retained | 344 KiB | 472 KiB | 244 KiB | 252 KiB | 1.41× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 39.9 ms | 41.4 ms | 69.7 ms | 71.2 ms | 0.572× | Loro |
| 10 | Throughput | 3,262 ops/s | 3,312 ops/s | 1,866 ops/s | 1,903 ops/s | 1.75× | Loro |
| 10 | Delivery p50 | 2.92 ms | 2.99 ms | 5.16 ms | 5.31 ms | 0.566× | Loro |
| 10 | Delivery p95 | 3.84 ms | 4.33 ms | 9.87 ms | 10.2 ms | 0.389× | Loro |
| 10 | Delivery p99 | 3.84 ms | 4.33 ms | 9.87 ms | 10.2 ms | 0.389× | Loro |
| 10 | Time to convergence | 3.49 ms | 3.6 ms | 9.87 ms | 10.2 ms | 0.354× | Loro |
| 10 | Operation p95 | 73.4 µs | 73.6 µs | 51.6 µs | 53.3 µs | 1.42× | Yjs |
| 10 | Bytes on the wire | 173 KiB | 173 KiB | 58.9 KiB | 58.9 KiB | 2.93× | Yjs |
| 10 | Peak memory | 56.6 MiB | 56.6 MiB | 48.4 MiB | 48.4 MiB | 1.17× | Yjs |
| 10 | Memory retained | 6.1 MiB | 6.16 MiB | 3.82 MiB | 4.59 MiB | 1.59× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 733 ms | 741 ms | 1.58 s | 1.63 s | 0.464× | Loro |
| 50 | Throughput | 886 ops/s | 896 ops/s | 411 ops/s | 432 ops/s | 2.16× | Loro |
| 50 | Delivery p50 | 59.5 ms | 59.8 ms | 120 ms | 128 ms | 0.498× | Loro |
| 50 | Delivery p95 | 71.4 ms | 73.8 ms | 259 ms | 263 ms | 0.276× | Loro |
| 50 | Delivery p99 | 71.4 ms | 73.8 ms | 259 ms | 263 ms | 0.276× | Loro |
| 50 | Time to convergence | 71.4 ms | 73.8 ms | 259 ms | 263 ms | 0.276× | Loro |
| 50 | Operation p95 | 78.3 µs | 82.4 µs | 41.7 µs | 42.7 µs | 1.88× | Yjs |
| 50 | Bytes on the wire | 3.73 MiB | 3.73 MiB | 1.38 MiB | 1.38 MiB | 2.7× | Yjs |
| 50 | Peak memory | 303 MiB | 303 MiB | 196 MiB | 196 MiB | 1.54× | Yjs |
| 50 | Memory retained | 86.4 MiB | 91.6 MiB | 50.8 MiB | 59.8 MiB | 1.7× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 78.1 ms | 80.1 ms | 160 ms | 162 ms | 0.487× | Loro |
| 2 | Throughput | 7,679 ops/s | 7,886 ops/s | 3,741 ops/s | 3,772 ops/s | 2.05× | Loro |
| 2 | Delivery p50 | 460 µs | 473 µs | 964 µs | 966 µs | 0.477× | Loro |
| 2 | Delivery p95 | 569 µs | 612 µs | 1.24 ms | 1.26 ms | 0.458× | Loro |
| 2 | Delivery p99 | 708 µs | 731 µs | 1.47 ms | 1.74 ms | 0.482× | Loro |
| 2 | Delivery, first tenth of the rounds | 482 µs | 502 µs | 933 µs | 1 ms | 0.517× | Loro |
| 2 | Delivery, last tenth of the rounds | 452 µs | 477 µs | 919 µs | 922 µs | 0.492× | Loro |
| 2 | Time to convergence | 431 µs | 473 µs | 942 µs | 967 µs | 0.458× | Loro |
| 2 | Operation p95 | 14.7 µs | 15.1 µs | 18.5 µs | 19 µs | 0.795× | Loro |
| 2 | Bytes on the wire | 149 KiB | 149 KiB | 41.3 KiB | 41.3 KiB | 3.61× | Yjs |
| 2 | Peak memory | 42.9 MiB | 42.9 MiB | 45.1 MiB | 45.1 MiB | 0.953× |  |
| 2 | Memory retained | 624 KiB | 684 KiB | 1.41 MiB | 1.57 MiB | 0.431× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 640 ms | 641 ms | 2.58 s | 2.65 s | 0.249× | Loro |
| 10 | Throughput | 4,686 ops/s | 4,686 ops/s | 1,164 ops/s | 1,201 ops/s | 4.02× | Loro |
| 10 | Delivery p50 | 4.03 ms | 4.04 ms | 16.3 ms | 16.3 ms | 0.248× | Loro |
| 10 | Delivery p95 | 4.38 ms | 4.5 ms | 20.1 ms | 22.2 ms | 0.218× | Loro |
| 10 | Delivery p99 | 5.4 ms | 5.64 ms | 22.8 ms | 26.8 ms | 0.237× | Loro |
| 10 | Delivery, first tenth of the rounds | 3.95 ms | 3.99 ms | 14.5 ms | 14.5 ms | 0.272× | Loro |
| 10 | Delivery, last tenth of the rounds | 4.15 ms | 4.17 ms | 18.8 ms | 19.9 ms | 0.221× | Loro |
| 10 | Time to convergence | 4.06 ms | 4.11 ms | 17.8 ms | 19.5 ms | 0.228× | Loro |
| 10 | Operation p95 | 12.2 µs | 13.1 µs | 65.9 µs | 70.2 µs | 0.185× | Loro |
| 10 | Bytes on the wire | 2.25 MiB | 2.25 MiB | 739 KiB | 739 KiB | 3.12× | Yjs |
| 10 | Peak memory | 145 MiB | 145 MiB | 148 MiB | 148 MiB | 0.979× |  |
| 10 | Memory retained | 32.4 MiB | 38.7 MiB | 33.1 MiB | 40 MiB | 0.979× |  |
