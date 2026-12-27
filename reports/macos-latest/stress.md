# Stress, many concurrent consumers: macos-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `6710fe9`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `6710fe9` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 21 s |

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
| 2 | Measured time | 3.88 ms | 4.1 ms | 3.15 ms | 3.27 ms | 0.812× | Loro |
| 2 | Throughput | 5,150 ops/s | 5,357 ops/s | 6,340 ops/s | 7,476 ops/s | 1.23× | Loro |
| 2 | Delivery p50 | 723 µs | 774 µs | 606 µs | 613 µs | 0.839× | Loro |
| 2 | Delivery p95 | 808 µs | 866 µs | 677 µs | 705 µs | 0.837× | Loro |
| 2 | Delivery p99 | 808 µs | 866 µs | 677 µs | 705 µs | 0.837× | Loro |
| 2 | Time to convergence | 773 µs | 774 µs | 521 µs | 595 µs | 0.674× | Loro |
| 2 | Operation p95 | 12.5 µs | 12.7 µs | 21.7 µs | 21.9 µs | 1.73× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 42.7 MiB | 42.7 MiB | 45.4 MiB | 45.4 MiB | 1.06× |  |
| 2 | Memory retained | 48 KiB | 128 KiB | 96 KiB | 96 KiB | 2× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 52.2 ms | 54.3 ms | 37.1 ms | 40.6 ms | 0.71× | Loro |
| 10 | Throughput | 1,915 ops/s | 1,999 ops/s | 2,697 ops/s | 2,862 ops/s | 1.41× | Loro |
| 10 | Delivery p50 | 10.1 ms | 10.4 ms | 7.03 ms | 7.88 ms | 0.698× | Loro |
| 10 | Delivery p95 | 10.6 ms | 11.5 ms | 8.92 ms | 10.2 ms | 0.841× | Loro |
| 10 | Delivery p99 | 10.6 ms | 11.5 ms | 8.92 ms | 10.2 ms | 0.841× | Loro |
| 10 | Time to convergence | 10 ms | 10.1 ms | 6.12 ms | 7.21 ms | 0.613× | Loro |
| 10 | Operation p95 | 18.1 µs | 18.5 µs | 34.2 µs | 37.7 µs | 1.89× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 101 KiB | 101 KiB | 5.89× | Yjs |
| 10 | Peak memory | 46 MiB | 46 MiB | 50.2 MiB | 50.2 MiB | 1.09× |  |
| 10 | Memory retained | 992 KiB | 1.47 MiB | 1.47 MiB | 2.3 MiB | 1.52× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.4 s | 1.6 s | 688 ms | 694 ms | 0.492× | Loro |
| 50 | Throughput | 358 ops/s | 369 ops/s | 726 ops/s | 737 ops/s | 2.03× | Loro |
| 50 | Delivery p50 | 273 ms | 302 ms | 138 ms | 143 ms | 0.506× | Loro |
| 50 | Delivery p95 | 320 ms | 431 ms | 160 ms | 179 ms | 0.499× | Loro |
| 50 | Delivery p99 | 320 ms | 431 ms | 160 ms | 179 ms | 0.499× | Loro |
| 50 | Time to convergence | 320 ms | 431 ms | 160 ms | 179 ms | 0.499× | Loro |
| 50 | Operation p95 | 27.6 µs | 57.2 µs | 12 µs | 15 µs | 0.434× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 2.4 MiB | 2.4 MiB | 6.37× | Yjs |
| 50 | Peak memory | 105 MiB | 105 MiB | 139 MiB | 139 MiB | 1.33× | Yjs |
| 50 | Memory retained | 19.1 MiB | 23.8 MiB | 29.3 MiB | 39.1 MiB | 1.53× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.72 ms | 5.18 ms | 8.08 ms | 9.31 ms | 1.71× |  |
| 2 | Throughput | 5,089 ops/s | 5,094 ops/s | 2,971 ops/s | 4,937 ops/s | 0.584× |  |
| 2 | Delivery p50 | 710 µs | 781 µs | 798 µs | 1.27 ms | 1.12× |  |
| 2 | Delivery p95 | 810 µs | 949 µs | 2 ms | 2.63 ms | 2.46× | Yjs |
| 2 | Delivery p99 | 810 µs | 949 µs | 2 ms | 2.63 ms | 2.46× | Yjs |
| 2 | Time to convergence | 810 µs | 949 µs | 2 ms | 2.63 ms | 2.46× | Yjs |
| 2 | Operation p95 | 27.3 µs | 36.2 µs | 71.7 µs | 102 µs | 2.63× | Yjs |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 43.9 MiB | 43.9 MiB | 47.3 MiB | 47.3 MiB | 1.08× |  |
| 2 | Memory retained | 256 KiB | 272 KiB | 352 KiB | 448 KiB | 1.38× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 52 ms | 55.1 ms | 50.8 ms | 55.3 ms | 0.977× |  |
| 10 | Throughput | 2,306 ops/s | 2,335 ops/s | 2,361 ops/s | 2,709 ops/s | 1.02× |  |
| 10 | Delivery p50 | 8.43 ms | 8.83 ms | 7.24 ms | 7.71 ms | 0.858× | Loro |
| 10 | Delivery p95 | 9.88 ms | 11.3 ms | 11.6 ms | 14.2 ms | 1.17× |  |
| 10 | Delivery p99 | 9.88 ms | 11.3 ms | 11.6 ms | 14.2 ms | 1.17× |  |
| 10 | Time to convergence | 8.91 ms | 11.3 ms | 11.6 ms | 14.2 ms | 1.3× |  |
| 10 | Operation p95 | 22.2 µs | 22.8 µs | 45.8 µs | 66.3 µs | 2.06× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 158 KiB | 158 KiB | 2.89× | Yjs |
| 10 | Peak memory | 51.6 MiB | 51.6 MiB | 59 MiB | 59 MiB | 1.14× | Yjs |
| 10 | Memory retained | 2.42 MiB | 3.2 MiB | 3.89 MiB | 4.75 MiB | 1.61× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.92 s | 2.04 s | 1.34 s | 1.41 s | 0.699× | Loro |
| 50 | Throughput | 313 ops/s | 351 ops/s | 447 ops/s | 547 ops/s | 1.43× | Loro |
| 50 | Delivery p50 | 288 ms | 342 ms | 192 ms | 210 ms | 0.665× | Loro |
| 50 | Delivery p95 | 383 ms | 452 ms | 371 ms | 400 ms | 0.97× |  |
| 50 | Delivery p99 | 383 ms | 452 ms | 371 ms | 400 ms | 0.97× |  |
| 50 | Time to convergence | 383 ms | 452 ms | 371 ms | 400 ms | 0.97× |  |
| 50 | Operation p95 | 26.9 µs | 27.4 µs | 43 µs | 47.5 µs | 1.6× | Yjs |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | 3.75 MiB | 3.8 MiB | 3.05× | Yjs |
| 50 | Peak memory | 188 MiB | 188 MiB | 261 MiB | 261 MiB | 1.39× | Yjs |
| 50 | Memory retained | 44.6 MiB | 52 MiB | 63.8 MiB | 84.5 MiB | 1.43× | Yjs |
