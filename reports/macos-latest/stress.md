# Stress, many concurrent consumers: macos-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `f0e6d40`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `f0e6d40` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.10.3, loro-sync 2.2.1 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 2 min 30 s |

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
| 2 | Measured time | 3.41 ms | 4.62 ms | 6.24 ms | 7.58 ms | 0.546× | Loro |
| 2 | Throughput | 5,871 ops/s | 6,235 ops/s | 3,204 ops/s | 3,853 ops/s | 1.83× | Loro |
| 2 | Delivery p50 | 629 µs | 749 µs | 952 µs | 1.28 ms | 0.661× | Loro |
| 2 | Delivery p95 | 719 µs | 1.53 ms | 1.78 ms | 2.08 ms | 0.405× | Loro |
| 2 | Delivery p99 | 719 µs | 1.53 ms | 1.78 ms | 2.08 ms | 0.405× | Loro |
| 2 | Time to convergence | 666 µs | 790 µs | 1.22 ms | 1.78 ms | 0.544× | Loro |
| 2 | Operation p95 | 25.2 µs | 31.7 µs | 44.6 µs | 57.6 µs | 0.565× |  |
| 2 | Bytes on the wire | 3.46 KiB | 3.49 KiB | 963 B | 963 B | 3.68× | Yjs |
| 2 | Peak memory | 44.2 MiB | 44.2 MiB | 42.6 MiB | 42.6 MiB | 1.04× |  |
| 2 | Memory retained | 96 KiB | 112 KiB | 96 KiB | 96 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 16.2 ms | 19.2 ms | 41 ms | 48 ms | 0.396× | Loro |
| 10 | Throughput | 6,160 ops/s | 6,408 ops/s | 2,439 ops/s | 2,494 ops/s | 2.53× | Loro |
| 10 | Delivery p50 | 2.95 ms | 3.4 ms | 7.93 ms | 8.74 ms | 0.372× | Loro |
| 10 | Delivery p95 | 3.32 ms | 4.18 ms | 8.57 ms | 10.7 ms | 0.387× | Loro |
| 10 | Delivery p99 | 3.32 ms | 4.18 ms | 8.57 ms | 10.7 ms | 0.387× | Loro |
| 10 | Time to convergence | 2.75 ms | 3.4 ms | 7.93 ms | 8.56 ms | 0.346× | Loro |
| 10 | Operation p95 | 37.5 µs | 43.5 µs | 15.5 µs | 26.6 µs | 2.41× |  |
| 10 | Bytes on the wire | 58.2 KiB | 58.2 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 49.8 MiB | 49.8 MiB | 45.7 MiB | 45.7 MiB | 1.09× |  |
| 10 | Memory retained | 1.8 MiB | 2.66 MiB | 960 KiB | 1.39 MiB | 1.92× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 213 ms | 226 ms | 1.04 s | 1.14 s | 0.204× | Loro |
| 50 | Throughput | 2,352 ops/s | 2,751 ops/s | 479 ops/s | 502 ops/s | 4.91× | Loro |
| 50 | Delivery p50 | 39.8 ms | 41.2 ms | 203 ms | 223 ms | 0.196× | Loro |
| 50 | Delivery p95 | 51.2 ms | 57.3 ms | 237 ms | 265 ms | 0.216× | Loro |
| 50 | Delivery p99 | 51.2 ms | 57.3 ms | 237 ms | 265 ms | 0.216× | Loro |
| 50 | Time to convergence | 39.8 ms | 51.2 ms | 203 ms | 265 ms | 0.196× | Loro |
| 50 | Operation p95 | 17.9 µs | 40.5 µs | 35 µs | 37.5 µs | 0.512× |  |
| 50 | Bytes on the wire | 1.14 MiB | 1.14 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 157 MiB | 157 MiB | 105 MiB | 105 MiB | 1.5× | Yjs |
| 50 | Memory retained | 37.4 MiB | 46 MiB | 19.1 MiB | 23.8 MiB | 1.96× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.49 ms | 4.06 ms | 4.67 ms | 5.65 ms | 0.748× | Loro |
| 2 | Throughput | 6,875 ops/s | 7,037 ops/s | 5,145 ops/s | 5,176 ops/s | 1.34× | Loro |
| 2 | Delivery p50 | 469 µs | 552 µs | 705 µs | 872 µs | 0.665× | Loro |
| 2 | Delivery p95 | 672 µs | 813 µs | 800 µs | 997 µs | 0.84× |  |
| 2 | Delivery p99 | 672 µs | 813 µs | 800 µs | 997 µs | 0.84× |  |
| 2 | Time to convergence | 672 µs | 813 µs | 798 µs | 954 µs | 0.842× |  |
| 2 | Operation p95 | 35.4 µs | 36.5 µs | 29.1 µs | 29.6 µs | 1.21× | Yjs |
| 2 | Bytes on the wire | 6.04 KiB | 6.13 KiB | 3.04 KiB | 3.04 KiB | 1.99× | Yjs |
| 2 | Peak memory | 46.5 MiB | 46.5 MiB | 43.8 MiB | 43.8 MiB | 1.06× |  |
| 2 | Memory retained | 384 KiB | 432 KiB | 240 KiB | 336 KiB | 1.6× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 24.6 ms | 30 ms | 48.9 ms | 69.7 ms | 0.502× | Loro |
| 10 | Throughput | 4,888 ops/s | 5,008 ops/s | 2,453 ops/s | 2,726 ops/s | 1.99× | Loro |
| 10 | Delivery p50 | 3.28 ms | 3.31 ms | 7.98 ms | 8.76 ms | 0.411× | Loro |
| 10 | Delivery p95 | 6.54 ms | 8.71 ms | 8.57 ms | 21.2 ms | 0.764× |  |
| 10 | Delivery p99 | 6.54 ms | 8.71 ms | 8.57 ms | 21.2 ms | 0.764× |  |
| 10 | Time to convergence | 6.54 ms | 8.71 ms | 8.27 ms | 8.76 ms | 0.791× |  |
| 10 | Operation p95 | 39.7 µs | 49.1 µs | 23.7 µs | 33.9 µs | 1.67× | Yjs |
| 10 | Bytes on the wire | 106 KiB | 108 KiB | 54.5 KiB | 54.5 KiB | 1.94× | Yjs |
| 10 | Peak memory | 60 MiB | 60 MiB | 51.5 MiB | 51.5 MiB | 1.16× | Yjs |
| 10 | Memory retained | 4.39 MiB | 4.81 MiB | 2.41 MiB | 3.09 MiB | 1.82× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 380 ms | 401 ms | 1.18 s | 1.19 s | 0.321× | Loro |
| 50 | Throughput | 1,580 ops/s | 1,658 ops/s | 507 ops/s | 507 ops/s | 3.12× | Loro |
| 50 | Delivery p50 | 44.3 ms | 47.5 ms | 193 ms | 193 ms | 0.23× | Loro |
| 50 | Delivery p95 | 141 ms | 147 ms | 225 ms | 226 ms | 0.626× | Loro |
| 50 | Delivery p99 | 141 ms | 147 ms | 225 ms | 226 ms | 0.626× | Loro |
| 50 | Time to convergence | 141 ms | 147 ms | 225 ms | 226 ms | 0.626× | Loro |
| 50 | Operation p95 | 33.2 µs | 38.2 µs | 23.5 µs | 23.9 µs | 1.41× | Yjs |
| 50 | Bytes on the wire | 2.13 MiB | 2.13 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 315 MiB | 315 MiB | 187 MiB | 187 MiB | 1.68× | Yjs |
| 50 | Memory retained | 83.3 MiB | 95.9 MiB | 44.3 MiB | 51.5 MiB | 1.88× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.53 ms | 2.79 ms | 1.7 ms | 1.74 ms | 1.49× | Yjs |
| 2 | Throughput | 3,164 ops/s | 3,764 ops/s | 4,711 ops/s | 4,744 ops/s | 0.672× | Yjs |
| 2 | Delivery p50 | 942 µs | 981 µs | 710 µs | 729 µs | 1.33× | Yjs |
| 2 | Delivery p95 | 1.12 ms | 1.37 ms | 765 µs | 798 µs | 1.46× | Yjs |
| 2 | Delivery p99 | 1.12 ms | 1.37 ms | 765 µs | 798 µs | 1.46× | Yjs |
| 2 | Time to convergence | 942 µs | 981 µs | 710 µs | 729 µs | 1.33× | Yjs |
| 2 | Operation p95 | 136 µs | 137 µs | 50.5 µs | 58.6 µs | 2.69× | Yjs |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 48.7 MiB | 48.7 MiB | 45.3 MiB | 45.3 MiB | 1.08× |  |
| 2 | Memory retained | 672 KiB | 704 KiB | 416 KiB | 496 KiB | 1.62× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 13.5 ms | 14.7 ms | 21.7 ms | 21.8 ms | 0.623× | Loro |
| 10 | Throughput | 2,964 ops/s | 2,967 ops/s | 1,845 ops/s | 2,061 ops/s | 1.61× | Loro |
| 10 | Delivery p50 | 5.77 ms | 6.54 ms | 10.1 ms | 10.2 ms | 0.571× | Loro |
| 10 | Delivery p95 | 6.37 ms | 6.61 ms | 10.5 ms | 10.5 ms | 0.608× | Loro |
| 10 | Delivery p99 | 6.37 ms | 6.61 ms | 10.5 ms | 10.5 ms | 0.608× | Loro |
| 10 | Time to convergence | 5.77 ms | 6.54 ms | 10.1 ms | 10.5 ms | 0.571× | Loro |
| 10 | Operation p95 | 44.7 µs | 44.7 µs | 30.5 µs | 32.5 µs | 1.46× | Yjs |
| 10 | Bytes on the wire | 84.2 KiB | 84.2 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 65.5 MiB | 65.5 MiB | 55.6 MiB | 55.6 MiB | 1.18× | Yjs |
| 10 | Memory retained | 4.78 MiB | 5.36 MiB | 3.39 MiB | 4.02 MiB | 1.41× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 250 ms | 251 ms | 443 ms | 451 ms | 0.563× | Loro |
| 50 | Throughput | 801 ops/s | 808 ops/s | 452 ops/s | 462 ops/s | 1.77× | Loro |
| 50 | Delivery p50 | 113 ms | 118 ms | 205 ms | 215 ms | 0.553× | Loro |
| 50 | Delivery p95 | 129 ms | 130 ms | 226 ms | 241 ms | 0.573× | Loro |
| 50 | Delivery p99 | 129 ms | 130 ms | 226 ms | 241 ms | 0.573× | Loro |
| 50 | Time to convergence | 129 ms | 130 ms | 226 ms | 241 ms | 0.573× | Loro |
| 50 | Operation p95 | 44.3 µs | 78.4 µs | 42.2 µs | 44.8 µs | 1.05× |  |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 340 MiB | 340 MiB | 206 MiB | 206 MiB | 1.65× | Yjs |
| 50 | Memory retained | 83.1 MiB | 91.8 MiB | 49.2 MiB | 56.7 MiB | 1.69× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.6 ms | 3.78 ms | 1.78 ms | 1.97 ms | 2.03× | Yjs |
| 2 | Throughput | 2,220 ops/s | 2,319 ops/s | 4,498 ops/s | 4,643 ops/s | 0.494× | Yjs |
| 2 | Delivery p50 | 941 µs | 1.01 ms | 757 µs | 887 µs | 1.24× |  |
| 2 | Delivery p95 | 2.45 ms | 2.51 ms | 953 µs | 1.01 ms | 2.57× | Yjs |
| 2 | Delivery p99 | 2.45 ms | 2.51 ms | 953 µs | 1.01 ms | 2.57× | Yjs |
| 2 | Time to convergence | 941 µs | 1.01 ms | 757 µs | 887 µs | 1.24× |  |
| 2 | Operation p95 | 86.5 µs | 95.8 µs | 26.3 µs | 29 µs | 3.28× | Yjs |
| 2 | Bytes on the wire | 1.84 KiB | 1.84 KiB | 243 B | 243 B | 7.75× | Yjs |
| 2 | Peak memory | 80.6 MiB | 80.6 MiB | 63.6 MiB | 63.6 MiB | 1.27× | Yjs |
| 2 | Memory retained | 5.56 MiB | 5.59 MiB | 3.08 MiB | 3.09 MiB | 1.81× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 18.1 ms | 19.8 ms | 22.8 ms | 23.3 ms | 0.794× | Loro |
| 10 | Throughput | 2,210 ops/s | 2,375 ops/s | 1,755 ops/s | 1,858 ops/s | 1.26× | Loro |
| 10 | Delivery p50 | 3.29 ms | 3.76 ms | 10.7 ms | 10.9 ms | 0.308× | Loro |
| 10 | Delivery p95 | 14.2 ms | 15.3 ms | 11.7 ms | 12 ms | 1.21× | Yjs |
| 10 | Delivery p99 | 14.2 ms | 15.3 ms | 11.7 ms | 12 ms | 1.21× | Yjs |
| 10 | Time to convergence | 3.29 ms | 3.76 ms | 10.7 ms | 10.9 ms | 0.308× | Loro |
| 10 | Operation p95 | 22.5 µs | 50.2 µs | 17.8 µs | 20.2 µs | 1.26× |  |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 144 MiB | 144 MiB | 105 MiB | 105 MiB | 1.38× | Yjs |
| 10 | Memory retained | 19.6 MiB | 19.7 MiB | 15.5 MiB | 17.2 MiB | 1.26× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 122 ms | 176 ms | 364 ms | 411 ms | 0.336× | Loro |
| 50 | Throughput | 1,635 ops/s | 1,670 ops/s | 549 ops/s | 615 ops/s | 2.98× | Loro |
| 50 | Delivery p50 | 36.2 ms | 50.2 ms | 168 ms | 203 ms | 0.216× | Loro |
| 50 | Delivery p95 | 83.4 ms | 122 ms | 195 ms | 207 ms | 0.428× | Loro |
| 50 | Delivery p99 | 83.4 ms | 122 ms | 195 ms | 207 ms | 0.428× | Loro |
| 50 | Time to convergence | 36.2 ms | 50.2 ms | 168 ms | 207 ms | 0.216× | Loro |
| 50 | Operation p95 | 24.3 µs | 41.8 µs | 10.8 µs | 11.3 µs | 2.24× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 466 MiB | 466 MiB | 315 MiB | 315 MiB | 1.48× | Yjs |
| 50 | Memory retained | 100 MiB | 101 MiB | 81.3 MiB | 94.3 MiB | 1.23× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.42 ms | 1.99 ms | 2.16 ms | 2.39 ms | 0.656× | Loro |
| 2 | Throughput | 5,637 ops/s | 6,878 ops/s | 3,700 ops/s | 3,733 ops/s | 1.52× | Loro |
| 2 | Delivery p50 | 523 µs | 859 µs | 807 µs | 826 µs | 0.648× |  |
| 2 | Delivery p95 | 729 µs | 919 µs | 896 µs | 1.05 ms | 0.814× |  |
| 2 | Delivery p99 | 729 µs | 919 µs | 896 µs | 1.05 ms | 0.814× |  |
| 2 | Time to convergence | 523 µs | 859 µs | 807 µs | 1.05 ms | 0.648× |  |
| 2 | Operation p95 | 47.6 µs | 81.3 µs | 90.2 µs | 99.3 µs | 0.527× | Loro |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 47.6 MiB | 47.6 MiB | 45.1 MiB | 45.1 MiB | 1.06× |  |
| 2 | Memory retained | 512 KiB | 512 KiB | 416 KiB | 432 KiB | 1.23× | Yjs |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 5.9 ms | 6.15 ms | – | – | – |  |
| 10 | Throughput | 6,777 ops/s | 6,829 ops/s | – | – | – |  |
| 10 | Delivery p50 | 2.38 ms | 2.5 ms | – | – | – |  |
| 10 | Delivery p95 | 3 ms | 3.07 ms | – | – | – |  |
| 10 | Delivery p99 | 3 ms | 3.07 ms | – | – | – |  |
| 10 | Time to convergence | 2.38 ms | 2.5 ms | – | – | – |  |
| 10 | Operation p95 | 19.8 µs | 20.6 µs | – | – | – |  |
| 10 | Bytes on the wire | 29.9 KiB | 29.9 KiB | – | – | – |  |
| 10 | Peak memory | 56.5 MiB | 56.5 MiB | – | – | – |  |
| 10 | Memory retained | 2.64 MiB | 2.83 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 60.4 ms | 61 ms | – | – | – |  |
| 50 | Throughput | 3,311 ops/s | 3,499 ops/s | – | – | – |  |
| 50 | Delivery p50 | 26.6 ms | 26.9 ms | – | – | – |  |
| 50 | Delivery p95 | 31.4 ms | 31.6 ms | – | – | – |  |
| 50 | Delivery p99 | 31.4 ms | 31.6 ms | – | – | – |  |
| 50 | Time to convergence | 31.4 ms | 31.6 ms | – | – | – |  |
| 50 | Operation p95 | 16.7 µs | 16.8 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 610 KiB | – | – | – |  |
| 50 | Peak memory | 131 MiB | 131 MiB | – | – | – |  |
| 50 | Memory retained | 24.1 MiB | 25 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.43 ms | 5.47 ms | 4.96 ms | 5 ms | 1.1× |  |
| 2 | Throughput | 4,421 ops/s | 4,427 ops/s | 4,842 ops/s | 4,845 ops/s | 0.913× |  |
| 2 | Delivery p50 | 443 µs | 450 µs | 410 µs | 423 µs | 1.08× |  |
| 2 | Delivery p95 | 477 µs | 487 µs | 692 µs | 707 µs | 0.689× | Loro |
| 2 | Delivery p99 | 477 µs | 487 µs | 692 µs | 707 µs | 0.689× | Loro |
| 2 | Time to convergence | 444 µs | 450 µs | 692 µs | 707 µs | 0.642× | Loro |
| 2 | Operation p95 | 48.1 µs | 52.9 µs | 28.8 µs | 30 µs | 1.67× | Yjs |
| 2 | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.4× | Yjs |
| 2 | Peak memory | 46.9 MiB | 46.9 MiB | 44 MiB | 44 MiB | 1.07× |  |
| 2 | Memory retained | 400 KiB | 560 KiB | 272 KiB | 288 KiB | 1.47× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 34.4 ms | 35.1 ms | 47.9 ms | 57.1 ms | 0.718× | Loro |
| 10 | Throughput | 3,492 ops/s | 3,708 ops/s | 2,507 ops/s | 2,642 ops/s | 1.39× | Loro |
| 10 | Delivery p50 | 2.75 ms | 2.83 ms | 3.85 ms | 4.83 ms | 0.713× | Loro |
| 10 | Delivery p95 | 3.34 ms | 4.21 ms | 8.1 ms | 9.63 ms | 0.412× | Loro |
| 10 | Delivery p99 | 3.34 ms | 4.21 ms | 8.1 ms | 9.63 ms | 0.412× | Loro |
| 10 | Time to convergence | 2.58 ms | 2.97 ms | 8.1 ms | 9.63 ms | 0.318× | Loro |
| 10 | Operation p95 | 68.8 µs | 80.2 µs | 40.3 µs | 57.3 µs | 1.71× | Yjs |
| 10 | Bytes on the wire | 199 KiB | 199 KiB | 76.6 KiB | 76.6 KiB | 2.59× | Yjs |
| 10 | Peak memory | 65.5 MiB | 65.5 MiB | 53.2 MiB | 53.2 MiB | 1.23× | Yjs |
| 10 | Memory retained | 6.39 MiB | 6.59 MiB | 2.73 MiB | 3.92 MiB | 2.34× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 524 ms | 559 ms | 1.12 s | 1.2 s | 0.467× | Loro |
| 50 | Throughput | 1,144 ops/s | 1,209 ops/s | 534 ops/s | 566 ops/s | 2.14× | Loro |
| 50 | Delivery p50 | 46.8 ms | 48.9 ms | 86.1 ms | 103 ms | 0.544× | Loro |
| 50 | Delivery p95 | 50.3 ms | 59.8 ms | 206 ms | 213 ms | 0.245× | Loro |
| 50 | Delivery p99 | 50.3 ms | 59.8 ms | 206 ms | 213 ms | 0.245× | Loro |
| 50 | Time to convergence | 44.8 ms | 48.2 ms | 206 ms | 213 ms | 0.218× | Loro |
| 50 | Operation p95 | 63.8 µs | 76.7 µs | 39.6 µs | 44.4 µs | 1.61× | Yjs |
| 50 | Bytes on the wire | 4.28 MiB | 4.28 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 415 MiB | 415 MiB | 209 MiB | 209 MiB | 1.99× | Yjs |
| 50 | Memory retained | 109 MiB | 148 MiB | 50.6 MiB | 59.8 MiB | 2.15× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 9.39 ms | 12.5 ms | – | – | – |  |
| 2 | Throughput | 3,835 ops/s | 4,360 ops/s | – | – | – |  |
| 2 | Delivery p50 | 485 µs | 668 µs | – | – | – |  |
| 2 | Delivery p95 | 650 µs | 1.02 ms | – | – | – |  |
| 2 | Delivery p99 | 650 µs | 1.02 ms | – | – | – |  |
| 2 | Time to convergence | 581 µs | 769 µs | – | – | – |  |
| 2 | Operation p95 | 80.2 µs | 83.8 µs | – | – | – |  |
| 2 | Bytes on the wire | 12 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 46.9 MiB | 46.9 MiB | – | – | – |  |
| 2 | Memory retained | 496 KiB | 512 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 61.8 ms | 67.3 ms | – | – | – |  |
| 10 | Throughput | 2,915 ops/s | 3,168 ops/s | – | – | – |  |
| 10 | Delivery p50 | 3.16 ms | 3.65 ms | – | – | – |  |
| 10 | Delivery p95 | 4.13 ms | 4.97 ms | – | – | – |  |
| 10 | Delivery p99 | 4.13 ms | 4.97 ms | – | – | – |  |
| 10 | Time to convergence | 3.83 ms | 4.03 ms | – | – | – |  |
| 10 | Operation p95 | 90.2 µs | 92 µs | – | – | – |  |
| 10 | Bytes on the wire | 246 KiB | 246 KiB | – | – | – |  |
| 10 | Peak memory | 69.2 MiB | 69.2 MiB | – | – | – |  |
| 10 | Memory retained | 7.55 MiB | 9.2 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 770 ms | 903 ms | – | – | – |  |
| 50 | Throughput | 1,168 ops/s | 1,235 ops/s | – | – | – |  |
| 50 | Delivery p50 | 45.5 ms | 49.6 ms | – | – | – |  |
| 50 | Delivery p95 | 61 ms | 93.5 ms | – | – | – |  |
| 50 | Delivery p99 | 61 ms | 93.5 ms | – | – | – |  |
| 50 | Time to convergence | 57.6 ms | 93.5 ms | – | – | – |  |
| 50 | Operation p95 | 71.1 µs | 71.7 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.14 MiB | 5.17 MiB | – | – | – |  |
| 50 | Peak memory | 477 MiB | 477 MiB | – | – | – |  |
| 50 | Memory retained | 143 MiB | 160 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 14 ms | 17 ms | 15 ms | 17.3 ms | 0.93× |  |
| 2 | Throughput | 4,863 ops/s | 4,972 ops/s | 4,522 ops/s | 4,650 ops/s | 1.08× |  |
| 2 | Delivery p50 | 482 µs | 539 µs | 538 µs | 554 µs | 0.897× |  |
| 2 | Delivery p95 | 617 µs | 827 µs | 950 µs | 1.1 ms | 0.65× |  |
| 2 | Delivery p99 | 617 µs | 827 µs | 950 µs | 1.1 ms | 0.65× |  |
| 2 | Time to convergence | 513 µs | 518 µs | 752 µs | 863 µs | 0.682× | Loro |
| 2 | Operation p95 | 50.4 µs | 57.8 µs | 39.1 µs | 43.2 µs | 1.29× | Yjs |
| 2 | Bytes on the wire | 24.4 KiB | 24.4 KiB | 13.8 KiB | 13.8 KiB | 1.77× | Yjs |
| 2 | Peak memory | 47.5 MiB | 47.5 MiB | 44.7 MiB | 44.7 MiB | 1.06× |  |
| 2 | Memory retained | 656 KiB | 704 KiB | 464 KiB | 496 KiB | 1.41× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 82.9 ms | 84.3 ms | 90.7 ms | 93.1 ms | 0.913× |  |
| 10 | Throughput | 4,102 ops/s | 4,270 ops/s | 3,748 ops/s | 3,864 ops/s | 1.09× |  |
| 10 | Delivery p50 | 2 ms | 2.06 ms | 3.6 ms | 3.61 ms | 0.557× | Loro |
| 10 | Delivery p95 | 3.11 ms | 3.69 ms | 7.04 ms | 8.18 ms | 0.441× | Loro |
| 10 | Delivery p99 | 3.11 ms | 3.69 ms | 7.04 ms | 8.18 ms | 0.441× | Loro |
| 10 | Time to convergence | 3.11 ms | 3.69 ms | 6.74 ms | 8.18 ms | 0.461× | Loro |
| 10 | Operation p95 | 38.7 µs | 42.2 µs | 23.6 µs | 24.5 µs | 1.64× | Yjs |
| 10 | Bytes on the wire | 289 KiB | 290 KiB | 131 KiB | 131 KiB | 2.2× | Yjs |
| 10 | Peak memory | 72.7 MiB | 72.7 MiB | 58 MiB | 58 MiB | 1.25× | Yjs |
| 10 | Memory retained | 8.45 MiB | 9 MiB | 4.58 MiB | 5.3 MiB | 1.85× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.72 s | 1.93 s | 2.15 s | 2.55 s | 0.799× | Loro |
| 50 | Throughput | 990 ops/s | 1,034 ops/s | 791 ops/s | 856 ops/s | 1.25× | Loro |
| 50 | Delivery p50 | 33.8 ms | 35 ms | 88.4 ms | 112 ms | 0.382× | Loro |
| 50 | Delivery p95 | 116 ms | 116 ms | 266 ms | 269 ms | 0.434× | Loro |
| 50 | Delivery p99 | 116 ms | 116 ms | 266 ms | 269 ms | 0.434× | Loro |
| 50 | Time to convergence | 116 ms | 116 ms | 266 ms | 269 ms | 0.434× | Loro |
| 50 | Operation p95 | 44.8 µs | 51.5 µs | 28.8 µs | 29 µs | 1.56× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 2.68 MiB | 2.68 MiB | 1.85× | Yjs |
| 50 | Peak memory | 782 MiB | 782 MiB | 319 MiB | 319 MiB | 2.45× | Yjs |
| 50 | Memory retained | 246 MiB | 249 MiB | 86.6 MiB | 97.5 MiB | 2.84× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 29.2 ms | 30 ms | 28.1 ms | 28.3 ms | 1.04× |  |
| 2 | Throughput | 479 ops/s | 479 ops/s | 499 ops/s | 508 ops/s | 0.961× |  |
| 2 | Delivery p50 | 545 µs | 553 µs | 457 µs | 561 µs | 1.19× |  |
| 2 | Delivery p95 | 26.3 ms | 26.3 ms | 25.2 ms | 25.3 ms | 1.04× |  |
| 2 | Delivery p99 | 26.3 ms | 26.3 ms | 25.2 ms | 25.3 ms | 1.04× |  |
| 2 | Time to convergence | 26.3 ms | 26.3 ms | 25.2 ms | 25.3 ms | 1.04× |  |
| 2 | Operation p95 | 53.2 µs | 82.2 µs | 20.8 µs | 30.2 µs | 2.57× | Yjs |
| 2 | Bytes on the wire | 21.2 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.16× | Yjs |
| 2 | Peak memory | 45.2 MiB | 45.2 MiB | 42.9 MiB | 42.9 MiB | 1.05× |  |
| 2 | Memory retained | 128 KiB | 176 KiB | 112 KiB | 128 KiB | 1.14× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 28.9 ms | 28.9 ms | 34.3 ms | 34.4 ms | 0.842× | Loro |
| 10 | Throughput | 2,421 ops/s | 2,438 ops/s | 2,039 ops/s | 2,147 ops/s | 1.19× | Loro |
| 10 | Delivery p50 | 3.14 ms | 3.17 ms | 4.79 ms | 4.82 ms | 0.654× | Loro |
| 10 | Delivery p95 | 8.39 ms | 9.08 ms | 5.14 ms | 5.49 ms | 1.63× | Yjs |
| 10 | Delivery p99 | 8.39 ms | 9.08 ms | 5.14 ms | 5.49 ms | 1.63× | Yjs |
| 10 | Time to convergence | 8.39 ms | 9.08 ms | 4.58 ms | 5.02 ms | 1.83× | Yjs |
| 10 | Operation p95 | 56.7 µs | 57.5 µs | 21.5 µs | 21.9 µs | 2.63× | Yjs |
| 10 | Bytes on the wire | 138 KiB | 138 KiB | 77.2 KiB | 77.2 KiB | 1.79× | Yjs |
| 10 | Peak memory | 52.1 MiB | 52.1 MiB | 45.9 MiB | 45.9 MiB | 1.13× | Yjs |
| 10 | Memory retained | 2.53 MiB | 2.66 MiB | 928 KiB | 1.36 MiB | 2.79× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 471 ms | 550 ms | 879 ms | 888 ms | 0.535× | Loro |
| 50 | Throughput | 744 ops/s | 856 ops/s | 398 ops/s | 506 ops/s | 1.87× | Loro |
| 50 | Delivery p50 | 58 ms | 68.2 ms | 117 ms | 126 ms | 0.494× | Loro |
| 50 | Delivery p95 | 89.4 ms | 135 ms | 140 ms | 158 ms | 0.638× |  |
| 50 | Delivery p99 | 89.4 ms | 135 ms | 140 ms | 158 ms | 0.638× |  |
| 50 | Time to convergence | 40 ms | 68.2 ms | 105 ms | 126 ms | 0.382× | Loro |
| 50 | Operation p95 | 42.7 µs | 44 µs | 36.5 µs | 40.5 µs | 1.17× |  |
| 50 | Bytes on the wire | 3 MiB | 3 MiB | 1.75 MiB | 1.75 MiB | 1.71× | Yjs |
| 50 | Peak memory | 204 MiB | 204 MiB | 104 MiB | 104 MiB | 1.96× | Yjs |
| 50 | Memory retained | 51.9 MiB | 64.8 MiB | 18 MiB | 23.2 MiB | 2.89× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.05 ms | 10.9 ms | 6.23 ms | 10.9 ms | 1.29× |  |
| 2 | Throughput | 3,232 ops/s | 3,414 ops/s | 4,176 ops/s | 4,250 ops/s | 0.774× |  |
| 2 | Delivery p50 | 576 µs | 776 µs | 460 µs | 799 µs | 1.25× |  |
| 2 | Delivery p95 | 727 µs | 1.02 ms | 787 µs | 1.4 ms | 0.924× |  |
| 2 | Delivery p99 | 727 µs | 1.02 ms | 787 µs | 1.4 ms | 0.924× |  |
| 2 | Time to convergence | 714 µs | 755 µs | 787 µs | 1.03 ms | 0.908× |  |
| 2 | Operation p95 | 85.3 µs | 193 µs | 28.7 µs | 50.6 µs | 2.98× | Yjs |
| 2 | Bytes on the wire | 8.37 KiB | 8.53 KiB | 3.12 KiB | 3.12 KiB | 2.68× | Yjs |
| 2 | Peak memory | 46.5 MiB | 46.5 MiB | 43.8 MiB | 43.8 MiB | 1.06× |  |
| 2 | Memory retained | 400 KiB | 416 KiB | 256 KiB | 272 KiB | 1.56× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 40.4 ms | 44.2 ms | 72.3 ms | 78.8 ms | 0.559× | Loro |
| 10 | Throughput | 3,219 ops/s | 3,744 ops/s | 1,798 ops/s | 1,869 ops/s | 1.79× | Loro |
| 10 | Delivery p50 | 2.93 ms | 3.1 ms | 5.31 ms | 5.39 ms | 0.552× | Loro |
| 10 | Delivery p95 | 4.55 ms | 4.65 ms | 10.7 ms | 13.6 ms | 0.427× | Loro |
| 10 | Delivery p99 | 4.55 ms | 4.65 ms | 10.7 ms | 13.6 ms | 0.427× | Loro |
| 10 | Time to convergence | 2.93 ms | 4.37 ms | 10.7 ms | 13.6 ms | 0.275× | Loro |
| 10 | Operation p95 | 86.9 µs | 96.7 µs | 50.3 µs | 52.2 µs | 1.73× | Yjs |
| 10 | Bytes on the wire | 174 KiB | 174 KiB | 58.9 KiB | 58.9 KiB | 2.95× | Yjs |
| 10 | Peak memory | 60 MiB | 60 MiB | 52 MiB | 52 MiB | 1.15× | Yjs |
| 10 | Memory retained | 4.47 MiB | 5.41 MiB | 2.42 MiB | 3.69 MiB | 1.85× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 509 ms | 515 ms | 1.34 s | 1.89 s | 0.38× | Loro |
| 50 | Throughput | 1,277 ops/s | 1,336 ops/s | 485 ops/s | 498 ops/s | 2.63× | Loro |
| 50 | Delivery p50 | 41.1 ms | 41.7 ms | 104 ms | 152 ms | 0.396× | Loro |
| 50 | Delivery p95 | 46.3 ms | 47.4 ms | 202 ms | 230 ms | 0.229× | Loro |
| 50 | Delivery p99 | 46.3 ms | 47.4 ms | 202 ms | 230 ms | 0.229× | Loro |
| 50 | Time to convergence | 41.7 ms | 43.5 ms | 202 ms | 230 ms | 0.206× | Loro |
| 50 | Operation p95 | 53.3 µs | 55.9 µs | 36.8 µs | 80.5 µs | 1.45× |  |
| 50 | Bytes on the wire | 3.73 MiB | 3.73 MiB | 1.38 MiB | 1.38 MiB | 2.7× | Yjs |
| 50 | Peak memory | 381 MiB | 381 MiB | 193 MiB | 193 MiB | 1.97× | Yjs |
| 50 | Memory retained | 113 MiB | 128 MiB | 45.7 MiB | 54 MiB | 2.48× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 90.8 ms | 105 ms | 175 ms | 198 ms | 0.519× | Loro |
| 2 | Throughput | 6,610 ops/s | 6,879 ops/s | 3,432 ops/s | 3,521 ops/s | 1.93× | Loro |
| 2 | Delivery p50 | 524 µs | 617 µs | 1.08 ms | 1.23 ms | 0.484× | Loro |
| 2 | Delivery p95 | 661 µs | 755 µs | 1.35 ms | 1.6 ms | 0.489× | Loro |
| 2 | Delivery p99 | 818 µs | 876 µs | 1.5 ms | 2.06 ms | 0.544× | Loro |
| 2 | Delivery, first tenth of the rounds | 536 µs | 607 µs | 1.02 ms | 1.23 ms | 0.524× | Loro |
| 2 | Delivery, last tenth of the rounds | 507 µs | 518 µs | 1.06 ms | 1.11 ms | 0.48× | Loro |
| 2 | Time to convergence | 525 µs | 528 µs | 1.05 ms | 1.42 ms | 0.499× | Loro |
| 2 | Operation p95 | 14.3 µs | 20.3 µs | 13.8 µs | 16 µs | 1.04× |  |
| 2 | Bytes on the wire | 149 KiB | 149 KiB | 41.3 KiB | 41.3 KiB | 3.62× | Yjs |
| 2 | Peak memory | 50.9 MiB | 50.9 MiB | 49 MiB | 49 MiB | 1.04× |  |
| 2 | Memory retained | 1.17 MiB | 1.25 MiB | 1.3 MiB | 1.31 MiB | 0.904× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 470 ms | 507 ms | 2.27 s | 2.88 s | 0.207× | Loro |
| 10 | Throughput | 6,379 ops/s | 6,699 ops/s | 1,321 ops/s | 1,340 ops/s | 4.83× | Loro |
| 10 | Delivery p50 | 2.9 ms | 3.02 ms | 14 ms | 18.5 ms | 0.207× | Loro |
| 10 | Delivery p95 | 3.47 ms | 3.78 ms | 19.7 ms | 26.4 ms | 0.176× | Loro |
| 10 | Delivery p99 | 3.78 ms | 4.79 ms | 27.9 ms | 29 ms | 0.135× | Loro |
| 10 | Delivery, first tenth of the rounds | 3.22 ms | 3.39 ms | 11.8 ms | 13.6 ms | 0.273× | Loro |
| 10 | Delivery, last tenth of the rounds | 2.67 ms | 3.01 ms | 18.1 ms | 18.2 ms | 0.147× | Loro |
| 10 | Time to convergence | 2.98 ms | 3.53 ms | 17.9 ms | 18.7 ms | 0.166× | Loro |
| 10 | Operation p95 | 12.4 µs | 13.7 µs | 44.7 µs | 59.3 µs | 0.278× | Loro |
| 10 | Bytes on the wire | 2.25 MiB | 2.26 MiB | 739 KiB | 739 KiB | 3.12× | Yjs |
| 10 | Peak memory | 148 MiB | 148 MiB | 153 MiB | 153 MiB | 0.967× |  |
| 10 | Memory retained | 28.9 MiB | 41.9 MiB | 32.6 MiB | 41.4 MiB | 0.889× |  |
