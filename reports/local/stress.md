# Stress, many concurrent consumers: local

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `03fdb18+dirty`, local run (a laptop under a 5 GiB memory cap, with other work running).

## Environment

| | |
|---|---|
| Platform | `local` |
| Ran on | local run (a laptop under a 5 GiB memory cap, with other work running) |
| Date, commit | 2026-12-27, commit `03fdb18+dirty` |
| OS | Linux-6.8.0-149-generic-x86_64-with-glibc2.35 |
| CPU | AMD Ryzen 7 PRO 7840U w/ Radeon 780M Graphics, 16 logical CPUs, x86_64 |
| Memory | 30.1 GiB (this run was capped at 5.0 GiB) |
| Python | 3.13.11 (CPython) |
| Node.js | 22.23.2 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.10.3, loro-sync 1.1.0 |
| Transport | websockets 17.3 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 1 min 16 s |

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
| Every client edits across the notebook | 50 | correct | correct |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.27 ms | 3.78 ms | 2.28 ms | 2.4 ms | 0.695× | Loro |
| 2 | Throughput | 6,109 ops/s | 6,333 ops/s | 8,789 ops/s | 8,868 ops/s | 1.44× | Loro |
| 2 | Delivery p50 | 623 µs | 713 µs | 414 µs | 432 µs | 0.664× | Loro |
| 2 | Delivery p95 | 664 µs | 764 µs | 437 µs | 439 µs | 0.657× | Loro |
| 2 | Delivery p99 | 664 µs | 764 µs | 437 µs | 439 µs | 0.657× | Loro |
| 2 | Time to convergence | 626 µs | 636 µs | 399 µs | 414 µs | 0.637× | Loro |
| 2 | Operation p95 | 15.1 µs | 15.7 µs | 23.7 µs | 30.1 µs | 1.57× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 42.3 MiB | 42.3 MiB | 41.5 MiB | 41.5 MiB | 0.981× |  |
| 2 | Memory retained | 92 KiB | 104 KiB | 84 KiB | 120 KiB | 0.913× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 39.6 ms | 41.6 ms | 50.2 ms | 51.6 ms | 1.27× | Yjs |
| 10 | Throughput | 2,523 ops/s | 2,566 ops/s | 1,993 ops/s | 2,135 ops/s | 0.79× | Yjs |
| 10 | Delivery p50 | 7.69 ms | 7.76 ms | 9.83 ms | 10.3 ms | 1.28× | Yjs |
| 10 | Delivery p95 | 8.04 ms | 9.6 ms | 11.6 ms | 12.2 ms | 1.44× | Yjs |
| 10 | Delivery p99 | 8.04 ms | 9.6 ms | 11.6 ms | 12.2 ms | 1.44× | Yjs |
| 10 | Time to convergence | 7.83 ms | 8.04 ms | 10.2 ms | 12.2 ms | 1.3× | Yjs |
| 10 | Operation p95 | 15.1 µs | 25.6 µs | 23.8 µs | 28.3 µs | 1.57× |  |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 45.4 MiB | 45.4 MiB | 46.8 MiB | 46.8 MiB | 1.03× |  |
| 10 | Memory retained | 1 MiB | 1.29 MiB | 1.37 MiB | 2.23 MiB | 1.36× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.15 s | 1.21 s | 7.27 s | 7.77 s | 6.33× | Yjs |
| 50 | Throughput | 435 ops/s | 446 ops/s | 69 ops/s | 71 ops/s | 0.158× | Yjs |
| 50 | Delivery p50 | 235 ms | 242 ms | 1.78 s | 1.79 s | 7.57× | Yjs |
| 50 | Delivery p95 | 256 ms | 291 ms | 1.82 s | 2.16 s | 7.1× | Yjs |
| 50 | Delivery p99 | 256 ms | 291 ms | 1.82 s | 2.16 s | 7.1× | Yjs |
| 50 | Time to convergence | 235 ms | 242 ms | 1.78 s | 1.82 s | 7.57× | Yjs |
| 50 | Operation p95 | 57.1 µs | 60 µs | 42.5 µs | 52 µs | 0.744× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 6.44 MiB | 6.44 MiB | 17.1× | Yjs |
| 50 | Peak memory | 101 MiB | 101 MiB | 556 MiB | 556 MiB | 5.53× | Yjs |
| 50 | Memory retained | 18.6 MiB | 21.2 MiB | 166 MiB | 183 MiB | 8.93× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.96 ms | 4.03 ms | 3.33 ms | 3.38 ms | 0.839× | Loro |
| 2 | Throughput | 6,056 ops/s | 6,071 ops/s | 7,217 ops/s | 7,355 ops/s | 1.19× | Loro |
| 2 | Delivery p50 | 568 µs | 576 µs | 409 µs | 418 µs | 0.72× | Loro |
| 2 | Delivery p95 | 684 µs | 721 µs | 769 µs | 827 µs | 1.12× | Yjs |
| 2 | Delivery p99 | 684 µs | 721 µs | 769 µs | 827 µs | 1.12× | Yjs |
| 2 | Time to convergence | 684 µs | 701 µs | 769 µs | 827 µs | 1.12× | Yjs |
| 2 | Operation p95 | 30.9 µs | 34.9 µs | 51.6 µs | 53.7 µs | 1.67× | Yjs |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 43.8 MiB | 43.8 MiB | 43.5 MiB | 43.5 MiB | 0.993× |  |
| 2 | Memory retained | 244 KiB | 244 KiB | 308 KiB | 312 KiB | 1.26× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 80.8 ms | 88.2 ms | 93.3 ms | 94.9 ms | 1.16× | Yjs |
| 10 | Throughput | 1,486 ops/s | 2,021 ops/s | 1,286 ops/s | 1,309 ops/s | 0.865× | Yjs |
| 10 | Delivery p50 | 12.3 ms | 14.4 ms | 11.6 ms | 11.6 ms | 0.942× |  |
| 10 | Delivery p95 | 15.4 ms | 17.8 ms | 34.5 ms | 35.9 ms | 2.25× | Yjs |
| 10 | Delivery p99 | 15.4 ms | 17.8 ms | 34.5 ms | 35.9 ms | 2.25× | Yjs |
| 10 | Time to convergence | 11.9 ms | 17.8 ms | 34.5 ms | 35.9 ms | 2.9× | Yjs |
| 10 | Operation p95 | 40.7 µs | 43.9 µs | 60.6 µs | 60.9 µs | 1.49× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 51 MiB | 51 MiB | 56.7 MiB | 56.7 MiB | 1.11× |  |
| 10 | Memory retained | 2.5 MiB | 2.86 MiB | 4.23 MiB | 4.89 MiB | 1.69× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.47 s | 1.48 s | 13.6 s | 14.1 s | 9.27× | Yjs |
| 50 | Throughput | 409 ops/s | 466 ops/s | 44 ops/s | 45 ops/s | 0.108× | Yjs |
| 50 | Delivery p50 | 209 ms | 233 ms | 1.9 s | 1.93 s | 9.1× | Yjs |
| 50 | Delivery p95 | 315 ms | 333 ms | 5.36 s | 5.68 s | 17× | Yjs |
| 50 | Delivery p99 | 315 ms | 333 ms | 5.36 s | 5.68 s | 17× | Yjs |
| 50 | Time to convergence | 315 ms | 333 ms | 5.36 s | 5.68 s | 17× | Yjs |
| 50 | Operation p95 | 26.9 µs | 27 µs | 70.7 µs | 73.4 µs | 2.63× | Yjs |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | 8.86 MiB | 8.86 MiB | 7.21× | Yjs |
| 50 | Peak memory | 185 MiB | 185 MiB | 784 MiB | 784 MiB | 4.24× | Yjs |
| 50 | Memory retained | 44.9 MiB | 48 MiB | 249 MiB | 250 MiB | 5.54× | Yjs |
