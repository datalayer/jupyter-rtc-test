# Stress, many concurrent consumers: macos-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `d178db3`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `d178db3` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 24 s |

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
| 2 | Measured time | 5.36 ms | 5.71 ms | 3.51 ms | 4.48 ms | 0.656× | Loro |
| 2 | Throughput | 3,734 ops/s | 3,738 ops/s | 5,691 ops/s | 5,868 ops/s | 1.52× | Loro |
| 2 | Delivery p50 | 1.03 ms | 1.06 ms | 636 µs | 881 µs | 0.619× | Loro |
| 2 | Delivery p95 | 1.18 ms | 1.45 ms | 806 µs | 906 µs | 0.684× | Loro |
| 2 | Delivery p99 | 1.18 ms | 1.45 ms | 806 µs | 906 µs | 0.684× | Loro |
| 2 | Time to convergence | 1.18 ms | 1.45 ms | 696 µs | 906 µs | 0.59× |  |
| 2 | Operation p95 | 18.4 µs | 29.5 µs | 26.6 µs | 50.6 µs | 1.45× |  |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 42.4 MiB | 42.4 MiB | 45.2 MiB | 45.2 MiB | 1.07× |  |
| 2 | Memory retained | 80 KiB | 96 KiB | 80 KiB | 96 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 50.3 ms | 51.9 ms | 48.2 ms | 53.7 ms | 0.957× |  |
| 10 | Throughput | 1,987 ops/s | 2,112 ops/s | 2,075 ops/s | 2,651 ops/s | 1.04× |  |
| 10 | Delivery p50 | 9.53 ms | 10.5 ms | 8.04 ms | 9.68 ms | 0.844× |  |
| 10 | Delivery p95 | 10.8 ms | 11 ms | 12.3 ms | 18.1 ms | 1.14× |  |
| 10 | Delivery p99 | 10.8 ms | 11 ms | 12.3 ms | 18.1 ms | 1.14× |  |
| 10 | Time to convergence | 10.8 ms | 11 ms | 8.04 ms | 9.68 ms | 0.747× |  |
| 10 | Operation p95 | 15.3 µs | 19.5 µs | 33.1 µs | 49.3 µs | 2.16× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 101 KiB | 103 KiB | 5.89× | Yjs |
| 10 | Peak memory | 46 MiB | 46 MiB | 49.9 MiB | 49.9 MiB | 1.08× |  |
| 10 | Memory retained | 1 MiB | 1.52 MiB | 1.3 MiB | 2.09 MiB | 1.3× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.63 s | 1.64 s | 855 ms | 981 ms | 0.526× | Loro |
| 50 | Throughput | 307 ops/s | 321 ops/s | 585 ops/s | 617 ops/s | 1.9× | Loro |
| 50 | Delivery p50 | 325 ms | 329 ms | 173 ms | 217 ms | 0.532× | Loro |
| 50 | Delivery p95 | 385 ms | 402 ms | 187 ms | 225 ms | 0.484× | Loro |
| 50 | Delivery p99 | 385 ms | 402 ms | 187 ms | 225 ms | 0.484× | Loro |
| 50 | Time to convergence | 385 ms | 402 ms | 173 ms | 221 ms | 0.449× | Loro |
| 50 | Operation p95 | 37.7 µs | 43.9 µs | 23.5 µs | 26 µs | 0.625× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 2.4 MiB | 2.4 MiB | 6.37× | Yjs |
| 50 | Peak memory | 104 MiB | 104 MiB | 144 MiB | 144 MiB | 1.38× | Yjs |
| 50 | Memory retained | 19 MiB | 23.8 MiB | 29.4 MiB | 39.9 MiB | 1.55× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.12 ms | 8.26 ms | 4.7 ms | 4.79 ms | 0.579× | Loro |
| 2 | Throughput | 2,957 ops/s | 3,145 ops/s | 5,104 ops/s | 5,562 ops/s | 1.73× | Loro |
| 2 | Delivery p50 | 1.22 ms | 1.34 ms | 604 µs | 637 µs | 0.497× | Loro |
| 2 | Delivery p95 | 1.64 ms | 1.95 ms | 998 µs | 1.04 ms | 0.607× | Loro |
| 2 | Delivery p99 | 1.64 ms | 1.95 ms | 998 µs | 1.04 ms | 0.607× | Loro |
| 2 | Time to convergence | 1.48 ms | 1.95 ms | 998 µs | 1.04 ms | 0.672× | Loro |
| 2 | Operation p95 | 40.8 µs | 65.3 µs | 50.8 µs | 52.7 µs | 1.24× |  |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 43.8 MiB | 43.8 MiB | 47.2 MiB | 47.2 MiB | 1.08× |  |
| 2 | Memory retained | 240 KiB | 256 KiB | 368 KiB | 416 KiB | 1.53× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 62.3 ms | 80 ms | 38.8 ms | 40.2 ms | 0.623× | Loro |
| 10 | Throughput | 1,926 ops/s | 2,251 ops/s | 3,090 ops/s | 3,136 ops/s | 1.6× | Loro |
| 10 | Delivery p50 | 9.65 ms | 10.6 ms | 5.44 ms | 5.68 ms | 0.564× | Loro |
| 10 | Delivery p95 | 12.7 ms | 20.3 ms | 9.36 ms | 9.49 ms | 0.739× |  |
| 10 | Delivery p99 | 12.7 ms | 20.3 ms | 9.36 ms | 9.49 ms | 0.739× |  |
| 10 | Time to convergence | 9.91 ms | 20.3 ms | 9.36 ms | 9.49 ms | 0.944× |  |
| 10 | Operation p95 | 27.6 µs | 30.3 µs | 31.6 µs | 39.6 µs | 1.14× |  |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 158 KiB | 158 KiB | 2.89× | Yjs |
| 10 | Peak memory | 51.5 MiB | 51.5 MiB | 59.1 MiB | 59.1 MiB | 1.15× | Yjs |
| 10 | Memory retained | 2.39 MiB | 3.16 MiB | 4.06 MiB | 4.75 MiB | 1.7× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.04 s | 2.2 s | 1.21 s | 1.36 s | 0.593× | Loro |
| 50 | Throughput | 294 ops/s | 296 ops/s | 496 ops/s | 499 ops/s | 1.69× | Loro |
| 50 | Delivery p50 | 303 ms | 354 ms | 174 ms | 208 ms | 0.575× | Loro |
| 50 | Delivery p95 | 446 ms | 515 ms | 374 ms | 398 ms | 0.839× | Loro |
| 50 | Delivery p99 | 446 ms | 515 ms | 374 ms | 398 ms | 0.839× | Loro |
| 50 | Time to convergence | 446 ms | 515 ms | 374 ms | 398 ms | 0.839× | Loro |
| 50 | Operation p95 | 29.2 µs | 32.1 µs | 39.5 µs | 44.7 µs | 1.35× | Yjs |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | 3.75 MiB | 3.75 MiB | 3.05× | Yjs |
| 50 | Peak memory | 187 MiB | 187 MiB | 260 MiB | 260 MiB | 1.39× | Yjs |
| 50 | Memory retained | 44.5 MiB | 51.1 MiB | 70.6 MiB | 77 MiB | 1.58× | Yjs |
