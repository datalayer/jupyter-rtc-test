# Stress, many concurrent consumers: ubuntu-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `74da74a`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `74da74a` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.0.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 8 min 6 s |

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
| Every client edits across the notebook | 50 | correct | error: timed out after 210 s |
| Every client edits across the notebook | 100 | the time budget of the run was used up | not run: 50 clients did not pass |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.35 ms | 4.47 ms | 3.22 ms | 3.29 ms | 0.74× | Loro |
| 2 | Throughput | 4,596 ops/s | 4,703 ops/s | 6,208 ops/s | 6,339 ops/s | 1.35× | Loro |
| 2 | Delivery p50 | 807 µs | 823 µs | 584 µs | 588 µs | 0.724× | Loro |
| 2 | Delivery p95 | 850 µs | 906 µs | 711 µs | 733 µs | 0.837× | Loro |
| 2 | Delivery p99 | 850 µs | 906 µs | 711 µs | 733 µs | 0.837× | Loro |
| 2 | Time to convergence | 782 µs | 801 µs | 588 µs | 631 µs | 0.751× | Loro |
| 2 | Operation p95 | 18.9 µs | 20.3 µs | 30.3 µs | 32.6 µs | 1.6× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 39.1 MiB | 39.1 MiB | 42.1 MiB | 42.1 MiB | 1.08× |  |
| 2 | Memory retained | 100 KiB | 100 KiB | 56 KiB | 68 KiB | 0.56× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 54.3 ms | 54.7 ms | 135 ms | 135 ms | 2.49× | Yjs |
| 10 | Throughput | 1,842 ops/s | 1,905 ops/s | 740 ops/s | 748 ops/s | 0.401× | Yjs |
| 10 | Delivery p50 | 10.3 ms | 10.4 ms | 31.1 ms | 31.3 ms | 3.03× | Yjs |
| 10 | Delivery p95 | 11.5 ms | 11.6 ms | 31.8 ms | 31.9 ms | 2.76× | Yjs |
| 10 | Delivery p99 | 11.5 ms | 11.6 ms | 31.8 ms | 31.9 ms | 2.76× | Yjs |
| 10 | Time to convergence | 10.2 ms | 11.5 ms | 31.5 ms | 31.5 ms | 3.08× | Yjs |
| 10 | Operation p95 | 20.8 µs | 21.9 µs | 30.2 µs | 30.6 µs | 1.45× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 120 KiB | 120 KiB | 6.99× | Yjs |
| 10 | Peak memory | 42.2 MiB | 42.2 MiB | 46.4 MiB | 46.4 MiB | 1.1× |  |
| 10 | Memory retained | 1020 KiB | 1.38 MiB | 1.2 MiB | 1.64 MiB | 1.2× |  |
| 50 | Result | correct | | error: timed out after 240 s | | | |
| 50 | Measured time | 1.3 s | 1.31 s | – | – | – |  |
| 50 | Throughput | 384 ops/s | 386 ops/s | – | – | – |  |
| 50 | Delivery p50 | 261 ms | 262 ms | – | – | – |  |
| 50 | Delivery p95 | 265 ms | 266 ms | – | – | – |  |
| 50 | Delivery p99 | 265 ms | 266 ms | – | – | – |  |
| 50 | Time to convergence | 265 ms | 266 ms | – | – | – |  |
| 50 | Operation p95 | 69.6 µs | 72 µs | – | – | – |  |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | – | – | – |  |
| 50 | Peak memory | 97.6 MiB | 97.6 MiB | – | – | – |  |
| 50 | Memory retained | 18.6 MiB | 21.3 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 50 clients did not pass | | | |
| 100 | Measured time | 6.97 s | 7.06 s | – | – | – |  |
| 100 | Throughput | 143 ops/s | 144 ops/s | – | – | – |  |
| 100 | Delivery p50 | 1.44 s | 1.47 s | – | – | – |  |
| 100 | Delivery p95 | 1.47 s | 1.51 s | – | – | – |  |
| 100 | Delivery p99 | 1.47 s | 1.51 s | – | – | – |  |
| 100 | Time to convergence | 1.47 s | 1.47 s | – | – | – |  |
| 100 | Operation p95 | 136 µs | 139 µs | – | – | – |  |
| 100 | Bytes on the wire | 1.48 MiB | 1.48 MiB | – | – | – |  |
| 100 | Peak memory | 257 MiB | 257 MiB | – | – | – |  |
| 100 | Memory retained | 70.5 MiB | 77.2 MiB | – | – | – |  |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.4 ms | 5.43 ms | 4.51 ms | 4.77 ms | 0.836× | Loro |
| 2 | Throughput | 4,445 ops/s | 4,557 ops/s | 5,316 ops/s | 5,324 ops/s | 1.2× | Loro |
| 2 | Delivery p50 | 766 µs | 782 µs | 507 µs | 511 µs | 0.662× | Loro |
| 2 | Delivery p95 | 944 µs | 944 µs | 1.16 ms | 1.16 ms | 1.23× | Yjs |
| 2 | Delivery p99 | 944 µs | 944 µs | 1.16 ms | 1.16 ms | 1.23× | Yjs |
| 2 | Time to convergence | 944 µs | 944 µs | 1.16 ms | 1.16 ms | 1.23× | Yjs |
| 2 | Operation p95 | 45.8 µs | 69.7 µs | 71.1 µs | 92.9 µs | 1.55× | Yjs |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 39.9 MiB | 39.9 MiB | 44 MiB | 44 MiB | 1.1× |  |
| 2 | Memory retained | 236 KiB | 240 KiB | 236 KiB | 252 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 65.6 ms | 65.9 ms | 117 ms | 117 ms | 1.78× | Yjs |
| 10 | Throughput | 1,830 ops/s | 1,833 ops/s | 1,027 ops/s | 1,035 ops/s | 0.561× | Yjs |
| 10 | Delivery p50 | 10.3 ms | 10.3 ms | 15.2 ms | 15.4 ms | 1.48× | Yjs |
| 10 | Delivery p95 | 11.8 ms | 12 ms | 38.8 ms | 39.2 ms | 3.29× | Yjs |
| 10 | Delivery p99 | 11.8 ms | 12 ms | 38.8 ms | 39.2 ms | 3.29× | Yjs |
| 10 | Time to convergence | 11.8 ms | 12 ms | 38.8 ms | 39.2 ms | 3.29× | Yjs |
| 10 | Operation p95 | 40.6 µs | 41.8 µs | 49.4 µs | 53.1 µs | 1.22× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 183 KiB | 183 KiB | 3.36× | Yjs |
| 10 | Peak memory | 47.8 MiB | 47.8 MiB | 54.8 MiB | 54.8 MiB | 1.15× | Yjs |
| 10 | Memory retained | 2.51 MiB | 2.93 MiB | 3.49 MiB | 4.13 MiB | 1.39× | Yjs |
| 50 | Result | correct | | error: timed out after 210 s | | | |
| 50 | Measured time | 1.67 s | 1.68 s | – | – | – |  |
| 50 | Throughput | 360 ops/s | 361 ops/s | – | – | – |  |
| 50 | Delivery p50 | 273 ms | 274 ms | – | – | – |  |
| 50 | Delivery p95 | 314 ms | 317 ms | – | – | – |  |
| 50 | Delivery p99 | 314 ms | 317 ms | – | – | – |  |
| 50 | Time to convergence | 314 ms | 317 ms | – | – | – |  |
| 50 | Operation p95 | 45 µs | 45.2 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | – | – | – |  |
| 50 | Peak memory | 182 MiB | 182 MiB | – | – | – |  |
| 50 | Memory retained | 45.1 MiB | 48.2 MiB | – | – | – |  |
| 100 | Result | the time budget of the run was used up | | not run: 50 clients did not pass | | | |
