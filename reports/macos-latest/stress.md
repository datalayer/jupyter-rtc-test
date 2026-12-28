# Stress, many concurrent consumers: macos-latest

Loro and Yjs through the same scenarios. N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

Measured on 2026-12-28, commit `18c974e`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `18c974e` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 3 repetitions per cell, each cell in its own process |
| Duration | 2 min 41 s |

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
| 2 | Measured time | 2.95 ms | 2.97 ms | 4.34 ms | 4.36 ms | 0.68× | Loro |
| 2 | Throughput | 6,787 ops/s | 7,236 ops/s | 4,613 ops/s | 4,947 ops/s | 1.47× | Loro |
| 2 | Delivery p50 | 511 µs | 530 µs | 802 µs | 899 µs | 0.637× | Loro |
| 2 | Delivery p95 | 656 µs | 660 µs | 910 µs | 1.02 ms | 0.721× | Loro |
| 2 | Delivery p99 | 656 µs | 660 µs | 910 µs | 1.02 ms | 0.721× | Loro |
| 2 | Time to convergence | 487 µs | 660 µs | 876 µs | 910 µs | 0.556× | Loro |
| 2 | Operation p95 | 24.9 µs | 25.1 µs | 20.2 µs | 21.8 µs | 1.23× | Yjs |
| 2 | Bytes on the wire | 3.43 KiB | 3.44 KiB | 963 B | 963 B | 3.65× | Yjs |
| 2 | Peak memory | 45.5 MiB | 45.5 MiB | 42.8 MiB | 42.8 MiB | 1.06× |  |
| 2 | Memory retained | 64 KiB | 64 KiB | 112 KiB | 128 KiB | 0.571× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 14.9 ms | 15.3 ms | 40.6 ms | 46.1 ms | 0.367× | Loro |
| 10 | Throughput | 6,710 ops/s | 7,411 ops/s | 2,461 ops/s | 2,547 ops/s | 2.73× | Loro |
| 10 | Delivery p50 | 2.7 ms | 2.74 ms | 7.86 ms | 8.13 ms | 0.344× | Loro |
| 10 | Delivery p95 | 3.27 ms | 3.62 ms | 9.13 ms | 10.7 ms | 0.359× | Loro |
| 10 | Delivery p99 | 3.27 ms | 3.62 ms | 9.13 ms | 10.7 ms | 0.359× | Loro |
| 10 | Time to convergence | 2.7 ms | 2.74 ms | 7.39 ms | 10.7 ms | 0.366× | Loro |
| 10 | Operation p95 | 20.6 µs | 21.1 µs | 16.5 µs | 47.7 µs | 1.25× |  |
| 10 | Bytes on the wire | 58.2 KiB | 58.2 KiB | 17.2 KiB | 17.2 KiB | 3.38× | Yjs |
| 10 | Peak memory | 49.6 MiB | 49.6 MiB | 46 MiB | 46 MiB | 1.08× |  |
| 10 | Memory retained | 1.25 MiB | 1.72 MiB | 1008 KiB | 1.5 MiB | 1.27× |  |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 255 ms | 307 ms | 1.06 s | 1.06 s | 0.241× | Loro |
| 50 | Throughput | 1,962 ops/s | 2,079 ops/s | 473 ops/s | 517 ops/s | 4.15× | Loro |
| 50 | Delivery p50 | 53.4 ms | 54.4 ms | 210 ms | 212 ms | 0.255× | Loro |
| 50 | Delivery p95 | 56.1 ms | 118 ms | 226 ms | 233 ms | 0.248× | Loro |
| 50 | Delivery p99 | 56.1 ms | 118 ms | 226 ms | 233 ms | 0.248× | Loro |
| 50 | Time to convergence | 55.8 ms | 118 ms | 210 ms | 214 ms | 0.266× | Loro |
| 50 | Operation p95 | 12.8 µs | 13.4 µs | 32 µs | 33.1 µs | 0.402× | Loro |
| 50 | Bytes on the wire | 1.14 MiB | 1.3 MiB | 385 KiB | 385 KiB | 3.02× | Yjs |
| 50 | Peak memory | 148 MiB | 148 MiB | 105 MiB | 105 MiB | 1.41× | Yjs |
| 50 | Memory retained | 31.6 MiB | 44.8 MiB | 19.1 MiB | 23.9 MiB | 1.65× | Yjs |

## Every client edits across the notebook

Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.

