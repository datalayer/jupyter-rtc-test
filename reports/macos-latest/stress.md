# Stress, many concurrent consumers: macos-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `26ecc71`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `26ecc71` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 1.1.2 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 6 min 19 s |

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
| Every client edits across the notebook | 50 | correct | error: timed out after 122 s |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.09 ms | 5.22 ms | 4.06 ms | 4.98 ms | 0.797× |  |
| 2 | Throughput | 3,926 ops/s | 4,706 ops/s | 4,923 ops/s | 5,937 ops/s | 1.25× |  |
| 2 | Delivery p50 | 933 µs | 1 ms | 641 µs | 818 µs | 0.688× |  |
| 2 | Delivery p95 | 1.07 ms | 1.22 ms | 1.29 ms | 1.76 ms | 1.21× |  |
| 2 | Delivery p99 | 1.07 ms | 1.22 ms | 1.29 ms | 1.76 ms | 1.21× |  |
| 2 | Time to convergence | 939 µs | 1 ms | 818 µs | 1.29 ms | 0.871× |  |
| 2 | Operation p95 | 15 µs | 17 µs | 23.8 µs | 31 µs | 1.58× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 42.6 MiB | 42.6 MiB | 45.4 MiB | 45.4 MiB | 1.07× |  |
| 2 | Memory retained | 144 KiB | 160 KiB | 64 KiB | 176 KiB | 0.444× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 46.9 ms | 52.1 ms | 134 ms | 140 ms | 2.86× | Yjs |
| 10 | Throughput | 2,133 ops/s | 2,190 ops/s | 745 ops/s | 809 ops/s | 0.349× | Yjs |
| 10 | Delivery p50 | 9.78 ms | 9.91 ms | 27.7 ms | 27.8 ms | 2.83× | Yjs |
| 10 | Delivery p95 | 9.95 ms | 10.7 ms | 34.3 ms | 35.3 ms | 3.45× | Yjs |
| 10 | Delivery p99 | 9.95 ms | 10.7 ms | 34.3 ms | 35.3 ms | 3.45× | Yjs |
| 10 | Time to convergence | 9.78 ms | 10.7 ms | 32.1 ms | 34.3 ms | 3.28× | Yjs |
| 10 | Operation p95 | 16.8 µs | 25.2 µs | 38.6 µs | 42.1 µs | 2.3× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 46 MiB | 46 MiB | 50 MiB | 50 MiB | 1.09× |  |
| 10 | Memory retained | 1.03 MiB | 1.5 MiB | 1.38 MiB | 2.2 MiB | 1.33× |  |
| 50 | Result | correct | | error: timed out after 240 s | | | |
| 50 | Measured time | 1.7 s | 1.76 s | – | – | – |  |
| 50 | Throughput | 293 ops/s | 324 ops/s | – | – | – |  |
| 50 | Delivery p50 | 325 ms | 347 ms | – | – | – |  |
| 50 | Delivery p95 | 389 ms | 405 ms | – | – | – |  |
| 50 | Delivery p99 | 389 ms | 405 ms | – | – | – |  |
| 50 | Time to convergence | 347 ms | 389 ms | – | – | – |  |
| 50 | Operation p95 | 47.7 µs | 50.7 µs | – | – | – |  |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | – | – | – |  |
| 50 | Peak memory | 104 MiB | 104 MiB | – | – | – |  |
| 50 | Memory retained | 18.9 MiB | 23.8 MiB | – | – | – |  |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.73 ms | 7.77 ms | 4.4 ms | 4.65 ms | 0.769× | Loro |
| 2 | Throughput | 4,192 ops/s | 4,614 ops/s | 5,449 ops/s | 5,719 ops/s | 1.3× | Loro |
| 2 | Delivery p50 | 810 µs | 865 µs | 590 µs | 592 µs | 0.729× | Loro |
| 2 | Delivery p95 | 1.1 ms | 1.99 ms | 952 µs | 1.02 ms | 0.865× |  |
| 2 | Delivery p99 | 1.1 ms | 1.99 ms | 952 µs | 1.02 ms | 0.865× |  |
| 2 | Time to convergence | 949 µs | 1.99 ms | 952 µs | 1.02 ms | 1× |  |
| 2 | Operation p95 | 39.5 µs | 71.1 µs | 50.9 µs | 51.8 µs | 1.29× |  |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 43.7 MiB | 43.7 MiB | 47 MiB | 47 MiB | 1.08× |  |
| 2 | Memory retained | 256 KiB | 256 KiB | 304 KiB | 368 KiB | 1.19× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 60.8 ms | 62.8 ms | 96.4 ms | 118 ms | 1.59× | Yjs |
| 10 | Throughput | 1,974 ops/s | 2,046 ops/s | 1,245 ops/s | 1,262 ops/s | 0.63× | Yjs |
| 10 | Delivery p50 | 9.07 ms | 9.14 ms | 13.1 ms | 14 ms | 1.44× | Yjs |
| 10 | Delivery p95 | 11.7 ms | 12 ms | 28.8 ms | 40.8 ms | 2.47× | Yjs |
| 10 | Delivery p99 | 11.7 ms | 12 ms | 28.8 ms | 40.8 ms | 2.47× | Yjs |
| 10 | Time to convergence | 11.1 ms | 11.7 ms | 28.8 ms | 40.8 ms | 2.59× | Yjs |
| 10 | Operation p95 | 28.4 µs | 33.2 µs | 49.2 µs | 59.8 µs | 1.73× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 51.5 MiB | 51.5 MiB | 58.5 MiB | 58.5 MiB | 1.13× | Yjs |
| 10 | Memory retained | 2.38 MiB | 3.11 MiB | 3.73 MiB | 4.34 MiB | 1.57× | Yjs |
| 50 | Result | correct | | error: timed out after 122 s | | | |
| 50 | Measured time | 2.12 s | 2.17 s | – | – | – |  |
| 50 | Throughput | 283 ops/s | 291 ops/s | – | – | – |  |
| 50 | Delivery p50 | 342 ms | 347 ms | – | – | – |  |
| 50 | Delivery p95 | 451 ms | 514 ms | – | – | – |  |
| 50 | Delivery p99 | 451 ms | 514 ms | – | – | – |  |
| 50 | Time to convergence | 451 ms | 514 ms | – | – | – |  |
| 50 | Operation p95 | 35.3 µs | 38.1 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | – | – | – |  |
| 50 | Peak memory | 188 MiB | 188 MiB | – | – | – |  |
| 50 | Memory retained | 44.2 MiB | 52 MiB | – | – | – |  |
