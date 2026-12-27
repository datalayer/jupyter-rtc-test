# Stress, many concurrent consumers: windows-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `74da74a`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `74da74a` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 2.0.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 6 min 56 s |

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
| Every client types in the same cell | 50 | correct | error: timed out after 240 s |
| Every client edits across the notebook | 2 | correct | correct |
| Every client edits across the notebook | 10 | correct | correct |
| Every client edits across the notebook | 50 | correct | error: timed out after 149 s |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.81 ms | 8.84 ms | 7.32 ms | 7.53 ms | 0.83× | Loro |
| 2 | Throughput | 2,270 ops/s | 2,359 ops/s | 2,734 ops/s | 2,776 ops/s | 1.2× | Loro |
| 2 | Delivery p50 | 1.63 ms | 1.64 ms | 1.34 ms | 1.36 ms | 0.82× | Loro |
| 2 | Delivery p95 | 1.77 ms | 1.89 ms | 1.47 ms | 1.48 ms | 0.833× | Loro |
| 2 | Delivery p99 | 1.77 ms | 1.89 ms | 1.47 ms | 1.48 ms | 0.833× | Loro |
| 2 | Time to convergence | 1.64 ms | 1.64 ms | 1.33 ms | 1.35 ms | 0.81× | Loro |
| 2 | Operation p95 | 35.6 µs | 50.1 µs | 49.7 µs | 50 µs | 1.4× |  |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 37.5 MiB | 37.5 MiB | 39.6 MiB | 39.6 MiB | 1.06× |  |
| 2 | Memory retained | 68 KiB | 72 KiB | 40 KiB | 128 KiB | 0.588× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 121 ms | 122 ms | 189 ms | 193 ms | 1.56× | Yjs |
| 10 | Throughput | 825 ops/s | 835 ops/s | 528 ops/s | 540 ops/s | 0.641× | Yjs |
| 10 | Delivery p50 | 23.6 ms | 23.7 ms | 40.5 ms | 40.6 ms | 1.72× | Yjs |
| 10 | Delivery p95 | 24.2 ms | 25.2 ms | 40.8 ms | 41.3 ms | 1.68× | Yjs |
| 10 | Delivery p99 | 24.2 ms | 25.2 ms | 40.8 ms | 41.3 ms | 1.68× | Yjs |
| 10 | Time to convergence | 23.6 ms | 24.1 ms | 40.5 ms | 41.3 ms | 1.71× | Yjs |
| 10 | Operation p95 | 29.4 µs | 35.5 µs | 44.8 µs | 54.7 µs | 1.52× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 42.2 MiB | 42.2 MiB | 45.7 MiB | 45.7 MiB | 1.08× |  |
| 10 | Memory retained | 1.87 MiB | 2.42 MiB | 3.11 MiB | 3.13 MiB | 1.66× |  |
| 50 | Result | correct | | error: timed out after 240 s | | | |
| 50 | Measured time | 2.74 s | 2.74 s | – | – | – |  |
| 50 | Throughput | 183 ops/s | 186 ops/s | – | – | – |  |
| 50 | Delivery p50 | 548 ms | 549 ms | – | – | – |  |
| 50 | Delivery p95 | 553 ms | 566 ms | – | – | – |  |
| 50 | Delivery p99 | 553 ms | 566 ms | – | – | – |  |
| 50 | Time to convergence | 549 ms | 566 ms | – | – | – |  |
| 50 | Operation p95 | 54.6 µs | 55.7 µs | – | – | – |  |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | – | – | – |  |
| 50 | Peak memory | 104 MiB | 104 MiB | – | – | – |  |
| 50 | Memory retained | 25.4 MiB | 28.2 MiB | – | – | – |  |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 11 ms | 12.8 ms | 9.17 ms | 10 ms | 0.834× | Loro |
| 2 | Throughput | 2,185 ops/s | 2,192 ops/s | 2,619 ops/s | 2,655 ops/s | 1.2× | Loro |
| 2 | Delivery p50 | 1.7 ms | 1.75 ms | 1.2 ms | 1.35 ms | 0.71× | Loro |
| 2 | Delivery p95 | 1.82 ms | 3.2 ms | 1.96 ms | 2.01 ms | 1.08× |  |
| 2 | Delivery p99 | 1.82 ms | 3.2 ms | 1.96 ms | 2.01 ms | 1.08× |  |
| 2 | Time to convergence | 1.8 ms | 1.84 ms | 1.96 ms | 2.01 ms | 1.09× |  |
| 2 | Operation p95 | 64.5 µs | 94 µs | 138 µs | 160 µs | 2.14× |  |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 38.7 MiB | 38.7 MiB | 41.7 MiB | 41.7 MiB | 1.08× |  |
| 2 | Memory retained | 332 KiB | 344 KiB | 360 KiB | 496 KiB | 1.08× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 150 ms | 151 ms | 174 ms | 175 ms | 1.16× | Yjs |
| 10 | Throughput | 801 ops/s | 805 ops/s | 691 ops/s | 699 ops/s | 0.863× | Yjs |
| 10 | Delivery p50 | 24 ms | 24.1 ms | 23.7 ms | 24.2 ms | 0.987× |  |
| 10 | Delivery p95 | 26.3 ms | 28.1 ms | 51.8 ms | 53.3 ms | 1.97× | Yjs |
| 10 | Delivery p99 | 26.3 ms | 28.1 ms | 51.8 ms | 53.3 ms | 1.97× | Yjs |
| 10 | Time to convergence | 26.3 ms | 28.1 ms | 51.8 ms | 53.3 ms | 1.97× | Yjs |
| 10 | Operation p95 | 61.4 µs | 62.8 µs | 94.7 µs | 96.6 µs | 1.54× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 48.3 MiB | 48.3 MiB | 55.2 MiB | 55.2 MiB | 1.14× | Yjs |
| 10 | Memory retained | 4.02 MiB | 4.46 MiB | 5.27 MiB | 5.62 MiB | 1.31× | Yjs |
| 50 | Result | correct | | error: timed out after 149 s | | | |
| 50 | Measured time | 3.78 s | 3.87 s | – | – | – |  |
| 50 | Throughput | 159 ops/s | 159 ops/s | – | – | – |  |
| 50 | Delivery p50 | 619 ms | 631 ms | – | – | – |  |
| 50 | Delivery p95 | 713 ms | 735 ms | – | – | – |  |
| 50 | Delivery p99 | 713 ms | 735 ms | – | – | – |  |
| 50 | Time to convergence | 713 ms | 735 ms | – | – | – |  |
| 50 | Operation p95 | 61.1 µs | 61.2 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | – | – | – |  |
| 50 | Peak memory | 188 MiB | 188 MiB | – | – | – |  |
| 50 | Memory retained | 50.1 MiB | 56.6 MiB | – | – | – |  |