Scenario `concurrent-notebook` with inserts=2, ops=10, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.34 ms | 4.7 ms | 5.15 ms | 5.36 ms | 0.843× | Loro |
| 2 | Throughput | 5,526 ops/s | 5,691 ops/s | 4,656 ops/s | 4,667 ops/s | 1.19× | Loro |
| 2 | Delivery p50 | 515 µs | 586 µs | 788 µs | 844 µs | 0.654× | Loro |
| 2 | Delivery p95 | 966 µs | 1.04 ms | 946 µs | 1.03 ms | 1.02× |  |
| 2 | Delivery p99 | 966 µs | 1.04 ms | 946 µs | 1.03 ms | 1.02× |  |
| 2 | Time to convergence | 966 µs | 1.04 ms | 946 µs | 1.03 ms | 1.02× |  |
| 2 | Operation p95 | 69.6 µs | 75.9 µs | 29.9 µs | 40.7 µs | 2.33× | Yjs |
| 2 | Bytes on the wire | 6.04 KiB | 6.04 KiB | 3.04 KiB | 3.04 KiB | 1.99× | Yjs |
| 2 | Peak memory | 47.6 MiB | 47.6 MiB | 43.7 MiB | 43.7 MiB | 1.09× |  |
| 2 | Memory retained | 368 KiB | 416 KiB | 224 KiB | 256 KiB | 1.64× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 23.7 ms | 27.3 ms | 52.2 ms | 53.6 ms | 0.455× | Loro |
| 10 | Throughput | 5,055 ops/s | 5,150 ops/s | 2,300 ops/s | 2,352 ops/s | 2.2× | Loro |
| 10 | Delivery p50 | 2.95 ms | 3.75 ms | 8.17 ms | 8.34 ms | 0.362× | Loro |
| 10 | Delivery p95 | 6.72 ms | 6.78 ms | 9.35 ms | 10.1 ms | 0.719× | Loro |
| 10 | Delivery p99 | 6.72 ms | 6.78 ms | 9.35 ms | 10.1 ms | 0.719× | Loro |
| 10 | Time to convergence | 6.72 ms | 6.78 ms | 9.35 ms | 10.1 ms | 0.719× | Loro |
| 10 | Operation p95 | 35.6 µs | 42.2 µs | 27.2 µs | 29.7 µs | 1.31× | Yjs |
| 10 | Bytes on the wire | 104 KiB | 104 KiB | 54.5 KiB | 54.5 KiB | 1.91× | Yjs |
| 10 | Peak memory | 60.3 MiB | 60.3 MiB | 51.6 MiB | 51.6 MiB | 1.17× | Yjs |
| 10 | Memory retained | 4.17 MiB | 5.48 MiB | 2.41 MiB | 3.2 MiB | 1.73× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 413 ms | 432 ms | 1.26 s | 1.36 s | 0.328× | Loro |
| 50 | Throughput | 1,452 ops/s | 1,482 ops/s | 477 ops/s | 512 ops/s | 3.05× | Loro |
| 50 | Delivery p50 | 57.1 ms | 57.1 ms | 202 ms | 225 ms | 0.283× | Loro |
| 50 | Delivery p95 | 133 ms | 152 ms | 245 ms | 248 ms | 0.543× | Loro |
| 50 | Delivery p99 | 133 ms | 152 ms | 245 ms | 248 ms | 0.543× | Loro |
| 50 | Time to convergence | 133 ms | 152 ms | 237 ms | 248 ms | 0.563× | Loro |
| 50 | Operation p95 | 38.2 µs | 39.9 µs | 29 µs | 29.3 µs | 1.32× | Yjs |
| 50 | Bytes on the wire | 2.13 MiB | 2.13 MiB | 1.23 MiB | 1.23 MiB | 1.73× | Yjs |
| 50 | Peak memory | 287 MiB | 287 MiB | 188 MiB | 188 MiB | 1.53× | Yjs |
| 50 | Memory retained | 66.5 MiB | 103 MiB | 44.3 MiB | 52.1 MiB | 1.5× | Yjs |

## Every client inserts cells

Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.

Scenario `concurrent-cells` with cells=50, delete=0, insert=1, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 2.84 ms | 3.37 ms | 2 ms | 2.03 ms | 1.42× | Yjs |
| 2 | Throughput | 2,820 ops/s | 3,181 ops/s | 3,991 ops/s | 4,095 ops/s | 0.707× | Yjs |
| 2 | Delivery p50 | 887 µs | 1.14 ms | 841 µs | 849 µs | 1.05× |  |
| 2 | Delivery p95 | 1.38 ms | 1.58 ms | 881 µs | 911 µs | 1.57× | Yjs |
| 2 | Delivery p99 | 1.38 ms | 1.58 ms | 881 µs | 911 µs | 1.57× | Yjs |
| 2 | Time to convergence | 887 µs | 1.14 ms | 841 µs | 849 µs | 1.05× |  |
| 2 | Operation p95 | 199 µs | 214 µs | 59.5 µs | 67.5 µs | 3.34× | Yjs |
| 2 | Bytes on the wire | 4.93 KiB | 4.93 KiB | 4.04 KiB | 4.04 KiB | 1.22× | Yjs |
| 2 | Peak memory | 49.4 MiB | 49.4 MiB | 45.3 MiB | 45.3 MiB | 1.09× |  |
| 2 | Memory retained | 608 KiB | 656 KiB | 448 KiB | 512 KiB | 1.36× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 16.3 ms | 16.6 ms | 19.3 ms | 20.1 ms | 0.844× | Loro |
| 10 | Throughput | 2,460 ops/s | 2,504 ops/s | 2,077 ops/s | 2,085 ops/s | 1.18× | Loro |
| 10 | Delivery p50 | 6.56 ms | 6.96 ms | 8.94 ms | 9.17 ms | 0.734× | Loro |
| 10 | Delivery p95 | 7.69 ms | 8.24 ms | 9.47 ms | 9.61 ms | 0.812× | Loro |
| 10 | Delivery p99 | 7.69 ms | 8.24 ms | 9.47 ms | 9.61 ms | 0.812× | Loro |
| 10 | Time to convergence | 6.56 ms | 6.96 ms | 9.47 ms | 9.61 ms | 0.693× | Loro |
| 10 | Operation p95 | 70 µs | 84.5 µs | 63.8 µs | 65.3 µs | 1.1× |  |
| 10 | Bytes on the wire | 84.2 KiB | 84.2 KiB | 72.7 KiB | 72.7 KiB | 1.16× | Yjs |
| 10 | Peak memory | 63.8 MiB | 63.8 MiB | 55.7 MiB | 55.7 MiB | 1.15× | Yjs |
| 10 | Memory retained | 4.88 MiB | 5.47 MiB | 3.36 MiB | 4.05 MiB | 1.45× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 258 ms | 263 ms | 445 ms | 479 ms | 0.581× | Loro |
| 50 | Throughput | 774 ops/s | 795 ops/s | 450 ops/s | 458 ops/s | 1.72× | Loro |
| 50 | Delivery p50 | 114 ms | 117 ms | 208 ms | 225 ms | 0.547× | Loro |
| 50 | Delivery p95 | 138 ms | 142 ms | 231 ms | 248 ms | 0.596× | Loro |
| 50 | Delivery p99 | 138 ms | 142 ms | 231 ms | 248 ms | 0.596× | Loro |
| 50 | Time to convergence | 138 ms | 142 ms | 231 ms | 248 ms | 0.596× | Loro |
| 50 | Operation p95 | 51.9 µs | 56.6 µs | 39.9 µs | 47 µs | 1.3× | Yjs |
| 50 | Bytes on the wire | 1.82 MiB | 1.82 MiB | 1.65 MiB | 1.65 MiB | 1.1× |  |
| 50 | Peak memory | 292 MiB | 292 MiB | 206 MiB | 206 MiB | 1.42× | Yjs |
| 50 | Memory retained | 76.1 MiB | 84.4 MiB | 49.5 MiB | 56.6 MiB | 1.54× | Yjs |

