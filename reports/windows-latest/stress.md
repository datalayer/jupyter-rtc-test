# Stress, many concurrent consumers: windows-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `2c59516`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `2c59516` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 2.0.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 6 min 54 s |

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
| Every client edits across the notebook | 50 | correct | error: timed out after 148 s |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.75 ms | 8.79 ms | 7.24 ms | 7.26 ms | 0.828× | Loro |
| 2 | Throughput | 2,287 ops/s | 2,292 ops/s | 2,761 ops/s | 2,766 ops/s | 1.21× | Loro |
| 2 | Delivery p50 | 1.66 ms | 1.68 ms | 1.34 ms | 1.35 ms | 0.807× | Loro |
| 2 | Delivery p95 | 1.7 ms | 1.72 ms | 1.39 ms | 1.39 ms | 0.816× | Loro |
| 2 | Delivery p99 | 1.7 ms | 1.72 ms | 1.39 ms | 1.39 ms | 0.816× | Loro |
| 2 | Time to convergence | 1.63 ms | 1.68 ms | 1.32 ms | 1.32 ms | 0.81× | Loro |
| 2 | Operation p95 | 26.9 µs | 31.7 µs | 42.3 µs | 44 µs | 1.57× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 37.4 MiB | 37.4 MiB | 39.4 MiB | 39.4 MiB | 1.05× |  |
| 2 | Memory retained | 88 KiB | 88 KiB | 52 KiB | 56 KiB | 0.591× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 122 ms | 123 ms | 187 ms | 189 ms | 1.54× | Yjs |
| 10 | Throughput | 822 ops/s | 830 ops/s | 535 ops/s | 541 ops/s | 0.651× | Yjs |
| 10 | Delivery p50 | 23.4 ms | 23.6 ms | 39.7 ms | 40.3 ms | 1.7× | Yjs |
| 10 | Delivery p95 | 25.3 ms | 26.3 ms | 40.6 ms | 41.3 ms | 1.61× | Yjs |
| 10 | Delivery p99 | 25.3 ms | 26.3 ms | 40.6 ms | 41.3 ms | 1.61× | Yjs |
| 10 | Time to convergence | 23.7 ms | 26.3 ms | 40.3 ms | 41.2 ms | 1.7× | Yjs |
| 10 | Operation p95 | 29.9 µs | 48.2 µs | 46.1 µs | 49.5 µs | 1.54× |  |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 42.1 MiB | 42.1 MiB | 45.6 MiB | 45.6 MiB | 1.08× |  |
| 10 | Memory retained | 2.15 MiB | 2.47 MiB | 2.93 MiB | 3.13 MiB | 1.36× |  |
| 50 | Result | correct | | error: timed out after 240 s | | | |
| 50 | Measured time | 2.76 s | 2.86 s | – | – | – |  |
| 50 | Throughput | 181 ops/s | 182 ops/s | – | – | – |  |
| 50 | Delivery p50 | 555 ms | 577 ms | – | – | – |  |
| 50 | Delivery p95 | 562 ms | 598 ms | – | – | – |  |
| 50 | Delivery p99 | 562 ms | 598 ms | – | – | – |  |
| 50 | Time to convergence | 556 ms | 598 ms | – | – | – |  |
| 50 | Operation p95 | 54.9 µs | 59.4 µs | – | – | – |  |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | – | – | – |  |
| 50 | Peak memory | 104 MiB | 104 MiB | – | – | – |  |
| 50 | Memory retained | 25.6 MiB | 27.9 MiB | – | – | – |  |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 11 ms | 11 ms | 9.13 ms | 9.18 ms | 0.829× | Loro |
| 2 | Throughput | 2,178 ops/s | 2,230 ops/s | 2,627 ops/s | 2,665 ops/s | 1.21× | Loro |
| 2 | Delivery p50 | 1.68 ms | 1.69 ms | 1.2 ms | 1.23 ms | 0.715× | Loro |
| 2 | Delivery p95 | 1.78 ms | 1.9 ms | 1.93 ms | 1.99 ms | 1.09× |  |
| 2 | Delivery p99 | 1.78 ms | 1.9 ms | 1.93 ms | 1.99 ms | 1.09× |  |
| 2 | Time to convergence | 1.78 ms | 1.9 ms | 1.93 ms | 1.99 ms | 1.09× |  |
| 2 | Operation p95 | 78.7 µs | 79.1 µs | 79.9 µs | 90.9 µs | 1.02× |  |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 38.6 MiB | 38.6 MiB | 41.8 MiB | 41.8 MiB | 1.08× |  |
| 2 | Memory retained | 272 KiB | 376 KiB | 344 KiB | 376 KiB | 1.26× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 151 ms | 154 ms | 170 ms | 177 ms | 1.13× | Yjs |
| 10 | Throughput | 797 ops/s | 818 ops/s | 704 ops/s | 706 ops/s | 0.884× | Yjs |
| 10 | Delivery p50 | 23.6 ms | 24.1 ms | 23.8 ms | 24.2 ms | 1.01× |  |
| 10 | Delivery p95 | 27.9 ms | 29.7 ms | 51.1 ms | 51.7 ms | 1.83× | Yjs |
| 10 | Delivery p99 | 27.9 ms | 29.7 ms | 51.1 ms | 51.7 ms | 1.83× | Yjs |
| 10 | Time to convergence | 27.9 ms | 29.7 ms | 51.1 ms | 51.7 ms | 1.83× | Yjs |
| 10 | Operation p95 | 56.3 µs | 66.4 µs | 95.1 µs | 97.6 µs | 1.69× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 48.2 MiB | 48.2 MiB | 55.2 MiB | 55.2 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.7 MiB | 4.44 MiB | 5.16 MiB | 5.74 MiB | 1.4× | Yjs |
| 50 | Result | correct | | error: timed out after 148 s | | | |
| 50 | Measured time | 3.43 s | 3.43 s | – | – | – |  |
| 50 | Throughput | 175 ops/s | 176 ops/s | – | – | – |  |
| 50 | Delivery p50 | 560 ms | 560 ms | – | – | – |  |
| 50 | Delivery p95 | 632 ms | 637 ms | – | – | – |  |
| 50 | Delivery p99 | 632 ms | 637 ms | – | – | – |  |
| 50 | Time to convergence | 632 ms | 637 ms | – | – | – |  |
| 50 | Operation p95 | 59.3 µs | 59.3 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | – | – | – |  |
| 50 | Peak memory | 189 MiB | 189 MiB | – | – | – |  |
| 50 | Memory retained | 50.2 MiB | 56.3 MiB | – | – | – |  |
