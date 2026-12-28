# Stress, many concurrent consumers: ubuntu-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `d38be46`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `d38be46` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 5 min 52 s |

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

Levels run here: 2, 10, 50, 100 clients. A scenario with fewer rows runs up to its own top level.

| Scenario | Clients | Loro | Yjs |
|---|---|---|---|
| Every client types in the same cell | 2 | correct | correct |
| Every client types in the same cell | 10 | correct | correct |
| Every client types in the same cell | 50 | correct | correct |
| Every client types in the same cell | 100 | correct | correct |
| Every client edits across the notebook | 2 | correct | correct |
| Every client edits across the notebook | 10 | correct | correct |
| Every client edits across the notebook | 50 | correct | correct |
| Every client edits across the notebook | 100 | correct | correct |
| Every client inserts cells | 2 | correct | correct |
| Every client inserts cells | 10 | correct | correct |
| Every client inserts cells | 50 | correct | correct |
| Every client inserts cells | 100 | correct | correct |
| Every client deletes cells | 2 | correct | correct |
| Every client deletes cells | 10 | correct | correct |
| Every client deletes cells | 50 | correct | correct |
| Every client deletes cells | 100 | correct | correct |
| Every client moves cells | 2 | correct | correct |
| Every client moves cells | 10 | correct | converged to another value: 5 duplicated cell ids |
| Every client moves cells | 50 | correct | not run: 10 clients did not pass |
| Every client moves cells | 100 | correct | not run: 10 clients did not pass |
| Cells are inserted and deleted while others type in them | 2 | correct | correct |
| Cells are inserted and deleted while others type in them | 10 | correct | correct |
| Cells are inserted and deleted while others type in them | 50 | correct | correct |
| Cells are inserted and deleted while others type in them | 100 | correct | correct |
| Cells are moved while others edit them | 2 | correct | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 |
| Cells are moved while others edit them | 10 | correct | not run: 2 clients did not pass |
| Cells are moved while others edit them | 50 | correct | not run: 2 clients did not pass |
| Cells are moved while others edit them | 100 | correct | not run: 2 clients did not pass |
| Clients go offline, edit and come back together | 2 | correct | correct |
| Clients go offline, edit and come back together | 10 | correct | correct |
| Clients go offline, edit and come back together | 50 | correct | correct |
| A few clients paste while the others type, one reads late | 2 | correct | correct |
| A few clients paste while the others type, one reads late | 10 | correct | correct |
| A few clients paste while the others type, one reads late | 50 | correct | correct |
| A few clients paste while the others type, one reads late | 100 | correct | correct |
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
| 2 | Measured time | 2.81 ms | 2.81 ms | 4.14 ms | 4.2 ms | 0.678× | Loro |
| 2 | Throughput | 7,123 ops/s | 7,126 ops/s | 4,829 ops/s | 4,860 ops/s | 1.48× | Loro |
| 2 | Delivery p50 | 516 µs | 521 µs | 758 µs | 765 µs | 0.681× | Loro |
| 2 | Delivery p95 | 547 µs | 577 µs | 809 µs | 829 µs | 0.676× | Loro |
| 2 | Delivery p99 | 547 µs | 577 µs | 809 µs | 829 µs | 0.676× | Loro |
| 2 | Time to convergence | 509 µs | 514 µs | 743 µs | 774 µs | 0.685× | Loro |
| 2 | Operation p95 | 22.8 µs | 23 µs | 18 µs | 34.2 µs | 1.27× |  |
| 2 | Bytes on the wire | 3.43 KiB | 3.43 KiB | 963 B | 963 B | 3.65× | Yjs |
| 2 | Peak memory | 42.5 MiB | 42.5 MiB | 39.1 MiB | 39.1 MiB | 1.09× |  |
| 2 | Memory retained | 88 KiB | 96 KiB | 84 KiB | 108 KiB | 1.05× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 17 ms | 17.2 ms | 49.4 ms | 49.5 ms | 0.344× | Loro |
| 10 | Throughput | 5,876 ops/s | 5,942 ops/s | 2,023 ops/s | 2,032 ops/s | 2.9× | Loro |
| 10 | Delivery p50 | 3.25 ms | 3.25 ms | 9.53 ms | 9.53 ms | 0.341× | Loro |
| 10 | Delivery p95 | 3.32 ms | 3.36 ms | 9.8 ms | 9.81 ms | 0.339× | Loro |
| 10 | Delivery p99 | 3.32 ms | 3.36 ms | 9.8 ms | 9.81 ms | 0.339× | Loro |
| 10 | Time to convergence | 3.22 ms | 3.36 ms | 9.67 ms | 9.68 ms | 0.333× | Loro |
| 10 | Operation p95 | 20.6 µs | 20.7 µs | 18.1 µs | 20.8 µs | 1.14× |  |
| 10 | Bytes on the wire | 58.2 KiB | 58.2 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 45.9 MiB | 45.9 MiB | 42.2 MiB | 42.2 MiB | 1.09× |  |
| 10 | Memory retained | 1.2 MiB | 1.41 MiB | 1020 KiB | 1.39 MiB | 1.21× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 267 ms | 269 ms | 1.08 s | 1.09 s | 0.247× | Loro |
| 50 | Throughput | 1,873 ops/s | 1,875 ops/s | 463 ops/s | 467 ops/s | 4.05× | Loro |
| 50 | Delivery p50 | 57.1 ms | 57.7 ms | 214 ms | 216 ms | 0.267× | Loro |
| 50 | Delivery p95 | 59 ms | 59.4 ms | 215 ms | 217 ms | 0.275× | Loro |
| 50 | Delivery p99 | 59 ms | 59.4 ms | 215 ms | 217 ms | 0.275× | Loro |
| 50 | Time to convergence | 59 ms | 59.4 ms | 214 ms | 217 ms | 0.276× | Loro |
| 50 | Operation p95 | 16.7 µs | 17.1 µs | 46.7 µs | 47 µs | 0.357× | Loro |
| 50 | Bytes on the wire | 1.14 MiB | 1.14 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 106 MiB | 106 MiB | 98.1 MiB | 98.1 MiB | 1.08× |  |
| 50 | Memory retained | 20.5 MiB | 22.9 MiB | 18.7 MiB | 21.3 MiB | 1.1× |  |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.2 s | 1.2 s | 4.57 s | 4.65 s | 0.263× | Loro |
| 100 | Throughput | 833 ops/s | 835 ops/s | 219 ops/s | 221 ops/s | 3.8× | Loro |
| 100 | Delivery p50 | 269 ms | 270 ms | 909 ms | 933 ms | 0.296× | Loro |
| 100 | Delivery p95 | 279 ms | 279 ms | 928 ms | 942 ms | 0.3× | Loro |
| 100 | Delivery p99 | 279 ms | 279 ms | 928 ms | 942 ms | 0.3× | Loro |
| 100 | Time to convergence | 279 ms | 279 ms | 928 ms | 933 ms | 0.3× | Loro |
| 100 | Operation p95 | 16.4 µs | 16.9 µs | 93.5 µs | 93.7 µs | 0.175× | Loro |
| 100 | Bytes on the wire | 4.41 MiB | 4.41 MiB | 1.48 MiB | 1.48 MiB | 2.97× | Yjs |
| 100 | Peak memory | 331 MiB | 331 MiB | 259 MiB | 259 MiB | 1.28× | Yjs |
| 100 | Memory retained | 94.5 MiB | 99.9 MiB | 71.1 MiB | 77 MiB | 1.33× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.32 ms | 4.38 ms | 5.04 ms | 5.07 ms | 0.858× | Loro |
| 2 | Throughput | 5,553 ops/s | 5,555 ops/s | 4,763 ops/s | 4,765 ops/s | 1.17× | Loro |
| 2 | Delivery p50 | 552 µs | 590 µs | 729 µs | 739 µs | 0.757× | Loro |
| 2 | Delivery p95 | 960 µs | 987 µs | 870 µs | 880 µs | 1.1× |  |
| 2 | Delivery p99 | 960 µs | 987 µs | 870 µs | 880 µs | 1.1× |  |
| 2 | Time to convergence | 960 µs | 987 µs | 870 µs | 880 µs | 1.1× |  |
| 2 | Operation p95 | 59.9 µs | 61.1 µs | 40.6 µs | 42.9 µs | 1.47× | Yjs |
| 2 | Bytes on the wire | 6.04 KiB | 6.04 KiB | 3.04 KiB | 3.04 KiB | 1.99× | Yjs |
| 2 | Peak memory | 44.1 MiB | 44.1 MiB | 40.2 MiB | 40.2 MiB | 1.1× |  |
| 2 | Memory retained | 348 KiB | 356 KiB | 236 KiB | 244 KiB | 1.47× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 29.1 ms | 29.4 ms | 62.1 ms | 62.2 ms | 0.469× | Loro |
| 10 | Throughput | 4,119 ops/s | 4,163 ops/s | 1,933 ops/s | 1,936 ops/s | 2.13× | Loro |
| 10 | Delivery p50 | 3.59 ms | 3.66 ms | 9.78 ms | 9.78 ms | 0.367× | Loro |
| 10 | Delivery p95 | 8.11 ms | 8.21 ms | 11.1 ms | 11.1 ms | 0.732× | Loro |
| 10 | Delivery p99 | 8.11 ms | 8.21 ms | 11.1 ms | 11.1 ms | 0.732× | Loro |
| 10 | Time to convergence | 8.11 ms | 8.21 ms | 11.1 ms | 11.1 ms | 0.732× | Loro |
| 10 | Operation p95 | 51.4 µs | 52 µs | 35.7 µs | 36.8 µs | 1.44× | Yjs |
| 10 | Bytes on the wire | 104 KiB | 104 KiB | 54.5 KiB | 54.5 KiB | 1.91× | Yjs |
| 10 | Peak memory | 55.1 MiB | 55.1 MiB | 48 MiB | 48 MiB | 1.15× | Yjs |
| 10 | Memory retained | 3.63 MiB | 4.49 MiB | 2.49 MiB | 2.95 MiB | 1.46× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 478 ms | 479 ms | 1.35 s | 1.35 s | 0.355× | Loro |
| 50 | Throughput | 1,256 ops/s | 1,258 ops/s | 446 ops/s | 450 ops/s | 2.82× | Loro |
| 50 | Delivery p50 | 65.2 ms | 65.4 ms | 215 ms | 216 ms | 0.304× | Loro |
| 50 | Delivery p95 | 162 ms | 163 ms | 248 ms | 249 ms | 0.653× | Loro |
| 50 | Delivery p99 | 162 ms | 163 ms | 248 ms | 249 ms | 0.653× | Loro |
| 50 | Time to convergence | 162 ms | 163 ms | 248 ms | 249 ms | 0.653× | Loro |
| 50 | Operation p95 | 55.9 µs | 56.9 µs | 36.9 µs | 37.7 µs | 1.51× | Yjs |
| 50 | Bytes on the wire | 2.13 MiB | 2.13 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 238 MiB | 238 MiB | 182 MiB | 182 MiB | 1.31× | Yjs |
| 50 | Memory retained | 62.8 MiB | 66.6 MiB | 44.8 MiB | 48.3 MiB | 1.4× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 2.01 s | 2.03 s | 5.66 s | 5.8 s | 0.355× | Loro |
| 100 | Throughput | 597 ops/s | 598 ops/s | 212 ops/s | 214 ops/s | 2.82× | Loro |
| 100 | Delivery p50 | 292 ms | 295 ms | 917 ms | 946 ms | 0.318× | Loro |
| 100 | Delivery p95 | 682 ms | 689 ms | 1.1 s | 1.12 s | 0.623× | Loro |
| 100 | Delivery p99 | 682 ms | 689 ms | 1.1 s | 1.12 s | 0.623× | Loro |
| 100 | Time to convergence | 682 ms | 689 ms | 1.1 s | 1.12 s | 0.623× | Loro |
| 100 | Operation p95 | 57 µs | 57.2 µs | 38.6 µs | 38.9 µs | 1.48× | Yjs |
| 100 | Bytes on the wire | 8.32 MiB | 8.32 MiB | 4.87 MiB | 4.87 MiB | 1.71× | Yjs |
| 100 | Peak memory | 725 MiB | 725 MiB | 564 MiB | 564 MiB | 1.29× | Yjs |
| 100 | Memory retained | 221 MiB | 229 MiB | 169 MiB | 176 MiB | 1.31× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.75 ms | 2.75 ms | 2.18 ms | 2.21 ms | 1.26× | Yjs |
| 2 | Throughput | 2,913 ops/s | 2,915 ops/s | 3,669 ops/s | 3,674 ops/s | 0.794× | Yjs |
| 2 | Delivery p50 | 859 µs | 861 µs | 865 µs | 874 µs | 0.993× |  |
| 2 | Delivery p95 | 1.25 ms | 1.25 ms | 928 µs | 944 µs | 1.34× | Yjs |
| 2 | Delivery p99 | 1.25 ms | 1.25 ms | 928 µs | 944 µs | 1.34× | Yjs |
| 2 | Time to convergence | 859 µs | 861 µs | 865 µs | 874 µs | 0.993× |  |
| 2 | Operation p95 | 183 µs | 193 µs | 75.5 µs | 78.1 µs | 2.43× | Yjs |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 45.4 MiB | 45.4 MiB | 41.6 MiB | 41.6 MiB | 1.09× |  |
| 2 | Memory retained | 580 KiB | 596 KiB | 444 KiB | 456 KiB | 1.31× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 19.4 ms | 19.6 ms | 24.2 ms | 24.6 ms | 0.8× | Loro |
| 10 | Throughput | 2,065 ops/s | 2,069 ops/s | 1,652 ops/s | 1,696 ops/s | 1.25× | Loro |
| 10 | Delivery p50 | 7.55 ms | 7.56 ms | 11.3 ms | 11.5 ms | 0.667× | Loro |
| 10 | Delivery p95 | 9.6 ms | 9.81 ms | 11.3 ms | 11.6 ms | 0.846× | Loro |
| 10 | Delivery p99 | 9.6 ms | 9.81 ms | 11.3 ms | 11.6 ms | 0.846× | Loro |
| 10 | Time to convergence | 7.55 ms | 7.56 ms | 11.3 ms | 11.5 ms | 0.665× | Loro |
| 10 | Operation p95 | 79.6 µs | 81.3 µs | 55.6 µs | 59.5 µs | 1.43× | Yjs |
| 10 | Bytes on the wire | 84.2 KiB | 84.2 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 58.5 MiB | 58.5 MiB | 52.4 MiB | 52.4 MiB | 1.12× | Yjs |
| 10 | Memory retained | 4.51 MiB | 4.99 MiB | 3.56 MiB | 4.03 MiB | 1.27× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 303 ms | 304 ms | 498 ms | 503 ms | 0.608× | Loro |
| 50 | Throughput | 660 ops/s | 660 ops/s | 402 ops/s | 402 ops/s | 1.64× | Loro |
| 50 | Delivery p50 | 134 ms | 135 ms | 243 ms | 245 ms | 0.551× | Loro |
| 50 | Delivery p95 | 158 ms | 160 ms | 247 ms | 250 ms | 0.639× | Loro |
| 50 | Delivery p99 | 158 ms | 160 ms | 247 ms | 250 ms | 0.639× | Loro |
| 50 | Time to convergence | 158 ms | 160 ms | 247 ms | 250 ms | 0.639× | Loro |
| 50 | Operation p95 | 73 µs | 76.7 µs | 50.3 µs | 52.4 µs | 1.45× | Yjs |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 262 MiB | 262 MiB | 207 MiB | 207 MiB | 1.26× | Yjs |
| 50 | Memory retained | 68.9 MiB | 73 MiB | 51.7 MiB | 55.3 MiB | 1.33× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 1.21 s | 1.23 s | 2.18 s | 2.2 s | 0.554× | Loro |
| 100 | Throughput | 331 ops/s | 333 ops/s | 183 ops/s | 185 ops/s | 1.8× | Loro |
| 100 | Delivery p50 | 492 ms | 494 ms | 1.03 s | 1.04 s | 0.479× | Loro |
| 100 | Delivery p95 | 693 ms | 717 ms | 1.14 s | 1.15 s | 0.609× | Loro |
| 100 | Delivery p99 | 693 ms | 717 ms | 1.14 s | 1.15 s | 0.609× | Loro |
| 100 | Time to convergence | 693 ms | 717 ms | 1.14 s | 1.15 s | 0.609× | Loro |
| 100 | Operation p95 | 73.1 µs | 74.1 µs | 68 µs | 82.9 µs | 1.08× |  |
| 100 | Bytes on the wire | 7.15 MiB | 7.15 MiB | 6.54 MiB | 6.54 MiB | 1.09× |  |
| 100 | Peak memory | 852 MiB | 852 MiB | 634 MiB | 634 MiB | 1.34× | Yjs |
| 100 | Memory retained | 259 MiB | 268 MiB | 188 MiB | 196 MiB | 1.37× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 5.48 ms | 5.54 ms | 1.71 ms | 1.74 ms | 3.21× | Yjs |
| 2 | Throughput | 1,461 ops/s | 1,516 ops/s | 4,683 ops/s | 4,718 ops/s | 0.312× | Yjs |
| 2 | Delivery p50 | 1.27 ms | 1.39 ms | 762 µs | 793 µs | 1.66× | Yjs |
| 2 | Delivery p95 | 3.87 ms | 4.05 ms | 883 µs | 883 µs | 4.38× | Yjs |
| 2 | Delivery p99 | 3.87 ms | 4.05 ms | 883 µs | 883 µs | 4.38× | Yjs |
| 2 | Time to convergence | 1.27 ms | 1.39 ms | 762 µs | 793 µs | 1.66× | Yjs |
| 2 | Operation p95 | 117 µs | 129 µs | 15.8 µs | 16.4 µs | 7.41× | Yjs |
| 2 | Bytes on the wire | 1.84 KiB | 1.84 KiB | 243 B | 243 B | 7.75× | Yjs |
| 2 | Peak memory | 66.3 MiB | 66.3 MiB | 60.7 MiB | 60.7 MiB | 1.09× |  |
| 2 | Memory retained | 3.48 MiB | 3.54 MiB | 3.7 MiB | 3.73 MiB | 0.939× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 29.1 ms | 29.2 ms | 20.8 ms | 21 ms | 1.4× | Yjs |
| 10 | Throughput | 1,374 ops/s | 1,403 ops/s | 1,925 ops/s | 1,946 ops/s | 0.714× | Yjs |
| 10 | Delivery p50 | 5.51 ms | 5.79 ms | 9.98 ms | 10 ms | 0.552× | Loro |
| 10 | Delivery p95 | 22.8 ms | 23 ms | 10.5 ms | 10.6 ms | 2.18× | Yjs |
| 10 | Delivery p99 | 22.8 ms | 23 ms | 10.5 ms | 10.6 ms | 2.18× | Yjs |
| 10 | Time to convergence | 5.51 ms | 5.79 ms | 9.98 ms | 10 ms | 0.552× | Loro |
| 10 | Operation p95 | 21.2 µs | 23.7 µs | 10.6 µs | 17.9 µs | 2× | Yjs |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 119 MiB | 119 MiB | 103 MiB | 103 MiB | 1.16× | Yjs |
| 10 | Memory retained | 19.2 MiB | 19.4 MiB | 17.9 MiB | 18.2 MiB | 1.07× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 195 ms | 198 ms | 415 ms | 416 ms | 0.471× | Loro |
| 50 | Throughput | 1,025 ops/s | 1,040 ops/s | 482 ops/s | 485 ops/s | 2.13× | Loro |
| 50 | Delivery p50 | 60.7 ms | 60.9 ms | 198 ms | 202 ms | 0.306× | Loro |
| 50 | Delivery p95 | 132 ms | 134 ms | 213 ms | 216 ms | 0.617× | Loro |
| 50 | Delivery p99 | 132 ms | 134 ms | 213 ms | 216 ms | 0.617× | Loro |
| 50 | Time to convergence | 60.7 ms | 60.9 ms | 198 ms | 202 ms | 0.306× | Loro |
| 50 | Operation p95 | 19.5 µs | 20.6 µs | 11.1 µs | 11.2 µs | 1.75× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 383 MiB | 383 MiB | 319 MiB | 319 MiB | 1.2× | Yjs |
| 50 | Memory retained | 101 MiB | 103 MiB | 87.1 MiB | 92.4 MiB | 1.16× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 574 ms | 574 ms | 1.44 s | 1.44 s | 0.399× | Loro |
| 100 | Throughput | 697 ops/s | 701 ops/s | 278 ops/s | 279 ops/s | 2.51× | Loro |
| 100 | Delivery p50 | 258 ms | 259 ms | 690 ms | 694 ms | 0.374× | Loro |
| 100 | Delivery p95 | 309 ms | 311 ms | 745 ms | 746 ms | 0.415× | Loro |
| 100 | Delivery p99 | 309 ms | 311 ms | 745 ms | 746 ms | 0.415× | Loro |
| 100 | Time to convergence | 258 ms | 259 ms | 690 ms | 694 ms | 0.374× | Loro |
| 100 | Operation p95 | 19.5 µs | 19.7 µs | 11.2 µs | 11.3 µs | 1.75× | Yjs |
| 100 | Bytes on the wire | 2.39 MiB | 2.39 MiB | 318 KiB | 318 KiB | 7.69× | Yjs |
| 100 | Peak memory | 761 MiB | 761 MiB | 597 MiB | 597 MiB | 1.27× | Yjs |
| 100 | Memory retained | 220 MiB | 226 MiB | 180 MiB | 185 MiB | 1.23× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.69 ms | 1.7 ms | 2.57 ms | 2.57 ms | 0.658× | Loro |
| 2 | Throughput | 4,735 ops/s | 4,805 ops/s | 3,117 ops/s | 3,129 ops/s | 1.52× | Loro |
| 2 | Delivery p50 | 551 µs | 572 µs | 861 µs | 880 µs | 0.64× | Loro |
| 2 | Delivery p95 | 920 µs | 922 µs | 907 µs | 927 µs | 1.01× |  |
| 2 | Delivery p99 | 920 µs | 922 µs | 907 µs | 927 µs | 1.01× |  |
| 2 | Time to convergence | 551 µs | 572 µs | 861 µs | 880 µs | 0.64× | Loro |
| 2 | Operation p95 | 112 µs | 112 µs | 124 µs | 129 µs | 0.9× | Loro |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 44.9 MiB | 44.9 MiB | 41.7 MiB | 41.7 MiB | 1.08× |  |
| 2 | Memory retained | 456 KiB | 468 KiB | 428 KiB | 436 KiB | 1.07× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 9.16 ms | 9.21 ms | – | – | – |  |
| 10 | Throughput | 4,366 ops/s | 4,385 ops/s | – | – | – |  |
| 10 | Delivery p50 | 3.3 ms | 3.33 ms | – | – | – |  |
| 10 | Delivery p95 | 5.31 ms | 5.32 ms | – | – | – |  |
| 10 | Delivery p99 | 5.31 ms | 5.32 ms | – | – | – |  |
| 10 | Time to convergence | 3.3 ms | 3.33 ms | – | – | – |  |
| 10 | Operation p95 | 23.6 µs | 23.9 µs | – | – | – |  |
| 10 | Bytes on the wire | 29.9 KiB | 29.9 KiB | – | – | – |  |
| 10 | Peak memory | 52.1 MiB | 52.1 MiB | – | – | – |  |
| 10 | Memory retained | 2.61 MiB | 2.84 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 112 ms | 112 ms | – | – | – |  |
| 50 | Throughput | 1,790 ops/s | 1,809 ops/s | – | – | – |  |
| 50 | Delivery p50 | 47.2 ms | 47.8 ms | – | – | – |  |
| 50 | Delivery p95 | 62 ms | 62.4 ms | – | – | – |  |
| 50 | Delivery p99 | 62 ms | 62.4 ms | – | – | – |  |
| 50 | Time to convergence | 62 ms | 62.4 ms | – | – | – |  |
| 50 | Operation p95 | 16.6 µs | 16.8 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 610 KiB | – | – | – |  |
| 50 | Peak memory | 108 MiB | 108 MiB | – | – | – |  |
| 50 | Memory retained | 20.5 MiB | 21.4 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 10 clients did not pass | | | |
| 100 | Measured time | 471 ms | 488 ms | – | – | – |  |
| 100 | Throughput | 850 ops/s | 852 ops/s | – | – | – |  |
| 100 | Delivery p50 | 160 ms | 161 ms | – | – | – |  |
| 100 | Delivery p95 | 306 ms | 322 ms | – | – | – |  |
| 100 | Delivery p99 | 306 ms | 322 ms | – | – | – |  |
| 100 | Time to convergence | 306 ms | 322 ms | – | – | – |  |
| 100 | Operation p95 | 18.3 µs | 18.4 µs | – | – | – |  |
| 100 | Bytes on the wire | 2.31 MiB | 2.31 MiB | – | – | – |  |
| 100 | Peak memory | 230 MiB | 230 MiB | – | – | – |  |
| 100 | Memory retained | 60 MiB | 64.3 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 7.1 ms | 7.1 ms | 5.82 ms | 5.82 ms | 1.22× | Yjs |
| 2 | Throughput | 3,381 ops/s | 3,403 ops/s | 4,122 ops/s | 4,169 ops/s | 0.82× | Yjs |
| 2 | Delivery p50 | 563 µs | 575 µs | 474 µs | 478 µs | 1.19× | Yjs |
| 2 | Delivery p95 | 748 µs | 751 µs | 721 µs | 747 µs | 1.04× |  |
| 2 | Delivery p99 | 748 µs | 751 µs | 721 µs | 747 µs | 1.04× |  |
| 2 | Time to convergence | 542 µs | 543 µs | 721 µs | 747 µs | 0.751× | Loro |
| 2 | Operation p95 | 83.7 µs | 84 µs | 54.6 µs | 55.2 µs | 1.53× | Yjs |
| 2 | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.4× | Yjs |
| 2 | Peak memory | 44.3 MiB | 44.3 MiB | 40.5 MiB | 40.5 MiB | 1.09× |  |
| 2 | Memory retained | 400 KiB | 432 KiB | 256 KiB | 260 KiB | 1.56× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 49.6 ms | 52.8 ms | 61.3 ms | 61.5 ms | 0.81× | Loro |
| 10 | Throughput | 2,418 ops/s | 2,419 ops/s | 1,959 ops/s | 1,962 ops/s | 1.23× | Loro |
| 10 | Delivery p50 | 4.09 ms | 4.13 ms | 5.21 ms | 5.31 ms | 0.785× | Loro |
| 10 | Delivery p95 | 5.09 ms | 6.17 ms | 9.82 ms | 9.92 ms | 0.519× | Loro |
| 10 | Delivery p99 | 5.09 ms | 6.17 ms | 9.82 ms | 9.92 ms | 0.519× | Loro |
| 10 | Time to convergence | 3.86 ms | 4.31 ms | 9.82 ms | 9.92 ms | 0.393× | Loro |
| 10 | Operation p95 | 78.6 µs | 82.9 µs | 57 µs | 58.1 µs | 1.38× | Yjs |
| 10 | Bytes on the wire | 199 KiB | 199 KiB | 76.6 KiB | 76.6 KiB | 2.59× | Yjs |
| 10 | Peak memory | 60.9 MiB | 60.9 MiB | 49.5 MiB | 49.5 MiB | 1.23× | Yjs |
| 10 | Memory retained | 5.56 MiB | 6.25 MiB | 2.83 MiB | 3.61 MiB | 1.96× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 869 ms | 872 ms | 1.25 s | 1.27 s | 0.694× | Loro |
| 50 | Throughput | 690 ops/s | 697 ops/s | 479 ops/s | 481 ops/s | 1.44× | Loro |
| 50 | Delivery p50 | 78.5 ms | 78.9 ms | 100 ms | 102 ms | 0.785× | Loro |
| 50 | Delivery p95 | 83.9 ms | 84.5 ms | 225 ms | 225 ms | 0.373× | Loro |
| 50 | Delivery p99 | 83.9 ms | 84.5 ms | 225 ms | 225 ms | 0.373× | Loro |
| 50 | Time to convergence | 78.3 ms | 78.9 ms | 225 ms | 225 ms | 0.349× | Loro |
| 50 | Operation p95 | 87.1 µs | 93.3 µs | 50.2 µs | 51.1 µs | 1.73× | Yjs |
| 50 | Bytes on the wire | 4.28 MiB | 4.28 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 386 MiB | 386 MiB | 205 MiB | 205 MiB | 1.88× | Yjs |
| 50 | Memory retained | 113 MiB | 119 MiB | 52.1 MiB | 56.7 MiB | 2.17× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 3.82 s | 3.86 s | 5.81 s | 5.88 s | 0.658× | Loro |
| 100 | Throughput | 314 ops/s | 316 ops/s | 207 ops/s | 212 ops/s | 1.52× | Loro |
| 100 | Delivery p50 | 364 ms | 367 ms | 473 ms | 473 ms | 0.77× | Loro |
| 100 | Delivery p95 | 385 ms | 388 ms | 1.07 s | 1.08 s | 0.359× | Loro |
| 100 | Delivery p99 | 385 ms | 388 ms | 1.07 s | 1.08 s | 0.359× | Loro |
| 100 | Time to convergence | 365 ms | 369 ms | 1.07 s | 1.08 s | 0.34× | Loro |
| 100 | Operation p95 | 95.5 µs | 95.6 µs | 75.8 µs | 79 µs | 1.26× | Yjs |
| 100 | Bytes on the wire | 16.8 MiB | 16.8 MiB | 6.87 MiB | 6.87 MiB | 2.45× | Yjs |
| 100 | Peak memory | 1.4 GiB | 1.4 GiB | 656 MiB | 656 MiB | 2.18× | Yjs |
| 100 | Memory retained | 455 MiB | 466 MiB | 198 MiB | 209 MiB | 2.3× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 9.62 ms | 9.72 ms | – | – | – |  |
| 2 | Throughput | 3,743 ops/s | 3,751 ops/s | – | – | – |  |
| 2 | Delivery p50 | 468 µs | 471 µs | – | – | – |  |
| 2 | Delivery p95 | 624 µs | 646 µs | – | – | – |  |
| 2 | Delivery p99 | 624 µs | 646 µs | – | – | – |  |
| 2 | Time to convergence | 526 µs | 549 µs | – | – | – |  |
| 2 | Operation p95 | 85 µs | 95.5 µs | – | – | – |  |
| 2 | Bytes on the wire | 12 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 44.2 MiB | 44.2 MiB | – | – | – |  |
| 2 | Memory retained | 404 KiB | 424 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 63 ms | 63.1 ms | – | – | – |  |
| 10 | Throughput | 2,857 ops/s | 2,858 ops/s | – | – | – |  |
| 10 | Delivery p50 | 3.48 ms | 3.57 ms | – | – | – |  |
| 10 | Delivery p95 | 4.13 ms | 4.15 ms | – | – | – |  |
| 10 | Delivery p99 | 4.13 ms | 4.15 ms | – | – | – |  |
| 10 | Time to convergence | 3.92 ms | 3.95 ms | – | – | – |  |
| 10 | Operation p95 | 70.5 µs | 72.7 µs | – | – | – |  |
| 10 | Bytes on the wire | 246 KiB | 246 KiB | – | – | – |  |
| 10 | Peak memory | 60.6 MiB | 60.6 MiB | – | – | – |  |
| 10 | Memory retained | 5.49 MiB | 6.2 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 1.11 s | 1.12 s | – | – | – |  |
| 50 | Throughput | 807 ops/s | 808 ops/s | – | – | – |  |
| 50 | Delivery p50 | 67.1 ms | 67.3 ms | – | – | – |  |
| 50 | Delivery p95 | 80.5 ms | 80.6 ms | – | – | – |  |
| 50 | Delivery p99 | 80.5 ms | 80.6 ms | – | – | – |  |
| 50 | Time to convergence | 80.5 ms | 80.6 ms | – | – | – |  |
| 50 | Operation p95 | 69.5 µs | 70.1 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.14 MiB | 5.14 MiB | – | – | – |  |
| 50 | Peak memory | 374 MiB | 374 MiB | – | – | – |  |
| 50 | Memory retained | 102 MiB | 124 MiB | – | – | – |  |
| 100 | Result | correct | | not run: 2 clients did not pass | | | |
| 100 | Measured time | 5.13 s | 5.16 s | – | – | – |  |
| 100 | Throughput | 351 ops/s | 357 ops/s | – | – | – |  |
| 100 | Delivery p50 | 310 ms | 322 ms | – | – | – |  |
| 100 | Delivery p95 | 372 ms | 390 ms | – | – | – |  |
| 100 | Delivery p99 | 372 ms | 390 ms | – | – | – |  |
| 100 | Time to convergence | 372 ms | 390 ms | – | – | – |  |
| 100 | Operation p95 | 76.1 µs | 77.1 µs | – | – | – |  |
| 100 | Bytes on the wire | 20.1 MiB | 20.1 MiB | – | – | – |  |
| 100 | Peak memory | 1.37 GiB | 1.37 GiB | – | – | – |  |
| 100 | Memory retained | 447 MiB | 457 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 13 ms | 13.3 ms | 15.7 ms | 15.9 ms | 0.83× | Loro |
| 2 | Throughput | 5,214 ops/s | 5,214 ops/s | 4,329 ops/s | 4,346 ops/s | 1.2× | Loro |
| 2 | Delivery p50 | 496 µs | 497 µs | 513 µs | 537 µs | 0.966× |  |
| 2 | Delivery p95 | 679 µs | 701 µs | 875 µs | 897 µs | 0.776× | Loro |
| 2 | Delivery p99 | 679 µs | 701 µs | 875 µs | 897 µs | 0.776× | Loro |
| 2 | Time to convergence | 523 µs | 524 µs | 790 µs | 790 µs | 0.663× | Loro |
| 2 | Operation p95 | 72.4 µs | 76.7 µs | 53.7 µs | 55.4 µs | 1.35× | Yjs |
| 2 | Bytes on the wire | 24.6 KiB | 24.6 KiB | 13.8 KiB | 13.8 KiB | 1.78× | Yjs |
| 2 | Peak memory | 44.8 MiB | 44.8 MiB | 41.1 MiB | 41.1 MiB | 1.09× |  |
| 2 | Memory retained | 512 KiB | 548 KiB | 520 KiB | 524 KiB | 0.985× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 84.5 ms | 85 ms | 126 ms | 126 ms | 0.672× | Loro |
| 10 | Throughput | 4,025 ops/s | 4,053 ops/s | 2,706 ops/s | 2,714 ops/s | 1.49× | Loro |
| 10 | Delivery p50 | 2.21 ms | 2.24 ms | 5.26 ms | 5.28 ms | 0.421× | Loro |
| 10 | Delivery p95 | 3.92 ms | 4.11 ms | 10 ms | 10.6 ms | 0.391× | Loro |
| 10 | Delivery p99 | 3.92 ms | 4.11 ms | 10 ms | 10.6 ms | 0.391× | Loro |
| 10 | Time to convergence | 3.6 ms | 3.73 ms | 10 ms | 10 ms | 0.36× | Loro |
| 10 | Operation p95 | 54.4 µs | 56.4 µs | 37.5 µs | 37.9 µs | 1.45× | Yjs |
| 10 | Bytes on the wire | 289 KiB | 289 KiB | 131 KiB | 131 KiB | 2.2× | Yjs |
| 10 | Peak memory | 66 MiB | 66 MiB | 54.6 MiB | 54.6 MiB | 1.21× | Yjs |
| 10 | Memory retained | 7.35 MiB | 8.16 MiB | 4.69 MiB | 5.18 MiB | 1.57× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.52 s | 1.53 s | 2.3 s | 2.32 s | 0.661× | Loro |
| 50 | Throughput | 1,121 ops/s | 1,125 ops/s | 740 ops/s | 742 ops/s | 1.51× | Loro |
| 50 | Delivery p50 | 40.8 ms | 40.9 ms | 97.8 ms | 98 ms | 0.417× | Loro |
| 50 | Delivery p95 | 80.4 ms | 81.6 ms | 231 ms | 232 ms | 0.348× | Loro |
| 50 | Delivery p99 | 80.4 ms | 81.6 ms | 231 ms | 232 ms | 0.348× | Loro |
| 50 | Time to convergence | 80.4 ms | 81.6 ms | 231 ms | 232 ms | 0.348× | Loro |
| 50 | Operation p95 | 62.4 µs | 62.7 µs | 41 µs | 41.2 µs | 1.52× | Yjs |
| 50 | Bytes on the wire | 4.9 MiB | 4.9 MiB | 2.68 MiB | 2.68 MiB | 1.83× | Yjs |
| 50 | Peak memory | 509 MiB | 509 MiB | 316 MiB | 316 MiB | 1.61× | Yjs |
| 50 | Memory retained | 149 MiB | 162 MiB | 89.2 MiB | 92.7 MiB | 1.67× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 27.6 ms | 27.7 ms | 27.4 ms | 27.5 ms | 1.01× |  |
| 2 | Throughput | 507 ops/s | 508 ops/s | 510 ops/s | 511 ops/s | 0.994× |  |
| 2 | Delivery p50 | 448 µs | 448 µs | 448 µs | 450 µs | 1× |  |
| 2 | Delivery p95 | 24.7 ms | 24.7 ms | 24.5 ms | 24.6 ms | 1.01× |  |
| 2 | Delivery p99 | 24.7 ms | 24.7 ms | 24.5 ms | 24.6 ms | 1.01× |  |
| 2 | Time to convergence | 24.7 ms | 24.7 ms | 24.5 ms | 24.6 ms | 1.01× |  |
| 2 | Operation p95 | 39.7 µs | 41.2 µs | 23.3 µs | 32.1 µs | 1.7× | Yjs |
| 2 | Bytes on the wire | 21.2 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.16× | Yjs |
| 2 | Peak memory | 42.9 MiB | 42.9 MiB | 39.3 MiB | 39.3 MiB | 1.09× |  |
| 2 | Memory retained | 80 KiB | 104 KiB | 96 KiB | 128 KiB | 0.833× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 28.8 ms | 29.5 ms | 36.5 ms | 37 ms | 0.789× | Loro |
| 10 | Throughput | 2,430 ops/s | 2,445 ops/s | 1,917 ops/s | 1,917 ops/s | 1.27× | Loro |
| 10 | Delivery p50 | 3.83 ms | 3.88 ms | 5.01 ms | 5.06 ms | 0.766× | Loro |
| 10 | Delivery p95 | 5.91 ms | 5.93 ms | 5.72 ms | 5.78 ms | 1.03× |  |
| 10 | Delivery p99 | 5.91 ms | 5.93 ms | 5.72 ms | 5.78 ms | 1.03× |  |
| 10 | Time to convergence | 5.91 ms | 5.93 ms | 5.04 ms | 5.26 ms | 1.17× | Yjs |
| 10 | Operation p95 | 25.9 µs | 26.4 µs | 21 µs | 22.3 µs | 1.23× | Yjs |
| 10 | Bytes on the wire | 138 KiB | 138 KiB | 77.2 KiB | 77.2 KiB | 1.79× | Yjs |
| 10 | Peak memory | 47.7 MiB | 47.7 MiB | 42.4 MiB | 42.4 MiB | 1.12× | Yjs |
| 10 | Memory retained | 1.74 MiB | 1.96 MiB | 972 KiB | 1.41 MiB | 1.84× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 522 ms | 525 ms | 768 ms | 774 ms | 0.68× | Loro |
| 50 | Throughput | 670 ops/s | 683 ops/s | 456 ops/s | 457 ops/s | 1.47× | Loro |
| 50 | Delivery p50 | 74.2 ms | 75.6 ms | 109 ms | 110 ms | 0.681× | Loro |
| 50 | Delivery p95 | 93.3 ms | 94.9 ms | 110 ms | 111 ms | 0.846× | Loro |
| 50 | Delivery p99 | 93.3 ms | 94.9 ms | 110 ms | 111 ms | 0.846× | Loro |
| 50 | Time to convergence | 55.1 ms | 55.3 ms | 109 ms | 109 ms | 0.507× | Loro |
| 50 | Operation p95 | 24.2 µs | 24.5 µs | 29.3 µs | 29.4 µs | 0.825× | Loro |
| 50 | Bytes on the wire | 3 MiB | 3 MiB | 1.75 MiB | 1.75 MiB | 1.71× | Yjs |
| 50 | Peak memory | 137 MiB | 137 MiB | 97.9 MiB | 97.9 MiB | 1.4× | Yjs |
| 50 | Memory retained | 29.7 MiB | 32.6 MiB | 18.2 MiB | 20.8 MiB | 1.63× | Yjs |
| 100 | Result | correct | | correct | | | |
| 100 | Measured time | 2.37 s | 2.37 s | 3.23 s | 3.25 s | 0.734× | Loro |
| 100 | Throughput | 296 ops/s | 300 ops/s | 217 ops/s | 218 ops/s | 1.36× | Loro |
| 100 | Delivery p50 | 343 ms | 343 ms | 459 ms | 464 ms | 0.747× | Loro |
| 100 | Delivery p95 | 438 ms | 439 ms | 475 ms | 480 ms | 0.923× |  |
| 100 | Delivery p99 | 438 ms | 439 ms | 475 ms | 480 ms | 0.923× |  |
| 100 | Time to convergence | 263 ms | 267 ms | 469 ms | 480 ms | 0.56× | Loro |
| 100 | Operation p95 | 22.3 µs | 23.3 µs | 47.8 µs | 48.1 µs | 0.467× | Loro |
| 100 | Bytes on the wire | 11.8 MiB | 11.8 MiB | 6.93 MiB | 6.93 MiB | 1.71× | Yjs |
| 100 | Peak memory | 473 MiB | 473 MiB | 262 MiB | 262 MiB | 1.8× | Yjs |
| 100 | Memory retained | 139 MiB | 145 MiB | 69.8 MiB | 76 MiB | 1.99× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 6.24 ms | 6.28 ms | 6.03 ms | 6.15 ms | 1.03× |  |
| 2 | Throughput | 4,166 ops/s | 4,220 ops/s | 4,311 ops/s | 4,322 ops/s | 0.966× |  |
| 2 | Delivery p50 | 424 µs | 431 µs | 429 µs | 429 µs | 0.987× |  |
| 2 | Delivery p95 | 583 µs | 604 µs | 726 µs | 929 µs | 0.803× | Loro |
| 2 | Delivery p99 | 583 µs | 604 µs | 726 µs | 929 µs | 0.803× | Loro |
| 2 | Time to convergence | 520 µs | 521 µs | 726 µs | 929 µs | 0.716× | Loro |
| 2 | Operation p95 | 71.2 µs | 75.8 µs | 51.1 µs | 54.5 µs | 1.39× | Yjs |
| 2 | Bytes on the wire | 8.53 KiB | 8.53 KiB | 3.12 KiB | 3.12 KiB | 2.73× | Yjs |
| 2 | Peak memory | 43.6 MiB | 43.6 MiB | 40 MiB | 40 MiB | 1.09× |  |
| 2 | Memory retained | 276 KiB | 296 KiB | 220 KiB | 228 KiB | 1.25× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 42.7 ms | 43.4 ms | 70 ms | 70.1 ms | 0.61× | Loro |
| 10 | Throughput | 3,047 ops/s | 3,066 ops/s | 1,858 ops/s | 1,859 ops/s | 1.64× | Loro |
| 10 | Delivery p50 | 3.18 ms | 3.21 ms | 5.2 ms | 5.23 ms | 0.611× | Loro |
| 10 | Delivery p95 | 4 ms | 4.01 ms | 9.95 ms | 9.97 ms | 0.402× | Loro |
| 10 | Delivery p99 | 4 ms | 4.01 ms | 9.95 ms | 9.97 ms | 0.402× | Loro |
| 10 | Time to convergence | 3.59 ms | 3.63 ms | 9.95 ms | 9.97 ms | 0.361× | Loro |
| 10 | Operation p95 | 73.5 µs | 76.6 µs | 53.6 µs | 53.9 µs | 1.37× | Yjs |
| 10 | Bytes on the wire | 173 KiB | 173 KiB | 58.9 KiB | 58.9 KiB | 2.93× | Yjs |
| 10 | Peak memory | 56.5 MiB | 56.5 MiB | 48 MiB | 48 MiB | 1.18× | Yjs |
| 10 | Memory retained | 4.59 MiB | 4.62 MiB | 2.51 MiB | 3.26 MiB | 1.83× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 734 ms | 740 ms | 1.49 s | 1.49 s | 0.492× | Loro |
| 50 | Throughput | 885 ops/s | 903 ops/s | 436 ops/s | 439 ops/s | 2.03× | Loro |
| 50 | Delivery p50 | 59.7 ms | 60.1 ms | 113 ms | 113 ms | 0.528× | Loro |
| 50 | Delivery p95 | 74.6 ms | 75.6 ms | 229 ms | 231 ms | 0.326× | Loro |
| 50 | Delivery p99 | 74.6 ms | 75.6 ms | 229 ms | 231 ms | 0.326× | Loro |
| 50 | Time to convergence | 74.6 ms | 75.6 ms | 229 ms | 231 ms | 0.326× | Loro |
| 50 | Operation p95 | 76.6 µs | 76.7 µs | 47.1 µs | 49.1 µs | 1.63× | Yjs |
| 50 | Bytes on the wire | 3.73 MiB | 3.73 MiB | 1.38 MiB | 1.38 MiB | 2.7× | Yjs |
| 50 | Peak memory | 282 MiB | 282 MiB | 190 MiB | 190 MiB | 1.48× | Yjs |
| 50 | Memory retained | 73.2 MiB | 89.2 MiB | 47.5 MiB | 52 MiB | 1.54× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 91 ms | 91.4 ms | 180 ms | 181 ms | 0.506× | Loro |
| 2 | Throughput | 6,590 ops/s | 6,622 ops/s | 3,332 ops/s | 3,334 ops/s | 1.98× | Loro |
| 2 | Delivery p50 | 552 µs | 554 µs | 1.09 ms | 1.1 ms | 0.506× | Loro |
| 2 | Delivery p95 | 615 µs | 622 µs | 1.38 ms | 1.4 ms | 0.447× | Loro |
| 2 | Delivery p99 | 650 µs | 654 µs | 1.47 ms | 1.5 ms | 0.443× | Loro |
| 2 | Delivery, first tenth of the rounds | 571 µs | 574 µs | 1.08 ms | 1.12 ms | 0.527× | Loro |
| 2 | Delivery, last tenth of the rounds | 539 µs | 543 µs | 1.11 ms | 1.12 ms | 0.485× | Loro |
| 2 | Time to convergence | 551 µs | 689 µs | 1.12 ms | 1.13 ms | 0.495× | Loro |
| 2 | Operation p95 | 18.5 µs | 18.7 µs | 17.9 µs | 18.4 µs | 1.03× |  |
| 2 | Bytes on the wire | 149 KiB | 149 KiB | 41.3 KiB | 41.3 KiB | 3.61× | Yjs |
| 2 | Peak memory | 44.8 MiB | 44.8 MiB | 46.4 MiB | 46.4 MiB | 0.966× |  |
| 2 | Memory retained | 552 KiB | 564 KiB | 1.6 MiB | 1.61 MiB | 0.337× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 652 ms | 661 ms | 2.43 s | 2.45 s | 0.268× | Loro |
| 10 | Throughput | 4,602 ops/s | 4,618 ops/s | 1,233 ops/s | 1,238 ops/s | 3.73× | Loro |
| 10 | Delivery p50 | 4.1 ms | 4.12 ms | 15.5 ms | 15.6 ms | 0.265× | Loro |
| 10 | Delivery p95 | 4.34 ms | 5.22 ms | 17.4 ms | 17.9 ms | 0.249× | Loro |
| 10 | Delivery p99 | 4.89 ms | 5.77 ms | 18.3 ms | 20 ms | 0.268× | Loro |
| 10 | Delivery, first tenth of the rounds | 3.96 ms | 3.99 ms | 15.1 ms | 15.3 ms | 0.263× | Loro |
| 10 | Delivery, last tenth of the rounds | 4.17 ms | 4.19 ms | 15.8 ms | 16 ms | 0.264× | Loro |
| 10 | Time to convergence | 4.17 ms | 4.32 ms | 16.3 ms | 16.3 ms | 0.256× | Loro |
| 10 | Operation p95 | 13 µs | 13.8 µs | 49.7 µs | 52.2 µs | 0.262× | Loro |
| 10 | Bytes on the wire | 2.25 MiB | 2.25 MiB | 739 KiB | 739 KiB | 3.12× | Yjs |
| 10 | Peak memory | 123 MiB | 123 MiB | 152 MiB | 152 MiB | 0.811× | Loro |
| 10 | Memory retained | 25.6 MiB | 28.7 MiB | 35 MiB | 39.2 MiB | 0.73× | Loro |