## Every client deletes cells

Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.

Scenario `concurrent-cells` with cells=450, delete=1, insert=0, move=0, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 4.9 ms | 4.91 ms | 1.94 ms | 2.24 ms | 2.52× | Yjs |
| 2 | Throughput | 1,632 ops/s | 1,718 ops/s | 4,120 ops/s | 4,249 ops/s | 0.396× | Yjs |
| 2 | Delivery p50 | 1.31 ms | 1.38 ms | 864 µs | 929 µs | 1.52× | Yjs |
| 2 | Delivery p95 | 3.36 ms | 3.4 ms | 1.01 ms | 1.23 ms | 3.33× | Yjs |
| 2 | Delivery p99 | 3.36 ms | 3.4 ms | 1.01 ms | 1.23 ms | 3.33× | Yjs |
| 2 | Time to convergence | 1.31 ms | 1.38 ms | 864 µs | 929 µs | 1.52× | Yjs |
| 2 | Operation p95 | 118 µs | 134 µs | 23.9 µs | 25.9 µs | 4.95× | Yjs |
| 2 | Bytes on the wire | 1.84 KiB | 1.84 KiB | 243 B | 243 B | 7.75× | Yjs |
| 2 | Peak memory | 73.5 MiB | 73.5 MiB | 63.3 MiB | 63.3 MiB | 1.16× | Yjs |
| 2 | Memory retained | 4.67 MiB | 4.77 MiB | 3.06 MiB | 3.12 MiB | 1.53× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 21.7 ms | 21.9 ms | 21.1 ms | 21.6 ms | 1.03× |  |
| 10 | Throughput | 1,844 ops/s | 1,849 ops/s | 1,899 ops/s | 1,990 ops/s | 0.971× |  |
| 10 | Delivery p50 | 4.35 ms | 4.58 ms | 10 ms | 10.5 ms | 0.432× | Loro |
| 10 | Delivery p95 | 16.8 ms | 16.8 ms | 10.7 ms | 10.7 ms | 1.57× | Yjs |
| 10 | Delivery p99 | 16.8 ms | 16.8 ms | 10.7 ms | 10.7 ms | 1.57× | Yjs |
| 10 | Time to convergence | 4.35 ms | 4.58 ms | 10 ms | 10.5 ms | 0.432× | Loro |
| 10 | Operation p95 | 23.7 µs | 25.8 µs | 13.4 µs | 18 µs | 1.76× |  |
| 10 | Bytes on the wire | 30.8 KiB | 30.8 KiB | 4.42 KiB | 4.42 KiB | 6.97× | Yjs |
| 10 | Peak memory | 129 MiB | 129 MiB | 104 MiB | 104 MiB | 1.24× | Yjs |
| 10 | Memory retained | 21.2 MiB | 21.3 MiB | 15.5 MiB | 17.2 MiB | 1.37× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 151 ms | 184 ms | 396 ms | 498 ms | 0.382× | Loro |
| 50 | Throughput | 1,321 ops/s | 1,388 ops/s | 505 ops/s | 506 ops/s | 2.62× | Loro |
| 50 | Delivery p50 | 51.6 ms | 58.5 ms | 190 ms | 225 ms | 0.272× | Loro |
| 50 | Delivery p95 | 98.3 ms | 123 ms | 206 ms | 271 ms | 0.478× | Loro |
| 50 | Delivery p99 | 98.3 ms | 123 ms | 206 ms | 271 ms | 0.478× | Loro |
| 50 | Time to convergence | 51.6 ms | 58.5 ms | 190 ms | 225 ms | 0.272× | Loro |
| 50 | Operation p95 | 18.9 µs | 21.6 µs | 12.3 µs | 12.3 µs | 1.54× | Yjs |
| 50 | Bytes on the wire | 629 KiB | 629 KiB | 93.7 KiB | 93.7 KiB | 6.71× | Yjs |
| 50 | Peak memory | 411 MiB | 411 MiB | 315 MiB | 315 MiB | 1.3× | Yjs |
| 50 | Memory retained | 107 MiB | 111 MiB | 81.3 MiB | 94.3 MiB | 1.32× | Yjs |

