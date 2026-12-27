# Stress, many concurrent consumers: macos-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `74da74a`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `74da74a` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.0.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 6 min 48 s |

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
| Every client edits across the notebook | 50 | correct | error: timed out after 170 s |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.2 ms | 4.27 ms | 2.93 ms | 3.18 ms | 0.699× | Loro |
| 2 | Throughput | 4,764 ops/s | 4,797 ops/s | 6,815 ops/s | 6,962 ops/s | 1.43× | Loro |
| 2 | Delivery p50 | 780 µs | 819 µs | 522 µs | 608 µs | 0.669× | Loro |
| 2 | Delivery p95 | 887 µs | 913 µs | 645 µs | 669 µs | 0.728× | Loro |
| 2 | Delivery p99 | 887 µs | 913 µs | 645 µs | 669 µs | 0.728× | Loro |
| 2 | Time to convergence | 877 µs | 913 µs | 545 µs | 631 µs | 0.622× | Loro |
| 2 | Operation p95 | 13.8 µs | 16 µs | 23.1 µs | 29.7 µs | 1.67× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 42.7 MiB | 42.7 MiB | 45.4 MiB | 45.4 MiB | 1.06× |  |
| 2 | Memory retained | 80 KiB | 128 KiB | 80 KiB | 80 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 40.3 ms | 40.6 ms | 93.2 ms | 105 ms | 2.31× | Yjs |
| 10 | Throughput | 2,483 ops/s | 2,622 ops/s | 1,073 ops/s | 1,089 ops/s | 0.432× | Yjs |
| 10 | Delivery p50 | 7.73 ms | 7.94 ms | 20.2 ms | 22.2 ms | 2.61× | Yjs |
| 10 | Delivery p95 | 8.07 ms | 8.3 ms | 21.9 ms | 24.3 ms | 2.72× | Yjs |
| 10 | Delivery p99 | 8.07 ms | 8.3 ms | 21.9 ms | 24.3 ms | 2.72× | Yjs |
| 10 | Time to convergence | 7.75 ms | 7.92 ms | 21.4 ms | 21.9 ms | 2.76× | Yjs |
| 10 | Operation p95 | 12.2 µs | 12.5 µs | 23.6 µs | 27.6 µs | 1.93× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 46 MiB | 46 MiB | 50.2 MiB | 50.2 MiB | 1.09× |  |
| 10 | Memory retained | 1008 KiB | 1.52 MiB | 1.38 MiB | 2.31 MiB | 1.4× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.22 s | 1.86 s | 76 s | 81.8 s | 62.5× | Yjs |
| 50 | Throughput | 411 ops/s | 423 ops/s | 7 ops/s | 8 ops/s | 0.016× | Yjs |
| 50 | Delivery p50 | 249 ms | 270 ms | 19.1 s | 21.3 s | 76.9× | Yjs |
| 50 | Delivery p95 | 264 ms | 650 ms | 22.2 s | 30.2 s | 84.1× | Yjs |
| 50 | Delivery p99 | 264 ms | 650 ms | 22.2 s | 30.2 s | 84.1× | Yjs |
| 50 | Time to convergence | 258 ms | 270 ms | 22.2 s | 23.5 s | 86× | Yjs |
| 50 | Operation p95 | 22.5 µs | 36.3 µs | 37.5 µs | 48.9 µs | 1.67× |  |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 6.44 MiB | 6.44 MiB | 17.1× | Yjs |
| 50 | Peak memory | 104 MiB | 104 MiB | 374 MiB | 374 MiB | 3.59× | Yjs |
| 50 | Memory retained | 19 MiB | 23.4 MiB | 110 MiB | 122 MiB | 5.81× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 13.9 ms | 14.7 ms | 5.45 ms | 9.07 ms | 0.394× | Loro |
| 2 | Throughput | 1,733 ops/s | 1,935 ops/s | 4,402 ops/s | 4,623 ops/s | 2.54× | Loro |
| 2 | Delivery p50 | 2.21 ms | 2.27 ms | 623 µs | 1.17 ms | 0.283× | Loro |
| 2 | Delivery p95 | 2.45 ms | 2.68 ms | 1.89 ms | 2.33 ms | 0.771× |  |
| 2 | Delivery p99 | 2.45 ms | 2.68 ms | 1.89 ms | 2.33 ms | 0.771× |  |
| 2 | Time to convergence | 2.45 ms | 2.47 ms | 1.14 ms | 2.33 ms | 0.464× |  |
| 2 | Operation p95 | 109 µs | 159 µs | 74.8 µs | 102 µs | 0.685× |  |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 43.7 MiB | 43.7 MiB | 47 MiB | 47 MiB | 1.08× |  |
| 2 | Memory retained | 256 KiB | 256 KiB | 304 KiB | 352 KiB | 1.19× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 94 ms | 96.6 ms | 112 ms | 125 ms | 1.19× | Yjs |
| 10 | Throughput | 1,276 ops/s | 1,586 ops/s | 1,074 ops/s | 1,120 ops/s | 0.841× | Yjs |
| 10 | Delivery p50 | 13.1 ms | 15.5 ms | 14.7 ms | 14.9 ms | 1.12× |  |
| 10 | Delivery p95 | 20 ms | 24.1 ms | 33.2 ms | 34.1 ms | 1.66× | Yjs |
| 10 | Delivery p99 | 20 ms | 24.1 ms | 33.2 ms | 34.1 ms | 1.66× | Yjs |
| 10 | Time to convergence | 13.8 ms | 17.1 ms | 33.2 ms | 34.1 ms | 2.41× | Yjs |
| 10 | Operation p95 | 42.9 µs | 90.2 µs | 68.2 µs | 112 µs | 1.59× |  |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 51.6 MiB | 51.6 MiB | 58.6 MiB | 58.6 MiB | 1.14× | Yjs |
| 10 | Memory retained | 2.42 MiB | 3.06 MiB | 3.91 MiB | 4.36 MiB | 1.61× | Yjs |
| 50 | Result | correct | | error: timed out after 170 s | | | |
| 50 | Measured time | 2.16 s | 2.2 s | – | – | – |  |
| 50 | Throughput | 278 ops/s | 285 ops/s | – | – | – |  |
| 50 | Delivery p50 | 319 ms | 320 ms | – | – | – |  |
| 50 | Delivery p95 | 492 ms | 530 ms | – | – | – |  |
| 50 | Delivery p99 | 492 ms | 530 ms | – | – | – |  |
| 50 | Time to convergence | 492 ms | 530 ms | – | – | – |  |
| 50 | Operation p95 | 28.5 µs | 31.2 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | – | – | – |  |
| 50 | Peak memory | 187 MiB | 187 MiB | – | – | – |  |
| 50 | Memory retained | 44.2 MiB | 51.7 MiB | – | – | – |  |
