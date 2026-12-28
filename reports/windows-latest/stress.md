# Stress, many concurrent consumers: windows-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `dda4c8d`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `dda4c8d` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 2 min 44 s |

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
| 2 | Measured time | 3.1 ms | 3.4 ms | 3.7 ms | 3.76 ms | 0.838× | Loro |
| 2 | Throughput | 6,454 ops/s | 6,704 ops/s | 5,406 ops/s | 5,417 ops/s | 1.19× | Loro |
| 2 | Delivery p50 | 530 µs | 544 µs | 670 µs | 694 µs | 0.791× | Loro |
| 2 | Delivery p95 | 670 µs | 912 µs | 769 µs | 801 µs | 0.87× |  |
| 2 | Delivery p99 | 670 µs | 912 µs | 769 µs | 801 µs | 0.87× |  |
| 2 | Time to convergence | 486 µs | 530 µs | 676 µs | 686 µs | 0.719× | Loro |
| 2 | Operation p95 | 31 µs | 37.1 µs | 15.6 µs | 20.3 µs | 1.99× | Yjs |
| 2 | Bytes on the wire | 3.53 KiB | 3.53 KiB | 963 B | 963 B | 3.75× | Yjs |
| 2 | Peak memory | 39.8 MiB | 39.8 MiB | 37.5 MiB | 37.5 MiB | 1.06× |  |
| 2 | Memory retained | 48 KiB | 80 KiB | 72 KiB | 76 KiB | 0.667× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 30.4 ms | 31 ms | 50.7 ms | 51.4 ms | 0.599× | Loro |
| 10 | Throughput | 3,293 ops/s | 3,439 ops/s | 1,972 ops/s | 1,995 ops/s | 1.67× | Loro |
| 10 | Delivery p50 | 5.92 ms | 5.95 ms | 9.86 ms | 9.93 ms | 0.601× | Loro |
| 10 | Delivery p95 | 6.14 ms | 6.36 ms | 10 ms | 10.3 ms | 0.611× | Loro |
| 10 | Delivery p99 | 6.14 ms | 6.36 ms | 10 ms | 10.3 ms | 0.611× | Loro |
| 10 | Time to convergence | 5.96 ms | 6.14 ms | 9.75 ms | 9.91 ms | 0.612× | Loro |
| 10 | Operation p95 | 25.8 µs | 31.6 µs | 17.9 µs | 23.9 µs | 1.44× | Yjs |
| 10 | Bytes on the wire | 101 KiB | 101 KiB | 17.2 KiB | 17.2 KiB | 5.89× | Yjs |
| 10 | Peak memory | 45.5 MiB | 45.5 MiB | 42.2 MiB | 42.2 MiB | 1.08× |  |
| 10 | Memory retained | 2.76 MiB | 3.21 MiB | 2.11 MiB | 2.39 MiB | 1.31× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 638 ms | 650 ms | 1.06 s | 1.06 s | 0.601× | Loro |
| 50 | Throughput | 784 ops/s | 786 ops/s | 471 ops/s | 473 ops/s | 1.66× | Loro |
| 50 | Delivery p50 | 132 ms | 132 ms | 210 ms | 211 ms | 0.628× | Loro |
| 50 | Delivery p95 | 140 ms | 142 ms | 214 ms | 222 ms | 0.655× | Loro |
| 50 | Delivery p99 | 140 ms | 142 ms | 214 ms | 222 ms | 0.655× | Loro |
| 50 | Time to convergence | 140 ms | 142 ms | 214 ms | 222 ms | 0.655× | Loro |
| 50 | Operation p95 | 19 µs | 22.3 µs | 59.4 µs | 61.6 µs | 0.32× | Loro |
| 50 | Bytes on the wire | 2.4 MiB | 2.4 MiB | 385 KiB | 385 KiB | 6.37× | Yjs |
| 50 | Peak memory | 140 MiB | 140 MiB | 105 MiB | 105 MiB | 1.34× | Yjs |
| 50 | Memory retained | 38.8 MiB | 40.8 MiB | 25.6 MiB | 28.4 MiB | 1.51× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.21 ms | 4.36 ms | 4.62 ms | 4.76 ms | 0.909× |  |
| 2 | Throughput | 5,707 ops/s | 5,791 ops/s | 5,190 ops/s | 5,207 ops/s | 1.1× |  |
| 2 | Delivery p50 | 534 µs | 539 µs | 710 µs | 711 µs | 0.752× | Loro |
| 2 | Delivery p95 | 965 µs | 987 µs | 782 µs | 793 µs | 1.23× | Yjs |
| 2 | Delivery p99 | 965 µs | 987 µs | 782 µs | 793 µs | 1.23× | Yjs |
| 2 | Time to convergence | 965 µs | 987 µs | 774 µs | 793 µs | 1.25× | Yjs |
| 2 | Operation p95 | 50.2 µs | 71.5 µs | 32.2 µs | 33.5 µs | 1.56× | Yjs |
| 2 | Bytes on the wire | 5.66 KiB | 5.66 KiB | 3.04 KiB | 3.04 KiB | 1.86× | Yjs |
| 2 | Peak memory | 42 MiB | 42 MiB | 38.7 MiB | 38.7 MiB | 1.09× |  |
| 2 | Memory retained | 428 KiB | 496 KiB | 328 KiB | 364 KiB | 1.3× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 44.1 ms | 44.4 ms | 61.5 ms | 61.7 ms | 0.717× | Loro |
| 10 | Throughput | 2,724 ops/s | 2,749 ops/s | 1,952 ops/s | 1,977 ops/s | 1.4× | Loro |
| 10 | Delivery p50 | 6.11 ms | 6.13 ms | 9.59 ms | 9.68 ms | 0.637× | Loro |
| 10 | Delivery p95 | 11.2 ms | 11.3 ms | 11 ms | 11.1 ms | 1.01× |  |
| 10 | Delivery p99 | 11.2 ms | 11.3 ms | 11 ms | 11.1 ms | 1.01× |  |
| 10 | Time to convergence | 11.2 ms | 11.3 ms | 11 ms | 11.1 ms | 1.01× |  |
| 10 | Operation p95 | 38 µs | 42.9 µs | 32.7 µs | 33 µs | 1.16× | Yjs |
| 10 | Bytes on the wire | 158 KiB | 158 KiB | 54.5 KiB | 54.5 KiB | 2.89× | Yjs |
| 10 | Peak memory | 55 MiB | 55 MiB | 48.7 MiB | 48.7 MiB | 1.13× | Yjs |
| 10 | Memory retained | 5.32 MiB | 6.05 MiB | 3.97 MiB | 4.47 MiB | 1.34× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 935 ms | 954 ms | 1.38 s | 1.42 s | 0.678× | Loro |
| 50 | Throughput | 641 ops/s | 645 ops/s | 435 ops/s | 436 ops/s | 1.48× | Loro |
| 50 | Delivery p50 | 136 ms | 138 ms | 219 ms | 226 ms | 0.622× | Loro |
| 50 | Delivery p95 | 280 ms | 285 ms | 270 ms | 295 ms | 1.04× |  |
| 50 | Delivery p99 | 280 ms | 285 ms | 270 ms | 295 ms | 1.04× |  |
| 50 | Time to convergence | 280 ms | 285 ms | 270 ms | 295 ms | 1.04× |  |
| 50 | Operation p95 | 43.1 µs | 43.9 µs | 30 µs | 31.7 µs | 1.44× | Yjs |
| 50 | Bytes on the wire | 3.75 MiB | 3.75 MiB | 1.23 MiB | 1.23 MiB | 3.05× | Yjs |
| 50 | Peak memory | 262 MiB | 262 MiB | 189 MiB | 189 MiB | 1.38× | Yjs |
| 50 | Memory retained | 73.9 MiB | 83.1 MiB | 49.7 MiB | 56.7 MiB | 1.49× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.55 ms | 2.65 ms | 1.9 ms | 1.92 ms | 1.34× | Yjs |
| 2 | Throughput | 3,138 ops/s | 3,303 ops/s | 4,203 ops/s | 4,266 ops/s | 0.747× | Yjs |
| 2 | Delivery p50 | 863 µs | 871 µs | 763 µs | 785 µs | 1.13× | Yjs |
| 2 | Delivery p95 | 1.21 ms | 1.27 ms | 798 µs | 815 µs | 1.51× | Yjs |
| 2 | Delivery p99 | 1.21 ms | 1.27 ms | 798 µs | 815 µs | 1.51× | Yjs |
| 2 | Time to convergence | 863 µs | 871 µs | 763 µs | 798 µs | 1.13× | Yjs |
| 2 | Operation p95 | 151 µs | 162 µs | 73 µs | 76.8 µs | 2.07× | Yjs |
| 2 | Bytes on the wire | 4.2 KiB | 4.2 KiB | 4.04 KiB | 4.04 KiB | 1.04× |  |
| 2 | Peak memory | 43.7 MiB | 43.7 MiB | 40.9 MiB | 40.9 MiB | 1.07× |  |
| 2 | Memory retained | 544 KiB | 1.2 MiB | 756 KiB | 908 KiB | 0.72× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 24.8 ms | 24.8 ms | 24.3 ms | 36.7 ms | 1.02× |  |
| 10 | Throughput | 1,616 ops/s | 1,640 ops/s | 1,647 ops/s | 1,660 ops/s | 0.981× |  |
| 10 | Delivery p50 | 11.3 ms | 11.4 ms | 11.2 ms | 11.4 ms | 1.02× |  |
| 10 | Delivery p95 | 11.4 ms | 11.5 ms | 11.5 ms | 24.4 ms | 0.994× |  |
| 10 | Delivery p99 | 11.4 ms | 11.5 ms | 11.5 ms | 24.4 ms | 0.994× |  |
| 10 | Time to convergence | 11.3 ms | 11.5 ms | 11.5 ms | 24.4 ms | 0.986× |  |
| 10 | Operation p95 | 102 µs | 104 µs | 60.7 µs | 68 µs | 1.68× | Yjs |
| 10 | Bytes on the wire | 110 KiB | 110 KiB | 72.7 KiB | 72.7 KiB | 1.51× | Yjs |
| 10 | Peak memory | 58.3 MiB | 58.3 MiB | 53.2 MiB | 53.2 MiB | 1.1× |  |
| 10 | Memory retained | 5.93 MiB | 7.2 MiB | 4.64 MiB | 5.44 MiB | 1.28× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 512 ms | 519 ms | 539 ms | 547 ms | 0.95× |  |
| 50 | Throughput | 391 ops/s | 408 ops/s | 371 ops/s | 390 ops/s | 1.05× |  |
| 50 | Delivery p50 | 216 ms | 222 ms | 253 ms | 258 ms | 0.853× | Loro |
| 50 | Delivery p95 | 281 ms | 295 ms | 274 ms | 287 ms | 1.02× |  |
| 50 | Delivery p99 | 281 ms | 295 ms | 274 ms | 287 ms | 1.02× |  |
| 50 | Time to convergence | 281 ms | 295 ms | 274 ms | 287 ms | 1.02× |  |
| 50 | Operation p95 | 77.6 µs | 82.3 µs | 53.7 µs | 62.5 µs | 1.45× | Yjs |
| 50 | Bytes on the wire | 2.67 MiB | 2.67 MiB | 1.65 MiB | 1.65 MiB | 1.62× | Yjs |
| 50 | Peak memory | 276 MiB | 276 MiB | 212 MiB | 212 MiB | 1.3× | Yjs |
| 50 | Memory retained | 77.5 MiB | 88 MiB | 56 MiB | 63 MiB | 1.38× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.03 ms | 5.23 ms | 1.72 ms | 2.14 ms | 2.92× | Yjs |
| 2 | Throughput | 1,589 ops/s | 1,595 ops/s | 4,645 ops/s | 4,649 ops/s | 0.342× | Yjs |
| 2 | Delivery p50 | 866 µs | 910 µs | 756 µs | 780 µs | 1.14× | Yjs |
| 2 | Delivery p95 | 4 ms | 4.11 ms | 946 µs | 1.26 ms | 4.23× | Yjs |
| 2 | Delivery p99 | 4 ms | 4.11 ms | 946 µs | 1.26 ms | 4.23× | Yjs |
| 2 | Time to convergence | 866 µs | 910 µs | 756 µs | 780 µs | 1.14× | Yjs |
| 2 | Operation p95 | 84.1 µs | 104 µs | 23.3 µs | 33.1 µs | 3.61× | Yjs |
| 2 | Bytes on the wire | 1.82 KiB | 1.82 KiB | 243 B | 243 B | 7.68× | Yjs |
| 2 | Peak memory | 65.9 MiB | 65.9 MiB | 60 MiB | 60 MiB | 1.1× |  |
| 2 | Memory retained | 6.58 MiB | 7.24 MiB | 6.09 MiB | 6.26 MiB | 1.08× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 32.4 ms | 34.3 ms | 21.1 ms | 23.6 ms | 1.53× | Yjs |
| 10 | Throughput | 1,234 ops/s | 1,236 ops/s | 1,892 ops/s | 1,914 ops/s | 0.652× | Yjs |
| 10 | Delivery p50 | 8.5 ms | 8.66 ms | 10.3 ms | 10.4 ms | 0.823× | Loro |
| 10 | Delivery p95 | 23.5 ms | 24.8 ms | 10.5 ms | 12.8 ms | 2.25× | Yjs |
| 10 | Delivery p99 | 23.5 ms | 24.8 ms | 10.5 ms | 12.8 ms | 2.25× | Yjs |
| 10 | Time to convergence | 8.5 ms | 8.66 ms | 10.4 ms | 10.4 ms | 0.817× | Loro |
| 10 | Operation p95 | 29.9 µs | 49.4 µs | 11.5 µs | 13.1 µs | 2.6× | Yjs |
| 10 | Bytes on the wire | 50.7 KiB | 50.7 KiB | 4.42 KiB | 4.42 KiB | 11.5× | Yjs |
| 10 | Peak memory | 116 MiB | 116 MiB | 105 MiB | 105 MiB | 1.1× |  |
| 10 | Memory retained | 20.7 MiB | 22.7 MiB | 20.5 MiB | 21.3 MiB | 1.01× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 325 ms | 343 ms | 476 ms | 488 ms | 0.683× | Loro |
| 50 | Throughput | 615 ops/s | 615 ops/s | 420 ops/s | 426 ops/s | 1.46× | Loro |
| 50 | Delivery p50 | 137 ms | 139 ms | 226 ms | 233 ms | 0.608× | Loro |
| 50 | Delivery p95 | 186 ms | 202 ms | 248 ms | 253 ms | 0.749× | Loro |
| 50 | Delivery p99 | 186 ms | 202 ms | 248 ms | 253 ms | 0.749× | Loro |
| 50 | Time to convergence | 137 ms | 139 ms | 233 ms | 243 ms | 0.591× | Loro |
| 50 | Operation p95 | 28.7 µs | 31.1 µs | 13.3 µs | 13.5 µs | 2.16× | Yjs |
| 50 | Bytes on the wire | 1.2 MiB | 1.2 MiB | 93.7 KiB | 93.7 KiB | 13.2× | Yjs |
| 50 | Peak memory | 378 MiB | 378 MiB | 333 MiB | 333 MiB | 1.14× | Yjs |
| 50 | Memory retained | 96.8 MiB | 112 MiB | 94.3 MiB | 97.7 MiB | 1.03× |  |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.52 ms | 1.55 ms | 2.41 ms | 2.73 ms | 0.631× | Loro |
| 2 | Throughput | 5,262 ops/s | 5,487 ops/s | 3,319 ops/s | 3,518 ops/s | 1.59× | Loro |
| 2 | Delivery p50 | 555 µs | 597 µs | 815 µs | 852 µs | 0.681× | Loro |
| 2 | Delivery p95 | 760 µs | 779 µs | 903 µs | 906 µs | 0.841× | Loro |
| 2 | Delivery p99 | 760 µs | 779 µs | 903 µs | 906 µs | 0.841× | Loro |
| 2 | Time to convergence | 555 µs | 597 µs | 815 µs | 903 µs | 0.681× | Loro |
| 2 | Operation p95 | 65.5 µs | 76.1 µs | 114 µs | 403 µs | 0.577× | Loro |
| 2 | Bytes on the wire | 1.78 KiB | 1.78 KiB | 4.66 KiB | 4.66 KiB | 0.381× | Loro |
| 2 | Peak memory | 42.7 MiB | 42.7 MiB | 40.6 MiB | 40.6 MiB | 1.05× |  |
| 2 | Memory retained | 540 KiB | 660 KiB | 572 KiB | 820 KiB | 0.944× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 12.5 ms | 12.5 ms | – | – | – |  |
| 10 | Throughput | 3,209 ops/s | 3,290 ops/s | – | – | – |  |
| 10 | Delivery p50 | 5.7 ms | 5.83 ms | – | – | – |  |
| 10 | Delivery p95 | 6.02 ms | 6.16 ms | – | – | – |  |
| 10 | Delivery p99 | 6.02 ms | 6.16 ms | – | – | – |  |
| 10 | Time to convergence | 5.7 ms | 5.83 ms | – | – | – |  |
| 10 | Operation p95 | 21.2 µs | 21.6 µs | – | – | – |  |
| 10 | Bytes on the wire | 48.6 KiB | 48.6 KiB | – | – | – |  |
| 10 | Peak memory | 51.5 MiB | 51.5 MiB | – | – | – |  |
| 10 | Memory retained | 3.86 MiB | 4.58 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 234 ms | 234 ms | – | – | – |  |
| 50 | Throughput | 854 ops/s | 856 ops/s | – | – | – |  |
| 50 | Delivery p50 | 105 ms | 105 ms | – | – | – |  |
| 50 | Delivery p95 | 126 ms | 129 ms | – | – | – |  |
| 50 | Delivery p99 | 126 ms | 129 ms | – | – | – |  |
| 50 | Time to convergence | 126 ms | 129 ms | – | – | – |  |
| 50 | Operation p95 | 23.3 µs | 26.5 µs | – | – | – |  |
| 50 | Bytes on the wire | 1.15 MiB | 1.15 MiB | – | – | – |  |
| 50 | Peak memory | 118 MiB | 118 MiB | – | – | – |  |
| 50 | Memory retained | 27.7 MiB | 32.7 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6 ms | 6.06 ms | 5.32 ms | 5.32 ms | 1.13× | Yjs |
| 2 | Throughput | 4,000 ops/s | 4,082 ops/s | 4,515 ops/s | 4,594 ops/s | 0.886× | Yjs |
| 2 | Delivery p50 | 459 µs | 460 µs | 424 µs | 434 µs | 1.08× |  |
| 2 | Delivery p95 | 622 µs | 651 µs | 664 µs | 684 µs | 0.936× |  |
| 2 | Delivery p99 | 622 µs | 651 µs | 664 µs | 684 µs | 0.936× |  |
| 2 | Time to convergence | 518 µs | 565 µs | 664 µs | 684 µs | 0.78× | Loro |
| 2 | Operation p95 | 78.2 µs | 102 µs | 47.1 µs | 47.5 µs | 1.66× | Yjs |
| 2 | Bytes on the wire | 7.26 KiB | 7.26 KiB | 4.2 KiB | 4.2 KiB | 1.73× | Yjs |
| 2 | Peak memory | 42.7 MiB | 42.7 MiB | 39.1 MiB | 39.1 MiB | 1.09× |  |
| 2 | Memory retained | 532 KiB | 1.02 MiB | 316 KiB | 368 KiB | 1.68× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 80.7 ms | 81.3 ms | 63.4 ms | 63.4 ms | 1.27× | Yjs |
| 10 | Throughput | 1,487 ops/s | 1,695 ops/s | 1,894 ops/s | 1,900 ops/s | 0.785× | Yjs |
| 10 | Delivery p50 | 6.48 ms | 6.93 ms | 5.25 ms | 5.45 ms | 1.23× | Yjs |
| 10 | Delivery p95 | 8.9 ms | 10.1 ms | 10.1 ms | 10.6 ms | 0.882× |  |
| 10 | Delivery p99 | 8.9 ms | 10.1 ms | 10.1 ms | 10.6 ms | 0.882× |  |
| 10 | Time to convergence | 8.32 ms | 8.45 ms | 10.1 ms | 10.6 ms | 0.825× | Loro |
| 10 | Operation p95 | 110 µs | 116 µs | 67.4 µs | 68.5 µs | 1.64× | Yjs |
| 10 | Bytes on the wire | 209 KiB | 209 KiB | 76.6 KiB | 76.6 KiB | 2.73× | Yjs |
| 10 | Peak memory | 60.4 MiB | 60.4 MiB | 49.9 MiB | 49.9 MiB | 1.21× | Yjs |
| 10 | Memory retained | 7.27 MiB | 7.47 MiB | 4.01 MiB | 4.93 MiB | 1.81× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.54 s | 1.57 s | 1.5 s | 1.6 s | 1.03× |  |
| 50 | Throughput | 390 ops/s | 393 ops/s | 401 ops/s | 422 ops/s | 0.974× |  |
| 50 | Delivery p50 | 143 ms | 145 ms | 119 ms | 132 ms | 1.2× | Yjs |
| 50 | Delivery p95 | 185 ms | 188 ms | 307 ms | 309 ms | 0.603× | Loro |
| 50 | Delivery p99 | 185 ms | 188 ms | 307 ms | 309 ms | 0.603× | Loro |
| 50 | Time to convergence | 185 ms | 188 ms | 307 ms | 309 ms | 0.603× | Loro |
| 50 | Operation p95 | 94.2 µs | 95.1 µs | 53 µs | 58.5 µs | 1.78× | Yjs |
| 50 | Bytes on the wire | 4.95 MiB | 4.95 MiB | 1.74 MiB | 1.74 MiB | 2.85× | Yjs |
| 50 | Peak memory | 373 MiB | 373 MiB | 213 MiB | 213 MiB | 1.75× | Yjs |
| 50 | Memory retained | 112 MiB | 116 MiB | 57.4 MiB | 64.8 MiB | 1.95× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 7.84 ms | 8.33 ms | – | – | – |  |
| 2 | Throughput | 4,591 ops/s | 4,619 ops/s | – | – | – |  |
| 2 | Delivery p50 | 363 µs | 378 µs | – | – | – |  |
| 2 | Delivery p95 | 593 µs | 681 µs | – | – | – |  |
| 2 | Delivery p99 | 593 µs | 681 µs | – | – | – |  |
| 2 | Time to convergence | 502 µs | 574 µs | – | – | – |  |
| 2 | Operation p95 | 85 µs | 93.5 µs | – | – | – |  |
| 2 | Bytes on the wire | 8.74 KiB | 8.74 KiB | – | – | – |  |
| 2 | Peak memory | 42.7 MiB | 42.7 MiB | – | – | – |  |
| 2 | Memory retained | 460 KiB | 468 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 91.3 ms | 94.4 ms | – | – | – |  |
| 10 | Throughput | 1,972 ops/s | 2,057 ops/s | – | – | – |  |
| 10 | Delivery p50 | 4.94 ms | 4.95 ms | – | – | – |  |
| 10 | Delivery p95 | 8.02 ms | 9.19 ms | – | – | – |  |
| 10 | Delivery p99 | 8.02 ms | 9.19 ms | – | – | – |  |
| 10 | Time to convergence | 8.02 ms | 9.19 ms | – | – | – |  |
| 10 | Operation p95 | 71.1 µs | 75.6 µs | – | – | – |  |
| 10 | Bytes on the wire | 265 KiB | 265 KiB | – | – | – |  |
| 10 | Peak memory | 60.7 MiB | 60.7 MiB | – | – | – |  |
| 10 | Memory retained | 6.29 MiB | 8.82 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 2.13 s | 2.17 s | – | – | – |  |
| 50 | Throughput | 422 ops/s | 424 ops/s | – | – | – |  |
| 50 | Delivery p50 | 124 ms | 125 ms | – | – | – |  |
| 50 | Delivery p95 | 217 ms | 218 ms | – | – | – |  |
| 50 | Delivery p99 | 217 ms | 218 ms | – | – | – |  |
| 50 | Time to convergence | 217 ms | 218 ms | – | – | – |  |
| 50 | Operation p95 | 70.5 µs | 73.8 µs | – | – | – |  |
| 50 | Bytes on the wire | 6.1 MiB | 6.1 MiB | – | – | – |  |
| 50 | Peak memory | 396 MiB | 396 MiB | – | – | – |  |
| 50 | Memory retained | 117 MiB | 138 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 13.8 ms | 14.3 ms | 13.5 ms | 13.7 ms | 1.02× |  |
| 2 | Throughput | 4,923 ops/s | 5,307 ops/s | 5,030 ops/s | 5,164 ops/s | 0.979× |  |
| 2 | Delivery p50 | 465 µs | 481 µs | 442 µs | 455 µs | 1.05× |  |
| 2 | Delivery p95 | 702 µs | 953 µs | 779 µs | 912 µs | 0.901× |  |
| 2 | Delivery p99 | 702 µs | 953 µs | 779 µs | 912 µs | 0.901× |  |
| 2 | Time to convergence | 481 µs | 524 µs | 622 µs | 634 µs | 0.773× | Loro |
| 2 | Operation p95 | 65.5 µs | 70.7 µs | 35.6 µs | 40.3 µs | 1.84× | Yjs |
| 2 | Bytes on the wire | 23.3 KiB | 23.3 KiB | 13.8 KiB | 13.8 KiB | 1.69× | Yjs |
| 2 | Peak memory | 43.4 MiB | 43.4 MiB | 40.2 MiB | 40.2 MiB | 1.08× |  |
| 2 | Memory retained | 1.25 MiB | 1.41 MiB | 1.04 MiB | 1.22 MiB | 1.19× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 130 ms | 131 ms | 122 ms | 124 ms | 1.06× |  |
| 10 | Throughput | 2,619 ops/s | 2,679 ops/s | 2,778 ops/s | 2,813 ops/s | 0.943× |  |
| 10 | Delivery p50 | 3.78 ms | 3.87 ms | 5.02 ms | 5.05 ms | 0.753× | Loro |
| 10 | Delivery p95 | 8.54 ms | 9.36 ms | 9.63 ms | 9.79 ms | 0.886× | Loro |
| 10 | Delivery p99 | 8.54 ms | 9.36 ms | 9.63 ms | 9.79 ms | 0.886× | Loro |
| 10 | Time to convergence | 8.54 ms | 9.36 ms | 9.45 ms | 9.63 ms | 0.903× |  |
| 10 | Operation p95 | 49.5 µs | 50.3 µs | 29.2 µs | 30.7 µs | 1.7× | Yjs |
| 10 | Bytes on the wire | 344 KiB | 344 KiB | 131 KiB | 131 KiB | 2.62× | Yjs |
| 10 | Peak memory | 67.9 MiB | 67.9 MiB | 56.4 MiB | 56.4 MiB | 1.2× | Yjs |
| 10 | Memory retained | 8.98 MiB | 11.8 MiB | 7.02 MiB | 7.86 MiB | 1.28× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 4.4 s | 4.42 s | 2.33 s | 2.49 s | 1.89× | Yjs |
| 50 | Throughput | 386 ops/s | 390 ops/s | 730 ops/s | 733 ops/s | 0.529× | Yjs |
| 50 | Delivery p50 | 85 ms | 87.4 ms | 100 ms | 101 ms | 0.85× | Loro |
| 50 | Delivery p95 | 187 ms | 193 ms | 254 ms | 262 ms | 0.738× | Loro |
| 50 | Delivery p99 | 187 ms | 193 ms | 254 ms | 262 ms | 0.738× | Loro |
| 50 | Time to convergence | 187 ms | 193 ms | 254 ms | 260 ms | 0.738× | Loro |
| 50 | Operation p95 | 51.2 µs | 53.5 µs | 34.3 µs | 35.8 µs | 1.49× | Yjs |
| 50 | Bytes on the wire | 6.87 MiB | 6.87 MiB | 2.64 MiB | 2.64 MiB | 2.6× | Yjs |
| 50 | Peak memory | 518 MiB | 518 MiB | 334 MiB | 334 MiB | 1.55× | Yjs |
| 50 | Memory retained | 153 MiB | 181 MiB | 100 MiB | 110 MiB | 1.53× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.8 ms | 29.6 ms | 29.6 ms | 30.8 ms | 0.974× |  |
| 2 | Throughput | 486 ops/s | 491 ops/s | 473 ops/s | 487 ops/s | 1.03× |  |
| 2 | Delivery p50 | 364 µs | 393 µs | 395 µs | 416 µs | 0.923× |  |
| 2 | Delivery p95 | 26.2 ms | 27 ms | 27 ms | 28 ms | 0.968× |  |
| 2 | Delivery p99 | 26.2 ms | 27 ms | 27 ms | 28 ms | 0.968× |  |
| 2 | Time to convergence | 26.2 ms | 27 ms | 27 ms | 28 ms | 0.968× |  |
| 2 | Operation p95 | 58.7 µs | 67.8 µs | 22 µs | 26.5 µs | 2.67× | Yjs |
| 2 | Bytes on the wire | 14.3 KiB | 14.3 KiB | 18.3 KiB | 18.3 KiB | 0.782× | Loro |
| 2 | Peak memory | 40.4 MiB | 40.4 MiB | 37.7 MiB | 37.7 MiB | 1.07× |  |
| 2 | Memory retained | 180 KiB | 308 KiB | 120 KiB | 184 KiB | 1.5× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 40.2 ms | 41.8 ms | 35.5 ms | 37.5 ms | 1.13× | Yjs |
| 10 | Throughput | 1,743 ops/s | 1,749 ops/s | 1,970 ops/s | 1,972 ops/s | 0.885× | Yjs |
| 10 | Delivery p50 | 5.4 ms | 5.53 ms | 4.94 ms | 5.03 ms | 1.09× |  |
| 10 | Delivery p95 | 8.6 ms | 8.66 ms | 5.49 ms | 6.17 ms | 1.57× | Yjs |
| 10 | Delivery p99 | 8.6 ms | 8.66 ms | 5.49 ms | 6.17 ms | 1.57× | Yjs |
| 10 | Time to convergence | 8.6 ms | 8.66 ms | 4.94 ms | 5.06 ms | 1.74× | Yjs |
| 10 | Operation p95 | 41.3 µs | 55.6 µs | 18.4 µs | 21.7 µs | 2.24× | Yjs |
| 10 | Bytes on the wire | 140 KiB | 140 KiB | 77.2 KiB | 77.2 KiB | 1.81× | Yjs |
| 10 | Peak memory | 47.6 MiB | 47.6 MiB | 42.2 MiB | 42.2 MiB | 1.13× | Yjs |
| 10 | Memory retained | 2.4 MiB | 4.02 MiB | 2.23 MiB | 2.56 MiB | 1.08× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.18 s | 1.19 s | 889 ms | 952 ms | 1.33× | Yjs |
| 50 | Throughput | 295 ops/s | 297 ops/s | 394 ops/s | 407 ops/s | 0.751× | Yjs |
| 50 | Delivery p50 | 179 ms | 180 ms | 126 ms | 130 ms | 1.41× | Yjs |
| 50 | Delivery p95 | 255 ms | 259 ms | 137 ms | 185 ms | 1.86× | Yjs |
| 50 | Delivery p99 | 255 ms | 259 ms | 137 ms | 185 ms | 1.86× | Yjs |
| 50 | Time to convergence | 255 ms | 259 ms | 120 ms | 185 ms | 2.13× | Yjs |
| 50 | Operation p95 | 34.5 µs | 60.8 µs | 32.4 µs | 32.6 µs | 1.06× |  |
| 50 | Bytes on the wire | 3.31 MiB | 3.31 MiB | 1.75 MiB | 1.75 MiB | 1.89× | Yjs |
| 50 | Peak memory | 175 MiB | 175 MiB | 105 MiB | 105 MiB | 1.67× | Yjs |
| 50 | Memory retained | 46.7 MiB | 53.4 MiB | 24 MiB | 28 MiB | 1.95× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.54 ms | 5.84 ms | 5.81 ms | 6.34 ms | 0.954× |  |
| 2 | Throughput | 4,692 ops/s | 4,851 ops/s | 4,476 ops/s | 4,784 ops/s | 1.05× |  |
| 2 | Delivery p50 | 349 µs | 357 µs | 406 µs | 451 µs | 0.86× | Loro |
| 2 | Delivery p95 | 559 µs | 661 µs | 699 µs | 714 µs | 0.8× | Loro |
| 2 | Delivery p99 | 559 µs | 661 µs | 699 µs | 714 µs | 0.8× | Loro |
| 2 | Time to convergence | 511 µs | 559 µs | 699 µs | 714 µs | 0.73× | Loro |
| 2 | Operation p95 | 84.7 µs | 86.3 µs | 42.9 µs | 57.3 µs | 1.97× | Yjs |
| 2 | Bytes on the wire | 6.25 KiB | 6.25 KiB | 3.12 KiB | 3.12 KiB | 2× | Yjs |
| 2 | Peak memory | 41.9 MiB | 41.9 MiB | 38.6 MiB | 38.6 MiB | 1.09× |  |
| 2 | Memory retained | 328 KiB | 480 KiB | 276 KiB | 316 KiB | 1.19× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 61.6 ms | 66.4 ms | 72.3 ms | 72.5 ms | 0.852× | Loro |
| 10 | Throughput | 2,110 ops/s | 2,155 ops/s | 1,798 ops/s | 1,810 ops/s | 1.17× | Loro |
| 10 | Delivery p50 | 4.47 ms | 4.79 ms | 5.37 ms | 5.41 ms | 0.832× | Loro |
| 10 | Delivery p95 | 7.11 ms | 7.22 ms | 10.3 ms | 10.4 ms | 0.691× | Loro |
| 10 | Delivery p99 | 7.11 ms | 7.22 ms | 10.3 ms | 10.4 ms | 0.691× | Loro |
| 10 | Time to convergence | 7.11 ms | 7.22 ms | 10.3 ms | 10.4 ms | 0.691× | Loro |
| 10 | Operation p95 | 103 µs | 103 µs | 61.4 µs | 61.9 µs | 1.68× | Yjs |
| 10 | Bytes on the wire | 188 KiB | 188 KiB | 58.9 KiB | 58.9 KiB | 3.2× | Yjs |
| 10 | Peak memory | 55.8 MiB | 55.8 MiB | 48.2 MiB | 48.2 MiB | 1.16× | Yjs |
| 10 | Memory retained | 5.35 MiB | 6.66 MiB | 3.7 MiB | 4.73 MiB | 1.45× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.23 s | 1.25 s | 1.83 s | 1.93 s | 0.674× | Loro |
| 50 | Throughput | 527 ops/s | 530 ops/s | 356 ops/s | 363 ops/s | 1.48× | Loro |
| 50 | Delivery p50 | 91.2 ms | 92.8 ms | 142 ms | 152 ms | 0.643× | Loro |
| 50 | Delivery p95 | 209 ms | 213 ms | 298 ms | 303 ms | 0.703× | Loro |
| 50 | Delivery p99 | 209 ms | 213 ms | 298 ms | 303 ms | 0.703× | Loro |
| 50 | Time to convergence | 209 ms | 213 ms | 298 ms | 303 ms | 0.703× | Loro |
| 50 | Operation p95 | 83.3 µs | 87.1 µs | 46.1 µs | 48 µs | 1.81× | Yjs |
| 50 | Bytes on the wire | 4.47 MiB | 4.47 MiB | 1.38 MiB | 1.38 MiB | 3.23× | Yjs |
| 50 | Peak memory | 290 MiB | 290 MiB | 196 MiB | 196 MiB | 1.48× | Yjs |
| 50 | Memory retained | 83 MiB | 88.8 MiB | 51.4 MiB | 59.6 MiB | 1.61× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 94.9 ms | 97.2 ms | 166 ms | 179 ms | 0.572× | Loro |
| 2 | Throughput | 6,322 ops/s | 6,342 ops/s | 3,618 ops/s | 3,812 ops/s | 1.75× | Loro |
| 2 | Delivery p50 | 552 µs | 569 µs | 990 µs | 997 µs | 0.557× | Loro |
| 2 | Delivery p95 | 672 µs | 684 µs | 1.26 ms | 2.13 ms | 0.535× | Loro |
| 2 | Delivery p99 | 726 µs | 865 µs | 1.31 ms | 2.74 ms | 0.552× | Loro |
| 2 | Delivery, first tenth of the rounds | 579 µs | 589 µs | 965 µs | 1.03 ms | 0.6× | Loro |
| 2 | Delivery, last tenth of the rounds | 543 µs | 564 µs | 954 µs | 1.7 ms | 0.569× | Loro |
| 2 | Time to convergence | 567 µs | 578 µs | 954 µs | 1.94 ms | 0.594× | Loro |
| 2 | Operation p95 | 19.6 µs | 21.3 µs | 18.9 µs | 20.1 µs | 1.04× |  |
| 2 | Bytes on the wire | 169 KiB | 169 KiB | 41.3 KiB | 41.3 KiB | 4.08× | Yjs |
| 2 | Peak memory | 46.8 MiB | 46.8 MiB | 44.9 MiB | 44.9 MiB | 1.04× |  |
| 2 | Memory retained | 1.08 MiB | 1.38 MiB | 1.62 MiB | 1.82 MiB | 0.667× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 2.47 s | 2.54 s | 2.8 s | 2.84 s | 0.883× | Loro |
| 10 | Throughput | 1,213 ops/s | 1,214 ops/s | 1,071 ops/s | 1,120 ops/s | 1.13× | Loro |
| 10 | Delivery p50 | 16.2 ms | 16.2 ms | 17.3 ms | 17.6 ms | 0.934× |  |
| 10 | Delivery p95 | 24.3 ms | 25 ms | 23.6 ms | 25.7 ms | 1.03× |  |
| 10 | Delivery p99 | 25.8 ms | 30.2 ms | 26.8 ms | 31.9 ms | 0.966× |  |
| 10 | Delivery, first tenth of the rounds | 8.22 ms | 9 ms | 14.8 ms | 15 ms | 0.557× | Loro |
| 10 | Delivery, last tenth of the rounds | 24.3 ms | 25 ms | 22.8 ms | 23.2 ms | 1.07× |  |
| 10 | Time to convergence | 24.7 ms | 25.5 ms | 20.2 ms | 25.9 ms | 1.23× |  |
| 10 | Operation p95 | 25 µs | 28 µs | 71.2 µs | 72.1 µs | 0.351× | Loro |
| 10 | Bytes on the wire | 4.55 MiB | 4.55 MiB | 739 KiB | 739 KiB | 6.3× | Yjs |
| 10 | Peak memory | 146 MiB | 146 MiB | 150 MiB | 150 MiB | 0.976× |  |
| 10 | Memory retained | 30.5 MiB | 43.9 MiB | 33.6 MiB | 39.5 MiB | 0.908× |  |
