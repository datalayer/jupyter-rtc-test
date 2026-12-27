# Stress, many concurrent consumers: windows-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `d178db3`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `d178db3` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 36 s |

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
| 2 | Measured time | 8.68 ms | 8.91 ms | 6.21 ms | 6.61 ms | 0.715× | Loro |
| 2 | Throughput | 2,304 ops/s | 2,319 ops/s | 3,223 ops/s | 3,264 ops/s | 1.4× | Loro |
| 2 | Delivery p50 | 1.63 ms | 1.69 ms | 1.14 ms | 1.17 ms | 0.697× | Loro |
| 2 | Delivery p95 | 1.74 ms | 1.75 ms | 1.18 ms | 1.45 ms | 0.681× | Loro |
| 2 | Delivery p99 | 1.74 ms | 1.75 ms | 1.18 ms | 1.45 ms | 0.681× | Loro |
| 2 | Time to convergence | 1.61 ms | 1.64 ms | 1.15 ms | 1.45 ms | 0.715× | Loro |
| 2 | Operation p95 | 27.6 µs | 37 µs | 45.3 µs | 53.9 µs | 1.64× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 37.7 MiB | 37.7 MiB | 39.4 MiB | 39.4 MiB | 1.05× |  |
| 2 | Memory retained | 76 KiB | 76 KiB | 76 KiB | 88 KiB | 1× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 120 ms | 120 ms | 55.3 ms | 59.7 ms | 0.461× | Loro |
| 10 | Throughput | 833 ops/s | 836 ops/s | 1,807 ops/s | 1,844 ops/s | 2.17× | Loro |
| 10 | Delivery p50 | 23.5 ms | 23.6 ms | 10.4 ms | 10.7 ms | 0.442× | Loro |
| 10 | Delivery p95 | 24.2 ms | 24.4 ms | 11.5 ms | 14.4 ms | 0.474× | Loro |
| 10 | Delivery p99 | 24.2 ms | 24.4 ms | 11.5 ms | 14.4 ms | 0.474× | Loro |
| 10 | Time to convergence | 23.9 ms | 24.4 ms | 10.4 ms | 10.5 ms | 0.437× | Loro |
| 10 | Operation p95 | 27.5 µs | 29.6 µs | 42.8 µs | 43 µs | 1.56× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 101 KiB | 101 KiB | 5.89× | Yjs |
| 10 | Peak memory | 42 MiB | 42 MiB | 45.4 MiB | 45.4 MiB | 1.08× |  |
| 10 | Memory retained | 2.18 MiB | 2.26 MiB | 2.97 MiB | 3.48 MiB | 1.36× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.86 s | 2.88 s | 1.03 s | 1.04 s | 0.359× | Loro |
| 50 | Throughput | 175 ops/s | 179 ops/s | 487 ops/s | 488 ops/s | 2.79× | Loro |
| 50 | Delivery p50 | 577 ms | 577 ms | 211 ms | 212 ms | 0.366× | Loro |
| 50 | Delivery p95 | 579 ms | 594 ms | 226 ms | 228 ms | 0.39× | Loro |
| 50 | Delivery p99 | 579 ms | 594 ms | 226 ms | 228 ms | 0.39× | Loro |
| 50 | Time to convergence | 577 ms | 579 ms | 226 ms | 228 ms | 0.391× | Loro |
| 50 | Operation p95 | 62.8 µs | 68.1 µs | 40 µs | 47.2 µs | 0.637× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 2.4 MiB | 2.4 MiB | 6.37× | Yjs |
| 50 | Peak memory | 104 MiB | 104 MiB | 142 MiB | 142 MiB | 1.36× | Yjs |
| 50 | Memory retained | 25.4 MiB | 28.3 MiB | 37.9 MiB | 45.6 MiB | 1.49× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 11 ms | 11.1 ms | 8.75 ms | 10 ms | 0.796× | Loro |
| 2 | Throughput | 2,185 ops/s | 2,221 ops/s | 2,744 ops/s | 2,896 ops/s | 1.26× | Loro |
| 2 | Delivery p50 | 1.66 ms | 1.67 ms | 1.14 ms | 1.16 ms | 0.688× | Loro |
| 2 | Delivery p95 | 1.82 ms | 1.82 ms | 1.65 ms | 2.62 ms | 0.909× |  |
| 2 | Delivery p99 | 1.82 ms | 1.82 ms | 1.65 ms | 2.62 ms | 0.909× |  |
| 2 | Time to convergence | 1.82 ms | 1.82 ms | 1.65 ms | 1.65 ms | 0.909× |  |
| 2 | Operation p95 | 67.1 µs | 67.9 µs | 98.2 µs | 124 µs | 1.46× | Yjs |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 39.1 MiB | 39.1 MiB | 41.9 MiB | 41.9 MiB | 1.07× |  |
| 2 | Memory retained | 368 KiB | 368 KiB | 356 KiB | 700 KiB | 0.967× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 147 ms | 154 ms | 77.1 ms | 79.7 ms | 0.526× | Loro |
| 10 | Throughput | 818 ops/s | 822 ops/s | 1,556 ops/s | 1,570 ops/s | 1.9× | Loro |
| 10 | Delivery p50 | 23.5 ms | 23.5 ms | 10.6 ms | 11 ms | 0.453× | Loro |
| 10 | Delivery p95 | 26.2 ms | 28 ms | 18.1 ms | 18.2 ms | 0.692× | Loro |
| 10 | Delivery p99 | 26.2 ms | 28 ms | 18.1 ms | 18.2 ms | 0.692× | Loro |
| 10 | Time to convergence | 26 ms | 26.2 ms | 18.1 ms | 18.2 ms | 0.696× | Loro |
| 10 | Operation p95 | 62.9 µs | 65.8 µs | 82.9 µs | 85.6 µs | 1.32× | Yjs |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 158 KiB | 158 KiB | 2.89× | Yjs |
| 10 | Peak memory | 48.2 MiB | 48.2 MiB | 55.2 MiB | 55.2 MiB | 1.15× | Yjs |
| 10 | Memory retained | 3.77 MiB | 4.46 MiB | 5.35 MiB | 6.22 MiB | 1.42× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 3.54 s | 3.61 s | 1.61 s | 2.01 s | 0.454× | Loro |
| 50 | Throughput | 170 ops/s | 170 ops/s | 373 ops/s | 386 ops/s | 2.2× | Loro |
| 50 | Delivery p50 | 576 ms | 596 ms | 224 ms | 230 ms | 0.389× | Loro |
| 50 | Delivery p95 | 657 ms | 667 ms | 445 ms | 688 ms | 0.678× |  |
| 50 | Delivery p99 | 657 ms | 667 ms | 445 ms | 688 ms | 0.678× |  |
| 50 | Time to convergence | 657 ms | 667 ms | 445 ms | 688 ms | 0.678× |  |
| 50 | Operation p95 | 60.5 µs | 61 µs | 84.4 µs | 121 µs | 1.4× | Yjs |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | 3.75 MiB | 3.75 MiB | 3.05× | Yjs |
| 50 | Peak memory | 189 MiB | 189 MiB | 257 MiB | 257 MiB | 1.36× | Yjs |
| 50 | Memory retained | 50.1 MiB | 56.3 MiB | 74.4 MiB | 78.9 MiB | 1.49× | Yjs |
