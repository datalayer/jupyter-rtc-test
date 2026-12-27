# Stress, many concurrent consumers: windows-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `26ecc71`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `26ecc71` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 1.1.2 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 7 min 55 s |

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
| Every client edits across the notebook | 50 | correct | error: timed out after 240 s |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 3.67 ms | 3.76 ms | 3.06 ms | 3.08 ms | 0.833× | Loro |
| 2 | Throughput | 5,451 ops/s | 5,452 ops/s | 6,543 ops/s | 6,626 ops/s | 1.2× | Loro |
| 2 | Delivery p50 | 695 µs | 697 µs | 539 µs | 555 µs | 0.776× | Loro |
| 2 | Delivery p95 | 752 µs | 794 µs | 633 µs | 640 µs | 0.841× | Loro |
| 2 | Delivery p99 | 752 µs | 794 µs | 633 µs | 640 µs | 0.841× | Loro |
| 2 | Time to convergence | 659 µs | 689 µs | 538 µs | 555 µs | 0.817× | Loro |
| 2 | Operation p95 | 16.6 µs | 16.9 µs | 27.8 µs | 28.3 µs | 1.67× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 37.4 MiB | 37.4 MiB | 39.4 MiB | 39.4 MiB | 1.05× |  |
| 2 | Memory retained | 72 KiB | 84 KiB | 44 KiB | 52 KiB | 0.611× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 51.7 ms | 53.7 ms | 115 ms | 117 ms | 2.22× | Yjs |
| 10 | Throughput | 1,934 ops/s | 1,956 ops/s | 871 ops/s | 903 ops/s | 0.45× | Yjs |
| 10 | Delivery p50 | 10.1 ms | 10.4 ms | 24.9 ms | 25.7 ms | 2.47× | Yjs |
| 10 | Delivery p95 | 10.4 ms | 10.7 ms | 25.9 ms | 30.9 ms | 2.49× | Yjs |
| 10 | Delivery p99 | 10.4 ms | 10.7 ms | 25.9 ms | 30.9 ms | 2.49× | Yjs |
| 10 | Time to convergence | 9.92 ms | 10.4 ms | 25.7 ms | 30.9 ms | 2.59× | Yjs |
| 10 | Operation p95 | 18.8 µs | 19.8 µs | 33.8 µs | 58.2 µs | 1.8× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 42.2 MiB | 42.2 MiB | 45.9 MiB | 45.9 MiB | 1.09× |  |
| 10 | Memory retained | 2.04 MiB | 2.39 MiB | 3 MiB | 3.12 MiB | 1.47× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.24 s | 1.27 s | 73.6 s | 74.8 s | 59.4× | Yjs |
| 50 | Throughput | 403 ops/s | 404 ops/s | 7 ops/s | 7 ops/s | 0.0168× | Yjs |
| 50 | Delivery p50 | 236 ms | 251 ms | 20.3 s | 20.4 s | 86× | Yjs |
| 50 | Delivery p95 | 270 ms | 274 ms | 21.5 s | 22 s | 79.6× | Yjs |
| 50 | Delivery p99 | 270 ms | 274 ms | 21.5 s | 22 s | 79.6× | Yjs |
| 50 | Time to convergence | 253 ms | 256 ms | 21.5 s | 21.8 s | 85.1× | Yjs |
| 50 | Operation p95 | 49 µs | 52.1 µs | 34 µs | 48.5 µs | 0.694× |  |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 6.44 MiB | 6.44 MiB | 17.1× | Yjs |
| 50 | Peak memory | 104 MiB | 104 MiB | 323 MiB | 323 MiB | 3.12× | Yjs |
| 50 | Memory retained | 25.3 MiB | 27.9 MiB | 111 MiB | 123 MiB | 4.41× |  |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.42 ms | 4.92 ms | 3.75 ms | 3.77 ms | 0.848× | Loro |
| 2 | Throughput | 5,424 ops/s | 5,458 ops/s | 6,395 ops/s | 6,584 ops/s | 1.18× | Loro |
| 2 | Delivery p50 | 663 µs | 687 µs | 444 µs | 468 µs | 0.669× | Loro |
| 2 | Delivery p95 | 746 µs | 1.16 ms | 909 µs | 933 µs | 1.22× |  |
| 2 | Delivery p99 | 746 µs | 1.16 ms | 909 µs | 933 µs | 1.22× |  |
| 2 | Time to convergence | 712 µs | 716 µs | 909 µs | 933 µs | 1.28× | Yjs |
| 2 | Operation p95 | 30.2 µs | 48.8 µs | 36.9 µs | 44.2 µs | 1.22× |  |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 38.7 MiB | 38.7 MiB | 41.7 MiB | 41.7 MiB | 1.08× |  |
| 2 | Memory retained | 236 KiB | 320 KiB | 384 KiB | 472 KiB | 1.63× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 81.7 ms | 87.6 ms | 96.3 ms | 102 ms | 1.18× | Yjs |
| 10 | Throughput | 1,468 ops/s | 1,554 ops/s | 1,246 ops/s | 1,313 ops/s | 0.848× | Yjs |
| 10 | Delivery p50 | 12.9 ms | 13.3 ms | 12.8 ms | 14.2 ms | 0.992× |  |
| 10 | Delivery p95 | 16.1 ms | 19.7 ms | 30.8 ms | 35.7 ms | 1.91× | Yjs |
| 10 | Delivery p99 | 16.1 ms | 19.7 ms | 30.8 ms | 35.7 ms | 1.91× | Yjs |
| 10 | Time to convergence | 11.1 ms | 15.1 ms | 30.8 ms | 35.7 ms | 2.77× | Yjs |
| 10 | Operation p95 | 28.2 µs | 40.2 µs | 47.7 µs | 64 µs | 1.69× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 48.6 MiB | 48.6 MiB | 55.1 MiB | 55.1 MiB | 1.13× | Yjs |
| 10 | Memory retained | 4.07 MiB | 4.43 MiB | 5.17 MiB | 5.58 MiB | 1.27× | Yjs |
| 50 | Result | correct | | error: timed out after 240 s | | | |
| 50 | Measured time | 1.58 s | 1.76 s | – | – | – |  |
| 50 | Throughput | 379 ops/s | 381 ops/s | – | – | – |  |
| 50 | Delivery p50 | 256 ms | 291 ms | – | – | – |  |
| 50 | Delivery p95 | 324 ms | 327 ms | – | – | – |  |
| 50 | Delivery p99 | 324 ms | 327 ms | – | – | – |  |
| 50 | Time to convergence | 324 ms | 325 ms | – | – | – |  |
| 50 | Operation p95 | 39.9 µs | 40.4 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | – | – | – |  |
| 50 | Peak memory | 188 MiB | 188 MiB | – | – | – |  |
| 50 | Memory retained | 50 MiB | 56.1 MiB | – | – | – |  |