## Every client moves cells

Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `concurrent-cells` with cells=50, delete=0, insert=0, move=1, ops=4, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 1.91 ms | 1.92 ms | 2.32 ms | 2.35 ms | 0.824× | Loro |
| 2 | Throughput | 4,184 ops/s | 4,527 ops/s | 3,450 ops/s | 3,686 ops/s | 1.21× | Loro |
| 2 | Delivery p50 | 562 µs | 635 µs | 858 µs | 880 µs | 0.655× | Loro |
| 2 | Delivery p95 | 1.04 ms | 1.13 ms | 910 µs | 970 µs | 1.14× | Yjs |
| 2 | Delivery p99 | 1.04 ms | 1.13 ms | 910 µs | 970 µs | 1.14× | Yjs |
| 2 | Time to convergence | 562 µs | 635 µs | 910 µs | 970 µs | 0.618× | Loro |
| 2 | Operation p95 | 134 µs | 148 µs | 95.2 µs | 97.1 µs | 1.41× | Yjs |
| 2 | Bytes on the wire | 1.79 KiB | 1.79 KiB | 4.66 KiB | 4.66 KiB | 0.384× | Loro |
| 2 | Peak memory | 48.8 MiB | 48.8 MiB | 45.3 MiB | 45.3 MiB | 1.08× |  |
| 2 | Memory retained | 464 KiB | 512 KiB | 448 KiB | 464 KiB | 1.04× |  |
| 10 | Result | correct | | converged to another value: 5 duplicated cell ids | | | |
| 10 | Measured time | 7.63 ms | 8.31 ms | – | – | – |  |
| 10 | Throughput | 5,243 ops/s | 5,295 ops/s | – | – | – |  |
| 10 | Delivery p50 | 2.86 ms | 3.12 ms | – | – | – |  |
| 10 | Delivery p95 | 4.32 ms | 4.65 ms | – | – | – |  |
| 10 | Delivery p99 | 4.32 ms | 4.65 ms | – | – | – |  |
| 10 | Time to convergence | 2.86 ms | 3.12 ms | – | – | – |  |
| 10 | Operation p95 | 15.9 µs | 17.6 µs | – | – | – |  |
| 10 | Bytes on the wire | 29.9 KiB | 30.1 KiB | – | – | – |  |
| 10 | Peak memory | 55.9 MiB | 55.9 MiB | – | – | – |  |
| 10 | Memory retained | 2.7 MiB | 2.86 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 10 clients did not pass | | | |
| 50 | Measured time | 100 ms | 101 ms | – | – | – |  |
| 50 | Throughput | 1,991 ops/s | 2,042 ops/s | – | – | – |  |
| 50 | Delivery p50 | 39.3 ms | 40.3 ms | – | – | – |  |
| 50 | Delivery p95 | 58.7 ms | 59.8 ms | – | – | – |  |
| 50 | Delivery p99 | 58.7 ms | 59.8 ms | – | – | – |  |
| 50 | Time to convergence | 58.7 ms | 59.8 ms | – | – | – |  |
| 50 | Operation p95 | 16.4 µs | 17.2 µs | – | – | – |  |
| 50 | Bytes on the wire | 610 KiB | 610 KiB | – | – | – |  |
| 50 | Peak memory | 113 MiB | 113 MiB | – | – | – |  |
| 50 | Memory retained | 20.2 MiB | 23.2 MiB | – | – | – |  |

## Cells are inserted and deleted while others type in them

Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.

