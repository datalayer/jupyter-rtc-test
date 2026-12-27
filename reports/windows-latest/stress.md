# Stress, many concurrent consumers: windows-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `6710fe9`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `6710fe9` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 2.1.0 |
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
| 2 | Measured time | 6.09 ms | 6.14 ms | 4.88 ms | 5.17 ms | 0.802× | Loro |
| 2 | Throughput | 3,285 ops/s | 3,346 ops/s | 4,095 ops/s | 4,116 ops/s | 1.25× | Loro |
| 2 | Delivery p50 | 1.16 ms | 1.17 ms | 880 µs | 899 µs | 0.759× | Loro |
| 2 | Delivery p95 | 1.26 ms | 1.29 ms | 945 µs | 1.12 ms | 0.751× | Loro |
| 2 | Delivery p99 | 1.26 ms | 1.29 ms | 945 µs | 1.12 ms | 0.751× | Loro |
| 2 | Time to convergence | 1.09 ms | 1.19 ms | 805 µs | 858 µs | 0.736× | Loro |
| 2 | Operation p95 | 23.1 µs | 23.2 µs | 38.8 µs | 46.5 µs | 1.68× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 37.4 MiB | 37.4 MiB | 39.9 MiB | 39.9 MiB | 1.07× |  |
| 2 | Memory retained | 80 KiB | 80 KiB | 24 KiB | 44 KiB | 0.3× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 89.5 ms | 92.8 ms | 46.6 ms | 48.5 ms | 0.521× | Loro |
| 10 | Throughput | 1,117 ops/s | 1,192 ops/s | 2,145 ops/s | 2,154 ops/s | 1.92× | Loro |
| 10 | Delivery p50 | 16.4 ms | 17.1 ms | 9.08 ms | 9.17 ms | 0.555× | Loro |
| 10 | Delivery p95 | 18.6 ms | 25.5 ms | 9.4 ms | 10.1 ms | 0.505× | Loro |
| 10 | Delivery p99 | 18.6 ms | 25.5 ms | 9.4 ms | 10.1 ms | 0.505× | Loro |
| 10 | Time to convergence | 16.4 ms | 17.9 ms | 9.4 ms | 10.1 ms | 0.575× | Loro |
| 10 | Operation p95 | 23.9 µs | 27.4 µs | 39 µs | 40.1 µs | 1.63× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 101 KiB | 101 KiB | 5.89× | Yjs |
| 10 | Peak memory | 42 MiB | 42 MiB | 45.5 MiB | 45.5 MiB | 1.09× |  |
| 10 | Memory retained | 1.9 MiB | 2.44 MiB | 2.91 MiB | 3.18 MiB | 1.53× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.04 s | 2.07 s | 955 ms | 976 ms | 0.467× | Loro |
| 50 | Throughput | 245 ops/s | 246 ops/s | 524 ops/s | 528 ops/s | 2.14× | Loro |
| 50 | Delivery p50 | 410 ms | 412 ms | 195 ms | 202 ms | 0.474× | Loro |
| 50 | Delivery p95 | 424 ms | 430 ms | 212 ms | 222 ms | 0.499× | Loro |
| 50 | Delivery p99 | 424 ms | 430 ms | 212 ms | 222 ms | 0.499× | Loro |
| 50 | Time to convergence | 424 ms | 430 ms | 212 ms | 222 ms | 0.499× | Loro |
| 50 | Operation p95 | 61.2 µs | 62 µs | 25.8 µs | 27.1 µs | 0.422× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 2.4 MiB | 2.4 MiB | 6.37× | Yjs |
| 50 | Peak memory | 104 MiB | 104 MiB | 138 MiB | 138 MiB | 1.33× | Yjs |
| 50 | Memory retained | 25.6 MiB | 28.3 MiB | 36.7 MiB | 40.2 MiB | 1.43× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.05 ms | 8.33 ms | 6.93 ms | 7.11 ms | 0.861× | Loro |
| 2 | Throughput | 2,983 ops/s | 3,086 ops/s | 3,465 ops/s | 3,522 ops/s | 1.16× | Loro |
| 2 | Delivery p50 | 1.21 ms | 1.25 ms | 899 µs | 911 µs | 0.742× | Loro |
| 2 | Delivery p95 | 1.34 ms | 1.55 ms | 1.59 ms | 1.6 ms | 1.18× |  |
| 2 | Delivery p99 | 1.34 ms | 1.55 ms | 1.59 ms | 1.6 ms | 1.18× |  |
| 2 | Time to convergence | 1.3 ms | 1.34 ms | 1.59 ms | 1.6 ms | 1.22× | Yjs |
| 2 | Operation p95 | 49.9 µs | 58.7 µs | 67 µs | 110 µs | 1.34× | Yjs |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 39 MiB | 39 MiB | 42 MiB | 42 MiB | 1.08× |  |
| 2 | Memory retained | 276 KiB | 412 KiB | 408 KiB | 440 KiB | 1.48× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 106 ms | 106 ms | 69.1 ms | 71.3 ms | 0.655× | Loro |
| 10 | Throughput | 1,137 ops/s | 1,161 ops/s | 1,737 ops/s | 1,777 ops/s | 1.53× | Loro |
| 10 | Delivery p50 | 16.4 ms | 16.9 ms | 9.45 ms | 9.87 ms | 0.576× | Loro |
| 10 | Delivery p95 | 19 ms | 19.1 ms | 17.4 ms | 17.9 ms | 0.912× |  |
| 10 | Delivery p99 | 19 ms | 19.1 ms | 17.4 ms | 17.9 ms | 0.912× |  |
| 10 | Time to convergence | 19 ms | 19.1 ms | 17.4 ms | 17.9 ms | 0.912× |  |
| 10 | Operation p95 | 45.6 µs | 49.2 µs | 65.7 µs | 75.7 µs | 1.44× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 158 KiB | 158 KiB | 2.89× | Yjs |
| 10 | Peak memory | 48 MiB | 48 MiB | 54.8 MiB | 54.8 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.59 MiB | 4.5 MiB | 5.39 MiB | 5.71 MiB | 1.5× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.64 s | 2.73 s | 1.5 s | 1.54 s | 0.568× | Loro |
| 50 | Throughput | 228 ops/s | 229 ops/s | 400 ops/s | 402 ops/s | 1.76× | Loro |
| 50 | Delivery p50 | 430 ms | 431 ms | 218 ms | 220 ms | 0.508× | Loro |
| 50 | Delivery p95 | 525 ms | 532 ms | 426 ms | 453 ms | 0.811× | Loro |
| 50 | Delivery p99 | 525 ms | 532 ms | 426 ms | 453 ms | 0.811× | Loro |
| 50 | Time to convergence | 525 ms | 532 ms | 426 ms | 453 ms | 0.811× | Loro |
| 50 | Operation p95 | 48.1 µs | 49.4 µs | 75.5 µs | 84.4 µs | 1.57× | Yjs |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | 3.75 MiB | 3.75 MiB | 3.05× | Yjs |
| 50 | Peak memory | 189 MiB | 189 MiB | 256 MiB | 256 MiB | 1.35× | Yjs |
| 50 | Memory retained | 49.8 MiB | 56.2 MiB | 68.8 MiB | 83.3 MiB | 1.38× | Yjs |
