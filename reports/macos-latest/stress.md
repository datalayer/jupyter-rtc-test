# Stress, many concurrent consumers: macos-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `3675aa0`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `3675aa0` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 3 min 15 s |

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
| 2 | Measured time | 3.3 ms | 3.31 ms | 3.98 ms | 4.55 ms | 0.83× | Loro |
| 2 | Throughput | 6,063 ops/s | 6,369 ops/s | 5,030 ops/s | 5,135 ops/s | 1.21× | Loro |
| 2 | Delivery p50 | 571 µs | 619 µs | 756 µs | 883 µs | 0.755× | Loro |
| 2 | Delivery p95 | 679 µs | 853 µs | 816 µs | 1.08 ms | 0.832× |  |
| 2 | Delivery p99 | 679 µs | 853 µs | 816 µs | 1.08 ms | 0.832× |  |
| 2 | Time to convergence | 571 µs | 679 µs | 801 µs | 806 µs | 0.713× | Loro |
| 2 | Operation p95 | 22.9 µs | 25 µs | 14.1 µs | 14.9 µs | 1.62× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 45.3 MiB | 45.3 MiB | 42.8 MiB | 42.8 MiB | 1.06× |  |
| 2 | Memory retained | 48 KiB | 64 KiB | 112 KiB | 112 KiB | 0.429× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 44.2 ms | 45 ms | 38.8 ms | 38.8 ms | 1.14× |  |
| 10 | Throughput | 2,262 ops/s | 3,050 ops/s | 2,575 ops/s | 2,585 ops/s | 0.879× |  |
| 10 | Delivery p50 | 8.88 ms | 9.36 ms | 7.52 ms | 7.54 ms | 1.18× |  |
| 10 | Delivery p95 | 11 ms | 11.9 ms | 7.87 ms | 7.9 ms | 1.4× |  |
| 10 | Delivery p99 | 11 ms | 11.9 ms | 7.87 ms | 7.9 ms | 1.4× |  |
| 10 | Time to convergence | 7.64 ms | 11 ms | 7.29 ms | 7.38 ms | 1.05× |  |
| 10 | Operation p95 | 26.3 µs | 27.9 µs | 13.7 µs | 14.2 µs | 1.92× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 50 MiB | 50 MiB | 45.7 MiB | 45.7 MiB | 1.09× |  |
| 10 | Memory retained | 1.23 MiB | 2.19 MiB | 976 KiB | 1.36 MiB | 1.3× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 688 ms | 730 ms | 1.02 s | 1.07 s | 0.676× | Loro |
| 50 | Throughput | 727 ops/s | 732 ops/s | 491 ops/s | 492 ops/s | 1.48× | Loro |
| 50 | Delivery p50 | 148 ms | 154 ms | 204 ms | 221 ms | 0.722× | Loro |
| 50 | Delivery p95 | 154 ms | 163 ms | 223 ms | 227 ms | 0.689× | Loro |
| 50 | Delivery p99 | 154 ms | 163 ms | 223 ms | 227 ms | 0.689× | Loro |
| 50 | Time to convergence | 154 ms | 163 ms | 221 ms | 223 ms | 0.695× | Loro |
| 50 | Operation p95 | 14 µs | 16.2 µs | 40.9 µs | 45.6 µs | 0.342× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 135 MiB | 135 MiB | 105 MiB | 105 MiB | 1.29× | Yjs |
| 50 | Memory retained | 29.6 MiB | 35.1 MiB | 19 MiB | 23.8 MiB | 1.55× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 9.38 ms | 11.6 ms | 11.5 ms | 14.4 ms | 0.813× |  |
| 2 | Throughput | 2,559 ops/s | 2,573 ops/s | 2,081 ops/s | 2,171 ops/s | 1.23× |  |
| 2 | Delivery p50 | 1.3 ms | 1.66 ms | 1.82 ms | 2.01 ms | 0.714× | Loro |
| 2 | Delivery p95 | 2.01 ms | 2.1 ms | 2.01 ms | 3.7 ms | 0.996× |  |
| 2 | Delivery p99 | 2.01 ms | 2.1 ms | 2.01 ms | 3.7 ms | 0.996× |  |
| 2 | Time to convergence | 2.01 ms | 2.1 ms | 1.5 ms | 3.7 ms | 1.34× |  |
| 2 | Operation p95 | 128 µs | 157 µs | 43.7 µs | 56.8 µs | 2.94× | Yjs |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 47 MiB | 47 MiB | 44 MiB | 44 MiB | 1.07× |  |
| 2 | Memory retained | 336 KiB | 336 KiB | 304 KiB | 320 KiB | 1.11× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 40.5 ms | 41.9 ms | 68 ms | 84.1 ms | 0.596× | Loro |
| 10 | Throughput | 2,960 ops/s | 2,979 ops/s | 1,765 ops/s | 2,494 ops/s | 1.68× | Loro |
| 10 | Delivery p50 | 5.74 ms | 5.93 ms | 8.36 ms | 11.1 ms | 0.686× | Loro |
| 10 | Delivery p95 | 9.97 ms | 10.1 ms | 18.6 ms | 22 ms | 0.535× |  |
| 10 | Delivery p99 | 9.97 ms | 10.1 ms | 18.6 ms | 22 ms | 0.535× |  |
| 10 | Time to convergence | 9.97 ms | 10.1 ms | 8.36 ms | 10.2 ms | 1.19× |  |
| 10 | Operation p95 | 31.6 µs | 34.1 µs | 30.8 µs | 78.1 µs | 1.03× |  |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 58.4 MiB | 58.4 MiB | 51.3 MiB | 51.3 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.7 MiB | 4.39 MiB | 2.38 MiB | 3.05 MiB | 1.56× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1 s | 1.15 s | 1.24 s | 1.26 s | 0.811× | Loro |
| 50 | Throughput | 597 ops/s | 617 ops/s | 484 ops/s | 486 ops/s | 1.23× | Loro |
| 50 | Delivery p50 | 142 ms | 148 ms | 204 ms | 207 ms | 0.693× | Loro |
| 50 | Delivery p95 | 294 ms | 367 ms | 235 ms | 241 ms | 1.25× | Yjs |
| 50 | Delivery p99 | 294 ms | 367 ms | 235 ms | 241 ms | 1.25× | Yjs |
| 50 | Time to convergence | 294 ms | 367 ms | 235 ms | 241 ms | 1.25× | Yjs |
| 50 | Operation p95 | 31.9 µs | 36.4 µs | 26.8 µs | 38.8 µs | 1.19× |  |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 264 MiB | 264 MiB | 187 MiB | 187 MiB | 1.41× | Yjs |
| 50 | Memory retained | 69.5 MiB | 75.6 MiB | 44.4 MiB | 50.7 MiB | 1.57× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.6 ms | 2.92 ms | 1.78 ms | 1.83 ms | 1.46× | Yjs |
| 2 | Throughput | 3,078 ops/s | 3,171 ops/s | 4,499 ops/s | 4,575 ops/s | 0.684× | Yjs |
| 2 | Delivery p50 | 823 µs | 1.16 ms | 766 µs | 801 µs | 1.07× |  |
| 2 | Delivery p95 | 1.28 ms | 1.31 ms | 801 µs | 811 µs | 1.6× | Yjs |
| 2 | Delivery p99 | 1.28 ms | 1.31 ms | 801 µs | 811 µs | 1.6× | Yjs |
| 2 | Time to convergence | 823 µs | 1.16 ms | 766 µs | 811 µs | 1.07× |  |
| 2 | Operation p95 | 186 µs | 193 µs | 46.7 µs | 48.2 µs | 3.98× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 49.3 MiB | 49.3 MiB | 45.3 MiB | 45.3 MiB | 1.09× |  |
| 2 | Memory retained | 672 KiB | 672 KiB | 432 KiB | 512 KiB | 1.56× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 23 ms | 24.4 ms | 18.1 ms | 18.9 ms | 1.27× | Yjs |
| 10 | Throughput | 1,737 ops/s | 1,823 ops/s | 2,206 ops/s | 2,234 ops/s | 0.788× | Yjs |
| 10 | Delivery p50 | 10.3 ms | 10.9 ms | 8.53 ms | 8.89 ms | 1.21× | Yjs |
| 10 | Delivery p95 | 11.2 ms | 11.9 ms | 8.62 ms | 8.9 ms | 1.3× | Yjs |
| 10 | Delivery p99 | 11.2 ms | 11.9 ms | 8.62 ms | 8.9 ms | 1.3× | Yjs |
| 10 | Time to convergence | 10.3 ms | 10.9 ms | 8.62 ms | 8.89 ms | 1.2× | Yjs |
| 10 | Operation p95 | 49.4 µs | 52.5 µs | 27.3 µs | 57.4 µs | 1.81× |  |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 62.7 MiB | 62.7 MiB | 55.5 MiB | 55.5 MiB | 1.13× | Yjs |
| 10 | Memory retained | 4.53 MiB | 5.41 MiB | 3.39 MiB | 3.94 MiB | 1.34× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 527 ms | 546 ms | 474 ms | 567 ms | 1.11× |  |
| 50 | Throughput | 379 ops/s | 381 ops/s | 422 ops/s | 423 ops/s | 0.899× |  |
| 50 | Delivery p50 | 217 ms | 221 ms | 229 ms | 236 ms | 0.947× |  |
| 50 | Delivery p95 | 303 ms | 318 ms | 239 ms | 323 ms | 1.27× |  |
| 50 | Delivery p99 | 303 ms | 318 ms | 239 ms | 323 ms | 1.27× |  |
| 50 | Time to convergence | 303 ms | 318 ms | 239 ms | 323 ms | 1.27× |  |
| 50 | Operation p95 | 43.1 µs | 60.6 µs | 78.9 µs | 89.8 µs | 0.546× |  |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 285 MiB | 285 MiB | 206 MiB | 206 MiB | 1.38× | Yjs |
| 50 | Memory retained | 73.4 MiB | 84.7 MiB | 49.4 MiB | 56.6 MiB | 1.49× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.33 ms | 4.48 ms | 2.02 ms | 2.11 ms | 2.15× | Yjs |
| 2 | Throughput | 1,847 ops/s | 1,932 ops/s | 3,966 ops/s | 4,103 ops/s | 0.466× | Yjs |
| 2 | Delivery p50 | 922 µs | 957 µs | 865 µs | 925 µs | 1.07× |  |
| 2 | Delivery p95 | 3.2 ms | 3.26 ms | 1.1 ms | 1.11 ms | 2.9× | Yjs |
| 2 | Delivery p99 | 3.2 ms | 3.26 ms | 1.1 ms | 1.11 ms | 2.9× | Yjs |
| 2 | Time to convergence | 922 µs | 957 µs | 865 µs | 925 µs | 1.07× |  |
| 2 | Operation p95 | 122 µs | 126 µs | 24.2 µs | 24.3 µs | 5.04× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 73.9 MiB | 73.9 MiB | 63.5 MiB | 63.5 MiB | 1.16× | Yjs |
| 2 | Memory retained | 4.62 MiB | 4.72 MiB | 3.11 MiB | 3.11 MiB | 1.49× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 36.3 ms | 39.8 ms | 21.1 ms | 22.1 ms | 1.72× | Yjs |
| 10 | Throughput | 1,102 ops/s | 1,280 ops/s | 1,893 ops/s | 2,043 ops/s | 0.582× | Yjs |
| 10 | Delivery p50 | 9.2 ms | 16.7 ms | 10.2 ms | 10.8 ms | 0.905× |  |
| 10 | Delivery p95 | 22.6 ms | 26.4 ms | 10.6 ms | 10.9 ms | 2.13× | Yjs |
| 10 | Delivery p99 | 22.6 ms | 26.4 ms | 10.6 ms | 10.9 ms | 2.13× | Yjs |
| 10 | Time to convergence | 9.2 ms | 16.7 ms | 10.2 ms | 10.9 ms | 0.905× |  |
| 10 | Operation p95 | 19.4 µs | 49.9 µs | 14.2 µs | 20.8 µs | 1.36× |  |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 127 MiB | 127 MiB | 105 MiB | 105 MiB | 1.21× | Yjs |
| 10 | Memory retained | 20.5 MiB | 20.6 MiB | 15.5 MiB | 17.2 MiB | 1.32× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 320 ms | 349 ms | 377 ms | 381 ms | 0.849× | Loro |
| 50 | Throughput | 625 ops/s | 631 ops/s | 531 ops/s | 548 ops/s | 1.18× | Loro |
| 50 | Delivery p50 | 143 ms | 144 ms | 180 ms | 184 ms | 0.79× | Loro |
| 50 | Delivery p95 | 175 ms | 204 ms | 191 ms | 199 ms | 0.919× |  |
| 50 | Delivery p99 | 175 ms | 204 ms | 191 ms | 199 ms | 0.919× |  |
| 50 | Time to convergence | 143 ms | 144 ms | 180 ms | 184 ms | 0.79× | Loro |
| 50 | Operation p95 | 29.5 µs | 33.8 µs | 12.6 µs | 13 µs | 2.35× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 402 MiB | 402 MiB | 315 MiB | 315 MiB | 1.27× | Yjs |
| 50 | Memory retained | 106 MiB | 110 MiB | 81.3 MiB | 94.3 MiB | 1.31× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.77 ms | 1.8 ms | 2.26 ms | 2.35 ms | 0.784× | Loro |
| 2 | Throughput | 4,520 ops/s | 4,610 ops/s | 3,545 ops/s | 3,772 ops/s | 1.27× | Loro |
| 2 | Delivery p50 | 638 µs | 662 µs | 821 µs | 881 µs | 0.777× | Loro |
| 2 | Delivery p95 | 941 µs | 968 µs | 912 µs | 946 µs | 1.03× |  |
| 2 | Delivery p99 | 941 µs | 968 µs | 912 µs | 946 µs | 1.03× |  |
| 2 | Time to convergence | 638 µs | 662 µs | 821 µs | 881 µs | 0.777× | Loro |
| 2 | Operation p95 | 106 µs | 110 µs | 102 µs | 104 µs | 1.04× |  |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 48.3 MiB | 48.3 MiB | 45.2 MiB | 45.2 MiB | 1.07× |  |
| 2 | Memory retained | 464 KiB | 464 KiB | 416 KiB | 464 KiB | 1.12× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 13.4 ms | 13.5 ms | – | – | – |  |
| 10 | Throughput | 2,979 ops/s | 3,007 ops/s | – | – | – |  |
| 10 | Delivery p50 | 6.04 ms | 6.26 ms | – | – | – |  |
| 10 | Delivery p95 | 6.86 ms | 6.91 ms | – | – | – |  |
| 10 | Delivery p99 | 6.86 ms | 6.91 ms | – | – | – |  |
| 10 | Time to convergence | 6.04 ms | 6.26 ms | – | – | – |  |
| 10 | Operation p95 | 18.4 µs | 22.5 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 55.4 MiB | 55.4 MiB | – | – | – |  |
| 10 | Memory retained | 2.66 MiB | 2.77 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 237 ms | 239 ms | – | – | – |  |
| 50 | Throughput | 846 ops/s | 855 ops/s | – | – | – |  |
| 50 | Delivery p50 | 106 ms | 109 ms | – | – | – |  |
| 50 | Delivery p95 | 128 ms | 128 ms | – | – | – |  |
| 50 | Delivery p99 | 128 ms | 128 ms | – | – | – |  |
| 50 | Time to convergence | 128 ms | 128 ms | – | – | – |  |
| 50 | Operation p95 | 14.1 µs | 16 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 113 MiB | 113 MiB | – | – | – |  |
| 50 | Memory retained | 21 MiB | 24 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 7.11 ms | 7.71 ms | 5.98 ms | 6.59 ms | 1.19× | Yjs |
| 2 | Throughput | 3,376 ops/s | 3,378 ops/s | 4,012 ops/s | 4,048 ops/s | 0.841× | Yjs |
| 2 | Delivery p50 | 601 µs | 626 µs | 489 µs | 502 µs | 1.23× | Yjs |
| 2 | Delivery p95 | 722 µs | 858 µs | 827 µs | 995 µs | 0.873× |  |
| 2 | Delivery p99 | 722 µs | 858 µs | 827 µs | 995 µs | 0.873× |  |
| 2 | Time to convergence | 621 µs | 626 µs | 771 µs | 827 µs | 0.805× | Loro |
| 2 | Operation p95 | 64.9 µs | 74.5 µs | 36.1 µs | 42.2 µs | 1.8× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 47.7 MiB | 47.7 MiB | 44.1 MiB | 44.1 MiB | 1.08× |  |
| 2 | Memory retained | 416 KiB | 432 KiB | 288 KiB | 320 KiB | 1.44× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 93.9 ms | 101 ms | 48.7 ms | 53.3 ms | 1.93× | Yjs |
| 10 | Throughput | 1,278 ops/s | 1,369 ops/s | 2,466 ops/s | 2,533 ops/s | 0.518× | Yjs |
| 10 | Delivery p50 | 8.17 ms | 8.6 ms | 4.18 ms | 4.34 ms | 1.96× | Yjs |
| 10 | Delivery p95 | 11.9 ms | 15.4 ms | 7.6 ms | 7.85 ms | 1.57× | Yjs |
| 10 | Delivery p99 | 11.9 ms | 15.4 ms | 7.6 ms | 7.85 ms | 1.57× | Yjs |
| 10 | Time to convergence | 8.69 ms | 9.22 ms | 7.6 ms | 7.85 ms | 1.14× | Yjs |
| 10 | Operation p95 | 112 µs | 140 µs | 45 µs | 50.4 µs | 2.49× | Yjs |
| 10 | Bytes on the wire | 211 KiB | 212 KiB | 76.6 KiB | 76.6 KiB | 2.75× | Yjs |
| 10 | Peak memory | 65 MiB | 65 MiB | 52.8 MiB | 52.8 MiB | 1.23× | Yjs |
| 10 | Memory retained | 5.5 MiB | 7.12 MiB | 2.62 MiB | 3.73 MiB | 2.1× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.17 s | 2.34 s | 1.43 s | 1.53 s | 1.51× | Yjs |
| 50 | Throughput | 277 ops/s | 324 ops/s | 420 ops/s | 480 ops/s | 0.66× | Yjs |
| 50 | Delivery p50 | 203 ms | 209 ms | 112 ms | 116 ms | 1.81× | Yjs |
| 50 | Delivery p95 | 272 ms | 286 ms | 267 ms | 286 ms | 1.02× |  |
| 50 | Delivery p99 | 272 ms | 286 ms | 267 ms | 286 ms | 1.02× |  |
| 50 | Time to convergence | 270 ms | 272 ms | 267 ms | 286 ms | 1.01× |  |
| 50 | Operation p95 | 76.9 µs | 115 µs | 57.2 µs | 63.7 µs | 1.34× | Yjs |
| 50 | Bytes on the wire | 4.96 MiB | 5 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 412 MiB | 412 MiB | 208 MiB | 208 MiB | 1.98× | Yjs |
| 50 | Memory retained | 121 MiB | 122 MiB | 50.4 MiB | 58.5 MiB | 2.4× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 23 ms | 25.3 ms | – | – | – |  |
| 2 | Throughput | 1,569 ops/s | 1,582 ops/s | – | – | – |  |
| 2 | Delivery p50 | 1.12 ms | 1.21 ms | – | – | – |  |
| 2 | Delivery p95 | 2.56 ms | 2.84 ms | – | – | – |  |
| 2 | Delivery p99 | 2.56 ms | 2.84 ms | – | – | – |  |
| 2 | Time to convergence | 1.45 ms | 2.29 ms | – | – | – |  |
| 2 | Operation p95 | 154 µs | 214 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 47.6 MiB | 47.6 MiB | – | – | – |  |
| 2 | Memory retained | 384 KiB | 416 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 121 ms | 146 ms | – | – | – |  |
| 10 | Throughput | 1,488 ops/s | 1,695 ops/s | – | – | – |  |
| 10 | Delivery p50 | 6.51 ms | 6.64 ms | – | – | – |  |
| 10 | Delivery p95 | 12.6 ms | 16.9 ms | – | – | – |  |
| 10 | Delivery p99 | 12.6 ms | 16.9 ms | – | – | – |  |
| 10 | Time to convergence | 12.6 ms | 16.9 ms | – | – | – |  |
| 10 | Operation p95 | 94.2 µs | 107 µs | – | – | – |  |
| 10 | Bytes on the wire | 266 KiB | 268 KiB | – | – | – |  |
| 10 | Peak memory | 65.9 MiB | 65.9 MiB | – | – | – |  |
| 10 | Memory retained | 6.45 MiB | 6.89 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 2.59 s | 2.6 s | – | – | – |  |
| 50 | Throughput | 347 ops/s | 366 ops/s | – | – | – |  |
| 50 | Delivery p50 | 137 ms | 138 ms | – | – | – |  |
| 50 | Delivery p95 | 271 ms | 283 ms | – | – | – |  |
| 50 | Delivery p99 | 271 ms | 283 ms | – | – | – |  |
| 50 | Time to convergence | 271 ms | 283 ms | – | – | – |  |
| 50 | Operation p95 | 47.8 µs | 50.9 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.13 MiB | 6.18 MiB | – | – | – |  |
| 50 | Peak memory | 459 MiB | 459 MiB | – | – | – |  |
| 50 | Memory retained | 125 MiB | 162 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 16.3 ms | 16.8 ms | 16.7 ms | 16.8 ms | 0.976× |  |
| 2 | Throughput | 4,169 ops/s | 4,372 ops/s | 4,067 ops/s | 4,099 ops/s | 1.03× |  |
| 2 | Delivery p50 | 538 µs | 557 µs | 639 µs | 689 µs | 0.842× | Loro |
| 2 | Delivery p95 | 850 µs | 1.22 ms | 916 µs | 977 µs | 0.928× |  |
| 2 | Delivery p99 | 850 µs | 1.22 ms | 916 µs | 977 µs | 0.928× |  |
| 2 | Time to convergence | 644 µs | 664 µs | 904 µs | 907 µs | 0.712× | Loro |
| 2 | Operation p95 | 44.6 µs | 48 µs | 36.4 µs | 38.4 µs | 1.23× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 48.2 MiB | 48.2 MiB | 44.6 MiB | 44.6 MiB | 1.08× |  |
| 2 | Memory retained | 624 KiB | 672 KiB | 448 KiB | 480 KiB | 1.39× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 196 ms | 201 ms | 101 ms | 101 ms | 1.94× | Yjs |
| 10 | Throughput | 1,737 ops/s | 2,597 ops/s | 3,376 ops/s | 3,399 ops/s | 0.514× | Yjs |
| 10 | Delivery p50 | 6.63 ms | 6.8 ms | 4.04 ms | 4.09 ms | 1.64× |  |
| 10 | Delivery p95 | 10.7 ms | 12.4 ms | 7.96 ms | 7.97 ms | 1.35× | Yjs |
| 10 | Delivery p99 | 10.7 ms | 12.4 ms | 7.96 ms | 7.97 ms | 1.35× | Yjs |
| 10 | Time to convergence | 9.68 ms | 10.7 ms | 7.96 ms | 7.97 ms | 1.22× | Yjs |
| 10 | Operation p95 | 65.4 µs | 84.4 µs | 23.8 µs | 24 µs | 2.75× | Yjs |
| 10 | Bytes on the wire | 344 KiB | 344 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 70.4 MiB | 70.4 MiB | 58.3 MiB | 58.3 MiB | 1.21× | Yjs |
| 10 | Memory retained | 7.64 MiB | 8.7 MiB | 4.59 MiB | 5.33 MiB | 1.66× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.02 s | 3.22 s | 2.18 s | 2.3 s | 1.38× | Yjs |
| 50 | Throughput | 563 ops/s | 576 ops/s | 779 ops/s | 798 ops/s | 0.723× | Yjs |
| 50 | Delivery p50 | 91.5 ms | 95.9 ms | 98.2 ms | 105 ms | 0.931× |  |
| 50 | Delivery p95 | 316 ms | 371 ms | 231 ms | 257 ms | 1.36× | Yjs |
| 50 | Delivery p99 | 316 ms | 371 ms | 231 ms | 257 ms | 1.36× | Yjs |
| 50 | Time to convergence | 313 ms | 371 ms | 218 ms | 231 ms | 1.43× | Yjs |
| 50 | Operation p95 | 37.8 µs | 40.7 µs | 30.7 µs | 39.6 µs | 1.23× |  |
| 50 | Bytes on the wire | 6.94 MiB | 7 MiB | 2.68 MiB | 2.68 MiB | 2.59× | Yjs |
| 50 | Peak memory | 607 MiB | 607 MiB | 319 MiB | 319 MiB | 1.9× | Yjs |
| 50 | Memory retained | 190 MiB | 201 MiB | 86.4 MiB | 97.6 MiB | 2.19× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.9 ms | 29.2 ms | 28.2 ms | 28.5 ms | 1.03× |  |
| 2 | Throughput | 484 ops/s | 493 ops/s | 497 ops/s | 596 ops/s | 0.973× |  |
| 2 | Delivery p50 | 538 µs | 553 µs | 668 µs | 990 µs | 0.805× | Loro |
| 2 | Delivery p95 | 25.6 ms | 25.7 ms | 24.3 ms | 24.8 ms | 1.05× |  |
| 2 | Delivery p99 | 25.6 ms | 25.7 ms | 24.3 ms | 24.8 ms | 1.05× |  |
| 2 | Time to convergence | 25.6 ms | 25.7 ms | 24.3 ms | 24.8 ms | 1.05× |  |
| 2 | Operation p95 | 44.3 µs | 89.3 µs | 39.4 µs | 65.4 µs | 1.13× |  |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 45.8 MiB | 45.8 MiB | 42.9 MiB | 42.9 MiB | 1.07× |  |
| 2 | Memory retained | 144 KiB | 144 KiB | 96 KiB | 112 KiB | 1.5× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 41.2 ms | 42 ms | 30.1 ms | 31.7 ms | 1.37× | Yjs |
| 10 | Throughput | 1,701 ops/s | 1,711 ops/s | 2,325 ops/s | 2,339 ops/s | 0.731× | Yjs |
| 10 | Delivery p50 | 5.44 ms | 5.7 ms | 4.03 ms | 4.11 ms | 1.35× | Yjs |
| 10 | Delivery p95 | 8.73 ms | 8.94 ms | 5.12 ms | 5.54 ms | 1.7× | Yjs |
| 10 | Delivery p99 | 8.73 ms | 8.94 ms | 5.12 ms | 5.54 ms | 1.7× | Yjs |
| 10 | Time to convergence | 8.73 ms | 8.94 ms | 5.12 ms | 5.54 ms | 1.7× | Yjs |
| 10 | Operation p95 | 32.7 µs | 37.7 µs | 20 µs | 37.6 µs | 1.64× |  |
| 10 | Bytes on the wire | 140 KiB | 141 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 51.5 MiB | 51.5 MiB | 46.1 MiB | 46.1 MiB | 1.12× | Yjs |
| 10 | Memory retained | 1.62 MiB | 2.39 MiB | 1 MiB | 1.47 MiB | 1.62× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.16 s | 2.47 s | 684 ms | 764 ms | 3.16× | Yjs |
| 50 | Throughput | 162 ops/s | 175 ops/s | 512 ops/s | 516 ops/s | 0.316× | Yjs |
| 50 | Delivery p50 | 264 ms | 291 ms | 96.5 ms | 109 ms | 2.74× | Yjs |
| 50 | Delivery p95 | 554 ms | 635 ms | 102 ms | 124 ms | 5.46× | Yjs |
| 50 | Delivery p99 | 554 ms | 635 ms | 102 ms | 124 ms | 5.46× | Yjs |
| 50 | Time to convergence | 554 ms | 635 ms | 101 ms | 109 ms | 5.47× | Yjs |
| 50 | Operation p95 | 31.5 µs | 54.3 µs | 26.3 µs | 28.2 µs | 1.2× |  |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 176 MiB | 176 MiB | 104 MiB | 104 MiB | 1.7× | Yjs |
| 50 | Memory retained | 40.8 MiB | 52.7 MiB | 17.8 MiB | 23.2 MiB | 2.29× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 14.9 ms | 18.5 ms | 14.1 ms | 19.3 ms | 1.05× |  |
| 2 | Throughput | 1,748 ops/s | 1,829 ops/s | 1,838 ops/s | 3,050 ops/s | 0.951× |  |
| 2 | Delivery p50 | 970 µs | 1.31 ms | 1.06 ms | 1.47 ms | 0.914× |  |
| 2 | Delivery p95 | 1.74 ms | 2.22 ms | 1.62 ms | 2.1 ms | 1.07× |  |
| 2 | Delivery p99 | 1.74 ms | 2.22 ms | 1.62 ms | 2.1 ms | 1.07× |  |
| 2 | Time to convergence | 1.74 ms | 2.22 ms | 1.62 ms | 2.1 ms | 1.07× |  |
| 2 | Operation p95 | 161 µs | 179 µs | 93.3 µs | 119 µs | 1.73× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 46.9 MiB | 46.9 MiB | 43.8 MiB | 43.8 MiB | 1.07× |  |
| 2 | Memory retained | 208 KiB | 272 KiB | 240 KiB | 288 KiB | 0.867× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 71.6 ms | 73.1 ms | 97.4 ms | 98.3 ms | 0.735× | Loro |
| 10 | Throughput | 1,815 ops/s | 1,832 ops/s | 1,335 ops/s | 1,538 ops/s | 1.36× | Loro |
| 10 | Delivery p50 | 4.63 ms | 5.35 ms | 6.21 ms | 7.8 ms | 0.746× |  |
| 10 | Delivery p95 | 9.01 ms | 11.4 ms | 11.5 ms | 12.3 ms | 0.784× |  |
| 10 | Delivery p99 | 9.01 ms | 11.4 ms | 11.5 ms | 12.3 ms | 0.784× |  |
| 10 | Time to convergence | 8 ms | 8.69 ms | 8.86 ms | 10.8 ms | 0.904× |  |
| 10 | Operation p95 | 95 µs | 95.6 µs | 67.7 µs | 98.6 µs | 1.4× |  |
| 10 | Bytes on the wire | 188 KiB | 192 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 59.2 MiB | 59.2 MiB | 51.9 MiB | 51.9 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.86 MiB | 4.88 MiB | 2.36 MiB | 3.53 MiB | 1.64× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.24 s | 1.49 s | 1.52 s | 1.57 s | 0.819× |  |
| 50 | Throughput | 524 ops/s | 530 ops/s | 429 ops/s | 455 ops/s | 1.22× |  |
| 50 | Delivery p50 | 83.6 ms | 89.6 ms | 112 ms | 113 ms | 0.749× | Loro |
| 50 | Delivery p95 | 237 ms | 279 ms | 221 ms | 229 ms | 1.07× |  |
| 50 | Delivery p99 | 237 ms | 279 ms | 221 ms | 229 ms | 1.07× |  |
| 50 | Time to convergence | 237 ms | 279 ms | 221 ms | 229 ms | 1.07× |  |
| 50 | Operation p95 | 59.5 µs | 62.7 µs | 47.6 µs | 51 µs | 1.25× |  |
| 50 | Bytes on the wire | 4.47 MiB | 4.6 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 338 MiB | 338 MiB | 192 MiB | 192 MiB | 1.76× | Yjs |
| 50 | Memory retained | 86.5 MiB | 117 MiB | 45.7 MiB | 53.2 MiB | 1.89× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 166 ms | 176 ms | 241 ms | 260 ms | 0.69× | Loro |
| 2 | Throughput | 3,616 ops/s | 4,162 ops/s | 2,494 ops/s | 3,171 ops/s | 1.45× | Loro |
| 2 | Delivery p50 | 780 µs | 789 µs | 1.25 ms | 1.28 ms | 0.623× | Loro |
| 2 | Delivery p95 | 2.14 ms | 2.39 ms | 3.01 ms | 3.15 ms | 0.71× |  |
| 2 | Delivery p99 | 3.07 ms | 4.73 ms | 3.57 ms | 3.62 ms | 0.861× |  |
| 2 | Delivery, first tenth of the rounds | 720 µs | 763 µs | 1.27 ms | 1.46 ms | 0.565× | Loro |
| 2 | Delivery, last tenth of the rounds | 910 µs | 1.8 ms | 1.17 ms | 1.32 ms | 0.776× |  |
| 2 | Time to convergence | 1.4 ms | 2.04 ms | 1.34 ms | 2.5 ms | 1.05× |  |
| 2 | Operation p95 | 23.1 µs | 34.2 µs | 33.6 µs | 36.1 µs | 0.686× |  |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 49.6 MiB | 49.6 MiB | 49.3 MiB | 49.3 MiB | 1.01× |  |
| 2 | Memory retained | 816 KiB | 848 KiB | 1.27 MiB | 1.3 MiB | 0.63× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 3.67 s | 5.32 s | 2.73 s | 3.51 s | 1.34× |  |
| 10 | Throughput | 817 ops/s | 1,125 ops/s | 1,099 ops/s | 1,202 ops/s | 0.744× |  |
| 10 | Delivery p50 | 18.3 ms | 22 ms | 16.9 ms | 20.6 ms | 1.08× |  |
| 10 | Delivery p95 | 41.9 ms | 82.2 ms | 26.1 ms | 39 ms | 1.61× |  |
| 10 | Delivery p99 | 49 ms | 89.8 ms | 35.7 ms | 52.5 ms | 1.37× |  |
| 10 | Delivery, first tenth of the rounds | 8.51 ms | 30.5 ms | 12.4 ms | 22.4 ms | 0.688× |  |
| 10 | Delivery, last tenth of the rounds | 25.1 ms | 77.7 ms | 19.5 ms | 21.3 ms | 1.29× | Yjs |
| 10 | Time to convergence | 26.9 ms | 82.7 ms | 20.4 ms | 30.5 ms | 1.32× |  |
| 10 | Operation p95 | 54.8 µs | 66.1 µs | 59.1 µs | 69.2 µs | 0.927× |  |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 159 MiB | 159 MiB | 153 MiB | 153 MiB | 1.04× |  |
| 10 | Memory retained | 29.8 MiB | 50.8 MiB | 32.8 MiB | 40.3 MiB | 0.907× |  |