Scenario `structure-conflict` with rounds=5.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 8.16 ms | 8.54 ms | 6.43 ms | 7.07 ms | 1.27× | Yjs |
| 2 | Throughput | 2,942 ops/s | 2,952 ops/s | 3,735 ops/s | 4,179 ops/s | 0.788× | Yjs |
| 2 | Delivery p50 | 666 µs | 692 µs | 551 µs | 551 µs | 1.21× | Yjs |
| 2 | Delivery p95 | 836 µs | 953 µs | 763 µs | 943 µs | 1.1× |  |
| 2 | Delivery p99 | 836 µs | 953 µs | 763 µs | 943 µs | 1.1× |  |
| 2 | Time to convergence | 644 µs | 707 µs | 763 µs | 943 µs | 0.843× |  |
| 2 | Operation p95 | 85.6 µs | 88.4 µs | 42.4 µs | 47.6 µs | 2.02× | Yjs |
| 2 | Bytes on the wire | 9.94 KiB | 10.1 KiB | 4.2 KiB | 4.2 KiB | 2.37× | Yjs |
| 2 | Peak memory | 47.7 MiB | 47.7 MiB | 44.2 MiB | 44.2 MiB | 1.08× |  |
| 2 | Memory retained | 368 KiB | 496 KiB | 288 KiB | 384 KiB | 1.28× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 42.3 ms | 44 ms | 52.9 ms | 54.4 ms | 0.8× | Loro |
| 10 | Throughput | 2,835 ops/s | 2,884 ops/s | 2,267 ops/s | 2,371 ops/s | 1.25× | Loro |
| 10 | Delivery p50 | 3.53 ms | 3.69 ms | 4.36 ms | 4.38 ms | 0.811× | Loro |
| 10 | Delivery p95 | 4.43 ms | 4.6 ms | 8.15 ms | 8.28 ms | 0.543× | Loro |
| 10 | Delivery p99 | 4.43 ms | 4.6 ms | 8.15 ms | 8.28 ms | 0.543× | Loro |
| 10 | Time to convergence | 3.34 ms | 4.17 ms | 8.15 ms | 8.28 ms | 0.409× | Loro |
| 10 | Operation p95 | 88 µs | 92.6 µs | 46.9 µs | 55.6 µs | 1.88× | Yjs |
| 10 | Bytes on the wire | 200 KiB | 201 KiB | 76.6 KiB | 76.6 KiB | 2.61× | Yjs |
| 10 | Peak memory | 67.5 MiB | 67.5 MiB | 53 MiB | 53 MiB | 1.27× | Yjs |
| 10 | Memory retained | 6.23 MiB | 8.02 MiB | 2.7 MiB | 3.86 MiB | 2.31× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 834 ms | 922 ms | 1.33 s | 1.44 s | 0.626× | Loro |
| 50 | Throughput | 720 ops/s | 783 ops/s | 450 ops/s | 503 ops/s | 1.6× | Loro |
| 50 | Delivery p50 | 74.4 ms | 78.1 ms | 110 ms | 119 ms | 0.679× | Loro |
| 50 | Delivery p95 | 90.7 ms | 120 ms | 249 ms | 265 ms | 0.364× | Loro |
| 50 | Delivery p99 | 90.7 ms | 120 ms | 249 ms | 265 ms | 0.364× | Loro |
| 50 | Time to convergence | 72.6 ms | 94.2 ms | 249 ms | 265 ms | 0.292× | Loro |
| 50 | Operation p95 | 84 µs | 124 µs | 45.4 µs | 52.4 µs | 1.85× | Yjs |
| 50 | Bytes on the wire | 4.28 MiB | 4.41 MiB | 1.74 MiB | 1.74 MiB | 2.46× | Yjs |
| 50 | Peak memory | 478 MiB | 478 MiB | 209 MiB | 209 MiB | 2.28× | Yjs |
| 50 | Memory retained | 146 MiB | 154 MiB | 50.6 MiB | 59.7 MiB | 2.9× | Yjs |

## Cells are moved while others edit them

Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.

Scenario `move-conflict` with rounds=4.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | | | |
| 2 | Measured time | 8.45 ms | 8.5 ms | – | – | – |  |
| 2 | Throughput | 4,261 ops/s | 4,398 ops/s | – | – | – |  |
| 2 | Delivery p50 | 443 µs | 459 µs | – | – | – |  |
| 2 | Delivery p95 | 545 µs | 615 µs | – | – | – |  |
| 2 | Delivery p99 | 545 µs | 615 µs | – | – | – |  |
| 2 | Time to convergence | 513 µs | 518 µs | – | – | – |  |
| 2 | Operation p95 | 52.2 µs | 56.5 µs | – | – | – |  |
| 2 | Bytes on the wire | 11.9 KiB | 12 KiB | – | – | – |  |
| 2 | Peak memory | 47.9 MiB | 47.9 MiB | – | – | – |  |
| 2 | Memory retained | 384 KiB | 432 KiB | – | – | – |  |
| 10 | Result | correct | | not run: 2 clients did not pass | | | |
| 10 | Measured time | 46.4 ms | 48.1 ms | – | – | – |  |
| 10 | Throughput | 3,877 ops/s | 4,135 ops/s | – | – | – |  |
| 10 | Delivery p50 | 2.55 ms | 2.6 ms | – | – | – |  |
| 10 | Delivery p95 | 3.33 ms | 3.64 ms | – | – | – |  |
| 10 | Delivery p99 | 3.33 ms | 3.64 ms | – | – | – |  |
| 10 | Time to convergence | 2.79 ms | 3.64 ms | – | – | – |  |
| 10 | Operation p95 | 46.9 µs | 57.5 µs | – | – | – |  |
| 10 | Bytes on the wire | 247 KiB | 249 KiB | – | – | – |  |
| 10 | Peak memory | 67.3 MiB | 67.3 MiB | – | – | – |  |
| 10 | Memory retained | 6.72 MiB | 7.52 MiB | – | – | – |  |
| 50 | Result | correct | | not run: 2 clients did not pass | | | |
| 50 | Measured time | 876 ms | 904 ms | – | – | – |  |
| 50 | Throughput | 1,027 ops/s | 1,102 ops/s | – | – | – |  |
| 50 | Delivery p50 | 49.9 ms | 50.2 ms | – | – | – |  |
| 50 | Delivery p95 | 65.3 ms | 66.3 ms | – | – | – |  |
| 50 | Delivery p99 | 65.3 ms | 66.3 ms | – | – | – |  |
| 50 | Time to convergence | 59.8 ms | 61 ms | – | – | – |  |
| 50 | Operation p95 | 51.4 µs | 53.7 µs | – | – | – |  |
| 50 | Bytes on the wire | 5.14 MiB | 5.14 MiB | – | – | – |  |
| 50 | Peak memory | 445 MiB | 445 MiB | – | – | – |  |
| 50 | Memory retained | 125 MiB | 144 MiB | – | – | – |  |

