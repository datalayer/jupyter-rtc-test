# Stress, many concurrent consumers: windows-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `6d9b86d`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `6d9b86d` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 1.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 7 min 43 s |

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
| 2 | Measured time | 5.15 ms | 5.24 ms | 4.68 ms | 4.78 ms | 0.909× |  |
| 2 | Throughput | 3,884 ops/s | 3,939 ops/s | 4,271 ops/s | 4,288 ops/s | 1.1× |  |
| 2 | Delivery p50 | 968 µs | 990 µs | 869 µs | 887 µs | 0.898× | Loro |
| 2 | Delivery p95 | 1.07 ms | 1.08 ms | 916 µs | 961 µs | 0.856× | Loro |
| 2 | Delivery p99 | 1.07 ms | 1.08 ms | 916 µs | 961 µs | 0.856× | Loro |
| 2 | Time to convergence | 989 µs | 996 µs | 843 µs | 867 µs | 0.852× | Loro |
| 2 | Operation p95 | 19.2 µs | 22 µs | 33.3 µs | 37.7 µs | 1.73× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 37.6 MiB | 37.6 MiB | 39.4 MiB | 39.4 MiB | 1.05× |  |
| 2 | Memory retained | 80 KiB | 88 KiB | 80 KiB | 88 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 73 ms | 82.4 ms | 138 ms | 140 ms | 1.89× | Yjs |
| 10 | Throughput | 1,370 ops/s | 1,443 ops/s | 725 ops/s | 746 ops/s | 0.529× | Yjs |
| 10 | Delivery p50 | 13.6 ms | 14.4 ms | 29 ms | 29 ms | 2.13× | Yjs |
| 10 | Delivery p95 | 17 ms | 21 ms | 30.1 ms | 33.1 ms | 1.77× | Yjs |
| 10 | Delivery p99 | 17 ms | 21 ms | 30.1 ms | 33.1 ms | 1.77× | Yjs |
| 10 | Time to convergence | 13.7 ms | 14.9 ms | 30.1 ms | 31.6 ms | 2.2× | Yjs |
| 10 | Operation p95 | 21.7 µs | 46.2 µs | 46.9 µs | 58.2 µs | 2.16× |  |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 42 MiB | 42 MiB | 45.6 MiB | 45.6 MiB | 1.09× |  |
| 10 | Memory retained | 1.88 MiB | 2.43 MiB | 2.84 MiB | 2.95 MiB | 1.51× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.88 s | 2.04 s | 68.6 s | 69.5 s | 36.5× | Yjs |
| 50 | Throughput | 266 ops/s | 277 ops/s | 7 ops/s | 7 ops/s | 0.0274× | Yjs |
| 50 | Delivery p50 | 368 ms | 423 ms | 18.5 s | 18.7 s | 50.4× | Yjs |
| 50 | Delivery p95 | 430 ms | 430 ms | 19.5 s | 21 s | 45.3× | Yjs |
| 50 | Delivery p99 | 430 ms | 430 ms | 19.5 s | 21 s | 45.3× | Yjs |
| 50 | Time to convergence | 423 ms | 430 ms | 19.5 s | 21 s | 46× | Yjs |
| 50 | Operation p95 | 58.3 µs | 67.2 µs | 39.1 µs | 41.8 µs | 0.671× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 6.44 MiB | 6.44 MiB | 17.1× | Yjs |
| 50 | Peak memory | 103 MiB | 103 MiB | 339 MiB | 339 MiB | 3.28× | Yjs |
| 50 | Memory retained | 25.1 MiB | 28.1 MiB | 111 MiB | 123 MiB | 4.41× |  |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.49 ms | 7.04 ms | 5.87 ms | 5.94 ms | 0.905× |  |
| 2 | Throughput | 3,696 ops/s | 3,759 ops/s | 4,085 ops/s | 4,122 ops/s | 1.11× |  |
| 2 | Delivery p50 | 977 µs | 986 µs | 756 µs | 798 µs | 0.774× | Loro |
| 2 | Delivery p95 | 1.06 ms | 1.49 ms | 1.32 ms | 1.34 ms | 1.24× |  |
| 2 | Delivery p99 | 1.06 ms | 1.49 ms | 1.32 ms | 1.34 ms | 1.24× |  |
| 2 | Time to convergence | 1.06 ms | 1.17 ms | 1.32 ms | 1.34 ms | 1.24× | Yjs |
| 2 | Operation p95 | 48.4 µs | 65.4 µs | 64.1 µs | 76.9 µs | 1.32× |  |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 38.9 MiB | 38.9 MiB | 41.8 MiB | 41.8 MiB | 1.08× |  |
| 2 | Memory retained | 312 KiB | 464 KiB | 384 KiB | 464 KiB | 1.23× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 86.4 ms | 87.8 ms | 121 ms | 123 ms | 1.4× | Yjs |
| 10 | Throughput | 1,389 ops/s | 1,399 ops/s | 995 ops/s | 1,025 ops/s | 0.716× | Yjs |
| 10 | Delivery p50 | 13.7 ms | 14 ms | 15.7 ms | 15.9 ms | 1.15× | Yjs |
| 10 | Delivery p95 | 15.5 ms | 15.7 ms | 38.5 ms | 41.9 ms | 2.48× | Yjs |
| 10 | Delivery p99 | 15.5 ms | 15.7 ms | 38.5 ms | 41.9 ms | 2.48× | Yjs |
| 10 | Time to convergence | 15.5 ms | 15.7 ms | 38.5 ms | 41.9 ms | 2.48× | Yjs |
| 10 | Operation p95 | 35.8 µs | 36.4 µs | 58.5 µs | 58.9 µs | 1.63× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 48.2 MiB | 48.2 MiB | 55.6 MiB | 55.6 MiB | 1.15× | Yjs |
| 10 | Memory retained | 3.87 MiB | 4.38 MiB | 5.62 MiB | 5.92 MiB | 1.45× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.36 s | 2.53 s | 78.5 s | 80.7 s | 33.3× | Yjs |
| 50 | Throughput | 255 ops/s | 261 ops/s | 8 ops/s | 8 ops/s | 0.03× | Yjs |
| 50 | Delivery p50 | 386 ms | 405 ms | 16.1 s | 16.5 s | 41.8× | Yjs |
| 50 | Delivery p95 | 486 ms | 519 ms | 20.3 s | 20.3 s | 41.7× | Yjs |
| 50 | Delivery p99 | 486 ms | 519 ms | 20.3 s | 20.3 s | 41.7× | Yjs |
| 50 | Time to convergence | 486 ms | 519 ms | 20.3 s | 20.3 s | 41.7× | Yjs |
| 50 | Operation p95 | 36.4 µs | 37.7 µs | 72 µs | 73.1 µs | 1.98× | Yjs |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | 8.86 MiB | 8.86 MiB | 7.21× | Yjs |
| 50 | Peak memory | 189 MiB | 189 MiB | 467 MiB | 467 MiB | 2.47× | Yjs |
| 50 | Memory retained | 50.2 MiB | 56.1 MiB | 165 MiB | 183 MiB | 3.29× |  |
