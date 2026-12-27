# Stress, many concurrent consumers: ubuntu-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-27, commit `bf68664`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `bf68664` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 9 min 51 s |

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
| Cells are inserted and deleted while others type in them | 100 | converged to another value: 6 deleted cells still there (new-97-66, new-78-93, new-67-56 and 3 more) | correct |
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
| 2 | Measured time | 3.19 ms | 3.22 ms | 4.34 ms | 4.37 ms | 0.735× | Loro |
| 2 | Throughput | 6,264 ops/s | 6,301 ops/s | 4,606 ops/s | 4,637 ops/s | 1.36× | Loro |
| 2 | Delivery p50 | 551 µs | 562 µs | 803 µs | 806 µs | 0.686× | Loro |
| 2 | Delivery p95 | 721 µs | 734 µs | 871 µs | 874 µs | 0.827× | Loro |
| 2 | Delivery p99 | 721 µs | 734 µs | 871 µs | 874 µs | 0.827× | Loro |
| 2 | Time to convergence | 539 µs | 546 µs | 753 µs | 803 µs | 0.716× | Loro |
| 2 | Operation p95 | 33 µs | 41.3 µs | 17.6 µs | 23 µs | 1.88× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 42.5 MiB | 42.5 MiB | 39.2 MiB | 39.2 MiB | 1.09× |  |
| 2 | Memory retained | 76 KiB | 80 KiB | 92 KiB | 104 KiB | 0.826× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 37.4 ms | 37.6 ms | 51.3 ms | 51.8 ms | 0.729× | Loro |
| 10 | Throughput | 2,673 ops/s | 2,682 ops/s | 1,948 ops/s | 1,956 ops/s | 1.37× | Loro |
| 10 | Delivery p50 | 7.26 ms | 7.32 ms | 9.82 ms | 9.93 ms | 0.739× | Loro |
| 10 | Delivery p95 | 7.42 ms | 7.52 ms | 10.2 ms | 10.5 ms | 0.724× | Loro |
| 10 | Delivery p99 | 7.42 ms | 7.52 ms | 10.2 ms | 10.5 ms | 0.724× | Loro |
| 10 | Time to convergence | 7.42 ms | 7.52 ms | 9.91 ms | 10.2 ms | 0.749× | Loro |
| 10 | Operation p95 | 34.4 µs | 34.7 µs | 22.6 µs | 23.1 µs | 1.52× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 46.8 MiB | 46.8 MiB | 42.3 MiB | 42.3 MiB | 1.11× |  |
| 10 | Memory retained | 1.39 MiB | 1.84 MiB | 1 MiB | 1.39 MiB | 1.39× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 906 ms | 928 ms | 1.18 s | 1.19 s | 0.769× | Loro |
| 50 | Throughput | 552 ops/s | 553 ops/s | 424 ops/s | 424 ops/s | 1.3× | Loro |
| 50 | Delivery p50 | 188 ms | 188 ms | 235 ms | 236 ms | 0.8× | Loro |
| 50 | Delivery p95 | 210 ms | 226 ms | 236 ms | 242 ms | 0.888× | Loro |
| 50 | Delivery p99 | 210 ms | 226 ms | 236 ms | 242 ms | 0.888× | Loro |
| 50 | Time to convergence | 210 ms | 226 ms | 236 ms | 236 ms | 0.888× | Loro |
| 50 | Operation p95 | 16.2 µs | 17.2 µs | 58.8 µs | 60 µs | 0.276× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 128 MiB | 128 MiB | 98.1 MiB | 98.1 MiB | 1.3× | Yjs |
| 50 | Memory retained | 28.3 MiB | 32.4 MiB | 18.7 MiB | 21.4 MiB | 1.51× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 4.49 s | 4.5 s | 5.51 s | 5.63 s | 0.814× | Loro |
| 100 | Throughput | 223 ops/s | 223 ops/s | 182 ops/s | 182 ops/s | 1.23× | Loro |
| 100 | Delivery p50 | 950 ms | 957 ms | 1.11 s | 1.12 s | 0.855× | Loro |
| 100 | Delivery p95 | 1.11 s | 1.11 s | 1.14 s | 1.18 s | 0.973× |  |
| 100 | Delivery p99 | 1.11 s | 1.11 s | 1.14 s | 1.18 s | 0.973× |  |
| 100 | Time to convergence | 1.11 s | 1.11 s | 1.12 s | 1.14 s | 0.993× |  |
| 100 | Operation p95 | 15.6 µs | 18.8 µs | 101 µs | 105 µs | 0.154× | Loro |
| 100 | Bytes on the wire | 9.55 MiB | 9.55 MiB | 1.48 MiB | 1.48 MiB | 6.44× | Yjs |
| 100 | Peak memory | 387 MiB | 387 MiB | 259 MiB | 259 MiB | 1.5× | Yjs |
| 100 | Memory retained | 113 MiB | 123 MiB | 71.1 MiB | 77 MiB | 1.59× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.16 ms | 5.19 ms | 5.61 ms | 5.62 ms | 0.919× |  |
| 2 | Throughput | 4,655 ops/s | 4,691 ops/s | 4,276 ops/s | 4,357 ops/s | 1.09× |  |
| 2 | Delivery p50 | 543 µs | 569 µs | 802 µs | 804 µs | 0.677× | Loro |
| 2 | Delivery p95 | 1.24 ms | 1.28 ms | 972 µs | 976 µs | 1.28× | Yjs |
| 2 | Delivery p99 | 1.24 ms | 1.28 ms | 972 µs | 976 µs | 1.28× | Yjs |
| 2 | Time to convergence | 1.24 ms | 1.28 ms | 972 µs | 976 µs | 1.28× | Yjs |
| 2 | Operation p95 | 82.7 µs | 104 µs | 51.2 µs | 57.1 µs | 1.61× | Yjs |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 44.2 MiB | 44.2 MiB | 40.2 MiB | 40.2 MiB | 1.1× |  |
| 2 | Memory retained | 244 KiB | 268 KiB | 232 KiB | 248 KiB | 1.05× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 55.6 ms | 56.3 ms | 65.4 ms | 67 ms | 0.85× | Loro |
| 10 | Throughput | 2,157 ops/s | 2,159 ops/s | 1,834 ops/s | 1,837 ops/s | 1.18× | Loro |
| 10 | Delivery p50 | 7.69 ms | 7.84 ms | 10.3 ms | 10.4 ms | 0.746× | Loro |
| 10 | Delivery p95 | 14.2 ms | 14.3 ms | 11.6 ms | 11.8 ms | 1.23× | Yjs |
| 10 | Delivery p99 | 14.2 ms | 14.3 ms | 11.6 ms | 11.8 ms | 1.23× | Yjs |
| 10 | Time to convergence | 14.2 ms | 14.3 ms | 11.6 ms | 11.8 ms | 1.23× | Yjs |
| 10 | Operation p95 | 49.1 µs | 49.2 µs | 43.9 µs | 45.9 µs | 1.12× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 54.8 MiB | 54.8 MiB | 48 MiB | 48 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.48 MiB | 4.22 MiB | 2.5 MiB | 2.95 MiB | 1.4× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.34 s | 1.34 s | 1.49 s | 1.5 s | 0.896× | Loro |
| 50 | Throughput | 448 ops/s | 451 ops/s | 401 ops/s | 405 ops/s | 1.12× | Loro |
| 50 | Delivery p50 | 194 ms | 194 ms | 239 ms | 242 ms | 0.812× | Loro |
| 50 | Delivery p95 | 380 ms | 383 ms | 281 ms | 284 ms | 1.35× | Yjs |
| 50 | Delivery p99 | 380 ms | 383 ms | 281 ms | 284 ms | 1.35× | Yjs |
| 50 | Time to convergence | 380 ms | 383 ms | 281 ms | 284 ms | 1.35× | Yjs |
| 50 | Operation p95 | 56.2 µs | 60.2 µs | 46.2 µs | 47.4 µs | 1.22× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 246 MiB | 246 MiB | 182 MiB | 182 MiB | 1.35× | Yjs |
| 50 | Memory retained | 67.2 MiB | 73.5 MiB | 45 MiB | 48.3 MiB | 1.49× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 6.59 s | 6.59 s | 6.93 s | 7.02 s | 0.951× |  |
| 100 | Throughput | 182 ops/s | 182 ops/s | 173 ops/s | 174 ops/s | 1.05× |  |
| 100 | Delivery p50 | 976 ms | 977 ms | 1.13 s | 1.16 s | 0.864× | Loro |
| 100 | Delivery p95 | 1.95 s | 1.95 s | 1.33 s | 1.33 s | 1.47× | Yjs |
| 100 | Delivery p99 | 1.95 s | 1.95 s | 1.33 s | 1.33 s | 1.47× | Yjs |
| 100 | Time to convergence | 1.95 s | 1.95 s | 1.33 s | 1.33 s | 1.47× | Yjs |
| 100 | Operation p95 | 54.9 µs | 55.1 µs | 50.6 µs | 51.1 µs | 1.09× |  |
| 100 | Bytes on the wire | 15 MiB | 15 MiB | 4.87 MiB | 4.87 MiB | 3.07× | Yjs |
| 100 | Peak memory | 799 MiB | 799 MiB | 564 MiB | 564 MiB | 1.42× | Yjs |
| 100 | Memory retained | 247 MiB | 263 MiB | 168 MiB | 176 MiB | 1.46× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.47 ms | 3.5 ms | 2.36 ms | 2.44 ms | 1.47× | Yjs |
| 2 | Throughput | 2,306 ops/s | 2,310 ops/s | 3,394 ops/s | 3,453 ops/s | 0.679× | Yjs |
| 2 | Delivery p50 | 1.11 ms | 1.11 ms | 902 µs | 978 µs | 1.23× | Yjs |
| 2 | Delivery p95 | 1.63 ms | 1.68 ms | 1.01 ms | 1.03 ms | 1.62× | Yjs |
| 2 | Delivery p99 | 1.63 ms | 1.68 ms | 1.01 ms | 1.03 ms | 1.62× | Yjs |
| 2 | Time to convergence | 1.11 ms | 1.11 ms | 902 µs | 978 µs | 1.23× | Yjs |
| 2 | Operation p95 | 232 µs | 232 µs | 85.7 µs | 86.8 µs | 2.71× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 45.7 MiB | 45.7 MiB | 41.6 MiB | 41.6 MiB | 1.1× |  |
| 2 | Memory retained | 484 KiB | 492 KiB | 448 KiB | 452 KiB | 1.08× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 33 ms | 33.5 ms | 25.7 ms | 26 ms | 1.28× | Yjs |
| 10 | Throughput | 1,213 ops/s | 1,219 ops/s | 1,554 ops/s | 1,568 ops/s | 0.78× | Yjs |
| 10 | Delivery p50 | 14.2 ms | 14.5 ms | 11.9 ms | 11.9 ms | 1.19× | Yjs |
| 10 | Delivery p95 | 16.4 ms | 16.5 ms | 11.9 ms | 12.3 ms | 1.37× | Yjs |
| 10 | Delivery p99 | 16.4 ms | 16.5 ms | 11.9 ms | 12.3 ms | 1.37× | Yjs |
| 10 | Time to convergence | 14.2 ms | 14.5 ms | 11.9 ms | 11.9 ms | 1.19× | Yjs |
| 10 | Operation p95 | 98.5 µs | 99.5 µs | 73.7 µs | 74 µs | 1.34× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.52× | Yjs |
| 10 | Peak memory | 58.5 MiB | 58.5 MiB | 52.3 MiB | 52.3 MiB | 1.12× | Yjs |
| 10 | Memory retained | 4.35 MiB | 5 MiB | 3.56 MiB | 4.02 MiB | 1.22× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 661 ms | 667 ms | 541 ms | 543 ms | 1.22× | Yjs |
| 50 | Throughput | 303 ops/s | 303 ops/s | 369 ops/s | 373 ops/s | 0.819× | Yjs |
| 50 | Delivery p50 | 281 ms | 282 ms | 262 ms | 265 ms | 1.07× |  |
| 50 | Delivery p95 | 369 ms | 373 ms | 268 ms | 270 ms | 1.37× | Yjs |
| 50 | Delivery p99 | 369 ms | 373 ms | 268 ms | 270 ms | 1.37× | Yjs |
| 50 | Time to convergence | 369 ms | 373 ms | 268 ms | 270 ms | 1.37× | Yjs |
| 50 | Operation p95 | 86.4 µs | 88.2 µs | 64 µs | 69.7 µs | 1.35× | Yjs |
| 50 | Bytes on the wire | 2.72 MiB | 2.72 MiB | 1.65 MiB | 1.65 MiB | 1.65× | Yjs |
| 50 | Peak memory | 269 MiB | 269 MiB | 207 MiB | 207 MiB | 1.3× | Yjs |
| 50 | Memory retained | 71.3 MiB | 78.2 MiB | 51.7 MiB | 55.3 MiB | 1.38× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 3.03 s | 3.03 s | 2.52 s | 2.53 s | 1.2× | Yjs |
| 100 | Throughput | 132 ops/s | 133 ops/s | 159 ops/s | 163 ops/s | 0.834× | Yjs |
| 100 | Delivery p50 | 1.14 s | 1.15 s | 1.17 s | 1.19 s | 0.975× |  |
| 100 | Delivery p95 | 1.86 s | 1.86 s | 1.31 s | 1.33 s | 1.42× | Yjs |
| 100 | Delivery p99 | 1.86 s | 1.86 s | 1.31 s | 1.33 s | 1.42× | Yjs |
| 100 | Time to convergence | 1.86 s | 1.86 s | 1.31 s | 1.33 s | 1.42× | Yjs |
| 100 | Operation p95 | 83.1 µs | 83.4 µs | 80.5 µs | 83.8 µs | 1.03× |  |
| 100 | Bytes on the wire | 11.2 MiB | 11.2 MiB | 6.54 MiB | 6.54 MiB | 1.71× | Yjs |
| 100 | Peak memory | 891 MiB | 891 MiB | 634 MiB | 634 MiB | 1.41× | Yjs |
| 100 | Memory retained | 271 MiB | 292 MiB | 188 MiB | 196 MiB | 1.44× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.52 ms | 6.54 ms | 2.16 ms | 2.17 ms | 3.02× | Yjs |
| 2 | Throughput | 1,227 ops/s | 1,242 ops/s | 3,700 ops/s | 3,777 ops/s | 0.332× | Yjs |
| 2 | Delivery p50 | 1.21 ms | 1.24 ms | 968 µs | 971 µs | 1.25× | Yjs |
| 2 | Delivery p95 | 4.97 ms | 5.03 ms | 1.09 ms | 1.1 ms | 4.55× | Yjs |
| 2 | Delivery p99 | 4.97 ms | 5.03 ms | 1.09 ms | 1.1 ms | 4.55× | Yjs |
| 2 | Time to convergence | 1.21 ms | 1.24 ms | 968 µs | 971 µs | 1.25× | Yjs |
| 2 | Operation p95 | 167 µs | 181 µs | 25.5 µs | 31.3 µs | 6.56× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 67.3 MiB | 67.3 MiB | 60.8 MiB | 60.8 MiB | 1.11× |  |
| 2 | Memory retained | 3.51 MiB | 3.59 MiB | 3.7 MiB | 3.73 MiB | 0.947× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 44.6 ms | 44.8 ms | 24.1 ms | 24.1 ms | 1.85× | Yjs |
| 10 | Throughput | 897 ops/s | 901 ops/s | 1,660 ops/s | 1,676 ops/s | 0.54× | Yjs |
| 10 | Delivery p50 | 10.5 ms | 10.6 ms | 11.5 ms | 11.5 ms | 0.917× |  |
| 10 | Delivery p95 | 33.3 ms | 33.5 ms | 12.1 ms | 12.2 ms | 2.74× | Yjs |
| 10 | Delivery p99 | 33.3 ms | 33.5 ms | 12.1 ms | 12.2 ms | 2.74× | Yjs |
| 10 | Time to convergence | 10.5 ms | 10.6 ms | 11.5 ms | 11.5 ms | 0.917× |  |
| 10 | Operation p95 | 30.4 µs | 32 µs | 19.6 µs | 20.4 µs | 1.55× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 116 MiB | 116 MiB | 103 MiB | 103 MiB | 1.13× | Yjs |
| 10 | Memory retained | 18.5 MiB | 18.6 MiB | 17.9 MiB | 18.2 MiB | 1.03× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 433 ms | 435 ms | 446 ms | 451 ms | 0.971× |  |
| 50 | Throughput | 462 ops/s | 462 ops/s | 448 ops/s | 452 ops/s | 1.03× |  |
| 50 | Delivery p50 | 192 ms | 193 ms | 218 ms | 222 ms | 0.88× | Loro |
| 50 | Delivery p95 | 238 ms | 239 ms | 228 ms | 230 ms | 1.04× |  |
| 50 | Delivery p99 | 238 ms | 239 ms | 228 ms | 230 ms | 1.04× |  |
| 50 | Time to convergence | 192 ms | 193 ms | 218 ms | 222 ms | 0.88× | Loro |
| 50 | Operation p95 | 23.4 µs | 24 µs | 13 µs | 15.3 µs | 1.8× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 370 MiB | 370 MiB | 319 MiB | 319 MiB | 1.16× | Yjs |
| 50 | Memory retained | 96.7 MiB | 100 MiB | 87.1 MiB | 92.4 MiB | 1.11× |  |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.71 s | 1.74 s | 1.76 s | 1.79 s | 0.972× |  |
| 100 | Throughput | 234 ops/s | 234 ops/s | 227 ops/s | 233 ops/s | 1.03× |  |
| 100 | Delivery p50 | 777 ms | 781 ms | 861 ms | 869 ms | 0.903× |  |
| 100 | Delivery p95 | 930 ms | 957 ms | 896 ms | 911 ms | 1.04× |  |
| 100 | Delivery p99 | 930 ms | 957 ms | 896 ms | 911 ms | 1.04× |  |
| 100 | Time to convergence | 930 ms | 957 ms | 861 ms | 869 ms | 1.08× |  |
| 100 | Operation p95 | 22.6 µs | 24.4 µs | 14.4 µs | 15.6 µs | 1.57× | Yjs |
| 100 | Bytes on the wire | 4.8 MiB | 4.8 MiB | 318 KiB | 318 KiB | 15.4× | Yjs |
| 100 | Peak memory | 740 MiB | 740 MiB | 597 MiB | 597 MiB | 1.24× | Yjs |
| 100 | Memory retained | 213 MiB | 225 MiB | 179 MiB | 185 MiB | 1.19× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.99 ms | 2.03 ms | 2.98 ms | 3.02 ms | 0.669× | Loro |
| 2 | Throughput | 4,018 ops/s | 4,020 ops/s | 2,686 ops/s | 2,697 ops/s | 1.5× | Loro |
| 2 | Delivery p50 | 648 µs | 657 µs | 970 µs | 988 µs | 0.668× | Loro |
| 2 | Delivery p95 | 1.1 ms | 1.12 ms | 1.05 ms | 1.07 ms | 1.05× |  |
| 2 | Delivery p99 | 1.1 ms | 1.12 ms | 1.05 ms | 1.07 ms | 1.05× |  |
| 2 | Time to convergence | 648 µs | 657 µs | 970 µs | 988 µs | 0.668× | Loro |
| 2 | Operation p95 | 141 µs | 149 µs | 155 µs | 158 µs | 0.91× |  |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 44.9 MiB | 44.9 MiB | 41.7 MiB | 41.7 MiB | 1.08× |  |
| 2 | Memory retained | 424 KiB | 444 KiB | 424 KiB | 436 KiB | 1× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 17.5 ms | 17.6 ms | – | – | – |  |
| 10 | Throughput | 2,285 ops/s | 2,298 ops/s | – | – | – |  |
| 10 | Delivery p50 | 7.33 ms | 7.35 ms | – | – | – |  |
| 10 | Delivery p95 | 9.58 ms | 9.67 ms | – | – | – |  |
| 10 | Delivery p99 | 9.58 ms | 9.67 ms | – | – | – |  |
| 10 | Time to convergence | 7.33 ms | 7.35 ms | – | – | – |  |
| 10 | Operation p95 | 23.2 µs | 28.1 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.8 KiB | 48.8 KiB | – | – | – |  |
| 10 | Peak memory | 51.6 MiB | 51.6 MiB | – | – | – |  |
| 10 | Memory retained | 2.35 MiB | 2.62 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 314 ms | 314 ms | – | – | – |  |
| 50 | Throughput | 638 ops/s | 638 ops/s | – | – | – |  |
| 50 | Delivery p50 | 137 ms | 138 ms | – | – | – |  |
| 50 | Delivery p95 | 174 ms | 175 ms | – | – | – |  |
| 50 | Delivery p99 | 174 ms | 175 ms | – | – | – |  |
| 50 | Time to convergence | 174 ms | 175 ms | – | – | – |  |
| 50 | Operation p95 | 18 µs | 18.7 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.16 MiB | 1.16 MiB | – | – | – |  |
| 50 | Peak memory | 108 MiB | 108 MiB | – | – | – |  |
| 50 | Memory retained | 20.5 MiB | 23.1 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 10 clients did not pass | | | |
| 100 | Measured time | 1.43 s | 1.43 s | – | – | – |  |
| 100 | Throughput | 280 ops/s | 280 ops/s | – | – | – |  |
| 100 | Delivery p50 | 561 ms | 565 ms | – | – | – |  |
| 100 | Delivery p95 | 860 ms | 864 ms | – | – | – |  |
| 100 | Delivery p99 | 860 ms | 864 ms | – | – | – |  |
| 100 | Time to convergence | 860 ms | 864 ms | – | – | – |  |
| 100 | Operation p95 | 19 µs | 19.9 µs | – | – | – |  |
| 100 | Bytes on the wire | 4.65 MiB | 4.65 MiB | – | – | – |  |
| 100 | Peak memory | 242 MiB | 242 MiB | – | – | – |  |
| 100 | Memory retained | 63.4 MiB | 73.4 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 7.94 ms | 8.11 ms | 6.52 ms | 6.54 ms | 1.22× | Yjs |
| 2 | Throughput | 3,024 ops/s | 3,036 ops/s | 3,680 ops/s | 3,712 ops/s | 0.822× | Yjs |
| 2 | Delivery p50 | 625 µs | 636 µs | 515 µs | 516 µs | 1.21× | Yjs |
| 2 | Delivery p95 | 814 µs | 827 µs | 795 µs | 828 µs | 1.02× |  |
| 2 | Delivery p99 | 814 µs | 827 µs | 795 µs | 828 µs | 1.02× |  |
| 2 | Time to convergence | 623 µs | 636 µs | 795 µs | 828 µs | 0.784× | Loro |
| 2 | Operation p95 | 105 µs | 113 µs | 70.7 µs | 86.1 µs | 1.48× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 44.4 MiB | 44.4 MiB | 40.5 MiB | 40.5 MiB | 1.1× |  |
| 2 | Memory retained | 304 KiB | 324 KiB | 256 KiB | 264 KiB | 1.19× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 86.8 ms | 86.9 ms | 67.2 ms | 67.8 ms | 1.29× | Yjs |
| 10 | Throughput | 1,383 ops/s | 1,406 ops/s | 1,786 ops/s | 1,788 ops/s | 0.775× | Yjs |
| 10 | Delivery p50 | 7.29 ms | 7.34 ms | 5.69 ms | 5.72 ms | 1.28× | Yjs |
| 10 | Delivery p95 | 9.03 ms | 9.09 ms | 10.7 ms | 10.8 ms | 0.845× | Loro |
| 10 | Delivery p99 | 9.03 ms | 9.09 ms | 10.7 ms | 10.8 ms | 0.845× | Loro |
| 10 | Time to convergence | 9.03 ms | 9.09 ms | 10.7 ms | 10.8 ms | 0.845× | Loro |
| 10 | Operation p95 | 113 µs | 128 µs | 76.9 µs | 77.1 µs | 1.46× | Yjs |
| 10 | Bytes on the wire | 210 KiB | 210 KiB | 76.6 KiB | 76.6 KiB | 2.74× | Yjs |
| 10 | Peak memory | 60.2 MiB | 60.2 MiB | 49.6 MiB | 49.6 MiB | 1.22× | Yjs |
| 10 | Memory retained | 5.63 MiB | 5.93 MiB | 2.87 MiB | 3.57 MiB | 1.96× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.21 s | 2.22 s | 1.48 s | 1.49 s | 1.5× | Yjs |
| 50 | Throughput | 271 ops/s | 275 ops/s | 406 ops/s | 409 ops/s | 0.668× | Yjs |
| 50 | Delivery p50 | 204 ms | 204 ms | 117 ms | 119 ms | 1.74× | Yjs |
| 50 | Delivery p95 | 278 ms | 280 ms | 266 ms | 269 ms | 1.04× |  |
| 50 | Delivery p99 | 278 ms | 280 ms | 266 ms | 269 ms | 1.04× |  |
| 50 | Time to convergence | 278 ms | 280 ms | 266 ms | 269 ms | 1.04× |  |
| 50 | Operation p95 | 106 µs | 107 µs | 69.9 µs | 71 µs | 1.52× | Yjs |
| 50 | Bytes on the wire | 4.97 MiB | 4.97 MiB | 1.74 MiB | 1.74 MiB | 2.86× | Yjs |
| 50 | Peak memory | 377 MiB | 377 MiB | 206 MiB | 206 MiB | 1.83× | Yjs |
| 50 | Memory retained | 112 MiB | 112 MiB | 52 MiB | 56.8 MiB | 2.15× | Yjs |
| 100 | Result | converged to another value: 6 deleted cells still there (new-97-66, new-78-93, new-67-56 and 3 more) | | correct | | | |
| 100 | Measured time | – | – | 7.06 s | 7.29 s | – |  |
| 100 | Throughput | – | – | 170 ops/s | 177 ops/s | – |  |
| 100 | Delivery p50 | – | – | 562 ms | 573 ms | – |  |
| 100 | Delivery p95 | – | – | 1.34 s | 1.37 s | – |  |
| 100 | Delivery p99 | – | – | 1.34 s | 1.37 s | – |  |
| 100 | Time to convergence | – | – | 1.34 s | 1.37 s | – |  |
| 100 | Operation p95 | – | – | 96.1 µs | 98.9 µs | – |  |
| 100 | Bytes on the wire | – | – | 6.87 MiB | 6.87 MiB | – |  |
| 100 | Peak memory | – | – | 656 MiB | 656 MiB | – |  |
| 100 | Memory retained | – | – | 199 MiB | 210 MiB | – |  |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 10.3 ms | 10.5 ms | – | – | – |  |
| 2 | Throughput | 3,496 ops/s | 3,516 ops/s | – | – | – |  |
| 2 | Delivery p50 | 476 µs | 491 µs | – | – | – |  |
| 2 | Delivery p95 | 861 µs | 871 µs | – | – | – |  |
| 2 | Delivery p99 | 861 µs | 871 µs | – | – | – |  |
| 2 | Time to convergence | 560 µs | 602 µs | – | – | – |  |
| 2 | Operation p95 | 125 µs | 137 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 44.3 MiB | 44.3 MiB | – | – | – |  |
| 2 | Memory retained | 308 KiB | 344 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 120 ms | 121 ms | – | – | – |  |
| 10 | Throughput | 1,494 ops/s | 1,524 ops/s | – | – | – |  |
| 10 | Delivery p50 | 6.83 ms | 6.9 ms | – | – | – |  |
| 10 | Delivery p95 | 10.6 ms | 10.7 ms | – | – | – |  |
| 10 | Delivery p99 | 10.6 ms | 10.7 ms | – | – | – |  |
| 10 | Time to convergence | 10.6 ms | 10.7 ms | – | – | – |  |
| 10 | Operation p95 | 100 µs | 105 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 61.6 MiB | 61.6 MiB | – | – | – |  |
| 10 | Memory retained | 5.98 MiB | 6.01 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 3.13 s | 3.15 s | – | – | – |  |
| 50 | Throughput | 287 ops/s | 287 ops/s | – | – | – |  |
| 50 | Delivery p50 | 171 ms | 173 ms | – | – | – |  |
| 50 | Delivery p95 | 325 ms | 332 ms | – | – | – |  |
| 50 | Delivery p99 | 325 ms | 332 ms | – | – | – |  |
| 50 | Time to convergence | 325 ms | 332 ms | – | – | – |  |
| 50 | Operation p95 | 79.2 µs | 79.3 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.13 MiB | 6.13 MiB | – | – | – |  |
| 50 | Peak memory | 353 MiB | 353 MiB | – | – | – |  |
| 50 | Memory retained | 101 MiB | 107 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 2 clients did not pass | | | |
| 100 | Measured time | 19 s | 19.1 s | – | – | – |  |
| 100 | Throughput | 95 ops/s | 95 ops/s | – | – | – |  |
| 100 | Delivery p50 | 1.02 s | 1.02 s | – | – | – |  |
| 100 | Delivery p95 | 2.18 s | 2.19 s | – | – | – |  |
| 100 | Delivery p99 | 2.18 s | 2.19 s | – | – | – |  |
| 100 | Time to convergence | 2.18 s | 2.19 s | – | – | – |  |
| 100 | Operation p95 | 82.1 µs | 82.9 µs | – | – | – |  |
| 100 | Bytes on the wire | 24.5 MiB | 24.5 MiB | – | – | – |  |
| 100 | Peak memory | 1.38 GiB | 1.38 GiB | – | – | – |  |
| 100 | Memory retained | 448 MiB | 466 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 16.5 ms | 16.8 ms | 17.3 ms | 17.4 ms | 0.955× |  |
| 2 | Throughput | 4,118 ops/s | 4,209 ops/s | 3,931 ops/s | 3,976 ops/s | 1.05× |  |
| 2 | Delivery p50 | 565 µs | 567 µs | 562 µs | 579 µs | 1× |  |
| 2 | Delivery p95 | 832 µs | 846 µs | 961 µs | 962 µs | 0.865× | Loro |
| 2 | Delivery p99 | 832 µs | 846 µs | 961 µs | 962 µs | 0.865× | Loro |
| 2 | Time to convergence | 567 µs | 622 µs | 797 µs | 807 µs | 0.712× | Loro |
| 2 | Operation p95 | 83.7 µs | 99.9 µs | 62.2 µs | 64.6 µs | 1.35× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 44.9 MiB | 44.9 MiB | 41 MiB | 41 MiB | 1.09× |  |
| 2 | Memory retained | 480 KiB | 496 KiB | 524 KiB | 528 KiB | 0.916× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 169 ms | 174 ms | 140 ms | 142 ms | 1.21× | Yjs |
| 10 | Throughput | 2,010 ops/s | 2,020 ops/s | 2,431 ops/s | 2,433 ops/s | 0.827× | Yjs |
| 10 | Delivery p50 | 5.21 ms | 5.34 ms | 5.74 ms | 5.78 ms | 0.907× |  |
| 10 | Delivery p95 | 12.4 ms | 12.7 ms | 11 ms | 11.5 ms | 1.13× | Yjs |
| 10 | Delivery p99 | 12.4 ms | 12.7 ms | 11 ms | 11.5 ms | 1.13× | Yjs |
| 10 | Time to convergence | 12.4 ms | 12.7 ms | 11 ms | 11.5 ms | 1.13× | Yjs |
| 10 | Operation p95 | 61.8 µs | 67.1 µs | 46.4 µs | 46.4 µs | 1.33× | Yjs |
| 10 | Bytes on the wire | 343 KiB | 343 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 65.2 MiB | 65.2 MiB | 54.7 MiB | 54.7 MiB | 1.19× | Yjs |
| 10 | Memory retained | 6.62 MiB | 7.75 MiB | 4.7 MiB | 5.16 MiB | 1.41× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.61 s | 3.61 s | 2.73 s | 2.76 s | 1.32× | Yjs |
| 50 | Throughput | 472 ops/s | 474 ops/s | 623 ops/s | 625 ops/s | 0.757× | Yjs |
| 50 | Delivery p50 | 119 ms | 120 ms | 112 ms | 113 ms | 1.07× |  |
| 50 | Delivery p95 | 268 ms | 272 ms | 289 ms | 290 ms | 0.926× |  |
| 50 | Delivery p99 | 268 ms | 272 ms | 289 ms | 290 ms | 0.926× |  |
| 50 | Time to convergence | 268 ms | 269 ms | 289 ms | 290 ms | 0.926× |  |
| 50 | Operation p95 | 67.6 µs | 68.1 µs | 53 µs | 53.1 µs | 1.28× | Yjs |
| 50 | Bytes on the wire | 6.96 MiB | 6.96 MiB | 2.68 MiB | 2.68 MiB | 2.6× | Yjs |
| 50 | Peak memory | 480 MiB | 480 MiB | 316 MiB | 316 MiB | 1.52× | Yjs |
| 50 | Memory retained | 136 MiB | 160 MiB | 89.2 MiB | 92.6 MiB | 1.53× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 27 ms | 27.1 ms | 27 ms | 27.1 ms | 1× |  |
| 2 | Throughput | 518 ops/s | 521 ops/s | 519 ops/s | 521 ops/s | 0.997× |  |
| 2 | Delivery p50 | 465 µs | 483 µs | 499 µs | 536 µs | 0.932× |  |
| 2 | Delivery p95 | 23.7 ms | 23.7 ms | 23.6 ms | 23.7 ms | 1× |  |
| 2 | Delivery p99 | 23.7 ms | 23.7 ms | 23.6 ms | 23.7 ms | 1× |  |
| 2 | Time to convergence | 23.7 ms | 23.7 ms | 23.6 ms | 23.7 ms | 1× |  |
| 2 | Operation p95 | 62.8 µs | 71.7 µs | 28.6 µs | 37.2 µs | 2.2× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 43 MiB | 43 MiB | 39.3 MiB | 39.3 MiB | 1.09× |  |
| 2 | Memory retained | 52 KiB | 68 KiB | 96 KiB | 128 KiB | 0.542× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 51 ms | 51.4 ms | 39.4 ms | 39.6 ms | 1.29× | Yjs |
| 10 | Throughput | 1,373 ops/s | 1,377 ops/s | 1,775 ops/s | 1,799 ops/s | 0.774× | Yjs |
| 10 | Delivery p50 | 6.48 ms | 6.51 ms | 5.4 ms | 5.48 ms | 1.2× | Yjs |
| 10 | Delivery p95 | 11.2 ms | 11.5 ms | 5.84 ms | 5.85 ms | 1.91× | Yjs |
| 10 | Delivery p99 | 11.2 ms | 11.5 ms | 5.84 ms | 5.85 ms | 1.91× | Yjs |
| 10 | Time to convergence | 5.76 ms | 5.92 ms | 5.4 ms | 5.64 ms | 1.07× |  |
| 10 | Operation p95 | 47.1 µs | 48.5 µs | 27.6 µs | 27.8 µs | 1.7× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 47.8 MiB | 47.8 MiB | 42.5 MiB | 42.5 MiB | 1.13× | Yjs |
| 10 | Memory retained | 1.45 MiB | 1.93 MiB | 960 KiB | 1.42 MiB | 1.55× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.36 s | 2.38 s | 909 ms | 919 ms | 2.6× | Yjs |
| 50 | Throughput | 148 ops/s | 149 ops/s | 385 ops/s | 388 ops/s | 0.385× | Yjs |
| 50 | Delivery p50 | 328 ms | 330 ms | 129 ms | 131 ms | 2.54× | Yjs |
| 50 | Delivery p95 | 568 ms | 569 ms | 135 ms | 136 ms | 4.21× | Yjs |
| 50 | Delivery p99 | 568 ms | 569 ms | 135 ms | 136 ms | 4.21× | Yjs |
| 50 | Time to convergence | 491 ms | 539 ms | 130 ms | 132 ms | 3.77× | Yjs |
| 50 | Operation p95 | 31.4 µs | 33 µs | 36.7 µs | 36.9 µs | 0.854× | Loro |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 154 MiB | 154 MiB | 98.2 MiB | 98.2 MiB | 1.57× | Yjs |
| 50 | Memory retained | 33.2 MiB | 44.1 MiB | 18.2 MiB | 20.8 MiB | 1.83× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 12.4 s | 12.5 s | 4.56 s | 4.65 s | 2.72× | Yjs |
| 100 | Throughput | 56 ops/s | 57 ops/s | 154 ops/s | 163 ops/s | 0.368× | Yjs |
| 100 | Delivery p50 | 1.84 s | 1.87 s | 647 ms | 662 ms | 2.84× | Yjs |
| 100 | Delivery p95 | 2.7 s | 2.73 s | 693 ms | 704 ms | 3.9× | Yjs |
| 100 | Delivery p99 | 2.7 s | 2.73 s | 693 ms | 704 ms | 3.9× | Yjs |
| 100 | Time to convergence | 2.7 s | 2.73 s | 661 ms | 662 ms | 4.09× | Yjs |
| 100 | Operation p95 | 29.8 µs | 30.3 µs | 59.7 µs | 61.5 µs | 0.5× | Loro |
| 100 | Bytes on the wire | 13.2 MiB | 13.2 MiB | 6.93 MiB | 6.93 MiB | 1.91× | Yjs |
| 100 | Peak memory | 508 MiB | 508 MiB | 262 MiB | 262 MiB | 1.94× | Yjs |
| 100 | Memory retained | 153 MiB | 157 MiB | 69.9 MiB | 75.9 MiB | 2.19× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 7.11 ms | 7.48 ms | 6.85 ms | 6.88 ms | 1.04× |  |
| 2 | Throughput | 3,656 ops/s | 3,701 ops/s | 3,793 ops/s | 3,864 ops/s | 0.964× |  |
| 2 | Delivery p50 | 432 µs | 470 µs | 485 µs | 485 µs | 0.89× | Loro |
| 2 | Delivery p95 | 832 µs | 854 µs | 797 µs | 848 µs | 1.04× |  |
| 2 | Delivery p99 | 832 µs | 854 µs | 797 µs | 848 µs | 1.04× |  |
| 2 | Time to convergence | 635 µs | 639 µs | 797 µs | 848 µs | 0.796× | Loro |
| 2 | Operation p95 | 105 µs | 121 µs | 64.3 µs | 84.1 µs | 1.64× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 43.9 MiB | 43.9 MiB | 40.2 MiB | 40.2 MiB | 1.09× |  |
| 2 | Memory retained | 216 KiB | 248 KiB | 228 KiB | 232 KiB | 0.947× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 77.4 ms | 78.1 ms | 78.6 ms | 79.3 ms | 0.984× |  |
| 10 | Throughput | 1,680 ops/s | 1,720 ops/s | 1,653 ops/s | 1,673 ops/s | 1.02× |  |
| 10 | Delivery p50 | 5.47 ms | 5.53 ms | 5.89 ms | 5.9 ms | 0.929× |  |
| 10 | Delivery p95 | 9.15 ms | 9.27 ms | 10.9 ms | 11.1 ms | 0.836× | Loro |
| 10 | Delivery p99 | 9.15 ms | 9.27 ms | 10.9 ms | 11.1 ms | 0.836× | Loro |
| 10 | Time to convergence | 9.15 ms | 9.27 ms | 10.9 ms | 11.1 ms | 0.836× | Loro |
| 10 | Operation p95 | 134 µs | 138 µs | 79.2 µs | 79.4 µs | 1.69× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 55.6 MiB | 55.6 MiB | 48 MiB | 48 MiB | 1.16× | Yjs |
| 10 | Memory retained | 4.21 MiB | 4.32 MiB | 2.5 MiB | 3.27 MiB | 1.68× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.7 s | 1.7 s | 2.06 s | 2.08 s | 0.823× | Loro |
| 50 | Throughput | 383 ops/s | 386 ops/s | 316 ops/s | 317 ops/s | 1.21× | Loro |
| 50 | Delivery p50 | 120 ms | 125 ms | 159 ms | 161 ms | 0.759× | Loro |
| 50 | Delivery p95 | 314 ms | 315 ms | 316 ms | 317 ms | 0.994× |  |
| 50 | Delivery p99 | 314 ms | 315 ms | 316 ms | 317 ms | 0.994× |  |
| 50 | Time to convergence | 314 ms | 315 ms | 316 ms | 317 ms | 0.994× |  |
| 50 | Operation p95 | 95.2 µs | 98.8 µs | 66.7 µs | 70.9 µs | 1.43× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 297 MiB | 297 MiB | 190 MiB | 190 MiB | 1.57× | Yjs |
| 50 | Memory retained | 82 MiB | 87.9 MiB | 47.4 MiB | 52 MiB | 1.73× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 109 ms | 109 ms | 196 ms | 197 ms | 0.554× | Loro |
| 2 | Throughput | 5,524 ops/s | 5,538 ops/s | 3,059 ops/s | 3,080 ops/s | 1.81× | Loro |
| 2 | Delivery p50 | 649 µs | 651 µs | 1.18 ms | 1.18 ms | 0.552× | Loro |
| 2 | Delivery p95 | 755 µs | 762 µs | 1.46 ms | 1.49 ms | 0.515× | Loro |
| 2 | Delivery p99 | 879 µs | 887 µs | 1.58 ms | 1.58 ms | 0.557× | Loro |
| 2 | Delivery, first tenth of the rounds | 689 µs | 698 µs | 1.14 ms | 1.16 ms | 0.603× | Loro |
| 2 | Delivery, last tenth of the rounds | 630 µs | 637 µs | 1.19 ms | 1.2 ms | 0.531× | Loro |
| 2 | Time to convergence | 651 µs | 662 µs | 1.22 ms | 1.23 ms | 0.532× | Loro |
| 2 | Operation p95 | 23.4 µs | 23.9 µs | 24.4 µs | 24.5 µs | 0.96× |  |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 46.1 MiB | 46.1 MiB | 46.2 MiB | 46.2 MiB | 0.997× |  |
| 2 | Memory retained | 672 KiB | 756 KiB | 1.6 MiB | 1.62 MiB | 0.411× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 3.28 s | 3.4 s | 3.27 s | 3.31 s | 1× |  |
| 10 | Throughput | 914 ops/s | 921 ops/s | 916 ops/s | 921 ops/s | 0.998× |  |
| 10 | Delivery p50 | 21.3 ms | 22.7 ms | 20.6 ms | 20.9 ms | 1.03× |  |
| 10 | Delivery p95 | 31.8 ms | 32 ms | 26.2 ms | 26.7 ms | 1.22× | Yjs |
| 10 | Delivery p99 | 33.1 ms | 37.1 ms | 28.5 ms | 28.6 ms | 1.16× | Yjs |
| 10 | Delivery, first tenth of the rounds | 11.1 ms | 11.2 ms | 16.6 ms | 17.4 ms | 0.669× | Loro |
| 10 | Delivery, last tenth of the rounds | 31.8 ms | 32 ms | 24.9 ms | 24.9 ms | 1.28× | Yjs |
| 10 | Time to convergence | 32.6 ms | 38.5 ms | 24.8 ms | 24.8 ms | 1.32× | Yjs |
| 10 | Operation p95 | 23.8 µs | 24.2 µs | 83.4 µs | 85.5 µs | 0.285× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 140 MiB | 140 MiB | 152 MiB | 152 MiB | 0.925× |  |
| 10 | Memory retained | 32.2 MiB | 36.3 MiB | 34.6 MiB | 39.2 MiB | 0.928× |  |