## Clients go offline, edit and come back together

A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.

Scenario `offline-churn` with ops=6, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 11.8 ms | 13.8 ms | 12.9 ms | 13.5 ms | 0.916× |  |
| 2 | Throughput | 5,758 ops/s | 5,900 ops/s | 5,277 ops/s | 5,322 ops/s | 1.09× |  |
| 2 | Delivery p50 | 450 µs | 481 µs | 482 µs | 508 µs | 0.933× |  |
| 2 | Delivery p95 | 600 µs | 641 µs | 740 µs | 805 µs | 0.81× | Loro |
| 2 | Delivery p99 | 600 µs | 641 µs | 740 µs | 805 µs | 0.81× | Loro |
| 2 | Time to convergence | 549 µs | 600 µs | 711 µs | 712 µs | 0.772× | Loro |
| 2 | Operation p95 | 38.9 µs | 55.7 µs | 28.4 µs | 29.8 µs | 1.37× | Yjs |
| 2 | Bytes on the wire | 24.6 KiB | 24.6 KiB | 13.8 KiB | 13.8 KiB | 1.78× | Yjs |
| 2 | Peak memory | 48.4 MiB | 48.4 MiB | 44.8 MiB | 44.8 MiB | 1.08× |  |
| 2 | Memory retained | 560 KiB | 624 KiB | 448 KiB | 464 KiB | 1.25× | Yjs |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 79.7 ms | 81.7 ms | 107 ms | 107 ms | 0.748× | Loro |
| 10 | Throughput | 4,264 ops/s | 4,269 ops/s | 3,189 ops/s | 3,306 ops/s | 1.34× | Loro |
| 10 | Delivery p50 | 2.13 ms | 2.19 ms | 4.33 ms | 4.37 ms | 0.492× | Loro |
| 10 | Delivery p95 | 3.56 ms | 3.6 ms | 9.03 ms | 9.06 ms | 0.394× | Loro |
| 10 | Delivery p99 | 3.56 ms | 3.6 ms | 9.03 ms | 9.06 ms | 0.394× | Loro |
| 10 | Time to convergence | 3.26 ms | 3.6 ms | 7.62 ms | 9.03 ms | 0.427× | Loro |
| 10 | Operation p95 | 40.1 µs | 40.7 µs | 25.1 µs | 26.2 µs | 1.6× | Yjs |
| 10 | Bytes on the wire | 290 KiB | 290 KiB | 131 KiB | 131 KiB | 2.21× | Yjs |
| 10 | Peak memory | 72.3 MiB | 72.3 MiB | 58.2 MiB | 58.2 MiB | 1.24× | Yjs |
| 10 | Memory retained | 7.72 MiB | 10.4 MiB | 4.55 MiB | 5.48 MiB | 1.7× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 1.56 s | 1.72 s | 2.27 s | 2.33 s | 0.688× | Loro |
| 50 | Throughput | 1,090 ops/s | 1,111 ops/s | 750 ops/s | 840 ops/s | 1.45× | Loro |
| 50 | Delivery p50 | 35.4 ms | 42.9 ms | 100 ms | 105 ms | 0.353× | Loro |
| 50 | Delivery p95 | 90.2 ms | 96.4 ms | 228 ms | 253 ms | 0.396× | Loro |
| 50 | Delivery p99 | 90.2 ms | 96.4 ms | 228 ms | 253 ms | 0.396× | Loro |
| 50 | Time to convergence | 88.2 ms | 89.9 ms | 228 ms | 253 ms | 0.387× | Loro |
| 50 | Operation p95 | 43.5 µs | 50.8 µs | 29.8 µs | 32.1 µs | 1.46× | Yjs |
| 50 | Bytes on the wire | 5.02 MiB | 5.03 MiB | 2.68 MiB | 2.68 MiB | 1.88× | Yjs |
| 50 | Peak memory | 606 MiB | 606 MiB | 319 MiB | 319 MiB | 1.9× | Yjs |
| 50 | Memory retained | 163 MiB | 227 MiB | 86.2 MiB | 98.1 MiB | 1.89× | Yjs |

## A few clients paste while the others type, one reads late

In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.

