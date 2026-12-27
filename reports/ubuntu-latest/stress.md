# Stress, many concurrent consumers: ubuntu-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `26ecc71`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `26ecc71` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 1.1.2 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 7 min 24 s |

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
| Every client types in the same cell | 50 | correct | error: timed out after 240 s |
| Every client types in the same cell | 100 | correct | not run: 50 clients did not pass |
| Every client edits across the notebook | 2 | correct | correct |
| Every client edits across the notebook | 10 | correct | correct |
| Every client edits across the notebook | 50 | correct | error: timed out after 153 s |
| Every client edits across the notebook | 100 | the time budget of the run was used up | not run: 50 clients did not pass |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.9 ms | 7.14 ms | 5.11 ms | 5.15 ms | 0.74× | Loro |
| 2 | Throughput | 2,897 ops/s | 2,915 ops/s | 3,914 ops/s | 3,939 ops/s | 1.35× | Loro |
| 2 | Delivery p50 | 1.29 ms | 1.33 ms | 947 µs | 983 µs | 0.732× | Loro |
| 2 | Delivery p95 | 1.32 ms | 1.38 ms | 1.01 ms | 1.05 ms | 0.769× | Loro |
| 2 | Delivery p99 | 1.32 ms | 1.38 ms | 1.01 ms | 1.05 ms | 0.769× | Loro |
| 2 | Time to convergence | 1.27 ms | 1.32 ms | 938 µs | 941 µs | 0.741× | Loro |
| 2 | Operation p95 | 30.3 µs | 38.4 µs | 30.4 µs | 31.6 µs | 1× |  |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 39 MiB | 39 MiB | 42.4 MiB | 42.4 MiB | 1.09× |  |
| 2 | Memory retained | 96 KiB | 108 KiB | 64 KiB | 72 KiB | 0.667× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 84 ms | 84.3 ms | 155 ms | 157 ms | 1.85× | Yjs |
| 10 | Throughput | 1,191 ops/s | 1,199 ops/s | 645 ops/s | 645 ops/s | 0.542× | Yjs |
| 10 | Delivery p50 | 16.3 ms | 16.4 ms | 33.8 ms | 34.5 ms | 2.07× | Yjs |
| 10 | Delivery p95 | 16.5 ms | 16.9 ms | 34.3 ms | 34.8 ms | 2.07× | Yjs |
| 10 | Delivery p99 | 16.5 ms | 16.9 ms | 34.3 ms | 34.8 ms | 2.07× | Yjs |
| 10 | Time to convergence | 16.2 ms | 16.4 ms | 34.3 ms | 34.7 ms | 2.11× | Yjs |
| 10 | Operation p95 | 27.6 µs | 29.9 µs | 28.6 µs | 28.9 µs | 1.03× |  |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 42.2 MiB | 42.2 MiB | 46.6 MiB | 46.6 MiB | 1.1× |  |
| 10 | Memory retained | 1016 KiB | 1.38 MiB | 1.19 MiB | 1.86 MiB | 1.2× |  |
| 50 | Result | correct | | error: timed out after 240 s | | | |
| 50 | Measured time | 1.93 s | 1.93 s | – | – | – |  |
| 50 | Throughput | 259 ops/s | 262 ops/s | – | – | – |  |
| 50 | Delivery p50 | 386 ms | 387 ms | – | – | – |  |
| 50 | Delivery p95 | 391 ms | 402 ms | – | – | – |  |
| 50 | Delivery p99 | 391 ms | 402 ms | – | – | – |  |
| 50 | Time to convergence | 391 ms | 402 ms | – | – | – |  |
| 50 | Operation p95 | 53.3 µs | 53.7 µs | – | – | – |  |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | – | – | – |  |
| 50 | Peak memory | 97.6 MiB | 97.6 MiB | – | – | – |  |
| 50 | Memory retained | 18.6 MiB | 21.3 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 50 clients did not pass | | | |
| 100 | Measured time | 10.2 s | 10.3 s | – | – | – |  |
| 100 | Throughput | 98 ops/s | 98 ops/s | – | – | – |  |
| 100 | Delivery p50 | 2.08 s | 2.09 s | – | – | – |  |
| 100 | Delivery p95 | 2.25 s | 2.27 s | – | – | – |  |
| 100 | Delivery p99 | 2.25 s | 2.27 s | – | – | – |  |
| 100 | Time to convergence | 2.25 s | 2.27 s | – | – | – |  |
| 100 | Operation p95 | 95.6 µs | 98.1 µs | – | – | – |  |
| 100 | Bytes on the wire | 1.48 MiB | 1.48 MiB | – | – | – |  |
| 100 | Peak memory | 257 MiB | 257 MiB | – | – | – |  |
| 100 | Memory retained | 70.5 MiB | 77.2 MiB | – | – | – |  |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.62 ms | 8.64 ms | 6.62 ms | 6.82 ms | 0.769× | Loro |
| 2 | Throughput | 2,786 ops/s | 2,803 ops/s | 3,625 ops/s | 3,625 ops/s | 1.3× | Loro |
| 2 | Delivery p50 | 1.28 ms | 1.3 ms | 829 µs | 857 µs | 0.645× | Loro |
| 2 | Delivery p95 | 1.44 ms | 1.45 ms | 1.45 ms | 1.48 ms | 1× |  |
| 2 | Delivery p99 | 1.44 ms | 1.45 ms | 1.45 ms | 1.48 ms | 1× |  |
| 2 | Time to convergence | 1.44 ms | 1.45 ms | 1.45 ms | 1.48 ms | 1× |  |
| 2 | Operation p95 | 62.1 µs | 62.7 µs | 72.4 µs | 89.3 µs | 1.17× | Yjs |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 40.2 MiB | 40.2 MiB | 44 MiB | 44 MiB | 1.09× |  |
| 2 | Memory retained | 248 KiB | 256 KiB | 244 KiB | 264 KiB | 0.984× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 106 ms | 107 ms | 149 ms | 149 ms | 1.4× | Yjs |
| 10 | Throughput | 1,134 ops/s | 1,141 ops/s | 807 ops/s | 809 ops/s | 0.712× | Yjs |
| 10 | Delivery p50 | 16.8 ms | 16.9 ms | 20.4 ms | 20.5 ms | 1.21× | Yjs |
| 10 | Delivery p95 | 18.7 ms | 18.7 ms | 45.4 ms | 45.5 ms | 2.43× | Yjs |
| 10 | Delivery p99 | 18.7 ms | 18.7 ms | 45.4 ms | 45.5 ms | 2.43× | Yjs |
| 10 | Time to convergence | 18.7 ms | 18.7 ms | 45.4 ms | 45.5 ms | 2.43× | Yjs |
| 10 | Operation p95 | 61.6 µs | 62.1 µs | 73 µs | 73.6 µs | 1.19× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 47.8 MiB | 47.8 MiB | 54.8 MiB | 54.8 MiB | 1.15× | Yjs |
| 10 | Memory retained | 2.47 MiB | 2.94 MiB | 3.49 MiB | 4.14 MiB | 1.41× | Yjs |
| 50 | Result | correct | | error: timed out after 153 s | | | |
| 50 | Measured time | 2.46 s | 2.49 s | – | – | – |  |
| 50 | Throughput | 244 ops/s | 246 ops/s | – | – | – |  |
| 50 | Delivery p50 | 394 ms | 399 ms | – | – | – |  |
| 50 | Delivery p95 | 480 ms | 485 ms | – | – | – |  |
| 50 | Delivery p99 | 480 ms | 485 ms | – | – | – |  |
| 50 | Time to convergence | 480 ms | 485 ms | – | – | – |  |
| 50 | Operation p95 | 61.8 µs | 85 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | – | – | – |  |
| 50 | Peak memory | 182 MiB | 182 MiB | – | – | – |  |
| 50 | Memory retained | 45.2 MiB | 48.1 MiB | – | – | – |  |
| 100 | Result | the time budget of the run was used up | | not run: 50 clients did not pass | | | |
