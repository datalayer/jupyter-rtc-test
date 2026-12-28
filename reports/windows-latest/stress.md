# Stress, many concurrent consumers: windows-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `f0e6d40`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `f0e6d40` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.10.3, loro-sync 2.2.1 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 3 min 2 s |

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
| 2 | Measured time | 3.99 ms | 4.04 ms | 6.09 ms | 6.2 ms | 0.655× | Loro |
| 2 | Throughput | 5,013 ops/s | 5,225 ops/s | 3,284 ops/s | 3,377 ops/s | 1.53× | Loro |
| 2 | Delivery p50 | 690 µs | 698 µs | 1.1 ms | 1.16 ms | 0.627× | Loro |
| 2 | Delivery p95 | 809 µs | 876 µs | 1.26 ms | 1.32 ms | 0.642× | Loro |
| 2 | Delivery p99 | 809 µs | 876 µs | 1.26 ms | 1.32 ms | 0.642× | Loro |
| 2 | Time to convergence | 641 µs | 684 µs | 1.16 ms | 1.32 ms | 0.554× | Loro |
| 2 | Operation p95 | 37.7 µs | 45.9 µs | 31.3 µs | 32 µs | 1.2× | Yjs |
| 2 | Bytes on the wire | 3.43 KiB | 3.43 KiB | 963 B | 963 B | 3.65× | Yjs |
| 2 | Peak memory | 39.4 MiB | 39.4 MiB | 37.4 MiB | 37.4 MiB | 1.05× |  |
| 2 | Memory retained | 56 KiB | 108 KiB | 76 KiB | 76 KiB | 0.737× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 23.7 ms | 27.3 ms | 85 ms | 87.8 ms | 0.278× | Loro |
| 10 | Throughput | 4,227 ops/s | 4,246 ops/s | 1,177 ops/s | 1,211 ops/s | 3.59× | Loro |
| 10 | Delivery p50 | 4.31 ms | 4.55 ms | 16.2 ms | 16.4 ms | 0.266× | Loro |
| 10 | Delivery p95 | 4.8 ms | 6.83 ms | 19 ms | 21.1 ms | 0.253× | Loro |
| 10 | Delivery p99 | 4.8 ms | 6.83 ms | 19 ms | 21.1 ms | 0.253× | Loro |
| 10 | Time to convergence | 4.25 ms | 4.27 ms | 17.1 ms | 17.3 ms | 0.248× | Loro |
| 10 | Operation p95 | 41.4 µs | 48.4 µs | 30.3 µs | 31.7 µs | 1.37× | Yjs |
| 10 | Bytes on the wire | 58.2 KiB | 58.2 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 45.4 MiB | 45.4 MiB | 42.1 MiB | 42.1 MiB | 1.08× |  |
| 10 | Memory retained | 2.22 MiB | 3.34 MiB | 1.98 MiB | 2.51 MiB | 1.12× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 339 ms | 347 ms | 1.73 s | 1.82 s | 0.196× | Loro |
| 50 | Throughput | 1,475 ops/s | 1,591 ops/s | 289 ops/s | 295 ops/s | 5.11× | Loro |
| 50 | Delivery p50 | 65 ms | 67.2 ms | 345 ms | 355 ms | 0.188× | Loro |
| 50 | Delivery p95 | 74.4 ms | 76.6 ms | 358 ms | 388 ms | 0.208× | Loro |
| 50 | Delivery p99 | 74.4 ms | 76.6 ms | 358 ms | 388 ms | 0.208× | Loro |
| 50 | Time to convergence | 65.6 ms | 74.4 ms | 338 ms | 355 ms | 0.194× | Loro |
| 50 | Operation p95 | 25.6 µs | 28 µs | 54.9 µs | 58.3 µs | 0.466× | Loro |
| 50 | Bytes on the wire | 1.14 MiB | 1.14 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 137 MiB | 137 MiB | 104 MiB | 104 MiB | 1.32× | Yjs |
| 50 | Memory retained | 33.8 MiB | 45.9 MiB | 25.4 MiB | 28.5 MiB | 1.33× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.8 ms | 5.95 ms | 7.3 ms | 8.19 ms | 0.795× | Loro |
| 2 | Throughput | 4,136 ops/s | 4,416 ops/s | 3,287 ops/s | 3,413 ops/s | 1.26× | Loro |
| 2 | Delivery p50 | 743 µs | 756 µs | 1.1 ms | 1.13 ms | 0.673× | Loro |
| 2 | Delivery p95 | 1.28 ms | 1.54 ms | 1.26 ms | 1.79 ms | 1.01× |  |
| 2 | Delivery p99 | 1.28 ms | 1.54 ms | 1.26 ms | 1.79 ms | 1.01× |  |
| 2 | Time to convergence | 1.28 ms | 1.54 ms | 1.16 ms | 1.79 ms | 1.11× |  |
| 2 | Operation p95 | 75.3 µs | 122 µs | 47.3 µs | 74 µs | 1.59× |  |
| 2 | Bytes on the wire | 6.04 KiB | 6.04 KiB | 3.04 KiB | 3.04 KiB | 1.99× | Yjs |
| 2 | Peak memory | 41.8 MiB | 41.8 MiB | 39.1 MiB | 39.1 MiB | 1.07× |  |
| 2 | Memory retained | 368 KiB | 412 KiB | 360 KiB | 392 KiB | 1.02× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 58.4 ms | 74 ms | 107 ms | 107 ms | 0.547× | Loro |
| 10 | Throughput | 2,054 ops/s | 2,419 ops/s | 1,123 ops/s | 1,291 ops/s | 1.83× | Loro |
| 10 | Delivery p50 | 7.28 ms | 7.71 ms | 15 ms | 17.1 ms | 0.484× | Loro |
| 10 | Delivery p95 | 17.2 ms | 25.7 ms | 19.3 ms | 21.3 ms | 0.894× |  |
| 10 | Delivery p99 | 17.2 ms | 25.7 ms | 19.3 ms | 21.3 ms | 0.894× |  |
| 10 | Time to convergence | 17.2 ms | 25.7 ms | 19.1 ms | 19.3 ms | 0.902× |  |
| 10 | Operation p95 | 88.3 µs | 125 µs | 44 µs | 46.2 µs | 2.01× | Yjs |
| 10 | Bytes on the wire | 104 KiB | 104 KiB | 54.5 KiB | 54.5 KiB | 1.91× | Yjs |
| 10 | Peak memory | 56.4 MiB | 56.4 MiB | 48.4 MiB | 48.4 MiB | 1.17× | Yjs |
| 10 | Memory retained | 5.58 MiB | 5.79 MiB | 3.8 MiB | 4.48 MiB | 1.47× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 569 ms | 577 ms | 2.1 s | 2.16 s | 0.272× | Loro |
| 50 | Throughput | 1,054 ops/s | 1,059 ops/s | 286 ops/s | 292 ops/s | 3.68× | Loro |
| 50 | Delivery p50 | 67.8 ms | 68.6 ms | 332 ms | 345 ms | 0.204× | Loro |
| 50 | Delivery p95 | 222 ms | 228 ms | 400 ms | 422 ms | 0.556× | Loro |
| 50 | Delivery p99 | 222 ms | 228 ms | 400 ms | 422 ms | 0.556× | Loro |
| 50 | Time to convergence | 222 ms | 228 ms | 400 ms | 422 ms | 0.556× | Loro |
| 50 | Operation p95 | 55.1 µs | 56.6 µs | 46.6 µs | 49.6 µs | 1.18× | Yjs |
| 50 | Bytes on the wire | 2.13 MiB | 2.13 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 290 MiB | 290 MiB | 189 MiB | 189 MiB | 1.53× | Yjs |
| 50 | Memory retained | 82.8 MiB | 90.4 MiB | 49.9 MiB | 56.6 MiB | 1.66× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.37 ms | 3.55 ms | 3.13 ms | 3.18 ms | 1.08× |  |
| 2 | Throughput | 2,372 ops/s | 2,395 ops/s | 2,559 ops/s | 2,577 ops/s | 0.927× |  |
| 2 | Delivery p50 | 1.21 ms | 1.25 ms | 1.31 ms | 1.33 ms | 0.919× |  |
| 2 | Delivery p95 | 1.46 ms | 1.62 ms | 1.39 ms | 1.39 ms | 1.05× |  |
| 2 | Delivery p99 | 1.46 ms | 1.62 ms | 1.39 ms | 1.39 ms | 1.05× |  |
| 2 | Time to convergence | 1.21 ms | 1.25 ms | 1.33 ms | 1.39 ms | 0.908× |  |
| 2 | Operation p95 | 174 µs | 186 µs | 112 µs | 124 µs | 1.56× | Yjs |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 44.4 MiB | 44.4 MiB | 41.3 MiB | 41.3 MiB | 1.07× |  |
| 2 | Memory retained | 712 KiB | 1.36 MiB | 744 KiB | 824 KiB | 0.957× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 26 ms | 26.4 ms | 36.1 ms | 36.2 ms | 0.72× | Loro |
| 10 | Throughput | 1,539 ops/s | 1,654 ops/s | 1,108 ops/s | 1,114 ops/s | 1.39× | Loro |
| 10 | Delivery p50 | 10.8 ms | 11.4 ms | 16.8 ms | 17 ms | 0.644× | Loro |
| 10 | Delivery p95 | 12.4 ms | 12.6 ms | 17.2 ms | 17.6 ms | 0.722× | Loro |
| 10 | Delivery p99 | 12.4 ms | 12.6 ms | 17.2 ms | 17.6 ms | 0.722× | Loro |
| 10 | Time to convergence | 10.8 ms | 11.4 ms | 17.2 ms | 17.6 ms | 0.628× | Loro |
| 10 | Operation p95 | 106 µs | 117 µs | 78.1 µs | 87.1 µs | 1.35× | Yjs |
| 10 | Bytes on the wire | 84.2 KiB | 84.2 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 62.1 MiB | 62.1 MiB | 53 MiB | 53 MiB | 1.17× | Yjs |
| 10 | Memory retained | 6.24 MiB | 7.5 MiB | 5.41 MiB | 5.88 MiB | 1.15× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 450 ms | 455 ms | 752 ms | 757 ms | 0.598× | Loro |
| 50 | Throughput | 445 ops/s | 452 ops/s | 266 ops/s | 270 ops/s | 1.67× | Loro |
| 50 | Delivery p50 | 206 ms | 208 ms | 369 ms | 372 ms | 0.559× | Loro |
| 50 | Delivery p95 | 232 ms | 235 ms | 373 ms | 376 ms | 0.621× | Loro |
| 50 | Delivery p99 | 232 ms | 235 ms | 373 ms | 376 ms | 0.621× | Loro |
| 50 | Time to convergence | 232 ms | 235 ms | 372 ms | 373 ms | 0.624× | Loro |
| 50 | Operation p95 | 107 µs | 112 µs | 77.6 µs | 80.9 µs | 1.38× | Yjs |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 319 MiB | 319 MiB | 212 MiB | 212 MiB | 1.5× | Yjs |
| 50 | Memory retained | 83.7 MiB | 92.4 MiB | 56.6 MiB | 62.8 MiB | 1.48× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.27 ms | 5.59 ms | 2.77 ms | 2.78 ms | 1.9× | Yjs |
| 2 | Throughput | 1,517 ops/s | 1,552 ops/s | 2,889 ops/s | 3,073 ops/s | 0.525× | Yjs |
| 2 | Delivery p50 | 1.14 ms | 1.16 ms | 1.26 ms | 1.32 ms | 0.904× |  |
| 2 | Delivery p95 | 3.84 ms | 4.1 ms | 1.36 ms | 1.4 ms | 2.82× | Yjs |
| 2 | Delivery p99 | 3.84 ms | 4.1 ms | 1.36 ms | 1.4 ms | 2.82× | Yjs |
| 2 | Time to convergence | 1.14 ms | 1.16 ms | 1.26 ms | 1.32 ms | 0.904× |  |
| 2 | Operation p95 | 102 µs | 106 µs | 23.3 µs | 24.4 µs | 4.39× | Yjs |
| 2 | Bytes on the wire | 1.84 KiB | 1.84 KiB | 243 B | 243 B | 7.75× | Yjs |
| 2 | Peak memory | 74.3 MiB | 74.3 MiB | 60.8 MiB | 60.8 MiB | 1.22× | Yjs |
| 2 | Memory retained | 8.62 MiB | 9.6 MiB | 5.18 MiB | 5.27 MiB | 1.66× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 35.1 ms | 35.1 ms | 30.9 ms | 31.4 ms | 1.13× | Yjs |
| 10 | Throughput | 1,140 ops/s | 1,182 ops/s | 1,294 ops/s | 1,301 ops/s | 0.881× | Yjs |
| 10 | Delivery p50 | 5.4 ms | 5.66 ms | 15 ms | 15.3 ms | 0.36× | Loro |
| 10 | Delivery p95 | 28.4 ms | 28.5 ms | 15.5 ms | 15.6 ms | 1.83× | Yjs |
| 10 | Delivery p99 | 28.4 ms | 28.5 ms | 15.5 ms | 15.6 ms | 1.83× | Yjs |
| 10 | Time to convergence | 5.4 ms | 5.66 ms | 15 ms | 15.3 ms | 0.36× | Loro |
| 10 | Operation p95 | 49.3 µs | 70.4 µs | 14.4 µs | 15.3 µs | 3.42× | Yjs |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 136 MiB | 136 MiB | 105 MiB | 105 MiB | 1.29× | Yjs |
| 10 | Memory retained | 21.2 MiB | 23.9 MiB | 20.5 MiB | 21.3 MiB | 1.03× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 246 ms | 251 ms | 595 ms | 644 ms | 0.414× | Loro |
| 50 | Throughput | 812 ops/s | 826 ops/s | 336 ops/s | 337 ops/s | 2.42× | Loro |
| 50 | Delivery p50 | 68.5 ms | 69.1 ms | 282 ms | 285 ms | 0.243× | Loro |
| 50 | Delivery p95 | 173 ms | 176 ms | 309 ms | 365 ms | 0.56× | Loro |
| 50 | Delivery p99 | 173 ms | 176 ms | 309 ms | 365 ms | 0.56× | Loro |
| 50 | Time to convergence | 68.5 ms | 69.1 ms | 282 ms | 285 ms | 0.243× | Loro |
| 50 | Operation p95 | 41.7 µs | 42.3 µs | 14.4 µs | 14.5 µs | 2.9× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 449 MiB | 449 MiB | 333 MiB | 333 MiB | 1.35× | Yjs |
| 50 | Memory retained | 93.6 MiB | 108 MiB | 94 MiB | 97.7 MiB | 0.996× |  |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.05 ms | 2.28 ms | 3.68 ms | 3.88 ms | 0.556× | Loro |
| 2 | Throughput | 3,907 ops/s | 3,957 ops/s | 2,172 ops/s | 2,345 ops/s | 1.8× | Loro |
| 2 | Delivery p50 | 774 µs | 939 µs | 1.27 ms | 1.36 ms | 0.608× | Loro |
| 2 | Delivery p95 | 1.04 ms | 1.05 ms | 1.41 ms | 1.47 ms | 0.737× | Loro |
| 2 | Delivery p99 | 1.04 ms | 1.05 ms | 1.41 ms | 1.47 ms | 0.737× | Loro |
| 2 | Time to convergence | 774 µs | 1.04 ms | 1.27 ms | 1.41 ms | 0.608× | Loro |
| 2 | Operation p95 | 98.3 µs | 104 µs | 170 µs | 174 µs | 0.577× | Loro |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 43.5 MiB | 43.5 MiB | 40.6 MiB | 40.6 MiB | 1.07× |  |
| 2 | Memory retained | 736 KiB | 868 KiB | 548 KiB | 764 KiB | 1.34× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 11 ms | 11.2 ms | – | – | – |  |
| 10 | Throughput | 3,621 ops/s | 3,622 ops/s | – | – | – |  |
| 10 | Delivery p50 | 4.67 ms | 4.71 ms | – | – | – |  |
| 10 | Delivery p95 | 5.58 ms | 5.71 ms | – | – | – |  |
| 10 | Delivery p99 | 5.58 ms | 5.71 ms | – | – | – |  |
| 10 | Time to convergence | 4.67 ms | 4.71 ms | – | – | – |  |
| 10 | Operation p95 | 34.1 µs | 48.6 µs | – | – | – |  |
| 10 | Bytes on the wire | 29.9 KiB | 29.9 KiB | – | – | – |  |
| 10 | Peak memory | 53.3 MiB | 53.3 MiB | – | – | – |  |
| 10 | Memory retained | 3.61 MiB | 4.53 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 116 ms | 117 ms | – | – | – |  |
| 50 | Throughput | 1,718 ops/s | 1,743 ops/s | – | – | – |  |
| 50 | Delivery p50 | 54.1 ms | 54.1 ms | – | – | – |  |
| 50 | Delivery p95 | 58 ms | 59.2 ms | – | – | – |  |
| 50 | Delivery p99 | 58 ms | 59.2 ms | – | – | – |  |
| 50 | Time to convergence | 58 ms | 59.2 ms | – | – | – |  |
| 50 | Operation p95 | 29.7 µs | 32.8 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 610 KiB | – | – | – |  |
| 50 | Peak memory | 128 MiB | 128 MiB | – | – | – |  |
| 50 | Memory retained | 28.3 MiB | 30.6 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 9.38 ms | 9.58 ms | 8.51 ms | 8.96 ms | 1.1× |  |
| 2 | Throughput | 2,559 ops/s | 2,563 ops/s | 2,820 ops/s | 2,941 ops/s | 0.907× |  |
| 2 | Delivery p50 | 752 µs | 757 µs | 715 µs | 724 µs | 1.05× |  |
| 2 | Delivery p95 | 898 µs | 975 µs | 1.06 ms | 1.19 ms | 0.851× | Loro |
| 2 | Delivery p99 | 898 µs | 975 µs | 1.06 ms | 1.19 ms | 0.851× | Loro |
| 2 | Time to convergence | 752 µs | 878 µs | 1.06 ms | 1.19 ms | 0.712× | Loro |
| 2 | Operation p95 | 115 µs | 136 µs | 69.7 µs | 76.3 µs | 1.65× | Yjs |
| 2 | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.4× | Yjs |
| 2 | Peak memory | 42.2 MiB | 42.2 MiB | 39.2 MiB | 39.2 MiB | 1.08× |  |
| 2 | Memory retained | 428 KiB | 492 KiB | 372 KiB | 392 KiB | 1.15× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 64.1 ms | 65.2 ms | 92.6 ms | 96.2 ms | 0.692× | Loro |
| 10 | Throughput | 1,873 ops/s | 1,908 ops/s | 1,296 ops/s | 1,333 ops/s | 1.45× | Loro |
| 10 | Delivery p50 | 5.22 ms | 5.44 ms | 7.81 ms | 7.98 ms | 0.668× | Loro |
| 10 | Delivery p95 | 5.8 ms | 5.97 ms | 15.1 ms | 17.4 ms | 0.384× | Loro |
| 10 | Delivery p99 | 5.8 ms | 5.97 ms | 15.1 ms | 17.4 ms | 0.384× | Loro |
| 10 | Time to convergence | 4.99 ms | 5.2 ms | 15.1 ms | 17.4 ms | 0.33× | Loro |
| 10 | Operation p95 | 119 µs | 129 µs | 77.2 µs | 77.8 µs | 1.54× | Yjs |
| 10 | Bytes on the wire | 199 KiB | 199 KiB | 76.6 KiB | 76.6 KiB | 2.59× | Yjs |
| 10 | Peak memory | 61.8 MiB | 61.8 MiB | 49.6 MiB | 49.6 MiB | 1.25× | Yjs |
| 10 | Memory retained | 7.63 MiB | 8.62 MiB | 4.24 MiB | 4.83 MiB | 1.8× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.02 s | 1.03 s | 1.85 s | 1.89 s | 0.552× | Loro |
| 50 | Throughput | 586 ops/s | 592 ops/s | 324 ops/s | 326 ops/s | 1.81× | Loro |
| 50 | Delivery p50 | 92.5 ms | 92.8 ms | 150 ms | 156 ms | 0.615× | Loro |
| 50 | Delivery p95 | 101 ms | 107 ms | 326 ms | 337 ms | 0.31× | Loro |
| 50 | Delivery p99 | 101 ms | 107 ms | 326 ms | 337 ms | 0.31× | Loro |
| 50 | Time to convergence | 80.1 ms | 82 ms | 326 ms | 337 ms | 0.246× | Loro |
| 50 | Operation p95 | 116 µs | 130 µs | 60.1 µs | 75.5 µs | 1.93× | Yjs |
| 50 | Bytes on the wire | 4.28 MiB | 4.28 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 419 MiB | 419 MiB | 213 MiB | 213 MiB | 1.96× | Yjs |
| 50 | Memory retained | 120 MiB | 135 MiB | 56.8 MiB | 65.1 MiB | 2.12× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 12.7 ms | 12.8 ms | – | – | – |  |
| 2 | Throughput | 2,832 ops/s | 2,853 ops/s | – | – | – |  |
| 2 | Delivery p50 | 623 µs | 666 µs | – | – | – |  |
| 2 | Delivery p95 | 890 µs | 909 µs | – | – | – |  |
| 2 | Delivery p99 | 890 µs | 909 µs | – | – | – |  |
| 2 | Time to convergence | 721 µs | 772 µs | – | – | – |  |
| 2 | Operation p95 | 122 µs | 136 µs | – | – | – |  |
| 2 | Bytes on the wire | 12 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 42.3 MiB | 42.3 MiB | – | – | – |  |
| 2 | Memory retained | 412 KiB | 648 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 81.1 ms | 83.3 ms | – | – | – |  |
| 10 | Throughput | 2,220 ops/s | 2,247 ops/s | – | – | – |  |
| 10 | Delivery p50 | 4.37 ms | 4.55 ms | – | – | – |  |
| 10 | Delivery p95 | 5.28 ms | 7.03 ms | – | – | – |  |
| 10 | Delivery p99 | 5.28 ms | 7.03 ms | – | – | – |  |
| 10 | Time to convergence | 5.1 ms | 5.28 ms | – | – | – |  |
| 10 | Operation p95 | 104 µs | 109 µs | – | – | – |  |
| 10 | Bytes on the wire | 246 KiB | 246 KiB | – | – | – |  |
| 10 | Peak memory | 61.6 MiB | 61.6 MiB | – | – | – |  |
| 10 | Memory retained | 7.03 MiB | 7.91 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 1.23 s | 1.24 s | – | – | – |  |
| 50 | Throughput | 732 ops/s | 741 ops/s | – | – | – |  |
| 50 | Delivery p50 | 76.1 ms | 79.3 ms | – | – | – |  |
| 50 | Delivery p95 | 94.1 ms | 94.5 ms | – | – | – |  |
| 50 | Delivery p99 | 94.1 ms | 94.5 ms | – | – | – |  |
| 50 | Time to convergence | 86.1 ms | 92.9 ms | – | – | – |  |
| 50 | Operation p95 | 81.3 µs | 88 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.14 MiB | 5.14 MiB | – | – | – |  |
| 50 | Peak memory | 491 MiB | 491 MiB | – | – | – |  |
| 50 | Memory retained | 142 MiB | 162 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 19.1 ms | 19.6 ms | 22 ms | 22.6 ms | 0.867× | Loro |
| 2 | Throughput | 3,564 ops/s | 3,603 ops/s | 3,088 ops/s | 3,132 ops/s | 1.15× | Loro |
| 2 | Delivery p50 | 627 µs | 667 µs | 697 µs | 777 µs | 0.899× |  |
| 2 | Delivery p95 | 950 µs | 1.03 ms | 1.23 ms | 1.27 ms | 0.771× | Loro |
| 2 | Delivery p99 | 950 µs | 1.03 ms | 1.23 ms | 1.27 ms | 0.771× | Loro |
| 2 | Time to convergence | 731 µs | 742 µs | 1.01 ms | 1.01 ms | 0.727× | Loro |
| 2 | Operation p95 | 86.7 µs | 86.8 µs | 64.5 µs | 71.4 µs | 1.34× | Yjs |
| 2 | Bytes on the wire | 24.4 KiB | 24.4 KiB | 13.8 KiB | 13.8 KiB | 1.77× | Yjs |
| 2 | Peak memory | 42.8 MiB | 42.8 MiB | 40.2 MiB | 40.2 MiB | 1.07× |  |
| 2 | Memory retained | 1.29 MiB | 1.48 MiB | 1.08 MiB | 1.18 MiB | 1.19× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 127 ms | 128 ms | 190 ms | 192 ms | 0.671× | Loro |
| 10 | Throughput | 2,669 ops/s | 2,723 ops/s | 1,791 ops/s | 1,842 ops/s | 1.49× | Loro |
| 10 | Delivery p50 | 3.06 ms | 3.18 ms | 7.83 ms | 8.02 ms | 0.391× | Loro |
| 10 | Delivery p95 | 5.21 ms | 5.43 ms | 15.2 ms | 15.6 ms | 0.343× | Loro |
| 10 | Delivery p99 | 5.21 ms | 5.43 ms | 15.2 ms | 15.6 ms | 0.343× | Loro |
| 10 | Time to convergence | 4.97 ms | 5.2 ms | 15.2 ms | 15.6 ms | 0.327× | Loro |
| 10 | Operation p95 | 63.2 µs | 68.2 µs | 45.9 µs | 48.8 µs | 1.38× | Yjs |
| 10 | Bytes on the wire | 290 KiB | 290 KiB | 131 KiB | 131 KiB | 2.21× | Yjs |
| 10 | Peak memory | 66.8 MiB | 66.8 MiB | 56.4 MiB | 56.4 MiB | 1.18× | Yjs |
| 10 | Memory retained | 8.69 MiB | 10.9 MiB | 6.98 MiB | 8.07 MiB | 1.25× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 5.39 s | 5.44 s | 3.46 s | 3.46 s | 1.56× | Yjs |
| 50 | Throughput | 315 ops/s | 316 ops/s | 492 ops/s | 494 ops/s | 0.641× | Yjs |
| 50 | Delivery p50 | 43.5 ms | 43.7 ms | 150 ms | 153 ms | 0.289× | Loro |
| 50 | Delivery p95 | 117 ms | 120 ms | 331 ms | 334 ms | 0.354× | Loro |
| 50 | Delivery p99 | 117 ms | 120 ms | 331 ms | 334 ms | 0.354× | Loro |
| 50 | Time to convergence | 87.1 ms | 88.3 ms | 331 ms | 334 ms | 0.263× | Loro |
| 50 | Operation p95 | 63.9 µs | 65 µs | 51.2 µs | 51.5 µs | 1.25× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 2.64 MiB | 2.64 MiB | 1.87× | Yjs |
| 50 | Peak memory | 621 MiB | 621 MiB | 334 MiB | 334 MiB | 1.86× | Yjs |
| 50 | Memory retained | 196 MiB | 197 MiB | 100 MiB | 110 MiB | 1.96× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.2 ms | 42.1 ms | 28 ms | 28.7 ms | 1.01× |  |
| 2 | Throughput | 496 ops/s | 498 ops/s | 499 ops/s | 505 ops/s | 0.993× |  |
| 2 | Delivery p50 | 642 µs | 699 µs | 678 µs | 710 µs | 0.947× |  |
| 2 | Delivery p95 | 23.9 ms | 37.8 ms | 23.9 ms | 24.6 ms | 0.999× |  |
| 2 | Delivery p99 | 23.9 ms | 37.8 ms | 23.9 ms | 24.6 ms | 0.999× |  |
| 2 | Time to convergence | 23.9 ms | 37.8 ms | 23.9 ms | 24.6 ms | 0.999× |  |
| 2 | Operation p95 | 122 µs | 131 µs | 30.5 µs | 39 µs | 4× | Yjs |
| 2 | Bytes on the wire | 21.2 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.16× | Yjs |
| 2 | Peak memory | 40.5 MiB | 40.5 MiB | 37.9 MiB | 37.9 MiB | 1.07× |  |
| 2 | Memory retained | 208 KiB | 360 KiB | 152 KiB | 224 KiB | 1.37× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 39.9 ms | 40.6 ms | 54.2 ms | 58.2 ms | 0.736× | Loro |
| 10 | Throughput | 1,755 ops/s | 1,838 ops/s | 1,292 ops/s | 1,364 ops/s | 1.36× | Loro |
| 10 | Delivery p50 | 5.1 ms | 5.24 ms | 7.55 ms | 7.71 ms | 0.675× | Loro |
| 10 | Delivery p95 | 8.4 ms | 11.2 ms | 8.2 ms | 11 ms | 1.02× |  |
| 10 | Delivery p99 | 8.4 ms | 11.2 ms | 8.2 ms | 11 ms | 1.02× |  |
| 10 | Time to convergence | 8.4 ms | 11.2 ms | 7.72 ms | 7.93 ms | 1.09× |  |
| 10 | Operation p95 | 55.7 µs | 57.4 µs | 26.5 µs | 32 µs | 2.1× | Yjs |
| 10 | Bytes on the wire | 138 KiB | 138 KiB | 77.2 KiB | 77.2 KiB | 1.79× | Yjs |
| 10 | Peak memory | 47.2 MiB | 47.2 MiB | 42.2 MiB | 42.2 MiB | 1.12× | Yjs |
| 10 | Memory retained | 2.61 MiB | 3.56 MiB | 2.15 MiB | 2.63 MiB | 1.21× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 564 ms | 572 ms | 1.16 s | 1.18 s | 0.488× | Loro |
| 50 | Throughput | 620 ops/s | 628 ops/s | 302 ops/s | 305 ops/s | 2.05× | Loro |
| 50 | Delivery p50 | 69.9 ms | 77.1 ms | 163 ms | 166 ms | 0.428× | Loro |
| 50 | Delivery p95 | 105 ms | 113 ms | 168 ms | 173 ms | 0.622× | Loro |
| 50 | Delivery p99 | 105 ms | 113 ms | 168 ms | 173 ms | 0.622× | Loro |
| 50 | Time to convergence | 51 ms | 52.2 ms | 163 ms | 166 ms | 0.312× | Loro |
| 50 | Operation p95 | 34 µs | 37.6 µs | 36.6 µs | 36.7 µs | 0.929× |  |
| 50 | Bytes on the wire | 3 MiB | 3 MiB | 1.75 MiB | 1.75 MiB | 1.71× | Yjs |
| 50 | Peak memory | 196 MiB | 196 MiB | 105 MiB | 105 MiB | 1.86× | Yjs |
| 50 | Memory retained | 53.7 MiB | 59.3 MiB | 24.2 MiB | 27.9 MiB | 2.21× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.28 ms | 10.6 ms | 8.91 ms | 9.37 ms | 0.929× |  |
| 2 | Throughput | 3,142 ops/s | 3,240 ops/s | 2,918 ops/s | 3,120 ops/s | 1.08× |  |
| 2 | Delivery p50 | 584 µs | 724 µs | 647 µs | 658 µs | 0.902× |  |
| 2 | Delivery p95 | 797 µs | 950 µs | 994 µs | 1.14 ms | 0.802× | Loro |
| 2 | Delivery p99 | 797 µs | 950 µs | 994 µs | 1.14 ms | 0.802× | Loro |
| 2 | Time to convergence | 676 µs | 883 µs | 994 µs | 1.14 ms | 0.68× | Loro |
| 2 | Operation p95 | 96.3 µs | 126 µs | 64.8 µs | 70.5 µs | 1.49× | Yjs |
| 2 | Bytes on the wire | 8.53 KiB | 8.53 KiB | 3.12 KiB | 3.12 KiB | 2.73× | Yjs |
| 2 | Peak memory | 41.8 MiB | 41.8 MiB | 38.8 MiB | 38.8 MiB | 1.08× |  |
| 2 | Memory retained | 412 KiB | 432 KiB | 260 KiB | 340 KiB | 1.58× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 58 ms | 58.7 ms | 106 ms | 107 ms | 0.55× | Loro |
| 10 | Throughput | 2,240 ops/s | 2,254 ops/s | 1,232 ops/s | 1,263 ops/s | 1.82× | Loro |
| 10 | Delivery p50 | 4.32 ms | 4.33 ms | 7.86 ms | 7.93 ms | 0.55× | Loro |
| 10 | Delivery p95 | 5.27 ms | 5.38 ms | 15.2 ms | 15.8 ms | 0.347× | Loro |
| 10 | Delivery p99 | 5.27 ms | 5.38 ms | 15.2 ms | 15.8 ms | 0.347× | Loro |
| 10 | Time to convergence | 4.76 ms | 4.95 ms | 15.2 ms | 15.8 ms | 0.313× | Loro |
| 10 | Operation p95 | 102 µs | 107 µs | 67.9 µs | 72.1 µs | 1.5× | Yjs |
| 10 | Bytes on the wire | 173 KiB | 173 KiB | 58.9 KiB | 58.9 KiB | 2.93× | Yjs |
| 10 | Peak memory | 56.2 MiB | 56.2 MiB | 48.3 MiB | 48.3 MiB | 1.16× | Yjs |
| 10 | Memory retained | 6.08 MiB | 6.11 MiB | 3.55 MiB | 4.68 MiB | 1.71× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 930 ms | 940 ms | 2.21 s | 2.21 s | 0.421× | Loro |
| 50 | Throughput | 699 ops/s | 710 ops/s | 294 ops/s | 294 ops/s | 2.38× | Loro |
| 50 | Delivery p50 | 76.6 ms | 77.3 ms | 170 ms | 170 ms | 0.452× | Loro |
| 50 | Delivery p95 | 85.1 ms | 87.4 ms | 326 ms | 329 ms | 0.261× | Loro |
| 50 | Delivery p99 | 85.1 ms | 87.4 ms | 326 ms | 329 ms | 0.261× | Loro |
| 50 | Time to convergence | 76.3 ms | 87.4 ms | 326 ms | 329 ms | 0.234× | Loro |
| 50 | Operation p95 | 91.4 µs | 95.2 µs | 60.2 µs | 63.3 µs | 1.52× | Yjs |
| 50 | Bytes on the wire | 3.73 MiB | 3.73 MiB | 1.38 MiB | 1.38 MiB | 2.7× | Yjs |
| 50 | Peak memory | 369 MiB | 369 MiB | 197 MiB | 197 MiB | 1.88× | Yjs |
| 50 | Memory retained | 104 MiB | 118 MiB | 51 MiB | 59.6 MiB | 2.03× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 135 ms | 142 ms | 258 ms | 260 ms | 0.524× | Loro |
| 2 | Throughput | 4,446 ops/s | 4,550 ops/s | 2,330 ops/s | 2,348 ops/s | 1.91× | Loro |
| 2 | Delivery p50 | 756 µs | 792 µs | 1.59 ms | 1.6 ms | 0.474× | Loro |
| 2 | Delivery p95 | 916 µs | 1.02 ms | 1.94 ms | 2.03 ms | 0.473× | Loro |
| 2 | Delivery p99 | 985 µs | 1.2 ms | 2.15 ms | 2.39 ms | 0.458× | Loro |
| 2 | Delivery, first tenth of the rounds | 799 µs | 830 µs | 1.61 ms | 1.67 ms | 0.498× | Loro |
| 2 | Delivery, last tenth of the rounds | 812 µs | 836 µs | 1.63 ms | 1.66 ms | 0.498× | Loro |
| 2 | Time to convergence | 869 µs | 1.11 ms | 1.63 ms | 1.66 ms | 0.533× | Loro |
| 2 | Operation p95 | 36.9 µs | 38.6 µs | 25.1 µs | 25.8 µs | 1.47× | Yjs |
| 2 | Bytes on the wire | 149 KiB | 149 KiB | 41.3 KiB | 41.3 KiB | 3.61× | Yjs |
| 2 | Peak memory | 46.4 MiB | 46.4 MiB | 45.1 MiB | 45.1 MiB | 1.03× |  |
| 2 | Memory retained | 952 KiB | 2.59 MiB | 1.67 MiB | 1.79 MiB | 0.556× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 891 ms | 892 ms | 3.66 s | 3.67 s | 0.244× | Loro |
| 10 | Throughput | 3,365 ops/s | 3,463 ops/s | 820 ops/s | 821 ops/s | 4.1× | Loro |
| 10 | Delivery p50 | 5.27 ms | 5.38 ms | 23.6 ms | 23.7 ms | 0.223× | Loro |
| 10 | Delivery p95 | 5.86 ms | 6.28 ms | 26.7 ms | 26.7 ms | 0.22× | Loro |
| 10 | Delivery p99 | 6.64 ms | 7.88 ms | 28.2 ms | 28.2 ms | 0.236× | Loro |
| 10 | Delivery, first tenth of the rounds | 5.21 ms | 5.38 ms | 22.3 ms | 22.6 ms | 0.233× | Loro |
| 10 | Delivery, last tenth of the rounds | 5.31 ms | 5.38 ms | 24.1 ms | 24.5 ms | 0.221× | Loro |
| 10 | Time to convergence | 5.45 ms | 5.56 ms | 23.8 ms | 24.2 ms | 0.229× | Loro |
| 10 | Operation p95 | 31.5 µs | 32.5 µs | 50.4 µs | 50.5 µs | 0.625× | Loro |
| 10 | Bytes on the wire | 2.25 MiB | 2.25 MiB | 739 KiB | 739 KiB | 3.12× | Yjs |
| 10 | Peak memory | 142 MiB | 142 MiB | 149 MiB | 149 MiB | 0.956× |  |
| 10 | Memory retained | 27 MiB | 46.9 MiB | 33 MiB | 40.4 MiB | 0.816× |  |