Scenario `burst-skew` with delay_ms=30, paste=1000, rounds=6.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 28.8 ms | 29.5 ms | 28.5 ms | 29.2 ms | 1.01× |  |
| 2 | Throughput | 487 ops/s | 490 ops/s | 491 ops/s | 507 ops/s | 0.991× |  |
| 2 | Delivery p50 | 579 µs | 618 µs | 527 µs | 704 µs | 1.1× |  |
| 2 | Delivery p95 | 25.1 ms | 26.6 ms | 25.5 ms | 26.1 ms | 0.981× |  |
| 2 | Delivery p99 | 25.1 ms | 26.6 ms | 25.5 ms | 26.1 ms | 0.981× |  |
| 2 | Time to convergence | 25.1 ms | 26.6 ms | 25.5 ms | 26.1 ms | 0.981× |  |
| 2 | Operation p95 | 44.9 µs | 54 µs | 20.4 µs | 25.9 µs | 2.2× | Yjs |
| 2 | Bytes on the wire | 20 KiB | 21.2 KiB | 18.3 KiB | 18.3 KiB | 1.09× |  |
| 2 | Peak memory | 46.3 MiB | 46.3 MiB | 43.1 MiB | 43.1 MiB | 1.07× |  |
| 2 | Memory retained | 144 KiB | 160 KiB | 128 KiB | 160 KiB | 1.12× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 30.4 ms | 30.9 ms | 30.5 ms | 32.8 ms | 0.997× |  |
| 10 | Throughput | 2,299 ops/s | 2,340 ops/s | 2,293 ops/s | 2,312 ops/s | 1× |  |
| 10 | Delivery p50 | 3.24 ms | 3.32 ms | 4.13 ms | 4.49 ms | 0.784× | Loro |
| 10 | Delivery p95 | 10.8 ms | 11.6 ms | 4.91 ms | 5.53 ms | 2.21× | Yjs |
| 10 | Delivery p99 | 10.8 ms | 11.6 ms | 4.91 ms | 5.53 ms | 2.21× | Yjs |
| 10 | Time to convergence | 10.8 ms | 11.6 ms | 4.81 ms | 4.91 ms | 2.25× | Yjs |
| 10 | Operation p95 | 24.6 µs | 29 µs | 16.6 µs | 17.2 µs | 1.48× | Yjs |
| 10 | Bytes on the wire | 139 KiB | 139 KiB | 77.2 KiB | 77.2 KiB | 1.79× | Yjs |
| 10 | Peak memory | 51.9 MiB | 51.9 MiB | 46.1 MiB | 46.1 MiB | 1.13× | Yjs |
| 10 | Memory retained | 1.8 MiB | 2.56 MiB | 992 KiB | 1.5 MiB | 1.85× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 512 ms | 709 ms | 679 ms | 697 ms | 0.754× |  |
| 50 | Throughput | 684 ops/s | 694 ops/s | 516 ops/s | 524 ops/s | 1.33× |  |
| 50 | Delivery p50 | 72.1 ms | 99.7 ms | 97.4 ms | 97.5 ms | 0.74× |  |
| 50 | Delivery p95 | 111 ms | 139 ms | 110 ms | 112 ms | 1.01× |  |
| 50 | Delivery p99 | 111 ms | 139 ms | 110 ms | 112 ms | 1.01× |  |
| 50 | Time to convergence | 52.4 ms | 116 ms | 99.1 ms | 101 ms | 0.529× |  |
| 50 | Operation p95 | 32.3 µs | 41.8 µs | 23.8 µs | 24 µs | 1.36× | Yjs |
| 50 | Bytes on the wire | 3 MiB | 3 MiB | 1.75 MiB | 1.75 MiB | 1.71× | Yjs |
| 50 | Peak memory | 165 MiB | 165 MiB | 104 MiB | 104 MiB | 1.58× | Yjs |
| 50 | Memory retained | 39.5 MiB | 40 MiB | 17.9 MiB | 23.4 MiB | 2.21× | Yjs |

## Outputs, metadata and execution counts change while the source is typed

Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.

Scenario `mixed-content` with rounds=7.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 10.8 ms | 13.8 ms | 8.18 ms | 16.3 ms | 1.32× |  |
| 2 | Throughput | 2,406 ops/s | 3,193 ops/s | 3,178 ops/s | 3,471 ops/s | 0.757× |  |
| 2 | Delivery p50 | 692 µs | 903 µs | 609 µs | 1.15 ms | 1.14× |  |
| 2 | Delivery p95 | 1.2 ms | 1.62 ms | 825 µs | 1.92 ms | 1.45× |  |
| 2 | Delivery p99 | 1.2 ms | 1.62 ms | 825 µs | 1.92 ms | 1.45× |  |
| 2 | Time to convergence | 1.08 ms | 1.14 ms | 825 µs | 1.92 ms | 1.31× |  |
| 2 | Operation p95 | 150 µs | 157 µs | 41.9 µs | 74.4 µs | 3.58× | Yjs |
| 2 | Bytes on the wire | 8.52 KiB | 8.53 KiB | 3.12 KiB | 3.12 KiB | 2.73× | Yjs |
| 2 | Peak memory | 47.2 MiB | 47.2 MiB | 43.7 MiB | 43.7 MiB | 1.08× |  |
| 2 | Memory retained | 240 KiB | 256 KiB | 256 KiB | 256 KiB | 0.938× |  |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 40.7 ms | 48.5 ms | 77.7 ms | 90.4 ms | 0.524× | Loro |
| 10 | Throughput | 3,194 ops/s | 3,519 ops/s | 1,674 ops/s | 2,016 ops/s | 1.91× | Loro |
| 10 | Delivery p50 | 2.8 ms | 3.83 ms | 4.65 ms | 4.68 ms | 0.602× | Loro |
| 10 | Delivery p95 | 4.55 ms | 5.3 ms | 12.7 ms | 23.9 ms | 0.358× | Loro |
| 10 | Delivery p99 | 4.55 ms | 5.3 ms | 12.7 ms | 23.9 ms | 0.358× | Loro |
| 10 | Time to convergence | 3.5 ms | 4.33 ms | 12.7 ms | 23.9 ms | 0.276× | Loro |
| 10 | Operation p95 | 78.7 µs | 80.1 µs | 54.1 µs | 60.9 µs | 1.45× | Yjs |
| 10 | Bytes on the wire | 173 KiB | 175 KiB | 58.9 KiB | 58.9 KiB | 2.94× | Yjs |
| 10 | Peak memory | 60.7 MiB | 60.7 MiB | 52 MiB | 52 MiB | 1.17× | Yjs |
| 10 | Memory retained | 4.3 MiB | 5.5 MiB | 2.36 MiB | 3.61 MiB | 1.82× | Yjs |
| 50 | Result | correct | | correct | | | |
| 50 | Measured time | 663 ms | 928 ms | 1.79 s | 1.8 s | 0.371× | Loro |
| 50 | Throughput | 981 ops/s | 991 ops/s | 364 ops/s | 385 ops/s | 2.69× | Loro |
| 50 | Delivery p50 | 50.3 ms | 69.5 ms | 131 ms | 139 ms | 0.385× | Loro |
| 50 | Delivery p95 | 81.3 ms | 113 ms | 247 ms | 274 ms | 0.329× | Loro |
| 50 | Delivery p99 | 81.3 ms | 113 ms | 247 ms | 274 ms | 0.329× | Loro |
| 50 | Time to convergence | 81.3 ms | 113 ms | 247 ms | 274 ms | 0.329× | Loro |
| 50 | Operation p95 | 65.9 µs | 138 µs | 53.1 µs | 84.6 µs | 1.24× |  |
| 50 | Bytes on the wire | 3.73 MiB | 3.76 MiB | 1.38 MiB | 1.38 MiB | 2.7× | Yjs |
| 50 | Peak memory | 361 MiB | 361 MiB | 193 MiB | 193 MiB | 1.87× | Yjs |
| 50 | Memory retained | 107 MiB | 116 MiB | 45.6 MiB | 53.6 MiB | 2.35× | Yjs |

