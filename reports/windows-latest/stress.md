# Stress, many concurrent consumers: windows-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `c66762b`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `c66762b` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 4 min 24 s |

## How to read

- **Median** and **p95** are taken over the 3 repetitions of a cell, the warm-up left out. With 3 repetitions the p95 is the slowest one.
- Rows named p50, p95 or p99 are percentiles over the operations (or the rounds) inside one repetition; the columns then give the median and the p95 of that percentile over the repetitions.
- **Loro / Yjs** is the ratio of the two medians: under 1 means the Loro figure is the lower one.
- **Better** names a side only when the difference is larger than 10% and the spreads of the repetitions do not overlap. Empty means this run cannot tell them apart, or the row is a plain fact.
- **Result**: `correct` means every client and the server ended with the same notebook, and that notebook is the expected one. The expected one is computed from the operations the clients issued, without any CRDT: the cells that were loaded and inserted, each once, without the deleted ones, those nobody moved in their order; in each cell the characters that were there and those typed into it, each once, the initial ones in their order; the output text a kernel streamed into it; and for its execution count and each metadata key, the last value written. Where the libraries are free to choose, either choice is correct: where concurrent characters land between the others, whether a cell deleted by one client and moved by another at the same time is kept, which of two values written at once stays.
- **`did not converge`**: the replicas ended different from each other, or never agreed in the time a round may take. **`converged to another value`**: they all agree, but on a notebook that is not the expected one; what is missing or in excess follows. A timeout and an error are reported as such. Any of these is a failure, logged when it happens; the levels above a failed one are not run.
- **Measured time** is all rounds of one repetition: the edits and the wait until every replica agrees, without the time the harness itself takes to compare the replicas. **Time to convergence** is that wait for the last round. **Delivery** percentiles are over the rounds.
- **Peak memory** is of the one process that holds the server and all the clients, interpreter included: the server's share is not measured apart.

## Outcome

Levels run here: 2, 10, 50 clients. A scenario with fewer rows runs up to its own top level. Not run on this platform: 100 clients (the top level is set per platform).

| Scenario | Clients | Loro | Yjs |
|---|---|---|---|
| Every client types in the same cell | 2 | correct | correct |
| Every client types in the same cell | 10 | correct | correct |
| Every client types in the same cell | 50 | correct | correct |
| Every client edits across the notebook | 2 | correct | correct |
| Every client edits across the notebook | 10 | correct | correct |
| Every client edits across the notebook | 50 | correct | correct |
| Every client inserts cells | 2 | correct | correct |
| Every client inserts cells | 10 | correct | correct |
| Every client inserts cells | 50 | correct | correct |
| Every client deletes cells | 2 | correct | correct |
| Every client deletes cells | 10 | correct | correct |
| Every client deletes cells | 50 | correct | correct |
| Every client moves cells | 2 | correct | correct |
| Every client moves cells | 10 | correct | converged to another value: 5 duplicated cell ids |
| Every client moves cells | 50 | correct | not run: 10 clients did not pass |
| Cells are inserted and deleted while others type in them | 2 | correct | correct |
| Cells are inserted and deleted while others type in them | 10 | correct | correct |
| Cells are inserted and deleted while others type in them | 50 | correct | correct |
| Cells are moved while others edit them | 2 | correct | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 |
| Cells are moved while others edit them | 10 | correct | not run: 2 clients did not pass |
| Cells are moved while others edit them | 50 | correct | not run: 2 clients did not pass |
| Clients go offline, edit and come back together | 2 | correct | correct |
| Clients go offline, edit and come back together | 10 | correct | correct |
| Clients go offline, edit and come back together | 50 | correct | correct |
| A few clients paste while the others type, one reads late | 2 | correct | correct |
| A few clients paste while the others type, one reads late | 10 | correct | correct |
| A few clients paste while the others type, one reads late | 50 | correct | correct |
| Outputs, metadata and execution counts change while the source is typed | 2 | correct | correct |
| Outputs, metadata and execution counts change while the source is typed | 10 | correct | correct |
| Outputs, metadata and execution counts change while the source is typed | 50 | correct | correct |
| A long session: 150 rounds on one notebook | 2 | correct | correct |
| A long session: 150 rounds on one notebook | 10 | correct | correct |

## Every client types in the same cell

Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.

