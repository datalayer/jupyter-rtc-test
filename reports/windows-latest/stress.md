# Stress, many concurrent consumers: windows-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `7b5f0f2`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `7b5f0f2` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 4 min 4 s |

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
| 2 | Measured time | 4.73 ms | 5 ms | 6.07 ms | 6.1 ms | 0.78× | Loro |
| 2 | Throughput | 4,226 ops/s | 4,248 ops/s | 3,296 ops/s | 3,323 ops/s | 1.28× | Loro |
| 2 | Delivery p50 | 895 µs | 900 µs | 1.13 ms | 1.16 ms | 0.791× | Loro |
| 2 | Delivery p95 | 913 µs | 963 µs | 1.22 ms | 1.23 ms | 0.751× | Loro |
| 2 | Delivery p99 | 913 µs | 963 µs | 1.22 ms | 1.23 ms | 0.751× | Loro |
| 2 | Time to convergence | 808 µs | 871 µs | 1.13 ms | 1.23 ms | 0.713× | Loro |
| 2 | Operation p95 | 41.1 µs | 54.9 µs | 27.1 µs | 57.7 µs | 1.52× |  |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 39.9 MiB | 39.9 MiB | 37.6 MiB | 37.6 MiB | 1.06× |  |
| 2 | Memory retained | 68 KiB | 96 KiB | 80 KiB | 104 KiB | 0.85× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 47.1 ms | 48.1 ms | 77.2 ms | 77.9 ms | 0.611× | Loro |
| 10 | Throughput | 2,122 ops/s | 2,130 ops/s | 1,296 ops/s | 1,309 ops/s | 1.64× | Loro |
| 10 | Delivery p50 | 9.11 ms | 9.16 ms | 15.2 ms | 15.3 ms | 0.601× | Loro |
| 10 | Delivery p95 | 9.29 ms | 10.3 ms | 15.3 ms | 15.4 ms | 0.605× | Loro |
| 10 | Delivery p99 | 9.29 ms | 10.3 ms | 15.3 ms | 15.4 ms | 0.605× | Loro |
| 10 | Time to convergence | 9.14 ms | 9.16 ms | 15.1 ms | 15.2 ms | 0.605× | Loro |
| 10 | Operation p95 | 42 µs | 43.9 µs | 25 µs | 25.6 µs | 1.68× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 45.7 MiB | 45.7 MiB | 42.1 MiB | 42.1 MiB | 1.09× |  |
| 10 | Memory retained | 2.8 MiB | 3.14 MiB | 1.88 MiB | 2.46 MiB | 1.49× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 971 ms | 977 ms | 1.72 s | 1.73 s | 0.565× | Loro |
| 50 | Throughput | 515 ops/s | 516 ops/s | 291 ops/s | 291 ops/s | 1.77× | Loro |
| 50 | Delivery p50 | 203 ms | 204 ms | 342 ms | 343 ms | 0.594× | Loro |
| 50 | Delivery p95 | 214 ms | 219 ms | 345 ms | 346 ms | 0.62× | Loro |
| 50 | Delivery p99 | 214 ms | 219 ms | 345 ms | 346 ms | 0.62× | Loro |
| 50 | Time to convergence | 214 ms | 219 ms | 344 ms | 345 ms | 0.623× | Loro |
| 50 | Operation p95 | 26.2 µs | 31 µs | 64.1 µs | 65.2 µs | 0.409× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 137 MiB | 137 MiB | 104 MiB | 104 MiB | 1.32× | Yjs |
| 50 | Memory retained | 36.7 MiB | 40.5 MiB | 25.7 MiB | 28.3 MiB | 1.43× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 7.04 ms | 7.12 ms | 7.58 ms | 7.59 ms | 0.929× |  |
| 2 | Throughput | 3,408 ops/s | 3,461 ops/s | 3,165 ops/s | 3,278 ops/s | 1.08× |  |
| 2 | Delivery p50 | 881 µs | 892 µs | 1.14 ms | 1.14 ms | 0.772× | Loro |
| 2 | Delivery p95 | 1.54 ms | 1.63 ms | 1.28 ms | 1.29 ms | 1.21× | Yjs |
| 2 | Delivery p99 | 1.54 ms | 1.63 ms | 1.28 ms | 1.29 ms | 1.21× | Yjs |
| 2 | Time to convergence | 1.54 ms | 1.63 ms | 1.28 ms | 1.29 ms | 1.21× | Yjs |
| 2 | Operation p95 | 83.1 µs | 107 µs | 55.7 µs | 81.8 µs | 1.49× |  |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 42.2 MiB | 42.2 MiB | 38.9 MiB | 38.9 MiB | 1.08× |  |
| 2 | Memory retained | 396 KiB | 424 KiB | 284 KiB | 384 KiB | 1.39× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 70.5 ms | 73.5 ms | 97.2 ms | 100 ms | 0.725× | Loro |
| 10 | Throughput | 1,701 ops/s | 1,720 ops/s | 1,234 ops/s | 1,252 ops/s | 1.38× | Loro |
| 10 | Delivery p50 | 9.66 ms | 9.66 ms | 15.3 ms | 15.5 ms | 0.633× | Loro |
| 10 | Delivery p95 | 18.1 ms | 18.4 ms | 18.1 ms | 18.1 ms | 0.998× |  |
| 10 | Delivery p99 | 18.1 ms | 18.4 ms | 18.1 ms | 18.1 ms | 0.998× |  |
| 10 | Time to convergence | 18.1 ms | 18.4 ms | 18.1 ms | 18.1 ms | 0.998× |  |
| 10 | Operation p95 | 64.6 µs | 70.8 µs | 46.4 µs | 50.1 µs | 1.39× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 54.7 MiB | 54.7 MiB | 48.6 MiB | 48.6 MiB | 1.13× | Yjs |
| 10 | Memory retained | 5.25 MiB | 5.6 MiB | 3.77 MiB | 4.36 MiB | 1.39× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.44 s | 1.44 s | 2.15 s | 2.15 s | 0.669× | Loro |
| 50 | Throughput | 417 ops/s | 420 ops/s | 279 ops/s | 282 ops/s | 1.49× | Loro |
| 50 | Delivery p50 | 203 ms | 205 ms | 346 ms | 346 ms | 0.588× | Loro |
| 50 | Delivery p95 | 415 ms | 416 ms | 401 ms | 410 ms | 1.04× |  |
| 50 | Delivery p99 | 415 ms | 416 ms | 401 ms | 410 ms | 1.04× |  |
| 50 | Time to convergence | 415 ms | 416 ms | 401 ms | 410 ms | 1.04× |  |
| 50 | Operation p95 | 64 µs | 64.6 µs | 48.7 µs | 48.8 µs | 1.31× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 256 MiB | 256 MiB | 189 MiB | 189 MiB | 1.35× | Yjs |
| 50 | Memory retained | 73.9 MiB | 78.1 MiB | 50.2 MiB | 55.9 MiB | 1.47× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.97 ms | 4.26 ms | 3.05 ms | 3.23 ms | 1.3× | Yjs |
| 2 | Throughput | 2,017 ops/s | 2,048 ops/s | 2,621 ops/s | 2,673 ops/s | 0.77× | Yjs |
| 2 | Delivery p50 | 1.45 ms | 1.51 ms | 1.31 ms | 1.33 ms | 1.1× |  |
| 2 | Delivery p95 | 1.81 ms | 1.96 ms | 1.32 ms | 1.39 ms | 1.37× | Yjs |
| 2 | Delivery p99 | 1.81 ms | 1.96 ms | 1.32 ms | 1.39 ms | 1.37× | Yjs |
| 2 | Time to convergence | 1.45 ms | 1.51 ms | 1.31 ms | 1.33 ms | 1.1× |  |
| 2 | Operation p95 | 195 µs | 210 µs | 87.7 µs | 101 µs | 2.22× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 44 MiB | 44 MiB | 40.7 MiB | 40.7 MiB | 1.08× |  |
| 2 | Memory retained | 800 KiB | 1.12 MiB | 696 KiB | 792 KiB | 1.15× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 38.4 ms | 38.5 ms | 37.5 ms | 43.2 ms | 1.02× |  |
| 10 | Throughput | 1,043 ops/s | 1,063 ops/s | 1,066 ops/s | 1,076 ops/s | 0.978× |  |
| 10 | Delivery p50 | 17.5 ms | 17.6 ms | 17.7 ms | 20 ms | 0.987× |  |
| 10 | Delivery p95 | 17.7 ms | 17.8 ms | 17.8 ms | 20.7 ms | 0.998× |  |
| 10 | Delivery p99 | 17.7 ms | 17.8 ms | 17.8 ms | 20.7 ms | 0.998× |  |
| 10 | Time to convergence | 17.5 ms | 17.6 ms | 17.8 ms | 20 ms | 0.983× |  |
| 10 | Operation p95 | 135 µs | 148 µs | 86.4 µs | 104 µs | 1.56× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 58.8 MiB | 58.8 MiB | 52.9 MiB | 52.9 MiB | 1.11× | Yjs |
| 10 | Memory retained | 6.57 MiB | 6.92 MiB | 5.41 MiB | 5.42 MiB | 1.21× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 765 ms | 765 ms | 799 ms | 825 ms | 0.957× |  |
| 50 | Throughput | 261 ops/s | 264 ops/s | 250 ops/s | 252 ops/s | 1.04× |  |
| 50 | Delivery p50 | 333 ms | 342 ms | 389 ms | 404 ms | 0.857× | Loro |
| 50 | Delivery p95 | 409 ms | 416 ms | 399 ms | 410 ms | 1.02× |  |
| 50 | Delivery p99 | 409 ms | 416 ms | 399 ms | 410 ms | 1.02× |  |
| 50 | Time to convergence | 409 ms | 416 ms | 399 ms | 410 ms | 1.02× |  |
| 50 | Operation p95 | 138 µs | 147 µs | 72.5 µs | 77.5 µs | 1.9× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 276 MiB | 276 MiB | 213 MiB | 213 MiB | 1.3× | Yjs |
| 50 | Memory retained | 78.9 MiB | 87.8 MiB | 56.2 MiB | 62.8 MiB | 1.4× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 7.89 ms | 8.24 ms | 2.87 ms | 2.9 ms | 2.75× | Yjs |
| 2 | Throughput | 1,014 ops/s | 1,015 ops/s | 2,790 ops/s | 2,858 ops/s | 0.363× | Yjs |
| 2 | Delivery p50 | 1.44 ms | 1.45 ms | 1.31 ms | 1.33 ms | 1.1× |  |
| 2 | Delivery p95 | 6.21 ms | 6.44 ms | 1.43 ms | 1.48 ms | 4.36× | Yjs |
| 2 | Delivery p99 | 6.21 ms | 6.44 ms | 1.43 ms | 1.48 ms | 4.36× | Yjs |
| 2 | Time to convergence | 1.44 ms | 1.45 ms | 1.31 ms | 1.33 ms | 1.1× |  |
| 2 | Operation p95 | 110 µs | 135 µs | 26.4 µs | 27.6 µs | 4.16× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 66.3 MiB | 66.3 MiB | 60.7 MiB | 60.7 MiB | 1.09× |  |
| 2 | Memory retained | 6.62 MiB | 6.81 MiB | 5.33 MiB | 5.39 MiB | 1.24× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 53.8 ms | 66.9 ms | 47.2 ms | 49.5 ms | 1.14× | Yjs |
| 10 | Throughput | 744 ops/s | 753 ops/s | 847 ops/s | 1,187 ops/s | 0.878× | Yjs |
| 10 | Delivery p50 | 13.6 ms | 15.6 ms | 22.8 ms | 23.2 ms | 0.597× | Loro |
| 10 | Delivery p95 | 39.5 ms | 49.2 ms | 23.8 ms | 25.6 ms | 1.66× | Yjs |
| 10 | Delivery p99 | 39.5 ms | 49.2 ms | 23.8 ms | 25.6 ms | 1.66× | Yjs |
| 10 | Time to convergence | 13.6 ms | 15.6 ms | 22.8 ms | 25.6 ms | 0.597× | Loro |
| 10 | Operation p95 | 84.5 µs | 94.6 µs | 18.9 µs | 28.8 µs | 4.47× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 116 MiB | 116 MiB | 105 MiB | 105 MiB | 1.1× |  |
| 10 | Memory retained | 20.5 MiB | 21.9 MiB | 20.8 MiB | 21.7 MiB | 0.988× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 522 ms | 535 ms | 718 ms | 751 ms | 0.727× | Loro |
| 50 | Throughput | 383 ops/s | 395 ops/s | 279 ops/s | 288 ops/s | 1.38× | Loro |
| 50 | Delivery p50 | 223 ms | 228 ms | 349 ms | 355 ms | 0.639× | Loro |
| 50 | Delivery p95 | 296 ms | 306 ms | 366 ms | 393 ms | 0.809× | Loro |
| 50 | Delivery p99 | 296 ms | 306 ms | 366 ms | 393 ms | 0.809× | Loro |
| 50 | Time to convergence | 223 ms | 228 ms | 349 ms | 355 ms | 0.639× | Loro |
| 50 | Operation p95 | 57.8 µs | 81 µs | 17 µs | 17 µs | 3.4× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 378 MiB | 378 MiB | 333 MiB | 333 MiB | 1.14× | Yjs |
| 50 | Memory retained | 106 MiB | 110 MiB | 95.1 MiB | 97.7 MiB | 1.12× |  |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.03 ms | 3.18 ms | 3.8 ms | 6.14 ms | 0.798× | Loro |
| 2 | Throughput | 2,638 ops/s | 3,199 ops/s | 2,105 ops/s | 2,122 ops/s | 1.25× | Loro |
| 2 | Delivery p50 | 1.23 ms | 1.32 ms | 1.35 ms | 2.21 ms | 0.917× |  |
| 2 | Delivery p95 | 1.45 ms | 1.5 ms | 1.44 ms | 2.4 ms | 1× |  |
| 2 | Delivery p99 | 1.45 ms | 1.5 ms | 1.44 ms | 2.4 ms | 1× |  |
| 2 | Time to convergence | 1.23 ms | 1.32 ms | 1.35 ms | 2.21 ms | 0.917× |  |
| 2 | Operation p95 | 120 µs | 126 µs | 179 µs | 248 µs | 0.671× | Loro |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 42.7 MiB | 42.7 MiB | 40.7 MiB | 40.7 MiB | 1.05× |  |
| 2 | Memory retained | 624 KiB | 1.05 MiB | 640 KiB | 764 KiB | 0.975× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 23.8 ms | 26.1 ms | – | – | – |  |
| 10 | Throughput | 1,680 ops/s | 1,846 ops/s | – | – | – |  |
| 10 | Delivery p50 | 10.2 ms | 11.1 ms | – | – | – |  |
| 10 | Delivery p95 | 12.7 ms | 13.6 ms | – | – | – |  |
| 10 | Delivery p99 | 12.7 ms | 13.6 ms | – | – | – |  |
| 10 | Time to convergence | 11.1 ms | 12.7 ms | – | – | – |  |
| 10 | Operation p95 | 57.4 µs | 91.6 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 51.7 MiB | 51.7 MiB | – | – | – |  |
| 10 | Memory retained | 3.88 MiB | 4.06 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 383 ms | 469 ms | – | – | – |  |
| 50 | Throughput | 522 ops/s | 557 ops/s | – | – | – |  |
| 50 | Delivery p50 | 182 ms | 182 ms | – | – | – |  |
| 50 | Delivery p95 | 197 ms | 282 ms | – | – | – |  |
| 50 | Delivery p99 | 197 ms | 282 ms | – | – | – |  |
| 50 | Time to convergence | 197 ms | 282 ms | – | – | – |  |
| 50 | Operation p95 | 31.7 µs | 40 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 120 MiB | 120 MiB | – | – | – |  |
| 50 | Memory retained | 27.6 MiB | 32.9 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 10.3 ms | 10.6 ms | 8.73 ms | 10.3 ms | 1.18× |  |
| 2 | Throughput | 2,328 ops/s | 2,344 ops/s | 2,748 ops/s | 2,809 ops/s | 0.847× |  |
| 2 | Delivery p50 | 813 µs | 828 µs | 715 µs | 941 µs | 1.14× |  |
| 2 | Delivery p95 | 1.06 ms | 1.27 ms | 1.1 ms | 1.13 ms | 0.972× |  |
| 2 | Delivery p99 | 1.06 ms | 1.27 ms | 1.1 ms | 1.13 ms | 0.972× |  |
| 2 | Time to convergence | 938 µs | 1.27 ms | 1.1 ms | 1.13 ms | 0.856× |  |
| 2 | Operation p95 | 139 µs | 146 µs | 73.2 µs | 96.1 µs | 1.9× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 42.7 MiB | 42.7 MiB | 39 MiB | 39 MiB | 1.09× |  |
| 2 | Memory retained | 424 KiB | 540 KiB | 300 KiB | 392 KiB | 1.41× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 122 ms | 124 ms | 104 ms | 107 ms | 1.18× | Yjs |
| 10 | Throughput | 983 ops/s | 1,080 ops/s | 1,158 ops/s | 1,163 ops/s | 0.849× | Yjs |
| 10 | Delivery p50 | 9.72 ms | 9.78 ms | 8.33 ms | 8.41 ms | 1.17× | Yjs |
| 10 | Delivery p95 | 15 ms | 16 ms | 17.5 ms | 18.1 ms | 0.859× |  |
| 10 | Delivery p99 | 15 ms | 16 ms | 17.5 ms | 18.1 ms | 0.859× |  |
| 10 | Time to convergence | 11.6 ms | 13.8 ms | 17.5 ms | 18.1 ms | 0.662× | Loro |
| 10 | Operation p95 | 154 µs | 155 µs | 87.1 µs | 88.4 µs | 1.77× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 60.9 MiB | 60.9 MiB | 49.8 MiB | 49.8 MiB | 1.22× | Yjs |
| 10 | Memory retained | 7.7 MiB | 8.32 MiB | 4.22 MiB | 4.94 MiB | 1.83× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.4 s | 2.42 s | 2.2 s | 2.36 s | 1.09× |  |
| 50 | Throughput | 250 ops/s | 253 ops/s | 272 ops/s | 275 ops/s | 0.917× |  |
| 50 | Delivery p50 | 218 ms | 224 ms | 178 ms | 188 ms | 1.23× | Yjs |
| 50 | Delivery p95 | 305 ms | 310 ms | 402 ms | 415 ms | 0.759× | Loro |
| 50 | Delivery p99 | 305 ms | 310 ms | 402 ms | 415 ms | 0.759× | Loro |
| 50 | Time to convergence | 305 ms | 310 ms | 402 ms | 415 ms | 0.759× | Loro |
| 50 | Operation p95 | 134 µs | 135 µs | 78.2 µs | 86.9 µs | 1.71× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 361 MiB | 361 MiB | 213 MiB | 213 MiB | 1.7× | Yjs |
| 50 | Memory retained | 101 MiB | 117 MiB | 57.2 MiB | 65 MiB | 1.76× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 15.8 ms | 16.4 ms | – | – | – |  |
| 2 | Throughput | 2,274 ops/s | 2,342 ops/s | – | – | – |  |
| 2 | Delivery p50 | 769 µs | 801 µs | – | – | – |  |
| 2 | Delivery p95 | 1.13 ms | 1.43 ms | – | – | – |  |
| 2 | Delivery p99 | 1.13 ms | 1.43 ms | – | – | – |  |
| 2 | Time to convergence | 904 µs | 1.12 ms | – | – | – |  |
| 2 | Operation p95 | 148 µs | 163 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 42.8 MiB | 42.8 MiB | – | – | – |  |
| 2 | Memory retained | 452 KiB | 512 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 157 ms | 194 ms | – | – | – |  |
| 10 | Throughput | 1,147 ops/s | 1,152 ops/s | – | – | – |  |
| 10 | Delivery p50 | 8.84 ms | 9.33 ms | – | – | – |  |
| 10 | Delivery p95 | 13.5 ms | 20.6 ms | – | – | – |  |
| 10 | Delivery p99 | 13.5 ms | 20.6 ms | – | – | – |  |
| 10 | Time to convergence | 13.2 ms | 13.5 ms | – | – | – |  |
| 10 | Operation p95 | 137 µs | 164 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 59.6 MiB | 59.6 MiB | – | – | – |  |
| 10 | Memory retained | 6.49 MiB | 7.91 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 3.68 s | 3.73 s | – | – | – |  |
| 50 | Throughput | 245 ops/s | 254 ops/s | – | – | – |  |
| 50 | Delivery p50 | 200 ms | 201 ms | – | – | – |  |
| 50 | Delivery p95 | 385 ms | 427 ms | – | – | – |  |
| 50 | Delivery p99 | 385 ms | 427 ms | – | – | – |  |
| 50 | Time to convergence | 385 ms | 427 ms | – | – | – |  |
| 50 | Operation p95 | 113 µs | 118 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 396 MiB | 396 MiB | – | – | – |  |
| 50 | Memory retained | 117 MiB | 138 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 30.6 ms | 31 ms | 24.7 ms | 27 ms | 1.24× | Yjs |
| 2 | Throughput | 2,222 ops/s | 2,421 ops/s | 2,748 ops/s | 2,764 ops/s | 0.809× | Yjs |
| 2 | Delivery p50 | 937 µs | 989 µs | 783 µs | 832 µs | 1.2× | Yjs |
| 2 | Delivery p95 | 1.74 ms | 1.75 ms | 1.65 ms | 1.89 ms | 1.06× |  |
| 2 | Delivery p99 | 1.74 ms | 1.75 ms | 1.65 ms | 1.89 ms | 1.06× |  |
| 2 | Time to convergence | 903 µs | 989 µs | 1.24 ms | 1.61 ms | 0.727× | Loro |
| 2 | Operation p95 | 137 µs | 158 µs | 67.1 µs | 81.2 µs | 2.04× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 43.4 MiB | 43.4 MiB | 40.2 MiB | 40.2 MiB | 1.08× |  |
| 2 | Memory retained | 1.32 MiB | 1.34 MiB | 1.2 MiB | 1.21 MiB | 1.1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 224 ms | 248 ms | 210 ms | 237 ms | 1.06× |  |
| 10 | Throughput | 1,520 ops/s | 1,520 ops/s | 1,618 ops/s | 1,677 ops/s | 0.939× |  |
| 10 | Delivery p50 | 7.35 ms | 7.76 ms | 8.39 ms | 9 ms | 0.875× | Loro |
| 10 | Delivery p95 | 13.5 ms | 13.6 ms | 19 ms | 23.7 ms | 0.709× | Loro |
| 10 | Delivery p99 | 13.5 ms | 13.6 ms | 19 ms | 23.7 ms | 0.709× | Loro |
| 10 | Time to convergence | 13.3 ms | 13.5 ms | 16.2 ms | 23.7 ms | 0.821× | Loro |
| 10 | Operation p95 | 83.3 µs | 99.3 µs | 50.1 µs | 54.8 µs | 1.66× | Yjs |
| 10 | Bytes on the wire | 344 KiB | 344 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 68.2 MiB | 68.2 MiB | 56.6 MiB | 56.6 MiB | 1.21× | Yjs |
| 10 | Memory retained | 10.2 MiB | 10.9 MiB | 7.14 MiB | 8.14 MiB | 1.42× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 6.53 s | 6.97 s | 4.2 s | 4.23 s | 1.56× | Yjs |
| 50 | Throughput | 260 ops/s | 263 ops/s | 405 ops/s | 412 ops/s | 0.643× | Yjs |
| 50 | Delivery p50 | 129 ms | 138 ms | 179 ms | 182 ms | 0.723× | Loro |
| 50 | Delivery p95 | 286 ms | 345 ms | 410 ms | 428 ms | 0.698× | Loro |
| 50 | Delivery p99 | 286 ms | 345 ms | 410 ms | 428 ms | 0.698× | Loro |
| 50 | Time to convergence | 286 ms | 345 ms | 410 ms | 428 ms | 0.698× | Loro |
| 50 | Operation p95 | 74.1 µs | 76.3 µs | 68 µs | 69.6 µs | 1.09× |  |
| 50 | Bytes on the wire | 6.87 MiB | 6.87 MiB | 2.64 MiB | 2.64 MiB | 2.6× | Yjs |
| 50 | Peak memory | 518 MiB | 518 MiB | 333 MiB | 333 MiB | 1.55× | Yjs |
| 50 | Memory retained | 154 MiB | 181 MiB | 99.1 MiB | 109 MiB | 1.56× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 40.9 ms | 41 ms | 40 ms | 40.2 ms | 1.02× |  |
| 2 | Throughput | 342 ops/s | 346 ops/s | 350 ops/s | 357 ops/s | 0.978× |  |
| 2 | Delivery p50 | 620 µs | 672 µs | 669 µs | 699 µs | 0.927× |  |
| 2 | Delivery p95 | 36.6 ms | 36.8 ms | 35.5 ms | 35.8 ms | 1.03× |  |
| 2 | Delivery p99 | 36.6 ms | 36.8 ms | 35.5 ms | 35.8 ms | 1.03× |  |
| 2 | Time to convergence | 36.6 ms | 36.8 ms | 35.5 ms | 35.8 ms | 1.03× |  |
| 2 | Operation p95 | 71.3 µs | 74.6 µs | 47.6 µs | 55.3 µs | 1.5× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 40.7 MiB | 40.7 MiB | 38 MiB | 38 MiB | 1.07× |  |
| 2 | Memory retained | 112 KiB | 128 KiB | 116 KiB | 128 KiB | 0.966× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 56.8 ms | 59.5 ms | 56.5 ms | 57.6 ms | 1.01× |  |
| 10 | Throughput | 1,233 ops/s | 1,275 ops/s | 1,240 ops/s | 1,253 ops/s | 0.994× |  |
| 10 | Delivery p50 | 7.31 ms | 7.94 ms | 7.81 ms | 7.84 ms | 0.937× |  |
| 10 | Delivery p95 | 10.8 ms | 11.3 ms | 8.23 ms | 8.74 ms | 1.31× | Yjs |
| 10 | Delivery p99 | 10.8 ms | 11.3 ms | 8.23 ms | 8.74 ms | 1.31× | Yjs |
| 10 | Time to convergence | 6.99 ms | 7.76 ms | 7.81 ms | 7.84 ms | 0.896× |  |
| 10 | Operation p95 | 65 µs | 70.9 µs | 30.9 µs | 33.8 µs | 2.1× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 47.5 MiB | 47.5 MiB | 42.5 MiB | 42.5 MiB | 1.12× | Yjs |
| 10 | Memory retained | 2.72 MiB | 3.68 MiB | 2.44 MiB | 2.86 MiB | 1.11× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.11 s | 2.11 s | 1.26 s | 1.26 s | 1.68× | Yjs |
| 50 | Throughput | 166 ops/s | 167 ops/s | 278 ops/s | 281 ops/s | 0.595× | Yjs |
| 50 | Delivery p50 | 309 ms | 311 ms | 178 ms | 178 ms | 1.73× | Yjs |
| 50 | Delivery p95 | 457 ms | 461 ms | 185 ms | 187 ms | 2.47× | Yjs |
| 50 | Delivery p99 | 457 ms | 461 ms | 185 ms | 187 ms | 2.47× | Yjs |
| 50 | Time to convergence | 457 ms | 461 ms | 174 ms | 177 ms | 2.63× | Yjs |
| 50 | Operation p95 | 47.5 µs | 51.8 µs | 39.7 µs | 42.8 µs | 1.2× | Yjs |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 171 MiB | 171 MiB | 105 MiB | 105 MiB | 1.63× | Yjs |
| 50 | Memory retained | 47.4 MiB | 47.6 MiB | 24.5 MiB | 27.7 MiB | 1.94× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.95 ms | 9.11 ms | 9.02 ms | 9.84 ms | 0.992× |  |
| 2 | Throughput | 2,905 ops/s | 2,909 ops/s | 2,881 ops/s | 2,887 ops/s | 1.01× |  |
| 2 | Delivery p50 | 597 µs | 609 µs | 634 µs | 721 µs | 0.941× |  |
| 2 | Delivery p95 | 990 µs | 995 µs | 1.18 ms | 1.18 ms | 0.836× | Loro |
| 2 | Delivery p99 | 990 µs | 995 µs | 1.18 ms | 1.18 ms | 0.836× | Loro |
| 2 | Time to convergence | 901 µs | 990 µs | 1.18 ms | 1.18 ms | 0.761× | Loro |
| 2 | Operation p95 | 119 µs | 126 µs | 71.3 µs | 72.9 µs | 1.66× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 41.8 MiB | 41.8 MiB | 38.6 MiB | 38.6 MiB | 1.08× |  |
| 2 | Memory retained | 560 KiB | 844 KiB | 284 KiB | 296 KiB | 1.97× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 91.5 ms | 94 ms | 111 ms | 112 ms | 0.822× | Loro |
| 10 | Throughput | 1,421 ops/s | 1,423 ops/s | 1,169 ops/s | 1,194 ops/s | 1.22× | Loro |
| 10 | Delivery p50 | 6.54 ms | 6.79 ms | 8.14 ms | 8.2 ms | 0.804× | Loro |
| 10 | Delivery p95 | 10.8 ms | 14.3 ms | 15.5 ms | 15.9 ms | 0.694× | Loro |
| 10 | Delivery p99 | 10.8 ms | 14.3 ms | 15.5 ms | 15.9 ms | 0.694× | Loro |
| 10 | Time to convergence | 10.8 ms | 14.3 ms | 15.5 ms | 15.9 ms | 0.694× | Loro |
| 10 | Operation p95 | 120 µs | 122 µs | 78.3 µs | 78.5 µs | 1.53× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 55.1 MiB | 55.1 MiB | 48.3 MiB | 48.3 MiB | 1.14× | Yjs |
| 10 | Memory retained | 5.68 MiB | 5.96 MiB | 3.46 MiB | 4.82 MiB | 1.64× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.87 s | 1.89 s | 2.55 s | 2.62 s | 0.732× | Loro |
| 50 | Throughput | 348 ops/s | 348 ops/s | 255 ops/s | 259 ops/s | 1.37× | Loro |
| 50 | Delivery p50 | 139 ms | 141 ms | 199 ms | 199 ms | 0.7× | Loro |
| 50 | Delivery p95 | 315 ms | 325 ms | 390 ms | 395 ms | 0.809× | Loro |
| 50 | Delivery p99 | 315 ms | 325 ms | 390 ms | 395 ms | 0.809× | Loro |
| 50 | Time to convergence | 315 ms | 325 ms | 390 ms | 395 ms | 0.809× | Loro |
| 50 | Operation p95 | 118 µs | 137 µs | 69.7 µs | 74.8 µs | 1.7× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 302 MiB | 302 MiB | 196 MiB | 196 MiB | 1.54× | Yjs |
| 50 | Memory retained | 87.9 MiB | 96.1 MiB | 50.8 MiB | 59.2 MiB | 1.73× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 169 ms | 175 ms | 268 ms | 280 ms | 0.63× | Loro |
| 2 | Throughput | 3,545 ops/s | 3,578 ops/s | 2,235 ops/s | 2,244 ops/s | 1.59× | Loro |
| 2 | Delivery p50 | 996 µs | 1.01 ms | 1.62 ms | 1.69 ms | 0.613× | Loro |
| 2 | Delivery p95 | 1.15 ms | 1.33 ms | 2.13 ms | 2.23 ms | 0.54× | Loro |
| 2 | Delivery p99 | 1.3 ms | 1.54 ms | 2.49 ms | 2.49 ms | 0.522× | Loro |
| 2 | Delivery, first tenth of the rounds | 1.03 ms | 1.06 ms | 1.62 ms | 1.68 ms | 0.635× | Loro |
| 2 | Delivery, last tenth of the rounds | 972 µs | 999 µs | 1.67 ms | 1.67 ms | 0.582× | Loro |
| 2 | Time to convergence | 940 µs | 999 µs | 1.74 ms | 1.97 ms | 0.539× | Loro |
| 2 | Operation p95 | 38.9 µs | 39.7 µs | 28.2 µs | 31 µs | 1.38× | Yjs |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 47.2 MiB | 47.2 MiB | 44.8 MiB | 44.8 MiB | 1.05× |  |
| 2 | Memory retained | 1.22 MiB | 2.17 MiB | 1.58 MiB | 1.83 MiB | 0.775× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 3.69 s | 3.72 s | 4.12 s | 4.15 s | 0.896× | Loro |
| 10 | Throughput | 813 ops/s | 816 ops/s | 729 ops/s | 739 ops/s | 1.12× | Loro |
| 10 | Delivery p50 | 23.9 ms | 24.1 ms | 26.6 ms | 26.7 ms | 0.898× | Loro |
| 10 | Delivery p95 | 35.3 ms | 35.4 ms | 30.7 ms | 31.1 ms | 1.15× | Yjs |
| 10 | Delivery p99 | 37.1 ms | 37.7 ms | 32.1 ms | 33.8 ms | 1.16× | Yjs |
| 10 | Delivery, first tenth of the rounds | 13 ms | 13.4 ms | 24 ms | 24.5 ms | 0.541× | Loro |
| 10 | Delivery, last tenth of the rounds | 35.1 ms | 35.3 ms | 29 ms | 29.9 ms | 1.21× | Yjs |
| 10 | Time to convergence | 36.1 ms | 37.1 ms | 29.7 ms | 30.1 ms | 1.22× | Yjs |
| 10 | Operation p95 | 34.2 µs | 36.9 µs | 70.4 µs | 70.7 µs | 0.486× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 153 MiB | 153 MiB | 149 MiB | 149 MiB | 1.03× |  |
| 10 | Memory retained | 36.4 MiB | 38.1 MiB | 34.4 MiB | 39.8 MiB | 1.06× |  |