## A long session: 150 rounds on one notebook

Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

Scenario `long-history` with chunk=2, ops=300, round=2.

| Clients | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| 2 | Result | correct | | correct | | | |
| 2 | Measured time | 171 ms | 195 ms | 246 ms | 375 ms | 0.695× |  |
| 2 | Throughput | 3,515 ops/s | 4,258 ops/s | 2,441 ops/s | 3,206 ops/s | 1.44× |  |
| 2 | Delivery p50 | 835 µs | 1.14 ms | 1.33 ms | 1.62 ms | 0.63× | Loro |
| 2 | Delivery p95 | 1.97 ms | 2.07 ms | 2.81 ms | 5.04 ms | 0.699× |  |
| 2 | Delivery p99 | 2.67 ms | 2.78 ms | 4.97 ms | 15.4 ms | 0.537× |  |
| 2 | Delivery, first tenth of the rounds | 742 µs | 883 µs | 1.34 ms | 1.67 ms | 0.555× | Loro |
| 2 | Delivery, last tenth of the rounds | 609 µs | 1.27 ms | 1.32 ms | 2.33 ms | 0.46× |  |
| 2 | Time to convergence | 637 µs | 949 µs | 2.33 ms | 2.37 ms | 0.273× | Loro |
| 2 | Operation p95 | 37.2 µs | 39.2 µs | 28.7 µs | 36.5 µs | 1.3× |  |
| 2 | Bytes on the wire | 150 KiB | 150 KiB | 41.3 KiB | 41.3 KiB | 3.62× | Yjs |
| 2 | Peak memory | 48.5 MiB | 48.5 MiB | 49.2 MiB | 49.2 MiB | 0.986× |  |
| 2 | Memory retained | 512 KiB | 592 KiB | 1.31 MiB | 1.31 MiB | 0.381× | Loro |
| 10 | Result | correct | | correct | | | |
| 10 | Measured time | 646 ms | 810 ms | 2.96 s | 3.02 s | 0.218× | Loro |
| 10 | Throughput | 4,645 ops/s | 4,862 ops/s | 1,015 ops/s | 1,035 ops/s | 4.58× | Loro |
| 10 | Delivery p50 | 3.97 ms | 4.03 ms | 19 ms | 19.3 ms | 0.209× | Loro |
| 10 | Delivery p95 | 5.27 ms | 10.1 ms | 27.3 ms | 27.5 ms | 0.193× | Loro |
| 10 | Delivery p99 | 5.75 ms | 11.3 ms | 32 ms | 35.2 ms | 0.18× | Loro |
| 10 | Delivery, first tenth of the rounds | 3.6 ms | 3.74 ms | 13.7 ms | 13.8 ms | 0.262× | Loro |
| 10 | Delivery, last tenth of the rounds | 3.84 ms | 4.11 ms | 20.5 ms | 24 ms | 0.188× | Loro |
| 10 | Time to convergence | 3.84 ms | 4.05 ms | 21.2 ms | 22.4 ms | 0.181× | Loro |
| 10 | Operation p95 | 14.8 µs | 24.2 µs | 59 µs | 62.5 µs | 0.251× | Loro |
| 10 | Bytes on the wire | 2.25 MiB | 2.26 MiB | 739 KiB | 739 KiB | 3.12× | Yjs |
| 10 | Peak memory | 144 MiB | 144 MiB | 152 MiB | 152 MiB | 0.944× |  |
| 10 | Memory retained | 34.7 MiB | 35 MiB | 31.6 MiB | 41.8 MiB | 1.1× |  |
