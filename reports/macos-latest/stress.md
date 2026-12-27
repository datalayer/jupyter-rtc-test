# Stress, many concurrent consumers: macos-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `2c59516`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `2c59516` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.0.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 4 min 42 s |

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
| Every client edits across the notebook | 50 | correct | error: timed out after 30 s |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.55 ms | 4.59 ms | 3.13 ms | 3.2 ms | 0.687× | Loro |
| 2 | Throughput | 4,395 ops/s | 4,639 ops/s | 6,400 ops/s | 6,523 ops/s | 1.46× | Loro |
| 2 | Delivery p50 | 854 µs | 879 µs | 595 µs | 600 µs | 0.697× | Loro |
| 2 | Delivery p95 | 899 µs | 953 µs | 663 µs | 706 µs | 0.737× | Loro |
| 2 | Delivery p99 | 899 µs | 953 µs | 663 µs | 706 µs | 0.737× | Loro |
| 2 | Time to convergence | 850 µs | 879 µs | 571 µs | 595 µs | 0.671× | Loro |
| 2 | Operation p95 | 15 µs | 15.2 µs | 20.8 µs | 20.9 µs | 1.38× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 42.6 MiB | 42.6 MiB | 45.2 MiB | 45.2 MiB | 1.06× |  |
| 2 | Memory retained | 80 KiB | 96 KiB | 80 KiB | 80 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 44.5 ms | 44.5 ms | 114 ms | 133 ms | 2.57× | Yjs |
| 10 | Throughput | 2,246 ops/s | 2,270 ops/s | 874 ops/s | 900 ops/s | 0.389× | Yjs |
| 10 | Delivery p50 | 8.63 ms | 8.66 ms | 23.8 ms | 25 ms | 2.76× | Yjs |
| 10 | Delivery p95 | 8.88 ms | 8.99 ms | 30.1 ms | 31.9 ms | 3.39× | Yjs |
| 10 | Delivery p99 | 8.88 ms | 8.99 ms | 30.1 ms | 31.9 ms | 3.39× | Yjs |
| 10 | Time to convergence | 8.88 ms | 8.99 ms | 25 ms | 25.4 ms | 2.81× | Yjs |
| 10 | Operation p95 | 13.9 µs | 15 µs | 31.7 µs | 45.9 µs | 2.29× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 45.8 MiB | 45.8 MiB | 49.9 MiB | 49.9 MiB | 1.09× |  |
| 10 | Memory retained | 1008 KiB | 1.5 MiB | 1.3 MiB | 2.16 MiB | 1.32× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.54 s | 1.71 s | 76.4 s | 84 s | 49.6× | Yjs |
| 50 | Throughput | 324 ops/s | 347 ops/s | 7 ops/s | 7 ops/s | 0.0202× | Yjs |
| 50 | Delivery p50 | 295 ms | 353 ms | 21 s | 22.5 s | 71.2× | Yjs |
| 50 | Delivery p95 | 364 ms | 393 ms | 22.4 s | 27.1 s | 61.5× | Yjs |
| 50 | Delivery p99 | 364 ms | 393 ms | 22.4 s | 27.1 s | 61.5× | Yjs |
| 50 | Time to convergence | 364 ms | 393 ms | 22.4 s | 22.5 s | 61.5× | Yjs |
| 50 | Operation p95 | 27.8 µs | 32 µs | 36.1 µs | 36.6 µs | 1.3× |  |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 6.44 MiB | 6.44 MiB | 17.1× | Yjs |
| 50 | Peak memory | 104 MiB | 104 MiB | 392 MiB | 392 MiB | 3.77× | Yjs |
| 50 | Memory retained | 18.9 MiB | 23.6 MiB | 110 MiB | 126 MiB | 5.81× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.82 ms | 6.03 ms | 4.88 ms | 8.99 ms | 0.838× |  |
| 2 | Throughput | 4,122 ops/s | 4,333 ops/s | 4,916 ops/s | 5,103 ops/s | 1.19× |  |
| 2 | Delivery p50 | 906 µs | 919 µs | 638 µs | 787 µs | 0.705× | Loro |
| 2 | Delivery p95 | 1.01 ms | 1.08 ms | 962 µs | 2.92 ms | 0.956× |  |
| 2 | Delivery p99 | 1.01 ms | 1.08 ms | 962 µs | 2.92 ms | 0.956× |  |
| 2 | Time to convergence | 974 µs | 1.01 ms | 962 µs | 2.92 ms | 0.988× |  |
| 2 | Operation p95 | 39.5 µs | 43.2 µs | 64.3 µs | 81.4 µs | 1.63× | Yjs |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 43.8 MiB | 43.8 MiB | 47.1 MiB | 47.1 MiB | 1.07× |  |
| 2 | Memory retained | 240 KiB | 288 KiB | 352 KiB | 400 KiB | 1.47× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 89.1 ms | 98.5 ms | 94 ms | 112 ms | 1.05× |  |
| 10 | Throughput | 1,346 ops/s | 1,354 ops/s | 1,276 ops/s | 1,310 ops/s | 0.948× |  |
| 10 | Delivery p50 | 12.6 ms | 15.1 ms | 13.1 ms | 15.4 ms | 1.04× |  |
| 10 | Delivery p95 | 21.1 ms | 25.6 ms | 28.7 ms | 37.2 ms | 1.35× | Yjs |
| 10 | Delivery p99 | 21.1 ms | 25.6 ms | 28.7 ms | 37.2 ms | 1.35× | Yjs |
| 10 | Time to convergence | 15.1 ms | 25.6 ms | 28.7 ms | 37.2 ms | 1.9× | Yjs |
| 10 | Operation p95 | 43.4 µs | 113 µs | 46.7 µs | 59.5 µs | 1.08× |  |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 51.4 MiB | 51.4 MiB | 58.6 MiB | 58.6 MiB | 1.14× | Yjs |
| 10 | Memory retained | 2.38 MiB | 3.16 MiB | 4.02 MiB | 4.39 MiB | 1.69× | Yjs |
| 50 | Result | correct | | error: timed out after 30 s | | | |
| 50 | Measured time | 2.31 s | 2.33 s | – | – | – |  |
| 50 | Throughput | 260 ops/s | 262 ops/s | – | – | – |  |
| 50 | Delivery p50 | 376 ms | 381 ms | – | – | – |  |
| 50 | Delivery p95 | 450 ms | 476 ms | – | – | – |  |
| 50 | Delivery p99 | 450 ms | 476 ms | – | – | – |  |
| 50 | Time to convergence | 441 ms | 476 ms | – | – | – |  |
| 50 | Operation p95 | 33.2 µs | 40.6 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | – | – | – |  |
| 50 | Peak memory | 188 MiB | 188 MiB | – | – | – |  |
| 50 | Memory retained | 44.4 MiB | 52 MiB | – | – | – |  |
