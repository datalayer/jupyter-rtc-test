# Stress, many concurrent consumers: ubuntu-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `eaede86`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `eaede86` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 2 min 27 s |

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

Levels run here: 2, 10, 50, 100 clients.

| Scenario | Clients | Yjs | Loro |
|---|---|---|---|
| Every client types in the same cell | 2 | correct | correct |
| Every client types in the same cell | 10 | correct | correct |
| Every client types in the same cell | 50 | correct | correct |
| Every client types in the same cell | 100 | correct | correct |
| Every client edits across the notebook | 2 | correct | correct |
| Every client edits across the notebook | 10 | correct | correct |
| Every client edits across the notebook | 50 | correct | correct |
| Every client edits across the notebook | 100 | correct | correct |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.79 ms | 6.85 ms | 4.46 ms | 4.63 ms | 0.657× | Loro |
| 2 | Throughput | 2,944 ops/s | 2,950 ops/s | 4,480 ops/s | 4,550 ops/s | 1.52× | Loro |
| 2 | Delivery p50 | 1.27 ms | 1.28 ms | 816 µs | 846 µs | 0.643× | Loro |
| 2 | Delivery p95 | 1.31 ms | 1.37 ms | 881 µs | 926 µs | 0.675× | Loro |
| 2 | Delivery p99 | 1.31 ms | 1.37 ms | 881 µs | 926 µs | 0.675× | Loro |
| 2 | Time to convergence | 1.26 ms | 1.3 ms | 816 µs | 826 µs | 0.646× | Loro |
| 2 | Operation p95 | 24.6 µs | 26 µs | 33 µs | 35.6 µs | 1.34× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 39.2 MiB | 39.2 MiB | 42.3 MiB | 42.3 MiB | 1.08× |  |
| 2 | Memory retained | 100 KiB | 116 KiB | 60 KiB | 68 KiB | 0.6× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 85.5 ms | 86.3 ms | 48.2 ms | 48.4 ms | 0.564× | Loro |
| 10 | Throughput | 1,170 ops/s | 1,177 ops/s | 2,074 ops/s | 2,082 ops/s | 1.77× | Loro |
| 10 | Delivery p50 | 16.7 ms | 16.8 ms | 9.39 ms | 9.44 ms | 0.562× | Loro |
| 10 | Delivery p95 | 16.9 ms | 17.1 ms | 9.51 ms | 9.66 ms | 0.564× | Loro |
| 10 | Delivery p99 | 16.9 ms | 17.1 ms | 9.51 ms | 9.66 ms | 0.564× | Loro |
| 10 | Time to convergence | 16.7 ms | 16.7 ms | 9.41 ms | 9.51 ms | 0.564× | Loro |
| 10 | Operation p95 | 27.4 µs | 27.6 µs | 28 µs | 29.7 µs | 1.02× |  |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 101 KiB | 101 KiB | 5.89× | Yjs |
| 10 | Peak memory | 42.3 MiB | 42.3 MiB | 46.6 MiB | 46.6 MiB | 1.1× |  |
| 10 | Memory retained | 1020 KiB | 1.37 MiB | 1.19 MiB | 1.83 MiB | 1.19× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.99 s | 2 s | 1.03 s | 1.04 s | 0.519× | Loro |
| 50 | Throughput | 251 ops/s | 251 ops/s | 484 ops/s | 486 ops/s | 1.93× | Loro |
| 50 | Delivery p50 | 402 ms | 402 ms | 215 ms | 216 ms | 0.534× | Loro |
| 50 | Delivery p95 | 411 ms | 414 ms | 235 ms | 237 ms | 0.573× | Loro |
| 50 | Delivery p99 | 411 ms | 414 ms | 235 ms | 237 ms | 0.573× | Loro |
| 50 | Time to convergence | 411 ms | 414 ms | 235 ms | 237 ms | 0.573× | Loro |
| 50 | Operation p95 | 56.6 µs | 56.7 µs | 27.8 µs | 28.5 µs | 0.491× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 2.4 MiB | 2.4 MiB | 6.37× | Yjs |
| 50 | Peak memory | 97.6 MiB | 97.6 MiB | 132 MiB | 132 MiB | 1.35× | Yjs |
| 50 | Memory retained | 18.6 MiB | 21.3 MiB | 29 MiB | 32.4 MiB | 1.56× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 11.2 s | 11.3 s | 4.89 s | 4.9 s | 0.439× | Loro |
| 100 | Throughput | 90 ops/s | 90 ops/s | 204 ops/s | 205 ops/s | 2.28× | Loro |
| 100 | Delivery p50 | 2.29 s | 2.34 s | 1.04 s | 1.05 s | 0.456× | Loro |
| 100 | Delivery p95 | 2.46 s | 2.47 s | 1.18 s | 1.18 s | 0.481× | Loro |
| 100 | Delivery p99 | 2.46 s | 2.47 s | 1.18 s | 1.18 s | 0.481× | Loro |
| 100 | Time to convergence | 2.46 s | 2.47 s | 1.18 s | 1.18 s | 0.481× | Loro |
| 100 | Operation p95 | 100 µs | 101 µs | 26 µs | 27.5 µs | 0.259× | Loro |
| 100 | Bytes on the wire | 1.48 MiB | 1.48 MiB | 9.55 MiB | 9.55 MiB | 6.44× | Yjs |
| 100 | Peak memory | 257 MiB | 257 MiB | 387 MiB | 387 MiB | 1.51× | Yjs |
| 100 | Memory retained | 70.5 MiB | 77.2 MiB | 112 MiB | 123 MiB | 1.6× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.67 ms | 8.73 ms | 6.47 ms | 6.47 ms | 0.746× | Loro |
| 2 | Throughput | 2,767 ops/s | 2,788 ops/s | 3,710 ops/s | 3,733 ops/s | 1.34× | Loro |
| 2 | Delivery p50 | 1.3 ms | 1.33 ms | 819 µs | 836 µs | 0.629× | Loro |
| 2 | Delivery p95 | 1.42 ms | 1.47 ms | 1.31 ms | 1.34 ms | 0.924× |  |
| 2 | Delivery p99 | 1.42 ms | 1.47 ms | 1.31 ms | 1.34 ms | 0.924× |  |
| 2 | Time to convergence | 1.42 ms | 1.47 ms | 1.31 ms | 1.34 ms | 0.924× |  |
| 2 | Operation p95 | 64.9 µs | 76.3 µs | 80.7 µs | 112 µs | 1.24× | Yjs |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 40.3 MiB | 40.3 MiB | 44.2 MiB | 44.2 MiB | 1.1× |  |
| 2 | Memory retained | 240 KiB | 244 KiB | 248 KiB | 284 KiB | 1.03× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 106 ms | 106 ms | 67.4 ms | 69.6 ms | 0.638× | Loro |
| 10 | Throughput | 1,134 ops/s | 1,135 ops/s | 1,779 ops/s | 1,785 ops/s | 1.57× | Loro |
| 10 | Delivery p50 | 16.7 ms | 16.8 ms | 9.43 ms | 9.72 ms | 0.565× | Loro |
| 10 | Delivery p95 | 18.8 ms | 18.9 ms | 15.9 ms | 16.4 ms | 0.846× | Loro |
| 10 | Delivery p99 | 18.8 ms | 18.9 ms | 15.9 ms | 16.4 ms | 0.846× | Loro |
| 10 | Time to convergence | 18.8 ms | 18.9 ms | 15.9 ms | 16.4 ms | 0.846× | Loro |
| 10 | Operation p95 | 62.4 µs | 64.1 µs | 78.6 µs | 81.1 µs | 1.26× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 158 KiB | 158 KiB | 2.89× | Yjs |
| 10 | Peak memory | 48 MiB | 48 MiB | 54.9 MiB | 54.9 MiB | 1.14× | Yjs |
| 10 | Memory retained | 2.5 MiB | 2.94 MiB | 3.71 MiB | 4.23 MiB | 1.49× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.57 s | 2.59 s | 1.51 s | 1.51 s | 0.587× | Loro |
| 50 | Throughput | 234 ops/s | 235 ops/s | 398 ops/s | 401 ops/s | 1.7× | Loro |
| 50 | Delivery p50 | 416 ms | 422 ms | 222 ms | 226 ms | 0.534× | Loro |
| 50 | Delivery p95 | 499 ms | 502 ms | 415 ms | 418 ms | 0.832× | Loro |
| 50 | Delivery p99 | 499 ms | 502 ms | 415 ms | 418 ms | 0.832× | Loro |
| 50 | Time to convergence | 499 ms | 502 ms | 415 ms | 418 ms | 0.832× | Loro |
| 50 | Operation p95 | 63.5 µs | 64.2 µs | 82.2 µs | 83.2 µs | 1.29× | Yjs |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | 3.75 MiB | 3.75 MiB | 3.05× | Yjs |
| 50 | Peak memory | 182 MiB | 182 MiB | 246 MiB | 246 MiB | 1.35× | Yjs |
| 50 | Memory retained | 45.2 MiB | 48.3 MiB | 67.4 MiB | 67.7 MiB | 1.49× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 14.1 s | 14.2 s | 6.99 s | 7.01 s | 0.496× | Loro |
| 100 | Throughput | 85 ops/s | 86 ops/s | 172 ops/s | 172 ops/s | 2.02× | Loro |
| 100 | Delivery p50 | 2.35 s | 2.42 s | 1.04 s | 1.04 s | 0.444× | Loro |
| 100 | Delivery p95 | 2.78 s | 2.81 s | 2 s | 2.03 s | 0.719× | Loro |
| 100 | Delivery p99 | 2.78 s | 2.81 s | 2 s | 2.03 s | 0.719× | Loro |
| 100 | Time to convergence | 2.78 s | 2.81 s | 2 s | 2.03 s | 0.719× | Loro |
| 100 | Operation p95 | 70 µs | 71.4 µs | 82.3 µs | 82.6 µs | 1.17× | Yjs |
| 100 | Bytes on the wire | 4.87 MiB | 4.87 MiB | 15 MiB | 15 MiB | 3.07× | Yjs |
| 100 | Peak memory | 562 MiB | 562 MiB | 798 MiB | 798 MiB | 1.42× | Yjs |
| 100 | Memory retained | 169 MiB | 176 MiB | 246 MiB | 263 MiB | 1.46× | Yjs |
