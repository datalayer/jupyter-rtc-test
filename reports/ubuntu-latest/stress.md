# Stress, many concurrent consumers: ubuntu-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `c66c33f`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `c66c33f` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 1.1.2 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 8 min 35 s |

## How to read

- **Median** and **p95** are taken over the 3 repetitions of a cell, the warm-up left out. With 3 repetitions the p95 is the slowest one.
- Rows named p50, p95 or p99 are percentiles over the operations (or the rounds) inside one repetition; the columns then give the median and the p95 of that percentile over the repetitions.
- **Loro / Yjs** is the ratio of the two medians: under 1 means the Loro figure is the lower one.
- **Better** names a side only when the difference is larger than 10% and the spreads of the repetitions do not overlap. Empty means this run cannot tell them apart, or the row is a plain fact.
- **Result**: `correct` means every client and the server ended with the same notebook and no edit was lost or doubled. Anything else is what went wrong; the levels above a failed one are not run.
- **Measured time** is all rounds of one repetition: the edits and the wait until every replica agrees. **Time to convergence** is that wait for the last round. **Delivery** percentiles are over the rounds.
- **Peak memory** is of the one process that holds the server and all the clients, interpreter included: the server's share is not measured apart.

## Outcome

Levels run here: 2, 10, 50, 100 clients.

