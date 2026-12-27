# Stress, many concurrent consumers: macos-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `c66c33f`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `c66c33f` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 1.1.2 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 5 min 51 s |

## How to read

- **Median** and **p95** are taken over the 3 repetitions of a cell, the warm-up left out. With 3 repetitions the p95 is the slowest one.
- Rows named p50, p95 or p99 are percentiles over the operations (or the rounds) inside one repetition; the columns then give the median and the p95 of that percentile over the repetitions.
- **Loro / Yjs** is the ratio of the two medians: under 1 means the Loro figure is the lower one.
- **Better** names a side only when the difference is larger than 10% and the spreads of the repetitions do not overlap. Empty means this run cannot tell them apart, or the row is a plain fact.
- **Result**: `correct` means every client and the server ended with the same notebook and no edit was lost or doubled. Anything else is what went wrong; the levels above a failed one are not run.
- **Measured time** is all rounds of one repetition: the edits and the wait until every replica agrees. **Time to convergence** is that wait for the last round. **Delivery** percentiles are over the rounds.
- **Peak memory** is of the one process that holds the server and all the clients, interpreter included: the server's share is not measured apart.

## Outcome

Levels run here: 2, 10, 50 clients. Not run on this platform: 100 clients (the top level is set per platform).

| Scenario | Clients | Yjs | Loro |
|---|---|---|---|
| Every client types in the same cell | 2 | correct | correct |
| Every client types in the same cell | 10 | correct | correct |
| Every client types in the same cell | 50 | correct | correct |
| Every client edits across the notebook | 2 | correct | correct |
| Every client edits across the notebook | 10 | correct | correct |
| Every client edits across the notebook | 50 | correct | error: timed out after 124 s |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.27 ms | 4.28 ms | 2.92 ms | 3.6 ms | 0.683× | Loro |
| 2 | Throughput | 4,683 ops/s | 4,808 ops/s | 6,859 ops/s | 7,315 ops/s | 1.46× | Loro |
| 2 | Delivery p50 | 788 µs | 804 µs | 554 µs | 681 µs | 0.704× | Loro |
| 2 | Delivery p95 | 931 µs | 1.07 ms | 585 µs | 783 µs | 0.629× | Loro |
| 2 | Delivery p99 | 931 µs | 1.07 ms | 585 µs | 783 µs | 0.629× | Loro |
| 2 | Time to convergence | 851 µs | 1.07 ms | 545 µs | 681 µs | 0.641× | Loro |
| 2 | Operation p95 | 13.8 µs | 14 µs | 21.1 µs | 22 µs | 1.53× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 42.5 MiB | 42.5 MiB | 45.2 MiB | 45.2 MiB | 1.06× |  |
| 2 | Memory retained | 128 KiB | 128 KiB | 64 KiB | 80 KiB | 0.5× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 43.1 ms | 44.5 ms | 109 ms | 128 ms | 2.54× | Yjs |
| 10 | Throughput | 2,320 ops/s | 2,328 ops/s | 914 ops/s | 997 ops/s | 0.394× | Yjs |
| 10 | Delivery p50 | 8.47 ms | 8.56 ms | 22.9 ms | 23.3 ms | 2.7× | Yjs |
| 10 | Delivery p95 | 8.86 ms | 9.28 ms | 24.4 ms | 45.2 ms | 2.75× | Yjs |
| 10 | Delivery p99 | 8.86 ms | 9.28 ms | 24.4 ms | 45.2 ms | 2.75× | Yjs |
| 10 | Time to convergence | 8.86 ms | 9.28 ms | 22.9 ms | 23.4 ms | 2.58× | Yjs |
| 10 | Operation p95 | 13.2 µs | 14.4 µs | 24.9 µs | 25.4 µs | 1.89× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 45.7 MiB | 45.7 MiB | 49.8 MiB | 49.8 MiB | 1.09× |  |
| 10 | Memory retained | 1008 KiB | 1.45 MiB | 1.31 MiB | 2.23 MiB | 1.33× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.38 s | 1.47 s | 71.5 s | 73.1 s | 52× | Yjs |
| 50 | Throughput | 364 ops/s | 365 ops/s | 7 ops/s | 7 ops/s | 0.0192× | Yjs |
| 50 | Delivery p50 | 271 ms | 282 ms | 19.6 s | 20.4 s | 72.4× | Yjs |
| 50 | Delivery p95 | 363 ms | 375 ms | 21.5 s | 22.3 s | 59.2× | Yjs |
| 50 | Delivery p99 | 363 ms | 375 ms | 21.5 s | 22.3 s | 59.2× | Yjs |
| 50 | Time to convergence | 363 ms | 375 ms | 20.4 s | 22.3 s | 56.4× | Yjs |
| 50 | Operation p95 | 28.5 µs | 29.8 µs | 22.9 µs | 25.3 µs | 0.801× |  |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 6.44 MiB | 6.44 MiB | 17.1× | Yjs |
| 50 | Peak memory | 104 MiB | 104 MiB | 392 MiB | 392 MiB | 3.76× | Yjs |
| 50 | Memory retained | 18.9 MiB | 23.8 MiB | 114 MiB | 122 MiB | 6.04× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.31 ms | 5.33 ms | 3.89 ms | 4.04 ms | 0.732× | Loro |
| 2 | Throughput | 4,516 ops/s | 4,746 ops/s | 6,172 ops/s | 6,300 ops/s | 1.37× | Loro |
| 2 | Delivery p50 | 768 µs | 772 µs | 500 µs | 503 µs | 0.652× | Loro |
| 2 | Delivery p95 | 1.05 ms | 1.06 ms | 881 µs | 949 µs | 0.836× |  |
| 2 | Delivery p99 | 1.05 ms | 1.06 ms | 881 µs | 949 µs | 0.836× |  |
| 2 | Time to convergence | 1.05 ms | 1.06 ms | 881 µs | 949 µs | 0.836× |  |
| 2 | Operation p95 | 27.6 µs | 33.7 µs | 45.5 µs | 46.9 µs | 1.65× | Yjs |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 43.7 MiB | 43.7 MiB | 46.9 MiB | 46.9 MiB | 1.07× |  |
| 2 | Memory retained | 224 KiB | 240 KiB | 368 KiB | 368 KiB | 1.64× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 53.7 ms | 54.2 ms | 81.6 ms | 83.1 ms | 1.52× | Yjs |
| 10 | Throughput | 2,233 ops/s | 2,266 ops/s | 1,471 ops/s | 1,511 ops/s | 0.659× | Yjs |
| 10 | Delivery p50 | 8.5 ms | 8.57 ms | 11.2 ms | 11.5 ms | 1.32× | Yjs |
| 10 | Delivery p95 | 9.62 ms | 10.3 ms | 25.5 ms | 25.6 ms | 2.65× | Yjs |
| 10 | Delivery p99 | 9.62 ms | 10.3 ms | 25.5 ms | 25.6 ms | 2.65× | Yjs |
| 10 | Time to convergence | 9.62 ms | 10.3 ms | 25.5 ms | 25.6 ms | 2.65× | Yjs |
| 10 | Operation p95 | 24.3 µs | 26.5 µs | 36.2 µs | 37.4 µs | 1.49× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 51.4 MiB | 51.4 MiB | 58.6 MiB | 58.6 MiB | 1.14× | Yjs |
| 10 | Memory retained | 2.41 MiB | 3.12 MiB | 3.81 MiB | 4.69 MiB | 1.58× | Yjs |
| 50 | Result | correct | | error: timed out after 124 s | | | |
| 50 | Measured time | 1.42 s | 1.63 s | – | – | – |  |
| 50 | Throughput | 423 ops/s | 438 ops/s | – | – | – |  |
| 50 | Delivery p50 | 226 ms | 276 ms | – | – | – |  |
| 50 | Delivery p95 | 312 ms | 324 ms | – | – | – |  |
| 50 | Delivery p99 | 312 ms | 324 ms | – | – | – |  |
| 50 | Time to convergence | 312 ms | 324 ms | – | – | – |  |
| 50 | Operation p95 | 20.8 µs | 23.7 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | – | – | – |  |
| 50 | Peak memory | 186 MiB | 186 MiB | – | – | – |  |
| 50 | Memory retained | 44.2 MiB | 50.9 MiB | – | – | – |  |