Scenario `concurrent-typing` with ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.83 ms | 8.86 ms | 10.6 ms | 13.1 ms | 0.647× | Loro |
| 2 | Throughput | 2,927 ops/s | 3,241 ops/s | 1,893 ops/s | 2,033 ops/s | 1.55× | Loro |
| 2 | Delivery p50 | 1.16 ms | 1.59 ms | 1.91 ms | 2.4 ms | 0.607× | Loro |
| 2 | Delivery p95 | 1.62 ms | 1.62 ms | 2.32 ms | 2.97 ms | 0.698× | Loro |
| 2 | Delivery p99 | 1.62 ms | 1.62 ms | 2.32 ms | 2.97 ms | 0.698× | Loro |
| 2 | Time to convergence | 1.12 ms | 1.59 ms | 2.32 ms | 2.97 ms | 0.482× | Loro |
| 2 | Operation p95 | 49.3 µs | 64.5 µs | 40.9 µs | 43.3 µs | 1.21× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 39.8 MiB | 39.8 MiB | 37.7 MiB | 37.7 MiB | 1.06× |  |
| 2 | Memory retained | 100 KiB | 104 KiB | 84 KiB | 92 KiB | 1.19× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 54.8 ms | 99.2 ms | 139 ms | 151 ms | 0.395× | Loro |
| 10 | Throughput | 1,824 ops/s | 1,859 ops/s | 720 ops/s | 879 ops/s | 2.53× | Loro |
| 10 | Delivery p50 | 10.4 ms | 15.3 ms | 27.5 ms | 30.6 ms | 0.38× | Loro |
| 10 | Delivery p95 | 10.8 ms | 40 ms | 27.8 ms | 31.8 ms | 0.389× |  |
| 10 | Delivery p99 | 10.8 ms | 40 ms | 27.8 ms | 31.8 ms | 0.389× |  |
| 10 | Time to convergence | 10.6 ms | 15.3 ms | 27.5 ms | 31.6 ms | 0.384× | Loro |
| 10 | Operation p95 | 44.3 µs | 84.5 µs | 38.9 µs | 47.9 µs | 1.14× |  |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 46.4 MiB | 46.4 MiB | 42.1 MiB | 42.1 MiB | 1.1× |  |
| 10 | Memory retained | 3.05 MiB | 3.43 MiB | 1.99 MiB | 2.38 MiB | 1.53× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.16 s | 1.17 s | 2.85 s | 2.97 s | 0.408× | Loro |
| 50 | Throughput | 430 ops/s | 462 ops/s | 176 ops/s | 178 ops/s | 2.45× | Loro |
| 50 | Delivery p50 | 231 ms | 235 ms | 560 ms | 574 ms | 0.414× | Loro |
| 50 | Delivery p95 | 245 ms | 249 ms | 585 ms | 700 ms | 0.418× | Loro |
| 50 | Delivery p99 | 245 ms | 249 ms | 585 ms | 700 ms | 0.418× | Loro |
| 50 | Time to convergence | 229 ms | 245 ms | 550 ms | 574 ms | 0.417× | Loro |
| 50 | Operation p95 | 46.5 µs | 57 µs | 67.5 µs | 74 µs | 0.689× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 138 MiB | 138 MiB | 104 MiB | 104 MiB | 1.33× | Yjs |
| 50 | Memory retained | 39.1 MiB | 39.9 MiB | 25.8 MiB | 28.3 MiB | 1.52× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.38 ms | 10.6 ms | 12 ms | 12.9 ms | 0.698× |  |
| 2 | Throughput | 2,864 ops/s | 2,873 ops/s | 1,999 ops/s | 2,301 ops/s | 1.43× |  |
| 2 | Delivery p50 | 1.14 ms | 1.5 ms | 1.63 ms | 1.72 ms | 0.701× | Loro |
| 2 | Delivery p95 | 1.67 ms | 2.27 ms | 2.37 ms | 2.47 ms | 0.705× |  |
| 2 | Delivery p99 | 1.67 ms | 2.27 ms | 2.37 ms | 2.47 ms | 0.705× |  |
| 2 | Time to convergence | 1.67 ms | 2.27 ms | 1.7 ms | 1.72 ms | 0.982× |  |
| 2 | Operation p95 | 86.6 µs | 177 µs | 63.7 µs | 66.3 µs | 1.36× | Yjs |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 42 MiB | 42 MiB | 38.9 MiB | 38.9 MiB | 1.08× |  |
| 2 | Memory retained | 444 KiB | 508 KiB | 296 KiB | 408 KiB | 1.5× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 77.5 ms | 78.6 ms | 138 ms | 174 ms | 0.561× | Loro |
| 10 | Throughput | 1,548 ops/s | 1,568 ops/s | 869 ops/s | 870 ops/s | 1.78× | Loro |
| 10 | Delivery p50 | 10.7 ms | 10.9 ms | 22 ms | 27.6 ms | 0.487× | Loro |
| 10 | Delivery p95 | 17.9 ms | 18.2 ms | 24.1 ms | 32.2 ms | 0.745× | Loro |
| 10 | Delivery p99 | 17.9 ms | 18.2 ms | 24.1 ms | 32.2 ms | 0.745× | Loro |
| 10 | Time to convergence | 17.9 ms | 18.2 ms | 24.1 ms | 30.2 ms | 0.745× | Loro |
| 10 | Operation p95 | 86.5 µs | 86.6 µs | 61.6 µs | 66.4 µs | 1.4× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 55 MiB | 55 MiB | 48.7 MiB | 48.7 MiB | 1.13× | Yjs |
| 10 | Memory retained | 5.44 MiB | 5.74 MiB | 4.08 MiB | 4.46 MiB | 1.33× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.49 s | 1.5 s | 3.02 s | 3.03 s | 0.495× | Loro |
| 50 | Throughput | 401 ops/s | 405 ops/s | 199 ops/s | 200 ops/s | 2.02× | Loro |
| 50 | Delivery p50 | 216 ms | 216 ms | 491 ms | 494 ms | 0.439× | Loro |
| 50 | Delivery p95 | 414 ms | 418 ms | 545 ms | 547 ms | 0.76× | Loro |
| 50 | Delivery p99 | 414 ms | 418 ms | 545 ms | 547 ms | 0.76× | Loro |
| 50 | Time to convergence | 414 ms | 418 ms | 545 ms | 547 ms | 0.76× | Loro |
| 50 | Operation p95 | 85.5 µs | 85.8 µs | 61.3 µs | 62.6 µs | 1.39× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 262 MiB | 262 MiB | 189 MiB | 189 MiB | 1.38× | Yjs |
| 50 | Memory retained | 74.1 MiB | 83.4 MiB | 49.9 MiB | 56.4 MiB | 1.48× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.33 ms | 4.69 ms | 4.04 ms | 4.08 ms | 1.07× |  |
| 2 | Throughput | 1,847 ops/s | 1,858 ops/s | 1,979 ops/s | 1,984 ops/s | 0.933× |  |
| 2 | Delivery p50 | 1.62 ms | 1.62 ms | 1.7 ms | 1.71 ms | 0.95× |  |
| 2 | Delivery p95 | 1.81 ms | 2.15 ms | 1.76 ms | 1.78 ms | 1.03× |  |
| 2 | Delivery p99 | 1.81 ms | 2.15 ms | 1.76 ms | 1.78 ms | 1.03× |  |
| 2 | Time to convergence | 1.62 ms | 1.62 ms | 1.7 ms | 1.71 ms | 0.95× |  |
| 2 | Operation p95 | 207 µs | 223 µs | 119 µs | 130 µs | 1.74× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 44 MiB | 44 MiB | 40.6 MiB | 40.6 MiB | 1.08× |  |
| 2 | Memory retained | 596 KiB | 1.04 MiB | 700 KiB | 776 KiB | 0.851× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 40.1 ms | 40.5 ms | 51.8 ms | 51.9 ms | 0.773× | Loro |
| 10 | Throughput | 999 ops/s | 1,022 ops/s | 772 ops/s | 774 ops/s | 1.29× | Loro |
| 10 | Delivery p50 | 18 ms | 18.1 ms | 24.5 ms | 24.5 ms | 0.735× | Loro |
| 10 | Delivery p95 | 18.1 ms | 18.6 ms | 24.8 ms | 24.9 ms | 0.729× | Loro |
| 10 | Delivery p99 | 18.1 ms | 18.6 ms | 24.8 ms | 24.9 ms | 0.729× | Loro |
| 10 | Time to convergence | 18.1 ms | 18.6 ms | 24.5 ms | 24.8 ms | 0.737× | Loro |
| 10 | Operation p95 | 142 µs | 143 µs | 83.9 µs | 84 µs | 1.7× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 58.7 MiB | 58.7 MiB | 52.8 MiB | 52.8 MiB | 1.11× | Yjs |
| 10 | Memory retained | 6.49 MiB | 7.11 MiB | 5.56 MiB | 5.7 MiB | 1.17× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 760 ms | 762 ms | 1.09 s | 1.09 s | 0.697× | Loro |
| 50 | Throughput | 263 ops/s | 265 ops/s | 184 ops/s | 185 ops/s | 1.43× | Loro |
| 50 | Delivery p50 | 330 ms | 332 ms | 536 ms | 538 ms | 0.616× | Loro |
| 50 | Delivery p95 | 408 ms | 412 ms | 538 ms | 544 ms | 0.757× | Loro |
| 50 | Delivery p99 | 408 ms | 412 ms | 538 ms | 544 ms | 0.757× | Loro |
| 50 | Time to convergence | 408 ms | 412 ms | 538 ms | 544 ms | 0.757× | Loro |
| 50 | Operation p95 | 151 µs | 153 µs | 105 µs | 106 µs | 1.43× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 275 MiB | 275 MiB | 212 MiB | 212 MiB | 1.3× | Yjs |
| 50 | Memory retained | 77.1 MiB | 86.7 MiB | 56.1 MiB | 62.8 MiB | 1.37× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 7.38 ms | 7.6 ms | 3.5 ms | 3.5 ms | 2.11× | Yjs |
| 2 | Throughput | 1,084 ops/s | 1,086 ops/s | 2,285 ops/s | 2,294 ops/s | 0.475× | Yjs |
| 2 | Delivery p50 | 1.37 ms | 1.4 ms | 1.63 ms | 1.65 ms | 0.843× | Loro |
| 2 | Delivery p95 | 5.78 ms | 5.9 ms | 1.74 ms | 1.76 ms | 3.31× | Yjs |
| 2 | Delivery p99 | 5.78 ms | 5.9 ms | 1.74 ms | 1.76 ms | 3.31× | Yjs |
| 2 | Time to convergence | 1.37 ms | 1.4 ms | 1.63 ms | 1.65 ms | 0.843× | Loro |
| 2 | Operation p95 | 74 µs | 88.2 µs | 22.2 µs | 23.6 µs | 3.33× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 66.1 MiB | 66.1 MiB | 60.5 MiB | 60.5 MiB | 1.09× |  |
| 2 | Memory retained | 6.48 MiB | 7.01 MiB | 5.71 MiB | 6.3 MiB | 1.13× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 47.2 ms | 48.1 ms | 46.8 ms | 47.1 ms | 1.01× |  |
| 10 | Throughput | 848 ops/s | 852 ops/s | 854 ops/s | 869 ops/s | 0.993× |  |
| 10 | Delivery p50 | 11.7 ms | 11.8 ms | 22.6 ms | 23.1 ms | 0.518× | Loro |
| 10 | Delivery p95 | 34 ms | 35 ms | 23.2 ms | 23.9 ms | 1.47× | Yjs |
| 10 | Delivery p99 | 34 ms | 35 ms | 23.2 ms | 23.9 ms | 1.47× | Yjs |
| 10 | Time to convergence | 11.7 ms | 11.8 ms | 22.6 ms | 23.1 ms | 0.518× | Loro |
| 10 | Operation p95 | 50.3 µs | 61.9 µs | 17.7 µs | 22.5 µs | 2.84× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 115 MiB | 115 MiB | 106 MiB | 106 MiB | 1.09× |  |
| 10 | Memory retained | 20.3 MiB | 22.7 MiB | 20.8 MiB | 21.3 MiB | 0.979× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 498 ms | 500 ms | 901 ms | 1 s | 0.553× | Loro |
| 50 | Throughput | 402 ops/s | 408 ops/s | 222 ops/s | 225 ops/s | 1.81× | Loro |
| 50 | Delivery p50 | 211 ms | 216 ms | 430 ms | 441 ms | 0.491× | Loro |
| 50 | Delivery p95 | 275 ms | 282 ms | 467 ms | 558 ms | 0.589× | Loro |
| 50 | Delivery p99 | 275 ms | 282 ms | 467 ms | 558 ms | 0.589× | Loro |
| 50 | Time to convergence | 211 ms | 216 ms | 430 ms | 441 ms | 0.491× | Loro |
| 50 | Operation p95 | 48.7 µs | 51.9 µs | 17.8 µs | 21.2 µs | 2.74× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 380 MiB | 380 MiB | 333 MiB | 333 MiB | 1.14× | Yjs |
| 50 | Memory retained | 97.7 MiB | 111 MiB | 94.4 MiB | 98.6 MiB | 1.03× |  |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.68 ms | 2.82 ms | 4.92 ms | 6.11 ms | 0.545× | Loro |
| 2 | Throughput | 2,983 ops/s | 2,992 ops/s | 1,627 ops/s | 1,643 ops/s | 1.83× | Loro |
| 2 | Delivery p50 | 1.1 ms | 1.17 ms | 1.79 ms | 1.81 ms | 0.613× | Loro |
| 2 | Delivery p95 | 1.28 ms | 1.32 ms | 2 ms | 3.02 ms | 0.64× | Loro |
| 2 | Delivery p99 | 1.28 ms | 1.32 ms | 2 ms | 3.02 ms | 0.64× | Loro |
| 2 | Time to convergence | 1.1 ms | 1.17 ms | 1.79 ms | 1.81 ms | 0.613× | Loro |
| 2 | Operation p95 | 86.8 µs | 87.3 µs | 166 µs | 204 µs | 0.524× | Loro |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 42.9 MiB | 42.9 MiB | 40.8 MiB | 40.8 MiB | 1.05× |  |
| 2 | Memory retained | 644 KiB | 1.15 MiB | 604 KiB | 768 KiB | 1.07× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 21.9 ms | 22.2 ms | – | – | – |  |
| 10 | Throughput | 1,830 ops/s | 1,836 ops/s | – | – | – |  |
| 10 | Delivery p50 | 10.2 ms | 10.4 ms | – | – | – |  |
| 10 | Delivery p95 | 10.4 ms | 10.5 ms | – | – | – |  |
| 10 | Delivery p99 | 10.4 ms | 10.5 ms | – | – | – |  |
| 10 | Time to convergence | 10.4 ms | 10.5 ms | – | – | – |  |
| 10 | Operation p95 | 44.1 µs | 63.7 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 51.9 MiB | 51.9 MiB | – | – | – |  |
| 10 | Memory retained | 4.11 MiB | 4.5 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 364 ms | 365 ms | – | – | – |  |
| 50 | Throughput | 550 ops/s | 550 ops/s | – | – | – |  |
| 50 | Delivery p50 | 165 ms | 170 ms | – | – | – |  |
| 50 | Delivery p95 | 193 ms | 197 ms | – | – | – |  |
| 50 | Delivery p99 | 193 ms | 197 ms | – | – | – |  |
| 50 | Time to convergence | 193 ms | 197 ms | – | – | – |  |
| 50 | Operation p95 | 45.2 µs | 45.9 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 119 MiB | 119 MiB | – | – | – |  |
| 50 | Memory retained | 26.2 MiB | 33.6 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 12.5 ms | 14.6 ms | 11.6 ms | 11.7 ms | 1.08× |  |
| 2 | Throughput | 1,916 ops/s | 2,087 ops/s | 2,075 ops/s | 2,103 ops/s | 0.923× |  |
| 2 | Delivery p50 | 959 µs | 1.11 ms | 951 µs | 973 µs | 1.01× |  |
| 2 | Delivery p95 | 1.43 ms | 1.45 ms | 1.61 ms | 1.62 ms | 0.893× | Loro |
| 2 | Delivery p99 | 1.43 ms | 1.45 ms | 1.61 ms | 1.62 ms | 0.893× | Loro |
| 2 | Time to convergence | 1.43 ms | 1.45 ms | 1.61 ms | 1.62 ms | 0.893× | Loro |
| 2 | Operation p95 | 140 µs | 184 µs | 77.9 µs | 99.1 µs | 1.8× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 42.8 MiB | 42.8 MiB | 39 MiB | 39 MiB | 1.1× |  |
| 2 | Memory retained | 428 KiB | 496 KiB | 332 KiB | 352 KiB | 1.29× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 122 ms | 122 ms | 138 ms | 140 ms | 0.883× | Loro |
| 10 | Throughput | 985 ops/s | 1,039 ops/s | 870 ops/s | 882 ops/s | 1.13× | Loro |
| 10 | Delivery p50 | 10.1 ms | 10.6 ms | 11.9 ms | 12 ms | 0.851× | Loro |
| 10 | Delivery p95 | 12.3 ms | 12.3 ms | 22.5 ms | 23.1 ms | 0.545× | Loro |
| 10 | Delivery p99 | 12.3 ms | 12.3 ms | 22.5 ms | 23.1 ms | 0.545× | Loro |
| 10 | Time to convergence | 12 ms | 12.3 ms | 22.5 ms | 23.1 ms | 0.532× | Loro |
| 10 | Operation p95 | 145 µs | 166 µs | 83.6 µs | 91 µs | 1.74× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 60.8 MiB | 60.8 MiB | 49.8 MiB | 49.8 MiB | 1.22× | Yjs |
| 10 | Memory retained | 6.45 MiB | 8.21 MiB | 4.1 MiB | 4.97 MiB | 1.57× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.4 s | 2.46 s | 2.84 s | 2.84 s | 0.845× | Loro |
| 50 | Throughput | 250 ops/s | 254 ops/s | 211 ops/s | 214 ops/s | 1.18× | Loro |
| 50 | Delivery p50 | 218 ms | 223 ms | 228 ms | 234 ms | 0.955× |  |
| 50 | Delivery p95 | 303 ms | 306 ms | 504 ms | 522 ms | 0.6× | Loro |
| 50 | Delivery p99 | 303 ms | 306 ms | 504 ms | 522 ms | 0.6× | Loro |
| 50 | Time to convergence | 303 ms | 306 ms | 504 ms | 522 ms | 0.6× | Loro |
| 50 | Operation p95 | 148 µs | 148 µs | 90.4 µs | 90.7 µs | 1.64× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 383 MiB | 383 MiB | 213 MiB | 213 MiB | 1.8× | Yjs |
| 50 | Memory retained | 112 MiB | 128 MiB | 57.3 MiB | 65.1 MiB | 1.95× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 15.6 ms | 17.9 ms | – | – | – |  |
| 2 | Throughput | 2,307 ops/s | 2,326 ops/s | – | – | – |  |
| 2 | Delivery p50 | 775 µs | 902 µs | – | – | – |  |
| 2 | Delivery p95 | 1.07 ms | 1.4 ms | – | – | – |  |
| 2 | Delivery p99 | 1.07 ms | 1.4 ms | – | – | – |  |
| 2 | Time to convergence | 1.07 ms | 1.12 ms | – | – | – |  |
| 2 | Operation p95 | 130 µs | 136 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 42.8 MiB | 42.8 MiB | – | – | – |  |
| 2 | Memory retained | 396 KiB | 664 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 155 ms | 156 ms | – | – | – |  |
| 10 | Throughput | 1,163 ops/s | 1,168 ops/s | – | – | – |  |
| 10 | Delivery p50 | 8.51 ms | 8.52 ms | – | – | – |  |
| 10 | Delivery p95 | 13.2 ms | 13.2 ms | – | – | – |  |
| 10 | Delivery p99 | 13.2 ms | 13.2 ms | – | – | – |  |
| 10 | Time to convergence | 13.2 ms | 13.2 ms | – | – | – |  |
| 10 | Operation p95 | 105 µs | 110 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 59.8 MiB | 59.8 MiB | – | – | – |  |
| 10 | Memory retained | 6.82 MiB | 7.74 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 3.34 s | 3.34 s | – | – | – |  |
| 50 | Throughput | 270 ops/s | 271 ops/s | – | – | – |  |
| 50 | Delivery p50 | 191 ms | 192 ms | – | – | – |  |
| 50 | Delivery p95 | 350 ms | 357 ms | – | – | – |  |
| 50 | Delivery p99 | 350 ms | 357 ms | – | – | – |  |
| 50 | Time to convergence | 350 ms | 357 ms | – | – | – |  |
| 50 | Operation p95 | 117 µs | 117 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 396 MiB | 396 MiB | – | – | – |  |
| 50 | Memory retained | 117 MiB | 137 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 25.1 ms | 25.2 ms | 29.7 ms | 30 ms | 0.846× | Loro |
| 2 | Throughput | 2,710 ops/s | 2,741 ops/s | 2,293 ops/s | 2,301 ops/s | 1.18× | Loro |
| 2 | Delivery p50 | 1.02 ms | 1.02 ms | 974 µs | 995 µs | 1.05× |  |
| 2 | Delivery p95 | 1.35 ms | 1.35 ms | 1.78 ms | 1.79 ms | 0.759× | Loro |
| 2 | Delivery p99 | 1.35 ms | 1.35 ms | 1.78 ms | 1.79 ms | 0.759× | Loro |
| 2 | Time to convergence | 1.08 ms | 1.09 ms | 1.57 ms | 1.59 ms | 0.687× | Loro |
| 2 | Operation p95 | 104 µs | 108 µs | 75.5 µs | 76.3 µs | 1.38× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 43.6 MiB | 43.6 MiB | 40.1 MiB | 40.1 MiB | 1.08× |  |
| 2 | Memory retained | 1.39 MiB | 1.4 MiB | 1.14 MiB | 1.19 MiB | 1.21× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 210 ms | 214 ms | 276 ms | 276 ms | 0.763× | Loro |
| 10 | Throughput | 1,617 ops/s | 1,635 ops/s | 1,233 ops/s | 1,237 ops/s | 1.31× | Loro |
| 10 | Delivery p50 | 6.39 ms | 6.68 ms | 11.8 ms | 12 ms | 0.541× | Loro |
| 10 | Delivery p95 | 13.2 ms | 13.4 ms | 22.9 ms | 26.3 ms | 0.577× | Loro |
| 10 | Delivery p99 | 13.2 ms | 13.4 ms | 22.9 ms | 26.3 ms | 0.577× | Loro |
| 10 | Time to convergence | 13.2 ms | 13.4 ms | 22.9 ms | 26.3 ms | 0.577× | Loro |
| 10 | Operation p95 | 88.6 µs | 93.5 µs | 61 µs | 64.2 µs | 1.45× | Yjs |
| 10 | Bytes on the wire | 344 KiB | 344 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 67.1 MiB | 67.1 MiB | 56.6 MiB | 56.6 MiB | 1.18× | Yjs |
| 10 | Memory retained | 9.07 MiB | 11 MiB | 7.53 MiB | 8.01 MiB | 1.2× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 6.3 s | 6.32 s | 5.04 s | 5.05 s | 1.25× | Yjs |
| 50 | Throughput | 270 ops/s | 270 ops/s | 338 ops/s | 340 ops/s | 0.8× | Yjs |
| 50 | Delivery p50 | 133 ms | 133 ms | 223 ms | 223 ms | 0.595× | Loro |
| 50 | Delivery p95 | 294 ms | 298 ms | 497 ms | 501 ms | 0.591× | Loro |
| 50 | Delivery p99 | 294 ms | 298 ms | 497 ms | 501 ms | 0.591× | Loro |
| 50 | Time to convergence | 294 ms | 298 ms | 490 ms | 501 ms | 0.599× | Loro |
| 50 | Operation p95 | 91.5 µs | 93.9 µs | 65.5 µs | 66 µs | 1.4× | Yjs |
| 50 | Bytes on the wire | 6.87 MiB | 6.87 MiB | 2.64 MiB | 2.64 MiB | 2.6× | Yjs |
| 50 | Peak memory | 502 MiB | 502 MiB | 334 MiB | 334 MiB | 1.5× | Yjs |
| 50 | Memory retained | 152 MiB | 166 MiB | 99.2 MiB | 109 MiB | 1.53× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 40.3 ms | 41.6 ms | 28.4 ms | 41.2 ms | 1.42× |  |
| 2 | Throughput | 347 ops/s | 508 ops/s | 493 ops/s | 505 ops/s | 0.704× |  |
| 2 | Delivery p50 | 718 µs | 751 µs | 898 µs | 912 µs | 0.799× | Loro |
| 2 | Delivery p95 | 35.6 ms | 36.6 ms | 21.9 ms | 35.4 ms | 1.63× |  |
| 2 | Delivery p99 | 35.6 ms | 36.6 ms | 21.9 ms | 35.4 ms | 1.63× |  |
| 2 | Time to convergence | 35.6 ms | 36.6 ms | 21.9 ms | 35.4 ms | 1.63× |  |
| 2 | Operation p95 | 66.6 µs | 67.7 µs | 32.7 µs | 34.6 µs | 2.04× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 40.3 MiB | 40.3 MiB | 37.9 MiB | 37.9 MiB | 1.06× |  |
| 2 | Memory retained | 40 KiB | 48 KiB | 96 KiB | 204 KiB | 0.417× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 61.6 ms | 62.4 ms | 93.4 ms | 97.5 ms | 0.659× | Loro |
| 10 | Throughput | 1,136 ops/s | 1,163 ops/s | 749 ops/s | 762 ops/s | 1.52× | Loro |
| 10 | Delivery p50 | 7.92 ms | 8.02 ms | 11.4 ms | 11.5 ms | 0.692× | Loro |
| 10 | Delivery p95 | 11.6 ms | 12.3 ms | 23.4 ms | 27.2 ms | 0.498× | Loro |
| 10 | Delivery p99 | 11.6 ms | 12.3 ms | 23.4 ms | 27.2 ms | 0.498× | Loro |
| 10 | Time to convergence | 7.85 ms | 7.92 ms | 23.4 ms | 27.2 ms | 0.336× | Loro |
| 10 | Operation p95 | 54.5 µs | 63.2 µs | 35.5 µs | 46.4 µs | 1.54× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 47.2 MiB | 47.2 MiB | 42.3 MiB | 42.3 MiB | 1.12× | Yjs |
| 10 | Memory retained | 2.37 MiB | 3.55 MiB | 2.32 MiB | 2.8 MiB | 1.02× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 2.27 s | 2.28 s | 1.74 s | 1.75 s | 1.31× | Yjs |
| 50 | Throughput | 154 ops/s | 155 ops/s | 202 ops/s | 202 ops/s | 0.763× | Yjs |
| 50 | Delivery p50 | 327 ms | 333 ms | 246 ms | 248 ms | 1.33× | Yjs |
| 50 | Delivery p95 | 490 ms | 493 ms | 254 ms | 256 ms | 1.93× | Yjs |
| 50 | Delivery p99 | 490 ms | 493 ms | 254 ms | 256 ms | 1.93× | Yjs |
| 50 | Time to convergence | 490 ms | 493 ms | 242 ms | 242 ms | 2.03× | Yjs |
| 50 | Operation p95 | 55 µs | 67 µs | 41.2 µs | 43.1 µs | 1.33× | Yjs |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 169 MiB | 169 MiB | 105 MiB | 105 MiB | 1.6× | Yjs |
| 50 | Memory retained | 44.9 MiB | 54 MiB | 24.2 MiB | 27.7 MiB | 1.86× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 10.6 ms | 11.5 ms | 12.4 ms | 12.4 ms | 0.86× | Loro |
| 2 | Throughput | 2,444 ops/s | 2,474 ops/s | 2,101 ops/s | 2,146 ops/s | 1.16× | Loro |
| 2 | Delivery p50 | 724 µs | 751 µs | 887 µs | 894 µs | 0.816× | Loro |
| 2 | Delivery p95 | 1.09 ms | 1.4 ms | 1.58 ms | 1.61 ms | 0.69× | Loro |
| 2 | Delivery p99 | 1.09 ms | 1.4 ms | 1.58 ms | 1.61 ms | 0.69× | Loro |
| 2 | Time to convergence | 1.09 ms | 1.4 ms | 1.58 ms | 1.61 ms | 0.69× | Loro |
| 2 | Operation p95 | 111 µs | 112 µs | 73.4 µs | 75.4 µs | 1.51× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 41.8 MiB | 41.8 MiB | 38.7 MiB | 38.7 MiB | 1.08× |  |
| 2 | Memory retained | 356 KiB | 412 KiB | 248 KiB | 284 KiB | 1.44× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 102 ms | 107 ms | 155 ms | 156 ms | 0.657× | Loro |
| 10 | Throughput | 1,277 ops/s | 1,286 ops/s | 838 ops/s | 846 ops/s | 1.52× | Loro |
| 10 | Delivery p50 | 7.47 ms | 7.57 ms | 11.7 ms | 11.7 ms | 0.639× | Loro |
| 10 | Delivery p95 | 11.6 ms | 11.7 ms | 22.4 ms | 22.5 ms | 0.519× | Loro |
| 10 | Delivery p99 | 11.6 ms | 11.7 ms | 22.4 ms | 22.5 ms | 0.519× | Loro |
| 10 | Time to convergence | 11.6 ms | 11.7 ms | 22.4 ms | 22.5 ms | 0.519× | Loro |
| 10 | Operation p95 | 126 µs | 130 µs | 74.5 µs | 75 µs | 1.69× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 55.4 MiB | 55.4 MiB | 48.6 MiB | 48.6 MiB | 1.14× | Yjs |
| 10 | Memory retained | 5.57 MiB | 5.65 MiB | 3.44 MiB | 4.59 MiB | 1.62× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.94 s | 1.94 s | 3.32 s | 3.32 s | 0.584× | Loro |
| 50 | Throughput | 336 ops/s | 341 ops/s | 196 ops/s | 197 ops/s | 1.71× | Loro |
| 50 | Delivery p50 | 142 ms | 145 ms | 253 ms | 256 ms | 0.561× | Loro |
| 50 | Delivery p95 | 330 ms | 333 ms | 499 ms | 499 ms | 0.662× | Loro |
| 50 | Delivery p99 | 330 ms | 333 ms | 499 ms | 499 ms | 0.662× | Loro |
| 50 | Time to convergence | 330 ms | 333 ms | 499 ms | 499 ms | 0.662× | Loro |
| 50 | Operation p95 | 119 µs | 131 µs | 75.1 µs | 82.1 µs | 1.59× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 279 MiB | 279 MiB | 197 MiB | 197 MiB | 1.42× | Yjs |
| 50 | Memory retained | 83.4 MiB | 88.3 MiB | 50.7 MiB | 59.6 MiB | 1.64× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 210 ms | 211 ms | 360 ms | 364 ms | 0.583× | Loro |
| 2 | Throughput | 2,859 ops/s | 2,925 ops/s | 1,667 ops/s | 1,667 ops/s | 1.72× | Loro |
| 2 | Delivery p50 | 1.23 ms | 1.23 ms | 2.2 ms | 2.21 ms | 0.558× | Loro |
| 2 | Delivery p95 | 1.38 ms | 1.48 ms | 2.81 ms | 2.82 ms | 0.49× | Loro |
| 2 | Delivery p99 | 1.49 ms | 1.69 ms | 2.92 ms | 3.32 ms | 0.511× | Loro |
| 2 | Delivery, first tenth of the rounds | 1.24 ms | 1.25 ms | 2.24 ms | 2.26 ms | 0.555× | Loro |
| 2 | Delivery, last tenth of the rounds | 1.22 ms | 1.28 ms | 2.2 ms | 2.22 ms | 0.554× | Loro |
| 2 | Time to convergence | 1.23 ms | 1.27 ms | 2.3 ms | 2.38 ms | 0.535× | Loro |
| 2 | Operation p95 | 39.4 µs | 42 µs | 31.6 µs | 31.8 µs | 1.25× | Yjs |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 46.9 MiB | 46.9 MiB | 45 MiB | 45 MiB | 1.04× |  |
| 2 | Memory retained | 1.14 MiB | 2.31 MiB | 1.62 MiB | 2.02 MiB | 0.705× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 3.93 s | 4.18 s | 5.31 s | 5.32 s | 0.74× | Loro |
| 10 | Throughput | 764 ops/s | 817 ops/s | 565 ops/s | 567 ops/s | 1.35× | Loro |
| 10 | Delivery p50 | 23.4 ms | 25.2 ms | 34.2 ms | 34.4 ms | 0.682× | Loro |
| 10 | Delivery p95 | 34.4 ms | 53.1 ms | 38.4 ms | 38.4 ms | 0.895× |  |
| 10 | Delivery p99 | 39.7 ms | 83.1 ms | 39.6 ms | 41.6 ms | 1× |  |
| 10 | Delivery, first tenth of the rounds | 13.8 ms | 19.3 ms | 34 ms | 34.1 ms | 0.406× | Loro |
| 10 | Delivery, last tenth of the rounds | 34 ms | 46.5 ms | 34.3 ms | 34.4 ms | 0.993× |  |
| 10 | Time to convergence | 34.4 ms | 41.9 ms | 34.2 ms | 34.3 ms | 1× |  |
| 10 | Operation p95 | 50.2 µs | 52 µs | 55.9 µs | 56.8 µs | 0.898× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 139 MiB | 139 MiB | 149 MiB | 149 MiB | 0.933× |  |
| 10 | Memory retained | 31.4 MiB | 35.3 MiB | 33 MiB | 40.1 MiB | 0.953× |  |
