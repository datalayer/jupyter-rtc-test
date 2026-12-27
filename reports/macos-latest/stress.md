# Stress, many concurrent consumers: macos-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `6d9b86d`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `6d9b86d` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 1.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 4 min 57 s |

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
| Every client edits across the notebook | 50 | correct | error: timed out after 69 s |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 9.34 ms | 12.8 ms | 5.82 ms | 6.84 ms | 0.624× | Loro |
| 2 | Throughput | 2,142 ops/s | 2,227 ops/s | 3,434 ops/s | 3,579 ops/s | 1.6× | Loro |
| 2 | Delivery p50 | 1.69 ms | 2.3 ms | 977 µs | 1.32 ms | 0.577× | Loro |
| 2 | Delivery p95 | 2.75 ms | 2.94 ms | 1.44 ms | 1.5 ms | 0.524× | Loro |
| 2 | Delivery p99 | 2.75 ms | 2.94 ms | 1.44 ms | 1.5 ms | 0.524× | Loro |
| 2 | Time to convergence | 1.69 ms | 2.3 ms | 887 µs | 1.16 ms | 0.524× | Loro |
| 2 | Operation p95 | 42.4 µs | 53 µs | 51.2 µs | 56.6 µs | 1.21× |  |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 42.6 MiB | 42.6 MiB | 45.3 MiB | 45.3 MiB | 1.06× |  |
| 2 | Memory retained | 128 KiB | 176 KiB | 48 KiB | 80 KiB | 0.375× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 94.1 ms | 115 ms | 135 ms | 169 ms | 1.44× | Yjs |
| 10 | Throughput | 1,063 ops/s | 1,350 ops/s | 738 ops/s | 740 ops/s | 0.695× | Yjs |
| 10 | Delivery p50 | 17 ms | 23.4 ms | 27.7 ms | 32.4 ms | 1.63× | Yjs |
| 10 | Delivery p95 | 27.9 ms | 30.4 ms | 37.1 ms | 40.9 ms | 1.33× | Yjs |
| 10 | Delivery p99 | 27.9 ms | 30.4 ms | 37.1 ms | 40.9 ms | 1.33× | Yjs |
| 10 | Time to convergence | 17 ms | 30.4 ms | 37.1 ms | 40.9 ms | 2.18× | Yjs |
| 10 | Operation p95 | 56.5 µs | 59.1 µs | 39 µs | 63.7 µs | 0.69× |  |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 46 MiB | 46 MiB | 50 MiB | 50 MiB | 1.09× |  |
| 10 | Memory retained | 1.08 MiB | 1.55 MiB | 1.33 MiB | 2.12 MiB | 1.23× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.92 s | 2.12 s | 68.6 s | 77.5 s | 35.8× | Yjs |
| 50 | Throughput | 261 ops/s | 294 ops/s | 7 ops/s | 8 ops/s | 0.028× | Yjs |
| 50 | Delivery p50 | 387 ms | 414 ms | 19.5 s | 20.7 s | 50.3× | Yjs |
| 50 | Delivery p95 | 415 ms | 499 ms | 20.4 s | 24.7 s | 49.1× | Yjs |
| 50 | Delivery p99 | 415 ms | 499 ms | 20.4 s | 24.7 s | 49.1× | Yjs |
| 50 | Time to convergence | 368 ms | 405 ms | 19.5 s | 22.6 s | 52.9× | Yjs |
| 50 | Operation p95 | 47.4 µs | 77.3 µs | 34.8 µs | 42.9 µs | 0.735× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 6.44 MiB | 6.44 MiB | 17.1× | Yjs |
| 50 | Peak memory | 104 MiB | 104 MiB | 388 MiB | 388 MiB | 3.73× | Yjs |
| 50 | Memory retained | 18.9 MiB | 23.6 MiB | 110 MiB | 123 MiB | 5.84× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.29 ms | 5.39 ms | 7.77 ms | 13.4 ms | 1.47× | Yjs |
| 2 | Throughput | 4,537 ops/s | 4,544 ops/s | 3,090 ops/s | 3,637 ops/s | 0.681× | Yjs |
| 2 | Delivery p50 | 768 µs | 782 µs | 1.1 ms | 1.51 ms | 1.43× | Yjs |
| 2 | Delivery p95 | 1 ms | 1.21 ms | 1.86 ms | 3.13 ms | 1.85× | Yjs |
| 2 | Delivery p99 | 1 ms | 1.21 ms | 1.86 ms | 3.13 ms | 1.85× | Yjs |
| 2 | Time to convergence | 821 µs | 966 µs | 1.86 ms | 2.8 ms | 2.26× | Yjs |
| 2 | Operation p95 | 25.9 µs | 28.3 µs | 146 µs | 149 µs | 5.65× | Yjs |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 43.8 MiB | 43.8 MiB | 47.2 MiB | 47.2 MiB | 1.08× |  |
| 2 | Memory retained | 224 KiB | 272 KiB | 384 KiB | 384 KiB | 1.71× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 48.6 ms | 49.6 ms | 90.2 ms | 94.7 ms | 1.85× | Yjs |
| 10 | Throughput | 2,467 ops/s | 2,478 ops/s | 1,331 ops/s | 1,565 ops/s | 0.54× | Yjs |
| 10 | Delivery p50 | 7.64 ms | 7.7 ms | 12.2 ms | 12.6 ms | 1.6× | Yjs |
| 10 | Delivery p95 | 8.67 ms | 9.61 ms | 26.7 ms | 30.1 ms | 3.08× | Yjs |
| 10 | Delivery p99 | 8.67 ms | 9.61 ms | 26.7 ms | 30.1 ms | 3.08× | Yjs |
| 10 | Time to convergence | 8.67 ms | 9.61 ms | 26.7 ms | 30.1 ms | 3.08× | Yjs |
| 10 | Operation p95 | 21.6 µs | 23.1 µs | 36.8 µs | 37 µs | 1.71× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 51.4 MiB | 51.4 MiB | 58.9 MiB | 58.9 MiB | 1.15× | Yjs |
| 10 | Memory retained | 2.39 MiB | 3.16 MiB | 4.09 MiB | 4.52 MiB | 1.71× | Yjs |
| 50 | Result | correct | | error: timed out after 69 s | | | |
| 50 | Measured time | 1.83 s | 1.99 s | – | – | – |  |
| 50 | Throughput | 327 ops/s | 368 ops/s | – | – | – |  |
| 50 | Delivery p50 | 308 ms | 333 ms | – | – | – |  |
| 50 | Delivery p95 | 394 ms | 439 ms | – | – | – |  |
| 50 | Delivery p99 | 394 ms | 439 ms | – | – | – |  |
| 50 | Time to convergence | 394 ms | 439 ms | – | – | – |  |
| 50 | Operation p95 | 24.7 µs | 26.7 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | – | – | – |  |
| 50 | Peak memory | 188 MiB | 188 MiB | – | – | – |  |
| 50 | Memory retained | 44.4 MiB | 51.9 MiB | – | – | – |  |
