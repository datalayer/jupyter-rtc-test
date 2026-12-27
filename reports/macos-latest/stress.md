# Stress, many concurrent consumers: macos-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `eaede86`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `eaede86` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 29 s |

## How to read

- **Median** and **p95** are taken over the 3 repetitions of a cell, the warm-up left out. With 3 repetitions the p95 is the slowest one.
- Rows named p50, p95 or p99 are percentiles over the operations (or the rounds) inside one repetition; the columns then give the median and the p95 of that percentile over the repetitions.
- **Loro / Yjs** is the ratio of the two medians: under 1 means the Loro figure is the lower one.
- **Better** names a side only when the difference is larger than 10% and the spreads of the repetitions do not overlap. Empty means this run cannot tell them apart, or the row is a plain fact.
- **Result**: `correct` means every client and the server ended with the same notebook, and that notebook is the expected one. The expected one is computed from the operations the clients issued, without any CRDT: the cells that were loaded and inserted, each once, and in each cell the characters that were there and those typed into it, each once, the initial ones in their order. Where concurrent characters land between the others is each library's choice and is not judged.
- **`did not converge`**: the replicas ended different from each other, or never agreed in the time a round may take. **`converged to another value`**: they all agree, but on a notebook that is not the expected one; what is missing or in excess follows. A timeout and an error are reported as such. Any of these is a failure, logged when it happens; the levels above a failed one are not run.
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
| Every client edits across the notebook | 50 | correct | correct |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.98 ms | 7.69 ms | 4.14 ms | 4.5 ms | 0.692× | Loro |
| 2 | Throughput | 3,344 ops/s | 3,637 ops/s | 4,830 ops/s | 4,997 ops/s | 1.44× | Loro |
| 2 | Delivery p50 | 1.15 ms | 1.49 ms | 731 µs | 799 µs | 0.634× | Loro |
| 2 | Delivery p95 | 1.33 ms | 2.08 ms | 921 µs | 1.14 ms | 0.694× | Loro |
| 2 | Delivery p99 | 1.33 ms | 2.08 ms | 921 µs | 1.14 ms | 0.694× | Loro |
| 2 | Time to convergence | 1.33 ms | 1.49 ms | 696 µs | 730 µs | 0.524× | Loro |
| 2 | Operation p95 | 16.9 µs | 22.6 µs | 28.5 µs | 39.2 µs | 1.68× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 42.8 MiB | 42.8 MiB | 45.4 MiB | 45.4 MiB | 1.06× |  |
| 2 | Memory retained | 128 KiB | 128 KiB | 96 KiB | 96 KiB | 0.75× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 50.4 ms | 52.3 ms | 45.2 ms | 45.6 ms | 0.897× | Loro |
| 10 | Throughput | 1,982 ops/s | 1,991 ops/s | 2,210 ops/s | 2,329 ops/s | 1.12× | Loro |
| 10 | Delivery p50 | 9.85 ms | 10 ms | 7.93 ms | 8.44 ms | 0.806× | Loro |
| 10 | Delivery p95 | 10.4 ms | 11.3 ms | 12.1 ms | 12.6 ms | 1.17× |  |
| 10 | Delivery p99 | 10.4 ms | 11.3 ms | 12.1 ms | 12.6 ms | 1.17× |  |
| 10 | Time to convergence | 9.48 ms | 10.5 ms | 7.9 ms | 12.6 ms | 0.834× |  |
| 10 | Operation p95 | 18 µs | 54.5 µs | 33.5 µs | 62.2 µs | 1.86× |  |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 101 KiB | 103 KiB | 5.89× | Yjs |
| 10 | Peak memory | 45.9 MiB | 45.9 MiB | 50 MiB | 50 MiB | 1.09× |  |
| 10 | Memory retained | 1.02 MiB | 1.59 MiB | 1.3 MiB | 2.05 MiB | 1.28× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.18 s | 2.23 s | 925 ms | 940 ms | 0.424× | Loro |
| 50 | Throughput | 230 ops/s | 243 ops/s | 541 ops/s | 565 ops/s | 2.36× | Loro |
| 50 | Delivery p50 | 449 ms | 459 ms | 191 ms | 196 ms | 0.427× | Loro |
| 50 | Delivery p95 | 476 ms | 557 ms | 216 ms | 221 ms | 0.453× | Loro |
| 50 | Delivery p99 | 476 ms | 557 ms | 216 ms | 221 ms | 0.453× | Loro |
| 50 | Time to convergence | 476 ms | 557 ms | 216 ms | 221 ms | 0.453× | Loro |
| 50 | Operation p95 | 55.5 µs | 78.2 µs | 24.5 µs | 27.5 µs | 0.442× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 2.4 MiB | 2.4 MiB | 6.37× | Yjs |
| 50 | Peak memory | 104 MiB | 104 MiB | 144 MiB | 144 MiB | 1.38× | Yjs |
| 50 | Memory retained | 18.9 MiB | 23.8 MiB | 29.5 MiB | 39.6 MiB | 1.56× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 11.3 ms | 11.8 ms | 7.72 ms | 11.6 ms | 0.685× |  |
| 2 | Throughput | 2,129 ops/s | 2,208 ops/s | 3,107 ops/s | 3,563 ops/s | 1.46× |  |
| 2 | Delivery p50 | 1.64 ms | 1.71 ms | 1.05 ms | 1.42 ms | 0.643× |  |
| 2 | Delivery p95 | 2.47 ms | 2.6 ms | 2 ms | 3.26 ms | 0.81× |  |
| 2 | Delivery p99 | 2.47 ms | 2.6 ms | 2 ms | 3.26 ms | 0.81× |  |
| 2 | Time to convergence | 2.47 ms | 2.6 ms | 2 ms | 3.26 ms | 0.81× |  |
| 2 | Operation p95 | 114 µs | 152 µs | 75 µs | 159 µs | 0.655× |  |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 43.9 MiB | 43.9 MiB | 47.3 MiB | 47.3 MiB | 1.08× |  |
| 2 | Memory retained | 240 KiB | 272 KiB | 336 KiB | 400 KiB | 1.4× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 98.1 ms | 104 ms | 60.9 ms | 63.3 ms | 0.621× | Loro |
| 10 | Throughput | 1,223 ops/s | 1,276 ops/s | 1,970 ops/s | 2,489 ops/s | 1.61× | Loro |
| 10 | Delivery p50 | 15.2 ms | 15.3 ms | 8.19 ms | 8.72 ms | 0.539× | Loro |
| 10 | Delivery p95 | 17.4 ms | 25 ms | 14.1 ms | 14.5 ms | 0.812× | Loro |
| 10 | Delivery p99 | 17.4 ms | 25 ms | 14.1 ms | 14.5 ms | 0.812× | Loro |
| 10 | Time to convergence | 17.4 ms | 19.7 ms | 14.1 ms | 14.5 ms | 0.812× | Loro |
| 10 | Operation p95 | 44.9 µs | 87.9 µs | 50.2 µs | 51.8 µs | 1.12× |  |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 158 KiB | 158 KiB | 2.89× | Yjs |
| 10 | Peak memory | 51.4 MiB | 51.4 MiB | 58.7 MiB | 58.7 MiB | 1.14× | Yjs |
| 10 | Memory retained | 2.36 MiB | 3.03 MiB | 3.81 MiB | 4.48 MiB | 1.62× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.77 s | 3.14 s | 1.32 s | 1.58 s | 0.477× | Loro |
| 50 | Throughput | 217 ops/s | 261 ops/s | 454 ops/s | 523 ops/s | 2.1× | Loro |
| 50 | Delivery p50 | 419 ms | 536 ms | 185 ms | 232 ms | 0.442× | Loro |
| 50 | Delivery p95 | 598 ms | 610 ms | 361 ms | 393 ms | 0.603× | Loro |
| 50 | Delivery p99 | 598 ms | 610 ms | 361 ms | 393 ms | 0.603× | Loro |
| 50 | Time to convergence | 561 ms | 610 ms | 361 ms | 393 ms | 0.644× | Loro |
| 50 | Operation p95 | 35.2 µs | 61 µs | 87.9 µs | 122 µs | 2.5× |  |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | 3.75 MiB | 3.75 MiB | 3.05× | Yjs |
| 50 | Peak memory | 188 MiB | 188 MiB | 258 MiB | 258 MiB | 1.38× | Yjs |
| 50 | Memory retained | 44.4 MiB | 51.9 MiB | 64.3 MiB | 81 MiB | 1.45× | Yjs |
