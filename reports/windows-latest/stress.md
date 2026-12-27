# Stress, many concurrent consumers: windows-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-27, commit `fe0a5f1`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `fe0a5f1` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 4 min 25 s |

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
| 2 | Measured time | 6.31 ms | 6.33 ms | 8.28 ms | 8.34 ms | 0.762× | Loro |
| 2 | Throughput | 3,170 ops/s | 3,222 ops/s | 2,417 ops/s | 2,457 ops/s | 1.31× | Loro |
| 2 | Delivery p50 | 1.15 ms | 1.15 ms | 1.56 ms | 1.57 ms | 0.737× | Loro |
| 2 | Delivery p95 | 1.22 ms | 1.22 ms | 1.58 ms | 1.62 ms | 0.772× | Loro |
| 2 | Delivery p99 | 1.22 ms | 1.22 ms | 1.58 ms | 1.62 ms | 0.772× | Loro |
| 2 | Time to convergence | 1.15 ms | 1.22 ms | 1.53 ms | 1.56 ms | 0.749× | Loro |
| 2 | Operation p95 | 43.3 µs | 48.4 µs | 26.6 µs | 34.1 µs | 1.63× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 39.9 MiB | 39.9 MiB | 37.5 MiB | 37.5 MiB | 1.06× |  |
| 2 | Memory retained | 76 KiB | 84 KiB | 64 KiB | 84 KiB | 1.19× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 54.4 ms | 55.9 ms | 114 ms | 117 ms | 0.478× | Loro |
| 10 | Throughput | 1,838 ops/s | 1,871 ops/s | 879 ops/s | 882 ops/s | 2.09× | Loro |
| 10 | Delivery p50 | 10.3 ms | 10.3 ms | 22.5 ms | 23.1 ms | 0.46× | Loro |
| 10 | Delivery p95 | 10.5 ms | 11.4 ms | 22.7 ms | 23.6 ms | 0.463× | Loro |
| 10 | Delivery p99 | 10.5 ms | 11.4 ms | 22.7 ms | 23.6 ms | 0.463× | Loro |
| 10 | Time to convergence | 10.4 ms | 10.5 ms | 22.2 ms | 22.4 ms | 0.47× | Loro |
| 10 | Operation p95 | 42.8 µs | 43.6 µs | 27.4 µs | 28 µs | 1.56× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 45.8 MiB | 45.8 MiB | 42.3 MiB | 42.3 MiB | 1.08× |  |
| 10 | Memory retained | 2.93 MiB | 3.15 MiB | 1.89 MiB | 2.44 MiB | 1.55× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.03 s | 1.03 s | 2.39 s | 2.39 s | 0.429× | Loro |
| 50 | Throughput | 487 ops/s | 488 ops/s | 209 ops/s | 210 ops/s | 2.33× | Loro |
| 50 | Delivery p50 | 206 ms | 209 ms | 476 ms | 479 ms | 0.434× | Loro |
| 50 | Delivery p95 | 222 ms | 224 ms | 477 ms | 489 ms | 0.466× | Loro |
| 50 | Delivery p99 | 222 ms | 224 ms | 477 ms | 489 ms | 0.466× | Loro |
| 50 | Time to convergence | 221 ms | 222 ms | 472 ms | 475 ms | 0.468× | Loro |
| 50 | Operation p95 | 39.5 µs | 42.3 µs | 45.9 µs | 51.1 µs | 0.861× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 141 MiB | 141 MiB | 104 MiB | 104 MiB | 1.36× | Yjs |
| 50 | Memory retained | 37.7 MiB | 40.2 MiB | 25.6 MiB | 28.6 MiB | 1.47× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.29 ms | 8.72 ms | 10.6 ms | 10.9 ms | 0.783× | Loro |
| 2 | Throughput | 2,896 ops/s | 2,903 ops/s | 2,269 ops/s | 2,355 ops/s | 1.28× | Loro |
| 2 | Delivery p50 | 1.1 ms | 1.14 ms | 1.61 ms | 1.63 ms | 0.685× | Loro |
| 2 | Delivery p95 | 1.63 ms | 1.63 ms | 1.75 ms | 1.84 ms | 0.933× |  |
| 2 | Delivery p99 | 1.63 ms | 1.63 ms | 1.75 ms | 1.84 ms | 0.933× |  |
| 2 | Time to convergence | 1.63 ms | 1.63 ms | 1.74 ms | 1.75 ms | 0.938× |  |
| 2 | Operation p95 | 99.5 µs | 111 µs | 65.5 µs | 66.9 µs | 1.52× | Yjs |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 41.9 MiB | 41.9 MiB | 39 MiB | 39 MiB | 1.08× |  |
| 2 | Memory retained | 412 KiB | 464 KiB | 276 KiB | 392 KiB | 1.49× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 77.2 ms | 79.9 ms | 138 ms | 145 ms | 0.562× | Loro |
| 10 | Throughput | 1,554 ops/s | 1,556 ops/s | 873 ops/s | 880 ops/s | 1.78× | Loro |
| 10 | Delivery p50 | 10.8 ms | 10.9 ms | 22 ms | 22.5 ms | 0.491× | Loro |
| 10 | Delivery p95 | 18.3 ms | 19.2 ms | 24 ms | 28.8 ms | 0.76× | Loro |
| 10 | Delivery p99 | 18.3 ms | 19.2 ms | 24 ms | 28.8 ms | 0.76× | Loro |
| 10 | Time to convergence | 18.3 ms | 19.2 ms | 24 ms | 28.8 ms | 0.76× | Loro |
| 10 | Operation p95 | 86.3 µs | 88.4 µs | 63.8 µs | 64.5 µs | 1.35× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 54.8 MiB | 54.8 MiB | 48.6 MiB | 48.6 MiB | 1.13× | Yjs |
| 10 | Memory retained | 5.46 MiB | 5.85 MiB | 3.95 MiB | 4.47 MiB | 1.38× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.51 s | 1.52 s | 3 s | 3.01 s | 0.504× | Loro |
| 50 | Throughput | 397 ops/s | 398 ops/s | 200 ops/s | 203 ops/s | 1.98× | Loro |
| 50 | Delivery p50 | 219 ms | 220 ms | 487 ms | 491 ms | 0.45× | Loro |
| 50 | Delivery p95 | 420 ms | 427 ms | 540 ms | 548 ms | 0.778× | Loro |
| 50 | Delivery p99 | 420 ms | 427 ms | 540 ms | 548 ms | 0.778× | Loro |
| 50 | Time to convergence | 420 ms | 427 ms | 540 ms | 548 ms | 0.778× | Loro |
| 50 | Operation p95 | 86.5 µs | 87.7 µs | 62.1 µs | 62.3 µs | 1.39× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 261 MiB | 261 MiB | 189 MiB | 189 MiB | 1.38× | Yjs |
| 50 | Memory retained | 73.7 MiB | 83 MiB | 50 MiB | 56 MiB | 1.47× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.23 ms | 4.31 ms | 4.1 ms | 4.3 ms | 1.03× |  |
| 2 | Throughput | 1,892 ops/s | 1,927 ops/s | 1,950 ops/s | 1,985 ops/s | 0.97× |  |
| 2 | Delivery p50 | 1.57 ms | 1.58 ms | 1.78 ms | 1.8 ms | 0.88× | Loro |
| 2 | Delivery p95 | 1.81 ms | 1.83 ms | 1.8 ms | 1.81 ms | 1× |  |
| 2 | Delivery p99 | 1.81 ms | 1.83 ms | 1.8 ms | 1.81 ms | 1× |  |
| 2 | Time to convergence | 1.57 ms | 1.58 ms | 1.78 ms | 1.8 ms | 0.88× | Loro |
| 2 | Operation p95 | 150 µs | 166 µs | 83 µs | 237 µs | 1.8× |  |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 43.6 MiB | 43.6 MiB | 41 MiB | 41 MiB | 1.06× |  |
| 2 | Memory retained | 624 KiB | 1.08 MiB | 616 KiB | 836 KiB | 1.01× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 39.7 ms | 40 ms | 51.9 ms | 52.3 ms | 0.764× | Loro |
| 10 | Throughput | 1,008 ops/s | 1,009 ops/s | 770 ops/s | 775 ops/s | 1.31× | Loro |
| 10 | Delivery p50 | 17.8 ms | 17.8 ms | 24.3 ms | 24.8 ms | 0.732× | Loro |
| 10 | Delivery p95 | 18 ms | 18.2 ms | 25 ms | 25.1 ms | 0.719× | Loro |
| 10 | Delivery p99 | 18 ms | 18.2 ms | 25 ms | 25.1 ms | 0.719× | Loro |
| 10 | Time to convergence | 17.8 ms | 18 ms | 24.3 ms | 24.8 ms | 0.734× | Loro |
| 10 | Operation p95 | 151 µs | 151 µs | 92 µs | 114 µs | 1.64× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 58.4 MiB | 58.4 MiB | 52.7 MiB | 52.7 MiB | 1.11× |  |
| 10 | Memory retained | 6.05 MiB | 6.47 MiB | 5.07 MiB | 5.39 MiB | 1.19× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 764 ms | 766 ms | 1.07 s | 1.08 s | 0.711× | Loro |
| 50 | Throughput | 262 ops/s | 265 ops/s | 186 ops/s | 187 ops/s | 1.41× | Loro |
| 50 | Delivery p50 | 333 ms | 336 ms | 526 ms | 529 ms | 0.634× | Loro |
| 50 | Delivery p95 | 410 ms | 411 ms | 532 ms | 540 ms | 0.77× | Loro |
| 50 | Delivery p99 | 410 ms | 411 ms | 532 ms | 540 ms | 0.77× | Loro |
| 50 | Time to convergence | 410 ms | 411 ms | 531 ms | 540 ms | 0.771× | Loro |
| 50 | Operation p95 | 160 µs | 160 µs | 97.1 µs | 101 µs | 1.65× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 274 MiB | 274 MiB | 212 MiB | 212 MiB | 1.3× | Yjs |
| 50 | Memory retained | 78.6 MiB | 85.3 MiB | 56.2 MiB | 62.5 MiB | 1.4× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 7.51 ms | 7.65 ms | 3.42 ms | 3.42 ms | 2.19× | Yjs |
| 2 | Throughput | 1,065 ops/s | 1,074 ops/s | 2,337 ops/s | 2,344 ops/s | 0.456× | Yjs |
| 2 | Delivery p50 | 1.35 ms | 1.35 ms | 1.61 ms | 1.61 ms | 0.839× | Loro |
| 2 | Delivery p95 | 5.82 ms | 6.01 ms | 1.7 ms | 1.71 ms | 3.42× | Yjs |
| 2 | Delivery p99 | 5.82 ms | 6.01 ms | 1.7 ms | 1.71 ms | 3.42× | Yjs |
| 2 | Time to convergence | 1.35 ms | 1.35 ms | 1.61 ms | 1.61 ms | 0.839× | Loro |
| 2 | Operation p95 | 80.6 µs | 94 µs | 20.3 µs | 49.3 µs | 3.97× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 66.1 MiB | 66.1 MiB | 60.9 MiB | 60.9 MiB | 1.08× |  |
| 2 | Memory retained | 6.43 MiB | 7 MiB | 5.38 MiB | 5.45 MiB | 1.19× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 46.4 ms | 47.4 ms | 46.2 ms | 49.3 ms | 1.01× |  |
| 10 | Throughput | 861 ops/s | 861 ops/s | 866 ops/s | 869 ops/s | 0.995× |  |
| 10 | Delivery p50 | 11.7 ms | 12.1 ms | 22.3 ms | 22.5 ms | 0.527× | Loro |
| 10 | Delivery p95 | 33.7 ms | 33.9 ms | 23.2 ms | 26.5 ms | 1.45× | Yjs |
| 10 | Delivery p99 | 33.7 ms | 33.9 ms | 23.2 ms | 26.5 ms | 1.45× | Yjs |
| 10 | Time to convergence | 11.7 ms | 12.1 ms | 22.3 ms | 22.5 ms | 0.527× | Loro |
| 10 | Operation p95 | 53 µs | 63.3 µs | 19.1 µs | 23.2 µs | 2.77× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 115 MiB | 115 MiB | 105 MiB | 105 MiB | 1.1× |  |
| 10 | Memory retained | 20.7 MiB | 21.6 MiB | 20.4 MiB | 21.3 MiB | 1.01× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 488 ms | 500 ms | 877 ms | 889 ms | 0.557× | Loro |
| 50 | Throughput | 410 ops/s | 413 ops/s | 228 ops/s | 228 ops/s | 1.8× | Loro |
| 50 | Delivery p50 | 204 ms | 206 ms | 419 ms | 419 ms | 0.487× | Loro |
| 50 | Delivery p95 | 278 ms | 289 ms | 455 ms | 467 ms | 0.61× | Loro |
| 50 | Delivery p99 | 278 ms | 289 ms | 455 ms | 467 ms | 0.61× | Loro |
| 50 | Time to convergence | 204 ms | 206 ms | 419 ms | 419 ms | 0.487× | Loro |
| 50 | Operation p95 | 44.8 µs | 45.2 µs | 19.1 µs | 21 µs | 2.35× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 379 MiB | 379 MiB | 333 MiB | 333 MiB | 1.14× | Yjs |
| 50 | Memory retained | 104 MiB | 112 MiB | 95 MiB | 97.9 MiB | 1.1× |  |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.72 ms | 2.79 ms | 4.83 ms | 4.93 ms | 0.563× | Loro |
| 2 | Throughput | 2,940 ops/s | 2,960 ops/s | 1,657 ops/s | 1,665 ops/s | 1.77× | Loro |
| 2 | Delivery p50 | 1.15 ms | 1.17 ms | 1.83 ms | 1.87 ms | 0.629× | Loro |
| 2 | Delivery p95 | 1.25 ms | 1.26 ms | 1.85 ms | 1.93 ms | 0.678× | Loro |
| 2 | Delivery p99 | 1.25 ms | 1.26 ms | 1.85 ms | 1.93 ms | 0.678× | Loro |
| 2 | Time to convergence | 1.15 ms | 1.17 ms | 1.83 ms | 1.87 ms | 0.629× | Loro |
| 2 | Operation p95 | 78.3 µs | 128 µs | 168 µs | 194 µs | 0.467× | Loro |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 42.9 MiB | 42.9 MiB | 40.9 MiB | 40.9 MiB | 1.05× |  |
| 2 | Memory retained | 540 KiB | 1.2 MiB | 636 KiB | 840 KiB | 0.849× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 21.2 ms | 21.7 ms | – | – | – |  |
| 10 | Throughput | 1,887 ops/s | 1,890 ops/s | – | – | – |  |
| 10 | Delivery p50 | 9.89 ms | 10 ms | – | – | – |  |
| 10 | Delivery p95 | 10.1 ms | 10.4 ms | – | – | – |  |
| 10 | Delivery p99 | 10.1 ms | 10.4 ms | – | – | – |  |
| 10 | Time to convergence | 9.89 ms | 10 ms | – | – | – |  |
| 10 | Operation p95 | 43 µs | 46.4 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 51.4 MiB | 51.4 MiB | – | – | – |  |
| 10 | Memory retained | 3.72 MiB | 4.42 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 354 ms | 366 ms | – | – | – |  |
| 50 | Throughput | 565 ops/s | 566 ops/s | – | – | – |  |
| 50 | Delivery p50 | 158 ms | 167 ms | – | – | – |  |
| 50 | Delivery p95 | 192 ms | 193 ms | – | – | – |  |
| 50 | Delivery p99 | 192 ms | 193 ms | – | – | – |  |
| 50 | Time to convergence | 192 ms | 193 ms | – | – | – |  |
| 50 | Operation p95 | 42.1 µs | 44.2 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 118 MiB | 118 MiB | – | – | – |  |
| 50 | Memory retained | 26.2 MiB | 31.9 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 11.1 ms | 11.2 ms | 11.2 ms | 11.2 ms | 0.995× |  |
| 2 | Throughput | 2,158 ops/s | 2,158 ops/s | 2,146 ops/s | 2,147 ops/s | 1.01× |  |
| 2 | Delivery p50 | 862 µs | 901 µs | 932 µs | 940 µs | 0.925× |  |
| 2 | Delivery p95 | 1.09 ms | 1.09 ms | 1.57 ms | 1.57 ms | 0.695× | Loro |
| 2 | Delivery p99 | 1.09 ms | 1.09 ms | 1.57 ms | 1.57 ms | 0.695× | Loro |
| 2 | Time to convergence | 1.07 ms | 1.09 ms | 1.57 ms | 1.57 ms | 0.684× | Loro |
| 2 | Operation p95 | 123 µs | 127 µs | 76.7 µs | 77.2 µs | 1.6× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 42.8 MiB | 42.8 MiB | 39.1 MiB | 39.1 MiB | 1.09× |  |
| 2 | Memory retained | 412 KiB | 616 KiB | 344 KiB | 448 KiB | 1.2× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 116 ms | 117 ms | 140 ms | 143 ms | 0.828× | Loro |
| 10 | Throughput | 1,037 ops/s | 1,040 ops/s | 858 ops/s | 898 ops/s | 1.21× | Loro |
| 10 | Delivery p50 | 9.8 ms | 10.1 ms | 11.8 ms | 11.9 ms | 0.832× | Loro |
| 10 | Delivery p95 | 11.9 ms | 12.3 ms | 22.3 ms | 25.9 ms | 0.532× | Loro |
| 10 | Delivery p99 | 11.9 ms | 12.3 ms | 22.3 ms | 25.9 ms | 0.532× | Loro |
| 10 | Time to convergence | 11.9 ms | 12.3 ms | 22.3 ms | 25.9 ms | 0.532× | Loro |
| 10 | Operation p95 | 146 µs | 146 µs | 82.2 µs | 91.2 µs | 1.77× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 59.5 MiB | 59.5 MiB | 49.5 MiB | 49.5 MiB | 1.2× | Yjs |
| 10 | Memory retained | 6.8 MiB | 7.69 MiB | 4.19 MiB | 4.95 MiB | 1.62× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.38 s | 2.38 s | 2.74 s | 2.76 s | 0.868× | Loro |
| 50 | Throughput | 252 ops/s | 253 ops/s | 219 ops/s | 219 ops/s | 1.15× | Loro |
| 50 | Delivery p50 | 216 ms | 216 ms | 224 ms | 228 ms | 0.965× |  |
| 50 | Delivery p95 | 295 ms | 295 ms | 486 ms | 493 ms | 0.607× | Loro |
| 50 | Delivery p99 | 295 ms | 295 ms | 486 ms | 493 ms | 0.607× | Loro |
| 50 | Time to convergence | 295 ms | 295 ms | 486 ms | 493 ms | 0.607× | Loro |
| 50 | Operation p95 | 145 µs | 150 µs | 79.4 µs | 92.4 µs | 1.83× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 372 MiB | 372 MiB | 213 MiB | 213 MiB | 1.74× | Yjs |
| 50 | Memory retained | 112 MiB | 116 MiB | 56.8 MiB | 65.1 MiB | 1.97× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 15.6 ms | 15.7 ms | – | – | – |  |
| 2 | Throughput | 2,301 ops/s | 2,313 ops/s | – | – | – |  |
| 2 | Delivery p50 | 763 µs | 781 µs | – | – | – |  |
| 2 | Delivery p95 | 1.12 ms | 1.19 ms | – | – | – |  |
| 2 | Delivery p99 | 1.12 ms | 1.19 ms | – | – | – |  |
| 2 | Time to convergence | 1.12 ms | 1.19 ms | – | – | – |  |
| 2 | Operation p95 | 131 µs | 131 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 42.8 MiB | 42.8 MiB | – | – | – |  |
| 2 | Memory retained | 480 KiB | 536 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 155 ms | 157 ms | – | – | – |  |
| 10 | Throughput | 1,160 ops/s | 1,160 ops/s | – | – | – |  |
| 10 | Delivery p50 | 8.63 ms | 8.68 ms | – | – | – |  |
| 10 | Delivery p95 | 13.3 ms | 14 ms | – | – | – |  |
| 10 | Delivery p99 | 13.3 ms | 14 ms | – | – | – |  |
| 10 | Time to convergence | 13.3 ms | 14 ms | – | – | – |  |
| 10 | Operation p95 | 115 µs | 117 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 61.2 MiB | 61.2 MiB | – | – | – |  |
| 10 | Memory retained | 7.55 MiB | 8.52 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 3.31 s | 3.32 s | – | – | – |  |
| 50 | Throughput | 272 ops/s | 274 ops/s | – | – | – |  |
| 50 | Delivery p50 | 189 ms | 191 ms | – | – | – |  |
| 50 | Delivery p95 | 348 ms | 353 ms | – | – | – |  |
| 50 | Delivery p99 | 348 ms | 353 ms | – | – | – |  |
| 50 | Time to convergence | 348 ms | 353 ms | – | – | – |  |
| 50 | Operation p95 | 112 µs | 113 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 362 MiB | 362 MiB | – | – | – |  |
| 50 | Memory retained | 100 MiB | 119 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 25.1 ms | 25.2 ms | 30.1 ms | 31.9 ms | 0.833× | Loro |
| 2 | Throughput | 2,713 ops/s | 2,714 ops/s | 2,259 ops/s | 2,295 ops/s | 1.2× | Loro |
| 2 | Delivery p50 | 1.02 ms | 1.03 ms | 968 µs | 978 µs | 1.06× |  |
| 2 | Delivery p95 | 1.3 ms | 1.31 ms | 1.82 ms | 2.8 ms | 0.717× | Loro |
| 2 | Delivery p99 | 1.3 ms | 1.31 ms | 1.82 ms | 2.8 ms | 0.717× | Loro |
| 2 | Time to convergence | 1.13 ms | 1.13 ms | 1.65 ms | 2.43 ms | 0.682× | Loro |
| 2 | Operation p95 | 108 µs | 120 µs | 74.7 µs | 75 µs | 1.45× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 43.5 MiB | 43.5 MiB | 40.2 MiB | 40.2 MiB | 1.08× |  |
| 2 | Memory retained | 1.26 MiB | 1.3 MiB | 1.07 MiB | 1.16 MiB | 1.18× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 212 ms | 216 ms | 269 ms | 272 ms | 0.788× | Loro |
| 10 | Throughput | 1,603 ops/s | 1,603 ops/s | 1,263 ops/s | 1,267 ops/s | 1.27× | Loro |
| 10 | Delivery p50 | 6.61 ms | 6.86 ms | 11.8 ms | 11.8 ms | 0.562× | Loro |
| 10 | Delivery p95 | 13.4 ms | 13.6 ms | 23 ms | 23.7 ms | 0.582× | Loro |
| 10 | Delivery p99 | 13.4 ms | 13.6 ms | 23 ms | 23.7 ms | 0.582× | Loro |
| 10 | Time to convergence | 13.3 ms | 13.4 ms | 22.3 ms | 23 ms | 0.599× | Loro |
| 10 | Operation p95 | 92.8 µs | 92.9 µs | 60.3 µs | 62 µs | 1.54× | Yjs |
| 10 | Bytes on the wire | 344 KiB | 344 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 68.7 MiB | 68.7 MiB | 56.7 MiB | 56.7 MiB | 1.21× | Yjs |
| 10 | Memory retained | 9.47 MiB | 11.8 MiB | 7.21 MiB | 8.03 MiB | 1.31× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 6.57 s | 7.39 s | 5.23 s | 5.47 s | 1.26× | Yjs |
| 50 | Throughput | 259 ops/s | 271 ops/s | 325 ops/s | 327 ops/s | 0.796× | Yjs |
| 50 | Delivery p50 | 136 ms | 146 ms | 235 ms | 238 ms | 0.58× | Loro |
| 50 | Delivery p95 | 301 ms | 317 ms | 544 ms | 557 ms | 0.552× | Loro |
| 50 | Delivery p99 | 301 ms | 317 ms | 544 ms | 557 ms | 0.552× | Loro |
| 50 | Time to convergence | 301 ms | 317 ms | 544 ms | 557 ms | 0.552× | Loro |
| 50 | Operation p95 | 95.9 µs | 105 µs | 67.9 µs | 68.5 µs | 1.41× | Yjs |
| 50 | Bytes on the wire | 6.87 MiB | 6.87 MiB | 2.64 MiB | 2.64 MiB | 2.6× | Yjs |
| 50 | Peak memory | 517 MiB | 517 MiB | 334 MiB | 334 MiB | 1.55× | Yjs |
| 50 | Memory retained | 156 MiB | 180 MiB | 100 MiB | 110 MiB | 1.56× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 29.5 ms | 29.6 ms | 27.9 ms | 40.4 ms | 1.06× |  |
| 2 | Throughput | 474 ops/s | 487 ops/s | 502 ops/s | 511 ops/s | 0.945× |  |
| 2 | Delivery p50 | 743 µs | 746 µs | 899 µs | 916 µs | 0.826× | Loro |
| 2 | Delivery p95 | 24.6 ms | 24.7 ms | 22.4 ms | 34.6 ms | 1.1× |  |
| 2 | Delivery p99 | 24.6 ms | 24.7 ms | 22.4 ms | 34.6 ms | 1.1× |  |
| 2 | Time to convergence | 24.6 ms | 24.7 ms | 22.4 ms | 34.6 ms | 1.1× |  |
| 2 | Operation p95 | 55 µs | 75.3 µs | 32.4 µs | 36.3 µs | 1.7× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 40.3 MiB | 40.3 MiB | 37.9 MiB | 37.9 MiB | 1.06× |  |
| 2 | Memory retained | 164 KiB | 196 KiB | 160 KiB | 192 KiB | 1.02× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 61.6 ms | 67.3 ms | 95.2 ms | 98.6 ms | 0.648× | Loro |
| 10 | Throughput | 1,136 ops/s | 1,165 ops/s | 736 ops/s | 746 ops/s | 1.54× | Loro |
| 10 | Delivery p50 | 7.84 ms | 8.11 ms | 11.5 ms | 11.5 ms | 0.683× | Loro |
| 10 | Delivery p95 | 11.5 ms | 11.9 ms | 25 ms | 28.6 ms | 0.461× | Loro |
| 10 | Delivery p99 | 11.5 ms | 11.9 ms | 25 ms | 28.6 ms | 0.461× | Loro |
| 10 | Time to convergence | 7.65 ms | 8.02 ms | 25 ms | 28.6 ms | 0.306× | Loro |
| 10 | Operation p95 | 52.3 µs | 61 µs | 32.2 µs | 39.7 µs | 1.62× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 47.2 MiB | 47.2 MiB | 42.2 MiB | 42.2 MiB | 1.12× | Yjs |
| 10 | Memory retained | 2.53 MiB | 3.48 MiB | 2.29 MiB | 2.45 MiB | 1.11× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.33 s | 2.46 s | 1.71 s | 1.76 s | 1.36× | Yjs |
| 50 | Throughput | 150 ops/s | 150 ops/s | 204 ops/s | 207 ops/s | 0.736× | Yjs |
| 50 | Delivery p50 | 343 ms | 352 ms | 242 ms | 245 ms | 1.42× | Yjs |
| 50 | Delivery p95 | 516 ms | 546 ms | 250 ms | 266 ms | 2.07× | Yjs |
| 50 | Delivery p99 | 516 ms | 546 ms | 250 ms | 266 ms | 2.07× | Yjs |
| 50 | Time to convergence | 516 ms | 546 ms | 238 ms | 256 ms | 2.16× | Yjs |
| 50 | Operation p95 | 64.4 µs | 67.2 µs | 38.2 µs | 39.1 µs | 1.69× | Yjs |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 177 MiB | 177 MiB | 105 MiB | 105 MiB | 1.68× | Yjs |
| 50 | Memory retained | 45.6 MiB | 55.9 MiB | 24.5 MiB | 28.1 MiB | 1.86× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 14.5 ms | 16.8 ms | 12.3 ms | 12.3 ms | 1.18× |  |
| 2 | Throughput | 1,791 ops/s | 2,142 ops/s | 2,108 ops/s | 2,135 ops/s | 0.849× |  |
| 2 | Delivery p50 | 1.02 ms | 1.03 ms | 895 µs | 903 µs | 1.14× |  |
| 2 | Delivery p95 | 1.61 ms | 3.09 ms | 1.57 ms | 1.57 ms | 1.03× |  |
| 2 | Delivery p99 | 1.61 ms | 3.09 ms | 1.57 ms | 1.57 ms | 1.03× |  |
| 2 | Time to convergence | 1.61 ms | 1.67 ms | 1.57 ms | 1.57 ms | 1.03× |  |
| 2 | Operation p95 | 150 µs | 153 µs | 74.5 µs | 74.9 µs | 2.02× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 41.9 MiB | 41.9 MiB | 38.7 MiB | 38.7 MiB | 1.08× |  |
| 2 | Memory retained | 276 KiB | 504 KiB | 276 KiB | 292 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 109 ms | 111 ms | 175 ms | 182 ms | 0.626× | Loro |
| 10 | Throughput | 1,190 ops/s | 1,240 ops/s | 744 ops/s | 766 ops/s | 1.6× | Loro |
| 10 | Delivery p50 | 7.91 ms | 8.16 ms | 13.1 ms | 13.4 ms | 0.605× | Loro |
| 10 | Delivery p95 | 13.5 ms | 16.3 ms | 24.5 ms | 31.3 ms | 0.55× | Loro |
| 10 | Delivery p99 | 13.5 ms | 16.3 ms | 24.5 ms | 31.3 ms | 0.55× | Loro |
| 10 | Time to convergence | 13.5 ms | 16.3 ms | 24.5 ms | 31.3 ms | 0.55× | Loro |
| 10 | Operation p95 | 115 µs | 158 µs | 99.4 µs | 105 µs | 1.15× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 54 MiB | 54 MiB | 48.8 MiB | 48.8 MiB | 1.11× |  |
| 10 | Memory retained | 4.69 MiB | 5.98 MiB | 3.66 MiB | 4.58 MiB | 1.28× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.19 s | 2.44 s | 3.74 s | 3.75 s | 0.584× | Loro |
| 50 | Throughput | 297 ops/s | 303 ops/s | 174 ops/s | 181 ops/s | 1.71× | Loro |
| 50 | Delivery p50 | 160 ms | 173 ms | 292 ms | 296 ms | 0.55× | Loro |
| 50 | Delivery p95 | 379 ms | 403 ms | 546 ms | 564 ms | 0.694× | Loro |
| 50 | Delivery p99 | 379 ms | 403 ms | 546 ms | 564 ms | 0.694× | Loro |
| 50 | Time to convergence | 379 ms | 403 ms | 546 ms | 564 ms | 0.694× | Loro |
| 50 | Operation p95 | 154 µs | 163 µs | 78.8 µs | 100 µs | 1.96× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 289 MiB | 289 MiB | 196 MiB | 196 MiB | 1.47× | Yjs |
| 50 | Memory retained | 88.6 MiB | 95.5 MiB | 50.7 MiB | 59.6 MiB | 1.75× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 213 ms | 224 ms | 380 ms | 422 ms | 0.561× | Loro |
| 2 | Throughput | 2,811 ops/s | 2,854 ops/s | 1,577 ops/s | 1,631 ops/s | 1.78× | Loro |
| 2 | Delivery p50 | 1.21 ms | 1.25 ms | 2.26 ms | 2.54 ms | 0.536× | Loro |
| 2 | Delivery p95 | 1.67 ms | 1.84 ms | 3.24 ms | 3.68 ms | 0.516× | Loro |
| 2 | Delivery p99 | 1.9 ms | 1.93 ms | 3.8 ms | 4.59 ms | 0.501× | Loro |
| 2 | Delivery, first tenth of the rounds | 1.29 ms | 1.47 ms | 2.46 ms | 2.91 ms | 0.525× | Loro |
| 2 | Delivery, last tenth of the rounds | 1.24 ms | 1.49 ms | 2.16 ms | 2.17 ms | 0.573× | Loro |
| 2 | Time to convergence | 1.7 ms | 1.81 ms | 2.21 ms | 2.38 ms | 0.768× | Loro |
| 2 | Operation p95 | 43.5 µs | 49.3 µs | 41.7 µs | 48.8 µs | 1.04× |  |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 46.7 MiB | 46.7 MiB | 45.2 MiB | 45.2 MiB | 1.03× |  |
| 2 | Memory retained | 1.07 MiB | 2.19 MiB | 1.64 MiB | 1.81 MiB | 0.655× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 3.64 s | 3.65 s | 5.27 s | 5.29 s | 0.69× | Loro |
| 10 | Throughput | 825 ops/s | 826 ops/s | 569 ops/s | 571 ops/s | 1.45× | Loro |
| 10 | Delivery p50 | 23.3 ms | 23.4 ms | 34 ms | 34 ms | 0.684× | Loro |
| 10 | Delivery p95 | 33.2 ms | 33.2 ms | 38.9 ms | 39.2 ms | 0.852× | Loro |
| 10 | Delivery p99 | 34.4 ms | 36 ms | 43 ms | 45.3 ms | 0.8× | Loro |
| 10 | Delivery, first tenth of the rounds | 14.1 ms | 14.1 ms | 33.8 ms | 35 ms | 0.416× | Loro |
| 10 | Delivery, last tenth of the rounds | 33.1 ms | 33.2 ms | 34 ms | 34.9 ms | 0.972× |  |
| 10 | Time to convergence | 33.8 ms | 33.9 ms | 34.3 ms | 34.4 ms | 0.985× |  |
| 10 | Operation p95 | 39 µs | 39.1 µs | 55.2 µs | 58.6 µs | 0.707× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 146 MiB | 146 MiB | 149 MiB | 149 MiB | 0.982× |  |
| 10 | Memory retained | 30.4 MiB | 44.2 MiB | 33.4 MiB | 39.8 MiB | 0.911× |  |
