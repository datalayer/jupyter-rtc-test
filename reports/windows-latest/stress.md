# Stress, many concurrent consumers: windows-latest

Yjs and Loro through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

Measured on 2026-12-27, commit `eaede86`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `eaede86` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 16 s |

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
| 2 | Measured time | 3.42 ms | 3.44 ms | 2.59 ms | 2.65 ms | 0.756× | Loro |
| 2 | Throughput | 5,845 ops/s | 5,886 ops/s | 7,731 ops/s | 7,766 ops/s | 1.32× | Loro |
| 2 | Delivery p50 | 632 µs | 641 µs | 456 µs | 457 µs | 0.721× | Loro |
| 2 | Delivery p95 | 692 µs | 707 µs | 552 µs | 611 µs | 0.798× | Loro |
| 2 | Delivery p99 | 692 µs | 707 µs | 552 µs | 611 µs | 0.798× | Loro |
| 2 | Time to convergence | 630 µs | 641 µs | 456 µs | 473 µs | 0.724× | Loro |
| 2 | Operation p95 | 13.4 µs | 19.2 µs | 24.3 µs | 25.8 µs | 1.81× | Yjs |
| 2 | Bytes on the wire | 963 B | 963 B | 3.53 KiB | 3.53 KiB | 3.75× | Yjs |
| 2 | Peak memory | 37.3 MiB | 37.3 MiB | 39.5 MiB | 39.5 MiB | 1.06× |  |
| 2 | Memory retained | 72 KiB | 80 KiB | 52 KiB | 80 KiB | 0.722× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 47.1 ms | 51.7 ms | 26.4 ms | 27.9 ms | 0.56× | Loro |
| 10 | Throughput | 2,125 ops/s | 2,141 ops/s | 3,792 ops/s | 3,871 ops/s | 1.78× | Loro |
| 10 | Delivery p50 | 9.21 ms | 9.27 ms | 5.02 ms | 5.08 ms | 0.544× | Loro |
| 10 | Delivery p95 | 9.26 ms | 11.7 ms | 5.13 ms | 7.21 ms | 0.554× | Loro |
| 10 | Delivery p99 | 9.26 ms | 11.7 ms | 5.13 ms | 7.21 ms | 0.554× | Loro |
| 10 | Time to convergence | 9.15 ms | 9.17 ms | 5.09 ms | 7.21 ms | 0.557× | Loro |
| 10 | Operation p95 | 13.2 µs | 14.7 µs | 21.7 µs | 22.1 µs | 1.64× | Yjs |
| 10 | Bytes on the wire | 17.2 KiB | 17.2 KiB | 101 KiB | 101 KiB | 5.89× | Yjs |
| 10 | Peak memory | 42 MiB | 42 MiB | 45.5 MiB | 45.5 MiB | 1.08× |  |
| 10 | Memory retained | 2.02 MiB | 2.38 MiB | 2.84 MiB | 3.28 MiB | 1.4× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.06 s | 1.07 s | 556 ms | 572 ms | 0.523× | Loro |
| 50 | Throughput | 471 ops/s | 477 ops/s | 900 ops/s | 901 ops/s | 1.91× | Loro |
| 50 | Delivery p50 | 213 ms | 214 ms | 114 ms | 121 ms | 0.537× | Loro |
| 50 | Delivery p95 | 217 ms | 225 ms | 122 ms | 126 ms | 0.563× | Loro |
| 50 | Delivery p99 | 217 ms | 225 ms | 122 ms | 126 ms | 0.563× | Loro |
| 50 | Time to convergence | 215 ms | 216 ms | 120 ms | 126 ms | 0.56× | Loro |
| 50 | Operation p95 | 28.5 µs | 35.3 µs | 14.7 µs | 15.1 µs | 0.516× | Loro |
| 50 | Bytes on the wire | 385 KiB | 385 KiB | 2.4 MiB | 2.4 MiB | 6.37× | Yjs |
| 50 | Peak memory | 104 MiB | 104 MiB | 146 MiB | 146 MiB | 1.41× | Yjs |
| 50 | Memory retained | 25.5 MiB | 28.3 MiB | 38.4 MiB | 45.1 MiB | 1.51× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.33 ms | 4.42 ms | 3.69 ms | 3.75 ms | 0.852× | Loro |
| 2 | Throughput | 5,539 ops/s | 5,541 ops/s | 6,503 ops/s | 6,602 ops/s | 1.17× | Loro |
| 2 | Delivery p50 | 654 µs | 673 µs | 474 µs | 476 µs | 0.724× | Loro |
| 2 | Delivery p95 | 728 µs | 729 µs | 816 µs | 859 µs | 1.12× | Yjs |
| 2 | Delivery p99 | 728 µs | 729 µs | 816 µs | 859 µs | 1.12× | Yjs |
| 2 | Time to convergence | 728 µs | 729 µs | 816 µs | 859 µs | 1.12× | Yjs |
| 2 | Operation p95 | 28.7 µs | 42.6 µs | 37.9 µs | 48.8 µs | 1.32× |  |
| 2 | Bytes on the wire | 3.04 KiB | 3.04 KiB | 5.66 KiB | 5.66 KiB | 1.86× | Yjs |
| 2 | Peak memory | 38.8 MiB | 38.8 MiB | 41.9 MiB | 41.9 MiB | 1.08× |  |
| 2 | Memory retained | 356 KiB | 432 KiB | 360 KiB | 708 KiB | 1.01× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 57.4 ms | 57.8 ms | 37.6 ms | 40.3 ms | 0.656× | Loro |
| 10 | Throughput | 2,092 ops/s | 2,093 ops/s | 3,190 ops/s | 3,242 ops/s | 1.53× | Loro |
| 10 | Delivery p50 | 9.11 ms | 9.12 ms | 5.23 ms | 5.42 ms | 0.574× | Loro |
| 10 | Delivery p95 | 10.4 ms | 10.4 ms | 9.54 ms | 11 ms | 0.921× |  |
| 10 | Delivery p99 | 10.4 ms | 10.4 ms | 9.54 ms | 11 ms | 0.921× |  |
| 10 | Time to convergence | 10.4 ms | 10.4 ms | 9.54 ms | 11 ms | 0.921× |  |
| 10 | Operation p95 | 26 µs | 28.9 µs | 29.2 µs | 37.8 µs | 1.12× |  |
| 10 | Bytes on the wire | 54.5 KiB | 54.5 KiB | 158 KiB | 158 KiB | 2.89× | Yjs |
| 10 | Peak memory | 48.8 MiB | 48.8 MiB | 54.6 MiB | 54.6 MiB | 1.12× | Yjs |
| 10 | Memory retained | 4.17 MiB | 4.42 MiB | 5.04 MiB | 5.62 MiB | 1.21× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.33 s | 1.41 s | 833 ms | 834 ms | 0.624× | Loro |
| 50 | Throughput | 449 ops/s | 451 ops/s | 721 ops/s | 732 ops/s | 1.6× | Loro |
| 50 | Delivery p50 | 219 ms | 220 ms | 118 ms | 118 ms | 0.538× | Loro |
| 50 | Delivery p95 | 252 ms | 293 ms | 241 ms | 250 ms | 0.959× |  |
| 50 | Delivery p99 | 252 ms | 293 ms | 241 ms | 250 ms | 0.959× |  |
| 50 | Time to convergence | 247 ms | 252 ms | 241 ms | 250 ms | 0.978× |  |
| 50 | Operation p95 | 26.3 µs | 26.3 µs | 34.8 µs | 34.9 µs | 1.32× | Yjs |
| 50 | Bytes on the wire | 1.23 MiB | 1.23 MiB | 3.75 MiB | 3.75 MiB | 3.05× | Yjs |
| 50 | Peak memory | 189 MiB | 189 MiB | 257 MiB | 257 MiB | 1.36× | Yjs |
| 50 | Memory retained | 50 MiB | 56 MiB | 73.8 MiB | 77.9 MiB | 1.48× | Yjs |
