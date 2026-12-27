# Stress, many concurrent consumers: windows-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `c66c33f`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `c66c33f` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 1.1.2 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 7 min 39 s |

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
| 2 | Measured time | 5.15 ms | 5.22 ms | 4.67 ms | 4.68 ms | 0.907× |  |
| 2 | Throughput | 3,886 ops/s | 3,890 ops/s | 4,285 ops/s | 4,389 ops/s | 1.1× |  |
| 2 | Delivery p50 | 980 µs | 989 µs | 862 µs | 874 µs | 0.879× | Loro |
| 2 | Delivery p95 | 1.02 ms | 1.06 ms | 929 µs | 936 µs | 0.912× |  |
| 2 | Delivery p99 | 1.02 ms | 1.06 ms | 929 µs | 936 µs | 0.912× |  |
| 2 | Time to convergence | 964 µs | 984 µs | 862 µs | 936 µs | 0.894× |  |
| 2 | Operation p95 | 25.9 µs | 28.2 µs | 29.1 µs | 33.6 µs | 1.12× |  |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 37.5 MiB | 37.5 MiB | 39.4 MiB | 39.4 MiB | 1.05× |  |
| 2 | Memory retained | 64 KiB | 76 KiB | 60 KiB | 84 KiB | 0.938× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 69 ms | 73.4 ms | 133 ms | 138 ms | 1.93× | Yjs |
| 10 | Throughput | 1,449 ops/s | 1,456 ops/s | 752 ops/s | 775 ops/s | 0.519× | Yjs |
| 10 | Delivery p50 | 13.4 ms | 13.5 ms | 28.8 ms | 28.9 ms | 2.14× | Yjs |
| 10 | Delivery p95 | 13.6 ms | 18.2 ms | 29.6 ms | 30.8 ms | 2.17× | Yjs |
| 10 | Delivery p99 | 13.6 ms | 18.2 ms | 29.6 ms | 30.8 ms | 2.17× | Yjs |
| 10 | Time to convergence | 13.4 ms | 13.5 ms | 28.8 ms | 29.2 ms | 2.14× | Yjs |
| 10 | Operation p95 | 20.1 µs | 20.6 µs | 41.1 µs | 41.4 µs | 2.04× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 41.9 MiB | 41.9 MiB | 45.7 MiB | 45.7 MiB | 1.09× |  |
| 10 | Memory retained | 1.87 MiB | 2.41 MiB | 2.91 MiB | 3.21 MiB | 1.56× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.73 s | 1.77 s | 68.9 s | 70.4 s | 39.9× | Yjs |
| 50 | Throughput | 290 ops/s | 291 ops/s | 7 ops/s | 7 ops/s | 0.025× | Yjs |
| 50 | Delivery p50 | 349 ms | 359 ms | 18.6 s | 19.5 s | 53.3× | Yjs |
| 50 | Delivery p95 | 363 ms | 364 ms | 20 s | 20.6 s | 55.2× | Yjs |
| 50 | Delivery p99 | 363 ms | 364 ms | 20 s | 20.6 s | 55.2× | Yjs |
| 50 | Time to convergence | 360 ms | 363 ms | 19.9 s | 20 s | 55.3× | Yjs |
| 50 | Operation p95 | 50.3 µs | 50.5 µs | 38.4 µs | 40.5 µs | 0.763× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 6.44 MiB | 6.44 MiB | 17.1× | Yjs |
| 50 | Peak memory | 103 MiB | 103 MiB | 378 MiB | 378 MiB | 3.65× | Yjs |
| 50 | Memory retained | 25.4 MiB | 28 MiB | 109 MiB | 124 MiB | 4.28× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.41 ms | 6.52 ms | 5.99 ms | 6.11 ms | 0.935× |  |
| 2 | Throughput | 3,747 ops/s | 3,851 ops/s | 4,008 ops/s | 4,080 ops/s | 1.07× |  |
| 2 | Delivery p50 | 963 µs | 1 ms | 765 µs | 782 µs | 0.794× | Loro |
| 2 | Delivery p95 | 1.06 ms | 1.08 ms | 1.37 ms | 1.38 ms | 1.3× | Yjs |
| 2 | Delivery p99 | 1.06 ms | 1.08 ms | 1.37 ms | 1.38 ms | 1.3× | Yjs |
| 2 | Time to convergence | 1.06 ms | 1.08 ms | 1.37 ms | 1.38 ms | 1.3× | Yjs |
| 2 | Operation p95 | 44.5 µs | 60.7 µs | 60.7 µs | 101 µs | 1.36× |  |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 38.7 MiB | 38.7 MiB | 41.9 MiB | 41.9 MiB | 1.08× |  |
| 2 | Memory retained | 228 KiB | 384 KiB | 304 KiB | 368 KiB | 1.33× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 87.1 ms | 96.9 ms | 121 ms | 123 ms | 1.38× | Yjs |
| 10 | Throughput | 1,377 ops/s | 1,396 ops/s | 995 ops/s | 1,011 ops/s | 0.722× | Yjs |
| 10 | Delivery p50 | 13.9 ms | 14.1 ms | 15.8 ms | 16.2 ms | 1.14× | Yjs |
| 10 | Delivery p95 | 15.5 ms | 20.2 ms | 38.9 ms | 39.2 ms | 2.52× | Yjs |
| 10 | Delivery p99 | 15.5 ms | 20.2 ms | 38.9 ms | 39.2 ms | 2.52× | Yjs |
| 10 | Time to convergence | 15.5 ms | 15.6 ms | 38.9 ms | 39.2 ms | 2.52× | Yjs |
| 10 | Operation p95 | 36.6 µs | 38.8 µs | 59.4 µs | 60.4 µs | 1.62× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 48.2 MiB | 48.2 MiB | 55.2 MiB | 55.2 MiB | 1.14× | Yjs |
| 10 | Memory retained | 3.46 MiB | 4.41 MiB | 5.49 MiB | 5.97 MiB | 1.58× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.21 s | 2.28 s | 77.6 s | 78.5 s | 35.2× | Yjs |
| 50 | Throughput | 272 ops/s | 275 ops/s | 8 ops/s | 8 ops/s | 0.0284× | Yjs |
| 50 | Delivery p50 | 360 ms | 376 ms | 16 s | 16.1 s | 44.4× | Yjs |
| 50 | Delivery p95 | 429 ms | 450 ms | 20.1 s | 20.5 s | 46.9× | Yjs |
| 50 | Delivery p99 | 429 ms | 450 ms | 20.1 s | 20.5 s | 46.9× | Yjs |
| 50 | Time to convergence | 429 ms | 450 ms | 20.1 s | 20.5 s | 46.9× | Yjs |
| 50 | Operation p95 | 36.1 µs | 36.3 µs | 72.9 µs | 73 µs | 2.02× | Yjs |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | 8.86 MiB | 8.86 MiB | 7.21× | Yjs |
| 50 | Peak memory | 189 MiB | 189 MiB | 457 MiB | 457 MiB | 2.42× | Yjs |
| 50 | Memory retained | 50.2 MiB | 56.1 MiB | 165 MiB | 183 MiB | 3.28× |  |
