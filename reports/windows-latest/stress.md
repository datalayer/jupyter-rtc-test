# Stress, many concurrent consumers: windows-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `18c974e`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `18c974e` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 3 min 28 s |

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
| 2 | Measured time | 4.32 ms | 4.58 ms | 6.08 ms | 6.3 ms | 0.711× | Loro |
| 2 | Throughput | 4,627 ops/s | 4,631 ops/s | 3,291 ops/s | 3,302 ops/s | 1.41× | Loro |
| 2 | Delivery p50 | 779 µs | 804 µs | 1.17 ms | 1.19 ms | 0.665× | Loro |
| 2 | Delivery p95 | 935 µs | 1.05 ms | 1.23 ms | 1.27 ms | 0.76× | Loro |
| 2 | Delivery p99 | 935 µs | 1.05 ms | 1.23 ms | 1.27 ms | 0.76× | Loro |
| 2 | Time to convergence | 793 µs | 834 µs | 1.19 ms | 1.21 ms | 0.664× | Loro |
| 2 | Operation p95 | 38.7 µs | 39.9 µs | 22.8 µs | 23.2 µs | 1.7× | Yjs |
| 2 | Bytes on the wire | 3.43 KiB | 3.43 KiB | 963 B | 963 B | 3.65× | Yjs |
| 2 | Peak memory | 39.9 MiB | 39.9 MiB | 37.3 MiB | 37.3 MiB | 1.07× |  |
| 2 | Memory retained | 76 KiB | 96 KiB | 68 KiB | 88 KiB | 1.12× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 28.1 ms | 28.5 ms | 80.7 ms | 85.4 ms | 0.348× | Loro |
| 10 | Throughput | 3,563 ops/s | 3,644 ops/s | 1,239 ops/s | 1,248 ops/s | 2.87× | Loro |
| 10 | Delivery p50 | 5.37 ms | 5.39 ms | 15.8 ms | 16.2 ms | 0.341× | Loro |
| 10 | Delivery p95 | 5.43 ms | 5.71 ms | 16.5 ms | 20.2 ms | 0.33× | Loro |
| 10 | Delivery p99 | 5.43 ms | 5.71 ms | 16.5 ms | 20.2 ms | 0.33× | Loro |
| 10 | Time to convergence | 5.16 ms | 5.35 ms | 15.6 ms | 15.8 ms | 0.331× | Loro |
| 10 | Operation p95 | 33 µs | 42.7 µs | 27.8 µs | 29.7 µs | 1.19× | Yjs |
| 10 | Bytes on the wire | 58.2 KiB | 58.2 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 45.1 MiB | 45.1 MiB | 42.1 MiB | 42.1 MiB | 1.07× |  |
| 10 | Memory retained | 2.04 MiB | 2.84 MiB | 2.01 MiB | 2.5 MiB | 1.01× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 421 ms | 427 ms | 1.74 s | 1.76 s | 0.242× | Loro |
| 50 | Throughput | 1,188 ops/s | 1,203 ops/s | 287 ops/s | 290 ops/s | 4.14× | Loro |
| 50 | Delivery p50 | 86.8 ms | 90.5 ms | 345 ms | 348 ms | 0.252× | Loro |
| 50 | Delivery p95 | 92.6 ms | 93.6 ms | 349 ms | 361 ms | 0.265× | Loro |
| 50 | Delivery p99 | 92.6 ms | 93.6 ms | 349 ms | 361 ms | 0.265× | Loro |
| 50 | Time to convergence | 90.3 ms | 92 ms | 345 ms | 348 ms | 0.262× | Loro |
| 50 | Operation p95 | 22.4 µs | 25 µs | 65 µs | 65.3 µs | 0.345× | Loro |
| 50 | Bytes on the wire | 1.14 MiB | 1.14 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 122 MiB | 122 MiB | 104 MiB | 104 MiB | 1.17× | Yjs |
| 50 | Memory retained | 30 MiB | 36.4 MiB | 25.7 MiB | 28.3 MiB | 1.17× |  |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.78 ms | 7.03 ms | 7.68 ms | 7.86 ms | 0.883× | Loro |
| 2 | Throughput | 3,537 ops/s | 3,607 ops/s | 3,123 ops/s | 3,152 ops/s | 1.13× | Loro |
| 2 | Delivery p50 | 868 µs | 881 µs | 1.16 ms | 1.17 ms | 0.746× | Loro |
| 2 | Delivery p95 | 1.59 ms | 1.67 ms | 1.29 ms | 1.33 ms | 1.24× | Yjs |
| 2 | Delivery p99 | 1.59 ms | 1.67 ms | 1.29 ms | 1.33 ms | 1.24× | Yjs |
| 2 | Time to convergence | 1.59 ms | 1.67 ms | 1.29 ms | 1.33 ms | 1.24× | Yjs |
| 2 | Operation p95 | 103 µs | 103 µs | 52.2 µs | 87.9 µs | 1.97× | Yjs |
| 2 | Bytes on the wire | 6.04 KiB | 6.04 KiB | 3.04 KiB | 3.04 KiB | 1.99× | Yjs |
| 2 | Peak memory | 42.3 MiB | 42.3 MiB | 38.9 MiB | 38.9 MiB | 1.09× |  |
| 2 | Memory retained | 440 KiB | 456 KiB | 316 KiB | 412 KiB | 1.39× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 46.7 ms | 49 ms | 100 ms | 103 ms | 0.466× | Loro |
| 10 | Throughput | 2,570 ops/s | 2,584 ops/s | 1,198 ops/s | 1,232 ops/s | 2.14× | Loro |
| 10 | Delivery p50 | 5.81 ms | 5.94 ms | 15.5 ms | 15.7 ms | 0.374× | Loro |
| 10 | Delivery p95 | 13.4 ms | 13.6 ms | 18 ms | 18.8 ms | 0.74× | Loro |
| 10 | Delivery p99 | 13.4 ms | 13.6 ms | 18 ms | 18.8 ms | 0.74× | Loro |
| 10 | Time to convergence | 13.4 ms | 13.6 ms | 17.8 ms | 18 ms | 0.751× | Loro |
| 10 | Operation p95 | 61.4 µs | 67.5 µs | 46.2 µs | 47.4 µs | 1.33× | Yjs |
| 10 | Bytes on the wire | 104 KiB | 104 KiB | 54.5 KiB | 54.5 KiB | 1.91× | Yjs |
| 10 | Peak memory | 54.9 MiB | 54.9 MiB | 48.2 MiB | 48.2 MiB | 1.14× | Yjs |
| 10 | Memory retained | 4.97 MiB | 5.83 MiB | 3.7 MiB | 4.27 MiB | 1.34× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 723 ms | 739 ms | 2.16 s | 2.22 s | 0.335× | Loro |
| 50 | Throughput | 829 ops/s | 833 ops/s | 278 ops/s | 279 ops/s | 2.98× | Loro |
| 50 | Delivery p50 | 94.8 ms | 96.2 ms | 348 ms | 359 ms | 0.272× | Loro |
| 50 | Delivery p95 | 254 ms | 257 ms | 406 ms | 418 ms | 0.627× | Loro |
| 50 | Delivery p99 | 254 ms | 257 ms | 406 ms | 418 ms | 0.627× | Loro |
| 50 | Time to convergence | 254 ms | 257 ms | 406 ms | 418 ms | 0.627× | Loro |
| 50 | Operation p95 | 61.9 µs | 62.6 µs | 48.4 µs | 69.6 µs | 1.28× |  |
| 50 | Bytes on the wire | 2.13 MiB | 2.13 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 243 MiB | 243 MiB | 189 MiB | 189 MiB | 1.28× | Yjs |
| 50 | Memory retained | 68.6 MiB | 71.9 MiB | 50.1 MiB | 56.4 MiB | 1.37× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.19 ms | 4.33 ms | 3.25 ms | 3.36 ms | 1.29× | Yjs |
| 2 | Throughput | 1,910 ops/s | 1,912 ops/s | 2,463 ops/s | 2,554 ops/s | 0.775× | Yjs |
| 2 | Delivery p50 | 1.36 ms | 1.36 ms | 1.36 ms | 1.38 ms | 0.998× |  |
| 2 | Delivery p95 | 1.97 ms | 2.04 ms | 1.38 ms | 1.5 ms | 1.43× | Yjs |
| 2 | Delivery p99 | 1.97 ms | 2.04 ms | 1.38 ms | 1.5 ms | 1.43× | Yjs |
| 2 | Time to convergence | 1.36 ms | 1.36 ms | 1.36 ms | 1.38 ms | 0.998× |  |
| 2 | Operation p95 | 288 µs | 291 µs | 100 µs | 108 µs | 2.87× | Yjs |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 44 MiB | 44 MiB | 40.7 MiB | 40.7 MiB | 1.08× |  |
| 2 | Memory retained | 604 KiB | 1.23 MiB | 764 KiB | 808 KiB | 0.791× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 31.8 ms | 32 ms | 38.4 ms | 39.5 ms | 0.83× | Loro |
| 10 | Throughput | 1,256 ops/s | 1,301 ops/s | 1,042 ops/s | 1,054 ops/s | 1.21× | Loro |
| 10 | Delivery p50 | 13 ms | 13.3 ms | 18.1 ms | 18.3 ms | 0.72× | Loro |
| 10 | Delivery p95 | 15.7 ms | 16 ms | 18.2 ms | 19.1 ms | 0.864× | Loro |
| 10 | Delivery p99 | 15.7 ms | 16 ms | 18.2 ms | 19.1 ms | 0.864× | Loro |
| 10 | Time to convergence | 13 ms | 13.3 ms | 18.1 ms | 19.1 ms | 0.72× | Loro |
| 10 | Operation p95 | 120 µs | 122 µs | 88.2 µs | 98.8 µs | 1.36× |  |
| 10 | Bytes on the wire | 84.2 KiB | 84.2 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 58.9 MiB | 58.9 MiB | 52.9 MiB | 52.9 MiB | 1.11× | Yjs |
| 10 | Memory retained | 6.09 MiB | 6.51 MiB | 4.79 MiB | 5.43 MiB | 1.27× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 483 ms | 484 ms | 822 ms | 822 ms | 0.588× | Loro |
| 50 | Throughput | 414 ops/s | 419 ops/s | 243 ops/s | 250 ops/s | 1.7× | Loro |
| 50 | Delivery p50 | 218 ms | 223 ms | 396 ms | 404 ms | 0.55× | Loro |
| 50 | Delivery p95 | 248 ms | 252 ms | 407 ms | 415 ms | 0.609× | Loro |
| 50 | Delivery p99 | 248 ms | 252 ms | 407 ms | 415 ms | 0.609× | Loro |
| 50 | Time to convergence | 248 ms | 252 ms | 404 ms | 415 ms | 0.613× | Loro |
| 50 | Operation p95 | 110 µs | 113 µs | 68.1 µs | 71.3 µs | 1.61× | Yjs |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 274 MiB | 274 MiB | 212 MiB | 212 MiB | 1.29× | Yjs |
| 50 | Memory retained | 76.2 MiB | 84.9 MiB | 56.1 MiB | 63.1 MiB | 1.36× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.84 ms | 9.51 ms | 2.94 ms | 2.96 ms | 3.01× | Yjs |
| 2 | Throughput | 905 ops/s | 909 ops/s | 2,720 ops/s | 2,761 ops/s | 0.333× | Yjs |
| 2 | Delivery p50 | 2.04 ms | 2.11 ms | 1.33 ms | 1.41 ms | 1.53× | Yjs |
| 2 | Delivery p95 | 6.5 ms | 6.99 ms | 1.45 ms | 1.46 ms | 4.47× | Yjs |
| 2 | Delivery p99 | 6.5 ms | 6.99 ms | 1.45 ms | 1.46 ms | 4.47× | Yjs |
| 2 | Time to convergence | 2.04 ms | 2.11 ms | 1.33 ms | 1.41 ms | 1.53× | Yjs |
| 2 | Operation p95 | 211 µs | 217 µs | 27.9 µs | 64.4 µs | 7.57× | Yjs |
| 2 | Bytes on the wire | 1.84 KiB | 1.84 KiB | 243 B | 243 B | 7.75× | Yjs |
| 2 | Peak memory | 66.8 MiB | 66.8 MiB | 60.6 MiB | 60.6 MiB | 1.1× |  |
| 2 | Memory retained | 6.39 MiB | 6.91 MiB | 5.68 MiB | 6.09 MiB | 1.13× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 45.6 ms | 45.7 ms | 33.8 ms | 33.9 ms | 1.35× | Yjs |
| 10 | Throughput | 878 ops/s | 883 ops/s | 1,184 ops/s | 1,188 ops/s | 0.742× | Yjs |
| 10 | Delivery p50 | 9.32 ms | 10.1 ms | 16.3 ms | 16.5 ms | 0.571× | Loro |
| 10 | Delivery p95 | 35 ms | 35.3 ms | 16.9 ms | 17 ms | 2.07× | Yjs |
| 10 | Delivery p99 | 35 ms | 35.3 ms | 16.9 ms | 17 ms | 2.07× | Yjs |
| 10 | Time to convergence | 9.32 ms | 10.1 ms | 16.3 ms | 16.5 ms | 0.571× | Loro |
| 10 | Operation p95 | 38 µs | 60.6 µs | 16.1 µs | 18.1 µs | 2.36× | Yjs |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 120 MiB | 120 MiB | 105 MiB | 105 MiB | 1.15× | Yjs |
| 10 | Memory retained | 21.5 MiB | 24.2 MiB | 20.9 MiB | 22 MiB | 1.03× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 288 ms | 292 ms | 657 ms | 666 ms | 0.439× | Loro |
| 50 | Throughput | 693 ops/s | 695 ops/s | 304 ops/s | 307 ops/s | 2.28× | Loro |
| 50 | Delivery p50 | 88.1 ms | 88.6 ms | 315 ms | 317 ms | 0.28× | Loro |
| 50 | Delivery p95 | 199 ms | 200 ms | 340 ms | 346 ms | 0.585× | Loro |
| 50 | Delivery p99 | 199 ms | 200 ms | 340 ms | 346 ms | 0.585× | Loro |
| 50 | Time to convergence | 88.1 ms | 88.6 ms | 315 ms | 317 ms | 0.28× | Loro |
| 50 | Operation p95 | 32 µs | 35.1 µs | 15.8 µs | 16.7 µs | 2.03× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 388 MiB | 388 MiB | 333 MiB | 333 MiB | 1.17× | Yjs |
| 50 | Memory retained | 101 MiB | 112 MiB | 94.7 MiB | 98.9 MiB | 1.07× |  |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.7 ms | 2.81 ms | 3.9 ms | 3.95 ms | 0.693× | Loro |
| 2 | Throughput | 2,958 ops/s | 3,038 ops/s | 2,051 ops/s | 2,094 ops/s | 1.44× | Loro |
| 2 | Delivery p50 | 877 µs | 918 µs | 1.42 ms | 1.45 ms | 0.618× | Loro |
| 2 | Delivery p95 | 1.49 ms | 1.54 ms | 1.46 ms | 1.53 ms | 1.02× |  |
| 2 | Delivery p99 | 1.49 ms | 1.54 ms | 1.46 ms | 1.53 ms | 1.02× |  |
| 2 | Time to convergence | 877 µs | 918 µs | 1.45 ms | 1.53 ms | 0.605× | Loro |
| 2 | Operation p95 | 205 µs | 250 µs | 199 µs | 199 µs | 1.03× |  |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 43.2 MiB | 43.2 MiB | 40.8 MiB | 40.8 MiB | 1.06× |  |
| 2 | Memory retained | 676 KiB | 708 KiB | 668 KiB | 692 KiB | 1.01× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 15.1 ms | 16.1 ms | – | – | – |  |
| 10 | Throughput | 2,645 ops/s | 2,682 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.48 ms | 6.4 ms | – | – | – |  |
| 10 | Delivery p95 | 8.79 ms | 8.94 ms | – | – | – |  |
| 10 | Delivery p99 | 8.79 ms | 8.94 ms | – | – | – |  |
| 10 | Time to convergence | 5.48 ms | 6.4 ms | – | – | – |  |
| 10 | Operation p95 | 48.1 µs | 60.8 µs | – | – | – |  |
| 10 | Bytes on the wire | 29.9 KiB | 29.9 KiB | – | – | – |  |
| 10 | Peak memory | 51.9 MiB | 51.9 MiB | – | – | – |  |
| 10 | Memory retained | 3.89 MiB | 4.23 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 177 ms | 178 ms | – | – | – |  |
| 50 | Throughput | 1,130 ops/s | 1,140 ops/s | – | – | – |  |
| 50 | Delivery p50 | 78.8 ms | 78.9 ms | – | – | – |  |
| 50 | Delivery p95 | 94.6 ms | 95.9 ms | – | – | – |  |
| 50 | Delivery p99 | 94.6 ms | 95.9 ms | – | – | – |  |
| 50 | Time to convergence | 94.6 ms | 95.9 ms | – | – | – |  |
| 50 | Operation p95 | 25 µs | 29.2 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 610 KiB | – | – | – |  |
| 50 | Peak memory | 114 MiB | 114 MiB | – | – | – |  |
| 50 | Memory retained | 25.4 MiB | 30.5 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 11 ms | 11.3 ms | 9.08 ms | 9.08 ms | 1.21× | Yjs |
| 2 | Throughput | 2,182 ops/s | 2,210 ops/s | 2,644 ops/s | 2,675 ops/s | 0.825× | Yjs |
| 2 | Delivery p50 | 875 µs | 881 µs | 748 µs | 751 µs | 1.17× | Yjs |
| 2 | Delivery p95 | 1.17 ms | 1.21 ms | 1.19 ms | 1.19 ms | 0.991× |  |
| 2 | Delivery p99 | 1.17 ms | 1.21 ms | 1.19 ms | 1.19 ms | 0.991× |  |
| 2 | Time to convergence | 760 µs | 815 µs | 1.19 ms | 1.19 ms | 0.641× | Loro |
| 2 | Operation p95 | 135 µs | 137 µs | 73.8 µs | 92.3 µs | 1.83× | Yjs |
| 2 | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.4× | Yjs |
| 2 | Peak memory | 42.6 MiB | 42.6 MiB | 39.1 MiB | 39.1 MiB | 1.09× |  |
| 2 | Memory retained | 584 KiB | 600 KiB | 364 KiB | 372 KiB | 1.6× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 80.5 ms | 83.8 ms | 99.5 ms | 102 ms | 0.809× | Loro |
| 10 | Throughput | 1,491 ops/s | 1,498 ops/s | 1,206 ops/s | 1,225 ops/s | 1.24× | Loro |
| 10 | Delivery p50 | 6.57 ms | 6.66 ms | 8.28 ms | 8.49 ms | 0.794× | Loro |
| 10 | Delivery p95 | 8.44 ms | 8.64 ms | 16.4 ms | 17.5 ms | 0.514× | Loro |
| 10 | Delivery p99 | 8.44 ms | 8.64 ms | 16.4 ms | 17.5 ms | 0.514× | Loro |
| 10 | Time to convergence | 6.6 ms | 6.67 ms | 16.4 ms | 17.5 ms | 0.402× | Loro |
| 10 | Operation p95 | 151 µs | 152 µs | 81.2 µs | 87.4 µs | 1.86× | Yjs |
| 10 | Bytes on the wire | 199 KiB | 199 KiB | 76.6 KiB | 76.6 KiB | 2.59× | Yjs |
| 10 | Peak memory | 62 MiB | 62 MiB | 49.6 MiB | 49.6 MiB | 1.25× | Yjs |
| 10 | Memory retained | 6.78 MiB | 7.98 MiB | 3.95 MiB | 4.95 MiB | 1.72× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.33 s | 1.34 s | 2.12 s | 2.16 s | 0.628× | Loro |
| 50 | Throughput | 452 ops/s | 454 ops/s | 283 ops/s | 284 ops/s | 1.59× | Loro |
| 50 | Delivery p50 | 123 ms | 123 ms | 173 ms | 174 ms | 0.71× | Loro |
| 50 | Delivery p95 | 128 ms | 132 ms | 385 ms | 386 ms | 0.332× | Loro |
| 50 | Delivery p99 | 128 ms | 132 ms | 385 ms | 386 ms | 0.332× | Loro |
| 50 | Time to convergence | 116 ms | 123 ms | 385 ms | 386 ms | 0.301× | Loro |
| 50 | Operation p95 | 141 µs | 145 µs | 72 µs | 89.7 µs | 1.96× | Yjs |
| 50 | Bytes on the wire | 4.28 MiB | 4.28 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 407 MiB | 407 MiB | 213 MiB | 213 MiB | 1.91× | Yjs |
| 50 | Memory retained | 120 MiB | 124 MiB | 56.7 MiB | 65.2 MiB | 2.11× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 14.7 ms | 15 ms | – | – | – |  |
| 2 | Throughput | 2,448 ops/s | 2,479 ops/s | – | – | – |  |
| 2 | Delivery p50 | 723 µs | 736 µs | – | – | – |  |
| 2 | Delivery p95 | 987 µs | 1.03 ms | – | – | – |  |
| 2 | Delivery p99 | 987 µs | 1.03 ms | – | – | – |  |
| 2 | Time to convergence | 898 µs | 980 µs | – | – | – |  |
| 2 | Operation p95 | 155 µs | 162 µs | – | – | – |  |
| 2 | Bytes on the wire | 12 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 42.4 MiB | 42.4 MiB | – | – | – |  |
| 2 | Memory retained | 456 KiB | 648 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 102 ms | 102 ms | – | – | – |  |
| 10 | Throughput | 1,772 ops/s | 1,796 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.51 ms | 5.66 ms | – | – | – |  |
| 10 | Delivery p95 | 6.81 ms | 7.16 ms | – | – | – |  |
| 10 | Delivery p99 | 6.81 ms | 7.16 ms | – | – | – |  |
| 10 | Time to convergence | 6.56 ms | 6.69 ms | – | – | – |  |
| 10 | Operation p95 | 111 µs | 122 µs | – | – | – |  |
| 10 | Bytes on the wire | 246 KiB | 246 KiB | – | – | – |  |
| 10 | Peak memory | 62.2 MiB | 62.2 MiB | – | – | – |  |
| 10 | Memory retained | 7.76 MiB | 8.02 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 1.71 s | 1.72 s | – | – | – |  |
| 50 | Throughput | 528 ops/s | 541 ops/s | – | – | – |  |
| 50 | Delivery p50 | 99.8 ms | 102 ms | – | – | – |  |
| 50 | Delivery p95 | 121 ms | 126 ms | – | – | – |  |
| 50 | Delivery p99 | 121 ms | 126 ms | – | – | – |  |
| 50 | Time to convergence | 121 ms | 126 ms | – | – | – |  |
| 50 | Operation p95 | 93 µs | 93.7 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.14 MiB | 5.14 MiB | – | – | – |  |
| 50 | Peak memory | 404 MiB | 404 MiB | – | – | – |  |
| 50 | Memory retained | 120 MiB | 120 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 21.9 ms | 21.9 ms | 23.6 ms | 24.1 ms | 0.925× |  |
| 2 | Throughput | 3,110 ops/s | 3,120 ops/s | 2,877 ops/s | 2,885 ops/s | 1.08× |  |
| 2 | Delivery p50 | 722 µs | 731 µs | 741 µs | 792 µs | 0.974× |  |
| 2 | Delivery p95 | 1.08 ms | 1.15 ms | 1.37 ms | 1.46 ms | 0.79× | Loro |
| 2 | Delivery p99 | 1.08 ms | 1.15 ms | 1.37 ms | 1.46 ms | 0.79× | Loro |
| 2 | Time to convergence | 758 µs | 797 µs | 1.12 ms | 1.27 ms | 0.675× | Loro |
| 2 | Operation p95 | 105 µs | 126 µs | 65.2 µs | 67.3 µs | 1.61× | Yjs |
| 2 | Bytes on the wire | 24.5 KiB | 24.6 KiB | 13.8 KiB | 13.8 KiB | 1.78× | Yjs |
| 2 | Peak memory | 43.3 MiB | 43.3 MiB | 40.4 MiB | 40.4 MiB | 1.07× |  |
| 2 | Memory retained | 1.13 MiB | 1.16 MiB | 1.18 MiB | 1.2 MiB | 0.96× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 145 ms | 146 ms | 202 ms | 209 ms | 0.715× | Loro |
| 10 | Throughput | 2,350 ops/s | 2,366 ops/s | 1,681 ops/s | 1,685 ops/s | 1.4× | Loro |
| 10 | Delivery p50 | 3.71 ms | 3.76 ms | 8.44 ms | 8.45 ms | 0.44× | Loro |
| 10 | Delivery p95 | 6.84 ms | 6.99 ms | 17.5 ms | 18.5 ms | 0.39× | Loro |
| 10 | Delivery p99 | 6.84 ms | 6.99 ms | 17.5 ms | 18.5 ms | 0.39× | Loro |
| 10 | Time to convergence | 6.47 ms | 6.49 ms | 17.5 ms | 18.5 ms | 0.37× | Loro |
| 10 | Operation p95 | 67.4 µs | 75.6 µs | 49.6 µs | 52 µs | 1.36× | Yjs |
| 10 | Bytes on the wire | 290 KiB | 290 KiB | 131 KiB | 131 KiB | 2.21× | Yjs |
| 10 | Peak memory | 68.4 MiB | 68.4 MiB | 56.5 MiB | 56.5 MiB | 1.21× | Yjs |
| 10 | Memory retained | 9.12 MiB | 12 MiB | 7.21 MiB | 8.24 MiB | 1.27× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 4.38 s | 4.39 s | 3.82 s | 3.89 s | 1.15× | Yjs |
| 50 | Throughput | 388 ops/s | 391 ops/s | 445 ops/s | 450 ops/s | 0.873× | Yjs |
| 50 | Delivery p50 | 61 ms | 61.9 ms | 162 ms | 165 ms | 0.377× | Loro |
| 50 | Delivery p95 | 126 ms | 132 ms | 372 ms | 376 ms | 0.338× | Loro |
| 50 | Delivery p99 | 126 ms | 132 ms | 372 ms | 376 ms | 0.338× | Loro |
| 50 | Time to convergence | 119 ms | 124 ms | 370 ms | 376 ms | 0.321× | Loro |
| 50 | Operation p95 | 71.6 µs | 73.4 µs | 54.6 µs | 57.1 µs | 1.31× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 2.64 MiB | 2.64 MiB | 1.87× | Yjs |
| 50 | Peak memory | 512 MiB | 512 MiB | 333 MiB | 333 MiB | 1.54× | Yjs |
| 50 | Memory retained | 150 MiB | 179 MiB | 99.2 MiB | 109 MiB | 1.51× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 36.9 ms | 40.4 ms | 40 ms | 40 ms | 0.921× |  |
| 2 | Throughput | 380 ops/s | 485 ops/s | 350 ops/s | 527 ops/s | 1.09× |  |
| 2 | Delivery p50 | 695 µs | 697 µs | 669 µs | 684 µs | 1.04× |  |
| 2 | Delivery p95 | 32.3 ms | 35.7 ms | 35.6 ms | 35.7 ms | 0.906× |  |
| 2 | Delivery p99 | 32.3 ms | 35.7 ms | 35.6 ms | 35.7 ms | 0.906× |  |
| 2 | Time to convergence | 32.3 ms | 35.7 ms | 35.6 ms | 35.7 ms | 0.906× |  |
| 2 | Operation p95 | 67.3 µs | 71.5 µs | 29.7 µs | 32.8 µs | 2.27× | Yjs |
| 2 | Bytes on the wire | 21.2 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.16× | Yjs |
| 2 | Peak memory | 40.8 MiB | 40.8 MiB | 38.1 MiB | 38.1 MiB | 1.07× |  |
| 2 | Memory retained | 644 KiB | 820 KiB | 140 KiB | 164 KiB | 4.6× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 44.7 ms | 45 ms | 57.3 ms | 58.1 ms | 0.78× | Loro |
| 10 | Throughput | 1,566 ops/s | 1,628 ops/s | 1,222 ops/s | 1,234 ops/s | 1.28× | Loro |
| 10 | Delivery p50 | 5.88 ms | 6.05 ms | 7.85 ms | 7.97 ms | 0.749× | Loro |
| 10 | Delivery p95 | 8.94 ms | 9.33 ms | 8.57 ms | 8.76 ms | 1.04× |  |
| 10 | Delivery p99 | 8.94 ms | 9.33 ms | 8.57 ms | 8.76 ms | 1.04× |  |
| 10 | Time to convergence | 4.58 ms | 4.65 ms | 8.21 ms | 8.76 ms | 0.558× | Loro |
| 10 | Operation p95 | 54 µs | 65.3 µs | 33.8 µs | 36.4 µs | 1.6× | Yjs |
| 10 | Bytes on the wire | 139 KiB | 139 KiB | 77.2 KiB | 77.2 KiB | 1.79× | Yjs |
| 10 | Peak memory | 47 MiB | 47 MiB | 42.3 MiB | 42.3 MiB | 1.11× | Yjs |
| 10 | Memory retained | 2.26 MiB | 3.61 MiB | 1.9 MiB | 2.45 MiB | 1.19× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 757 ms | 776 ms | 1.25 s | 1.29 s | 0.605× | Loro |
| 50 | Throughput | 462 ops/s | 469 ops/s | 279 ops/s | 280 ops/s | 1.65× | Loro |
| 50 | Delivery p50 | 106 ms | 109 ms | 177 ms | 182 ms | 0.597× | Loro |
| 50 | Delivery p95 | 132 ms | 138 ms | 183 ms | 192 ms | 0.725× | Loro |
| 50 | Delivery p99 | 132 ms | 138 ms | 183 ms | 192 ms | 0.725× | Loro |
| 50 | Time to convergence | 84.6 ms | 88.8 ms | 176 ms | 188 ms | 0.481× | Loro |
| 50 | Operation p95 | 39 µs | 39.3 µs | 40.3 µs | 40.5 µs | 0.968× |  |
| 50 | Bytes on the wire | 3 MiB | 3 MiB | 1.75 MiB | 1.75 MiB | 1.71× | Yjs |
| 50 | Peak memory | 165 MiB | 165 MiB | 105 MiB | 105 MiB | 1.57× | Yjs |
| 50 | Memory retained | 41.3 MiB | 49 MiB | 24.3 MiB | 28 MiB | 1.7× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 9.55 ms | 9.86 ms | 10.4 ms | 10.9 ms | 0.921× |  |
| 2 | Throughput | 2,722 ops/s | 2,732 ops/s | 2,507 ops/s | 2,809 ops/s | 1.09× |  |
| 2 | Delivery p50 | 645 µs | 675 µs | 705 µs | 791 µs | 0.915× |  |
| 2 | Delivery p95 | 940 µs | 956 µs | 1.11 ms | 1.21 ms | 0.846× | Loro |
| 2 | Delivery p99 | 940 µs | 956 µs | 1.11 ms | 1.21 ms | 0.846× | Loro |
| 2 | Time to convergence | 744 µs | 814 µs | 1.11 ms | 1.21 ms | 0.67× | Loro |
| 2 | Operation p95 | 119 µs | 150 µs | 85.6 µs | 95.1 µs | 1.39× | Yjs |
| 2 | Bytes on the wire | 8.53 KiB | 8.53 KiB | 3.12 KiB | 3.12 KiB | 2.73× | Yjs |
| 2 | Peak memory | 41.6 MiB | 41.6 MiB | 38.6 MiB | 38.6 MiB | 1.08× |  |
| 2 | Memory retained | 584 KiB | 672 KiB | 304 KiB | 312 KiB | 1.92× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 87.9 ms | 94.2 ms | 130 ms | 138 ms | 0.677× | Loro |
| 10 | Throughput | 1,479 ops/s | 1,728 ops/s | 1,001 ops/s | 1,068 ops/s | 1.48× | Loro |
| 10 | Delivery p50 | 5.67 ms | 7.29 ms | 9.73 ms | 10 ms | 0.583× | Loro |
| 10 | Delivery p95 | 10.3 ms | 10.4 ms | 18.2 ms | 19.8 ms | 0.567× | Loro |
| 10 | Delivery p99 | 10.3 ms | 10.4 ms | 18.2 ms | 19.8 ms | 0.567× | Loro |
| 10 | Time to convergence | 6.56 ms | 10.3 ms | 18.2 ms | 19.8 ms | 0.36× | Loro |
| 10 | Operation p95 | 158 µs | 186 µs | 84 µs | 86.6 µs | 1.88× | Yjs |
| 10 | Bytes on the wire | 173 KiB | 173 KiB | 58.9 KiB | 58.9 KiB | 2.93× | Yjs |
| 10 | Peak memory | 56.4 MiB | 56.4 MiB | 48.5 MiB | 48.5 MiB | 1.16× | Yjs |
| 10 | Memory retained | 5.98 MiB | 6.36 MiB | 3.52 MiB | 4.67 MiB | 1.7× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.17 s | 1.18 s | 2.9 s | 2.93 s | 0.403× | Loro |
| 50 | Throughput | 556 ops/s | 570 ops/s | 224 ops/s | 235 ops/s | 2.48× | Loro |
| 50 | Delivery p50 | 91.9 ms | 96.7 ms | 222 ms | 224 ms | 0.414× | Loro |
| 50 | Delivery p95 | 117 ms | 120 ms | 440 ms | 470 ms | 0.267× | Loro |
| 50 | Delivery p99 | 117 ms | 120 ms | 440 ms | 470 ms | 0.267× | Loro |
| 50 | Time to convergence | 110 ms | 117 ms | 440 ms | 470 ms | 0.251× | Loro |
| 50 | Operation p95 | 119 µs | 124 µs | 89.1 µs | 95.1 µs | 1.34× | Yjs |
| 50 | Bytes on the wire | 3.73 MiB | 3.73 MiB | 1.38 MiB | 1.38 MiB | 2.7× | Yjs |
| 50 | Peak memory | 290 MiB | 290 MiB | 196 MiB | 196 MiB | 1.48× | Yjs |
| 50 | Memory retained | 84.8 MiB | 86.5 MiB | 50.6 MiB | 59.6 MiB | 1.68× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 143 ms | 146 ms | 281 ms | 287 ms | 0.51× | Loro |
| 2 | Throughput | 4,185 ops/s | 4,272 ops/s | 2,134 ops/s | 2,199 ops/s | 1.96× | Loro |
| 2 | Delivery p50 | 861 µs | 886 µs | 1.68 ms | 1.72 ms | 0.512× | Loro |
| 2 | Delivery p95 | 1.04 ms | 1.12 ms | 2.13 ms | 2.21 ms | 0.489× | Loro |
| 2 | Delivery p99 | 1.16 ms | 1.25 ms | 2.73 ms | 3 ms | 0.425× | Loro |
| 2 | Delivery, first tenth of the rounds | 908 µs | 912 µs | 1.63 ms | 1.97 ms | 0.559× | Loro |
| 2 | Delivery, last tenth of the rounds | 840 µs | 1 ms | 1.65 ms | 1.68 ms | 0.508× | Loro |
| 2 | Time to convergence | 938 µs | 1.02 ms | 1.86 ms | 2.31 ms | 0.505× | Loro |
| 2 | Operation p95 | 28.1 µs | 28.8 µs | 29 µs | 30 µs | 0.969× |  |
| 2 | Bytes on the wire | 149 KiB | 149 KiB | 41.3 KiB | 41.3 KiB | 3.61× | Yjs |
| 2 | Peak memory | 42.8 MiB | 42.8 MiB | 45 MiB | 45 MiB | 0.951× |  |
| 2 | Memory retained | 580 KiB | 704 KiB | 1.65 MiB | 1.84 MiB | 0.343× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 1.12 s | 1.2 s | 4.52 s | 4.54 s | 0.248× | Loro |
| 10 | Throughput | 2,671 ops/s | 2,764 ops/s | 664 ops/s | 717 ops/s | 4.02× | Loro |
| 10 | Delivery p50 | 6.8 ms | 7.17 ms | 28.7 ms | 28.9 ms | 0.237× | Loro |
| 10 | Delivery p95 | 9.53 ms | 9.81 ms | 35.5 ms | 36.2 ms | 0.268× | Loro |
| 10 | Delivery p99 | 10.2 ms | 11.8 ms | 37.4 ms | 37.9 ms | 0.273× | Loro |
| 10 | Delivery, first tenth of the rounds | 6.41 ms | 9.07 ms | 24.9 ms | 26.9 ms | 0.257× | Loro |
| 10 | Delivery, last tenth of the rounds | 6.73 ms | 7.65 ms | 32.8 ms | 33.4 ms | 0.205× | Loro |
| 10 | Time to convergence | 6.57 ms | 7.95 ms | 34.7 ms | 37.4 ms | 0.189× | Loro |
| 10 | Operation p95 | 24.3 µs | 26.6 µs | 75 µs | 76.3 µs | 0.324× | Loro |
| 10 | Bytes on the wire | 2.25 MiB | 2.25 MiB | 739 KiB | 739 KiB | 3.12× | Yjs |
| 10 | Peak memory | 138 MiB | 138 MiB | 148 MiB | 148 MiB | 0.933× |  |
| 10 | Memory retained | 31.8 MiB | 39 MiB | 32.9 MiB | 40 MiB | 0.968× |  |
