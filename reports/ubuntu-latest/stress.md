# Stress, many concurrent consumers: ubuntu-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `d178db3`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `d178db3` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 2 min 44 s |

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
| 2 | Measured time | 6.92 ms | 7 ms | 4.56 ms | 4.67 ms | 0.659× | Loro |
| 2 | Throughput | 2,891 ops/s | 2,908 ops/s | 4,385 ops/s | 4,422 ops/s | 1.52× | Loro |
| 2 | Delivery p50 | 1.28 ms | 1.29 ms | 826 µs | 888 µs | 0.645× | Loro |
| 2 | Delivery p95 | 1.35 ms | 1.44 ms | 922 µs | 985 µs | 0.681× | Loro |
| 2 | Delivery p99 | 1.35 ms | 1.44 ms | 922 µs | 985 µs | 0.681× | Loro |
| 2 | Time to convergence | 1.25 ms | 1.29 ms | 809 µs | 893 µs | 0.647× | Loro |
| 2 | Operation p95 | 26.3 µs | 27.8 µs | 34.6 µs | 35.1 µs | 1.31× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 39 MiB | 39 MiB | 42.4 MiB | 42.4 MiB | 1.09× |  |
| 2 | Memory retained | 100 KiB | 116 KiB | 76 KiB | 80 KiB | 0.76× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 88.1 ms | 89.4 ms | 51.4 ms | 51.9 ms | 0.583× | Loro |
| 10 | Throughput | 1,136 ops/s | 1,140 ops/s | 1,947 ops/s | 1,967 ops/s | 1.71× | Loro |
| 10 | Delivery p50 | 17.1 ms | 17.5 ms | 9.89 ms | 10 ms | 0.577× | Loro |
| 10 | Delivery p95 | 17.7 ms | 17.7 ms | 10.2 ms | 10.6 ms | 0.58× | Loro |
| 10 | Delivery p99 | 17.7 ms | 17.7 ms | 10.2 ms | 10.6 ms | 0.58× | Loro |
| 10 | Time to convergence | 17.6 ms | 17.7 ms | 10.2 ms | 10.6 ms | 0.581× | Loro |
| 10 | Operation p95 | 31.3 µs | 32.1 µs | 37.4 µs | 40.2 µs | 1.19× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 101 KiB | 101 KiB | 5.89× | Yjs |
| 10 | Peak memory | 42.3 MiB | 42.3 MiB | 46.4 MiB | 46.4 MiB | 1.1× |  |
| 10 | Memory retained | 1016 KiB | 1.37 MiB | 1.2 MiB | 1.62 MiB | 1.21× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.45 s | 2.56 s | 1.04 s | 1.06 s | 0.425× | Loro |
| 50 | Throughput | 204 ops/s | 207 ops/s | 481 ops/s | 482 ops/s | 2.35× | Loro |
| 50 | Delivery p50 | 499 ms | 522 ms | 218 ms | 219 ms | 0.438× | Loro |
| 50 | Delivery p95 | 533 ms | 538 ms | 239 ms | 249 ms | 0.448× | Loro |
| 50 | Delivery p99 | 533 ms | 538 ms | 239 ms | 249 ms | 0.448× | Loro |
| 50 | Time to convergence | 533 ms | 538 ms | 239 ms | 249 ms | 0.448× | Loro |
| 50 | Operation p95 | 65.9 µs | 66.6 µs | 29.9 µs | 31.2 µs | 0.454× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 2.4 MiB | 2.4 MiB | 6.37× | Yjs |
| 50 | Peak memory | 97.8 MiB | 97.8 MiB | 128 MiB | 128 MiB | 1.3× | Yjs |
| 50 | Memory retained | 18.6 MiB | 21.3 MiB | 28.3 MiB | 32.4 MiB | 1.53× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 13 s | 13.1 s | 4.92 s | 4.94 s | 0.379× | Loro |
| 100 | Throughput | 77 ops/s | 78 ops/s | 203 ops/s | 204 ops/s | 2.64× | Loro |
| 100 | Delivery p50 | 2.67 s | 2.73 s | 1.05 s | 1.05 s | 0.392× | Loro |
| 100 | Delivery p95 | 2.78 s | 2.85 s | 1.2 s | 1.2 s | 0.431× | Loro |
| 100 | Delivery p99 | 2.78 s | 2.85 s | 1.2 s | 1.2 s | 0.431× | Loro |
| 100 | Time to convergence | 2.77 s | 2.85 s | 1.2 s | 1.2 s | 0.432× | Loro |
| 100 | Operation p95 | 102 µs | 108 µs | 25.9 µs | 28.5 µs | 0.255× | Loro |
| 100 | Bytes on the wire | 1.48 MiB | 1.48 MiB | 9.55 MiB | 9.55 MiB | 6.44× | Yjs |
| 100 | Peak memory | 257 MiB | 257 MiB | 387 MiB | 387 MiB | 1.51× | Yjs |
| 100 | Memory retained | 70.5 MiB | 77.2 MiB | 113 MiB | 123 MiB | 1.6× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.75 ms | 8.82 ms | 6.6 ms | 6.61 ms | 0.755× | Loro |
| 2 | Throughput | 2,743 ops/s | 2,759 ops/s | 3,634 ops/s | 3,748 ops/s | 1.33× | Loro |
| 2 | Delivery p50 | 1.29 ms | 1.32 ms | 808 µs | 816 µs | 0.626× | Loro |
| 2 | Delivery p95 | 1.44 ms | 1.53 ms | 1.36 ms | 1.37 ms | 0.94× |  |
| 2 | Delivery p99 | 1.44 ms | 1.53 ms | 1.36 ms | 1.37 ms | 0.94× |  |
| 2 | Time to convergence | 1.44 ms | 1.53 ms | 1.36 ms | 1.37 ms | 0.94× |  |
| 2 | Operation p95 | 66 µs | 67.2 µs | 96 µs | 96.1 µs | 1.46× | Yjs |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 40.1 MiB | 40.1 MiB | 44.1 MiB | 44.1 MiB | 1.1× |  |
| 2 | Memory retained | 240 KiB | 244 KiB | 276 KiB | 292 KiB | 1.15× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 111 ms | 112 ms | 69.5 ms | 69.8 ms | 0.625× | Loro |
| 10 | Throughput | 1,079 ops/s | 1,081 ops/s | 1,727 ops/s | 1,749 ops/s | 1.6× | Loro |
| 10 | Delivery p50 | 17.6 ms | 17.7 ms | 9.73 ms | 9.94 ms | 0.554× | Loro |
| 10 | Delivery p95 | 19.5 ms | 20.3 ms | 15.9 ms | 16 ms | 0.815× | Loro |
| 10 | Delivery p99 | 19.5 ms | 20.3 ms | 15.9 ms | 16 ms | 0.815× | Loro |
| 10 | Time to convergence | 19.5 ms | 20.3 ms | 15.9 ms | 16 ms | 0.815× | Loro |
| 10 | Operation p95 | 65.1 µs | 65.4 µs | 77.2 µs | 78.2 µs | 1.18× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 158 KiB | 158 KiB | 2.89× | Yjs |
| 10 | Peak memory | 48 MiB | 48 MiB | 55.2 MiB | 55.2 MiB | 1.15× | Yjs |
| 10 | Memory retained | 2.5 MiB | 2.94 MiB | 3.83 MiB | 4.32 MiB | 1.53× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.05 s | 3.1 s | 1.56 s | 1.58 s | 0.51× | Loro |
| 50 | Throughput | 197 ops/s | 201 ops/s | 386 ops/s | 389 ops/s | 1.96× | Loro |
| 50 | Delivery p50 | 488 ms | 489 ms | 225 ms | 230 ms | 0.462× | Loro |
| 50 | Delivery p95 | 588 ms | 629 ms | 447 ms | 473 ms | 0.76× | Loro |
| 50 | Delivery p99 | 588 ms | 629 ms | 447 ms | 473 ms | 0.76× | Loro |
| 50 | Time to convergence | 588 ms | 629 ms | 447 ms | 473 ms | 0.76× | Loro |
| 50 | Operation p95 | 66.5 µs | 69 µs | 85.7 µs | 86.2 µs | 1.29× | Yjs |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | 3.75 MiB | 3.75 MiB | 3.05× | Yjs |
| 50 | Peak memory | 182 MiB | 182 MiB | 248 MiB | 248 MiB | 1.36× | Yjs |
| 50 | Memory retained | 45.2 MiB | 48.2 MiB | 68.2 MiB | 73.8 MiB | 1.51× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 16.3 s | 16.6 s | 7.15 s | 7.3 s | 0.44× | Loro |
| 100 | Throughput | 74 ops/s | 75 ops/s | 168 ops/s | 168 ops/s | 2.27× | Loro |
| 100 | Delivery p50 | 2.67 s | 2.75 s | 1.08 s | 1.08 s | 0.404× | Loro |
| 100 | Delivery p95 | 3.16 s | 3.22 s | 2.09 s | 2.15 s | 0.66× | Loro |
| 100 | Delivery p99 | 3.16 s | 3.22 s | 2.09 s | 2.15 s | 0.66× | Loro |
| 100 | Time to convergence | 3.16 s | 3.22 s | 2.09 s | 2.15 s | 0.66× | Loro |
| 100 | Operation p95 | 71.2 µs | 72.2 µs | 82 µs | 82.6 µs | 1.15× | Yjs |
| 100 | Bytes on the wire | 4.87 MiB | 4.87 MiB | 15 MiB | 15 MiB | 3.07× | Yjs |
| 100 | Peak memory | 561 MiB | 561 MiB | 798 MiB | 798 MiB | 1.42× | Yjs |
| 100 | Memory retained | 169 MiB | 176 MiB | 250 MiB | 264 MiB | 1.48× | Yjs |