| Scenario | Clients | Yjs | Loro |
|---|---|---|---|
| Every client types in the same cell | 2 | correct | correct |
| Every client types in the same cell | 10 | correct | correct |
| Every client types in the same cell | 50 | correct | correct |
| Every client types in the same cell | 100 | correct | error: timed out after 240 s |
| Every client edits across the notebook | 2 | correct | correct |
| Every client edits across the notebook | 10 | correct | correct |
| Every client edits across the notebook | 50 | correct | error: timed out after 30 s |
| Every client edits across the notebook | 100 | the time budget of the run was used up | not run: 50 clients did not pass |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.37 ms | 4.4 ms | 3.44 ms | 3.5 ms | 0.787× | Loro |
| 2 | Throughput | 4,574 ops/s | 4,706 ops/s | 5,812 ops/s | 5,876 ops/s | 1.27× | Loro |
| 2 | Delivery p50 | 812 µs | 840 µs | 647 µs | 650 µs | 0.797× | Loro |
| 2 | Delivery p95 | 841 µs | 864 µs | 713 µs | 731 µs | 0.847× | Loro |
| 2 | Delivery p99 | 841 µs | 864 µs | 713 µs | 731 µs | 0.847× | Loro |
| 2 | Time to convergence | 763 µs | 789 µs | 616 µs | 640 µs | 0.808× | Loro |
| 2 | Operation p95 | 19.9 µs | 35.6 µs | 24.4 µs | 25.2 µs | 1.22× |  |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 39 MiB | 39 MiB | 42.3 MiB | 42.3 MiB | 1.09× |  |
| 2 | Memory retained | 96 KiB | 100 KiB | 72 KiB | 72 KiB | 0.75× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 54.9 ms | 55.3 ms | 113 ms | 114 ms | 2.06× | Yjs |
| 10 | Throughput | 1,823 ops/s | 1,824 ops/s | 884 ops/s | 904 ops/s | 0.485× | Yjs |
| 10 | Delivery p50 | 10.6 ms | 10.7 ms | 24.9 ms | 24.9 ms | 2.34× | Yjs |
| 10 | Delivery p95 | 10.9 ms | 11 ms | 25.6 ms | 25.6 ms | 2.35× | Yjs |
| 10 | Delivery p99 | 10.9 ms | 11 ms | 25.6 ms | 25.6 ms | 2.35× | Yjs |
| 10 | Time to convergence | 10.7 ms | 11 ms | 25.5 ms | 25.6 ms | 2.39× | Yjs |
| 10 | Operation p95 | 22.5 µs | 24 µs | 30.7 µs | 32.9 µs | 1.37× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 41.9 MiB | 41.9 MiB | 46.4 MiB | 46.4 MiB | 1.11× |  |
| 10 | Memory retained | 1016 KiB | 1.39 MiB | 1.19 MiB | 1.68 MiB | 1.2× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.53 s | 1.69 s | 66 s | 66.1 s | 43.2× | Yjs |
| 50 | Throughput | 328 ops/s | 328 ops/s | 8 ops/s | 8 ops/s | 0.0231× | Yjs |
| 50 | Delivery p50 | 316 ms | 324 ms | 18.3 s | 18.4 s | 58.1× | Yjs |
| 50 | Delivery p95 | 332 ms | 373 ms | 19.3 s | 19.4 s | 58.1× | Yjs |
| 50 | Delivery p99 | 332 ms | 373 ms | 19.3 s | 19.4 s | 58.1× | Yjs |
| 50 | Time to convergence | 325 ms | 332 ms | 19.3 s | 19.4 s | 59.5× | Yjs |
| 50 | Operation p95 | 56.2 µs | 57.1 µs | 25.9 µs | 28.3 µs | 0.461× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 6.44 MiB | 6.44 MiB | 17.1× | Yjs |
| 50 | Peak memory | 97.4 MiB | 97.4 MiB | 366 MiB | 366 MiB | 3.76× | Yjs |
| 50 | Memory retained | 18.6 MiB | 21.3 MiB | 106 MiB | 112 MiB | 5.72× | Yjs |
| 100 | Result | correct | | error: timed out after 240 s | | | |
| 100 | Measured time | 10.1 s | 10.4 s | – | – | – |  |
| 100 | Throughput | 99 ops/s | 105 ops/s | – | – | – |  |
| 100 | Delivery p50 | 2.09 s | 2.16 s | – | – | – |  |
| 100 | Delivery p95 | 2.15 s | 2.25 s | – | – | – |  |
| 100 | Delivery p99 | 2.15 s | 2.25 s | – | – | – |  |
| 100 | Time to convergence | 2.12 s | 2.25 s | – | – | – |  |
| 100 | Operation p95 | 103 µs | 104 µs | – | – | – |  |
| 100 | Bytes on the wire | 1.48 MiB | 1.48 MiB | – | – | – |  |
| 100 | Peak memory | 257 MiB | 257 MiB | – | – | – |  |
| 100 | Memory retained | 70.5 MiB | 77.2 MiB | – | – | – |  |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.56 ms | 5.61 ms | 4.6 ms | 4.77 ms | 0.828× | Loro |
| 2 | Throughput | 4,318 ops/s | 4,378 ops/s | 5,213 ops/s | 5,215 ops/s | 1.21× | Loro |
| 2 | Delivery p50 | 795 µs | 811 µs | 522 µs | 535 µs | 0.657× | Loro |
| 2 | Delivery p95 | 955 µs | 990 µs | 1.07 ms | 1.15 ms | 1.12× | Yjs |
| 2 | Delivery p99 | 955 µs | 990 µs | 1.07 ms | 1.15 ms | 1.12× | Yjs |
| 2 | Time to convergence | 939 µs | 955 µs | 1.07 ms | 1.15 ms | 1.14× | Yjs |
| 2 | Operation p95 | 41.8 µs | 71.1 µs | 60.9 µs | 63.8 µs | 1.46× |  |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 40.2 MiB | 40.2 MiB | 43.9 MiB | 43.9 MiB | 1.09× |  |
| 2 | Memory retained | 244 KiB | 252 KiB | 236 KiB | 268 KiB | 0.967× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 71.5 ms | 71.7 ms | 110 ms | 110 ms | 1.53× | Yjs |
| 10 | Throughput | 1,679 ops/s | 1,690 ops/s | 1,094 ops/s | 1,118 ops/s | 0.652× | Yjs |
| 10 | Delivery p50 | 11.2 ms | 11.2 ms | 14.1 ms | 14.7 ms | 1.26× | Yjs |
| 10 | Delivery p95 | 12.5 ms | 12.8 ms | 35.8 ms | 36 ms | 2.86× | Yjs |
| 10 | Delivery p99 | 12.5 ms | 12.8 ms | 35.8 ms | 36 ms | 2.86× | Yjs |
| 10 | Time to convergence | 12.5 ms | 12.8 ms | 35.8 ms | 36 ms | 2.86× | Yjs |
| 10 | Operation p95 | 38 µs | 41.7 µs | 52.5 µs | 54.1 µs | 1.38× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 47.8 MiB | 47.8 MiB | 55.2 MiB | 55.2 MiB | 1.15× | Yjs |
| 10 | Memory retained | 2.47 MiB | 2.94 MiB | 3.71 MiB | 4.37 MiB | 1.5× | Yjs |
| 50 | Result | correct | | error: timed out after 30 s | | | |
| 50 | Measured time | 2.12 s | 2.14 s | – | – | – |  |
| 50 | Throughput | 283 ops/s | 285 ops/s | – | – | – |  |
| 50 | Delivery p50 | 352 ms | 357 ms | – | – | – |  |
| 50 | Delivery p95 | 408 ms | 415 ms | – | – | – |  |
| 50 | Delivery p99 | 408 ms | 415 ms | – | – | – |  |
| 50 | Time to convergence | 408 ms | 415 ms | – | – | – |  |
| 50 | Operation p95 | 38.4 µs | 38.6 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | – | – | – |  |
| 50 | Peak memory | 182 MiB | 182 MiB | – | – | – |  |
| 50 | Memory retained | 45 MiB | 48 MiB | – | – | – |  |
| 100 | Result | the time budget of the run was used up | | not run: 50 clients did not pass | | | |
