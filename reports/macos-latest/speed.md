# Speed, single consumer: macos-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `9a0e4a3`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `9a0e4a3` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 8 min 24 s |

## How to read

- **Median** and **p95** are taken over the 5 repetitions of a cell, the warm-up left out. With 5 repetitions the p95 is the slowest one.
- Rows named p50, p95 or p99 are percentiles over the operations (or the rounds) inside one repetition; the columns then give the median and the p95 of that percentile over the repetitions.
- **Loro / Yjs** is the ratio of the two medians: under 1 means the Loro figure is the lower one.
- **Better** names a side only when the difference is larger than 10% and the spreads of the repetitions do not overlap. Empty means this run cannot tell them apart, or the row is a plain fact.
- **Level**: `crdt` is the CRDT library alone, `notebook` adds the notebook model, `wire` adds a real room server and websockets on localhost (server and clients in one process).

## Outcome

All 78 cells ran and ended with the right notebook on every replica.

## Open a notebook of 100 cells

One client writes the notebook (load), a second one opens it (join). Each cell has 400 characters of source and one output of 400 characters. Encode is the save of the whole document, decode its read into an empty one.

Scenario `large-notebook-load` with cells=100.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 2.26 ms | 3.33 ms | 1.52 ms | 1.61 ms | 1.48× | Yjs |
| `crdt` | Join time | 1.4 ms | 1.55 ms | 617 µs | 1.77 ms | 2.27× |  |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.29 ms | 2.01 ms | 175 µs | 356 µs | 7.39× | Yjs |
| `crdt` | Decode time | 174 µs | 213 µs | 302 µs | 498 µs | 0.577× | Loro |
| `notebook` | Load time | 4.06 ms | 4.52 ms | 3.02 ms | 3.03 ms | 1.34× | Yjs |
| `notebook` | Join time | 2.13 ms | 3.34 ms | 883 µs | 1.04 ms | 2.41× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.87 ms | 2.78 ms | 187 µs | 191 µs | 9.98× | Yjs |
| `notebook` | Decode time | 198 µs | 238 µs | 568 µs | 735 µs | 0.349× | Loro |
| `wire` | Load time | 4.23 ms | 7.71 ms | 4.27 ms | 5.46 ms | 0.989× |  |
| `wire` | Join time | 5.68 ms | 7.21 ms | 3.13 ms | 3.86 ms | 1.81× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 1.99 ms | 2.15 ms | 203 µs | 216 µs | 9.81× | Yjs |
| `wire` | Decode time | 180 µs | 192 µs | 624 µs | 652 µs | 0.289× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 26 ms | 31.5 ms | 25.7 ms | 35.9 ms | 1.01× |  |
| `crdt` | Join time | 19.7 ms | 22.6 ms | 6.8 ms | 7.05 ms | 2.9× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 12.6 ms | 24.8 ms | 1.76 ms | 2.45 ms | 7.14× | Yjs |
| `crdt` | Decode time | 1.03 ms | 1.48 ms | 3.03 ms | 3.34 ms | 0.341× | Loro |
| `crdt` | Peak memory | 215 MiB | 215 MiB | 129 MiB | 129 MiB | 1.67× | Yjs |
| `notebook` | Load time | 32.2 ms | 33.3 ms | 33.4 ms | 47 ms | 0.964× |  |
| `notebook` | Join time | 18.3 ms | 23.9 ms | 8.2 ms | 11 ms | 2.23× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 16.4 ms | 23.1 ms | 1.74 ms | 2.34 ms | 9.43× | Yjs |
| `notebook` | Decode time | 1.29 ms | 1.5 ms | 5.08 ms | 11.6 ms | 0.253× | Loro |
| `notebook` | Peak memory | 275 MiB | 275 MiB | 196 MiB | 196 MiB | 1.41× | Yjs |
| `wire` | Load time | 39.1 ms | 42.2 ms | 35.7 ms | 37.9 ms | 1.09× |  |
| `wire` | Join time | 23.7 ms | 49.5 ms | 9.86 ms | 14.5 ms | 2.4× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1.96 MiB | 1.89× |  |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 19.5 ms | 22 ms | 1.94 ms | 3.58 ms | 10× | Yjs |
| `wire` | Decode time | 1.34 ms | 1.69 ms | 5.79 ms | 10.7 ms | 0.231× | Loro |
| `wire` | Peak memory | 247 MiB | 247 MiB | 214 MiB | 214 MiB | 1.15× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.96 µs | 3 µs | 8.79 µs | 9.08 µs | 0.337× | Loro |
| `crdt` | Operation p95 | 4.17 µs | 9.46 µs | 12 µs | 13.8 µs | 0.348× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 11.3 µs | 11.4 µs | 8.79 µs | 9.29 µs | 1.28× | Yjs |
| `crdt` | Delivery p95 | 16.8 µs | 38.8 µs | 12.6 µs | 13.5 µs | 1.34× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 3.5 µs | 3.54 µs | 9.54 µs | 9.67 µs | 0.367× | Loro |
| `notebook` | Operation p95 | 4.58 µs | 5.25 µs | 14.5 µs | 29.3 µs | 0.315× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 10.8 µs | 11 µs | 9.79 µs | 10.2 µs | 1.11× |  |
| `notebook` | Delivery p95 | 14.7 µs | 16.8 µs | 15.1 µs | 30.3 µs | 0.972× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 8.04 µs | 11 µs | 11.9 µs | 12.1 µs | 0.675× | Loro |
| `wire` | Operation p95 | 23.9 µs | 37.2 µs | 17.8 µs | 22.5 µs | 1.34× |  |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 292 µs | 399 µs | 378 µs | 383 µs | 0.771× |  |
| `wire` | Delivery p95 | 623 µs | 785 µs | 600 µs | 635 µs | 1.04× |  |
| `wire` | Bytes on the wire | 164 KiB | 164 KiB | 43.3 KiB | 43.3 KiB | 3.78× | Yjs |
| `wire` | Document growth | 2.06 KiB | 2.06 KiB | 1006 B | 1006 B | 2.1× | Yjs |

## Typing, coalesced

The same 1,000 keystrokes written 20 at a time in one transaction (Yjs) or one commit (Loro), as a binding or a server that coalesces a burst does. An operation is one batch of 20.

Scenario `sequential-typing` with batch=20, ops=1000, round=20.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `crdt` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.32× | Yjs |
| `crdt` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3 KiB | 3 KiB | 3.32× | Yjs |
| `crdt` | Measured time | 1.61 ms | 2.01 ms | 5.78 ms | 8.72 ms | 0.278× | Loro |
| `crdt` | Operation p50 | 20 µs | 24 µs | 90.2 µs | 96.8 µs | 0.222× | Loro |
| `crdt` | Operation p95 | 34.9 µs | 54 µs | 202 µs | 300 µs | 0.172× | Loro |
| `crdt` | Delivery p50 | 8.58 µs | 10.8 µs | 10.6 µs | 11.5 µs | 0.808× |  |
| `crdt` | Delivery p95 | 14 µs | 23.8 µs | 22.8 µs | 60.9 µs | 0.614× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.28 ms | 2.59 ms | 5.34 ms | 5.68 ms | 0.427× | Loro |
| `notebook` | Operation p50 | 29.8 µs | 30.4 µs | 86 µs | 89.4 µs | 0.347× | Loro |
| `notebook` | Operation p95 | 72.5 µs | 91.4 µs | 137 µs | 183 µs | 0.527× | Loro |
| `notebook` | Delivery p50 | 9.12 µs | 9.25 µs | 11.2 µs | 11.4 µs | 0.811× | Loro |
| `notebook` | Delivery p95 | 19.9 µs | 21 µs | 16.2 µs | 53.6 µs | 1.23× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 17.1 ms | 19 ms | 26.2 ms | 26.9 ms | 0.655× | Loro |
| `wire` | Operation p50 | 33.2 µs | 34.2 µs | 93.3 µs | 94.2 µs | 0.356× | Loro |
| `wire` | Operation p95 | 86.5 µs | 109 µs | 152 µs | 159 µs | 0.568× | Loro |
| `wire` | Delivery p50 | 276 µs | 302 µs | 387 µs | 417 µs | 0.712× | Loro |
| `wire` | Delivery p95 | 428 µs | 545 µs | 577 µs | 615 µs | 0.742× |  |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 73.9 µs | 82.3 µs | 43.3 µs | 45.5 µs | 1.71× | Yjs |
| `crdt` | Operation p95 | 125 µs | 166 µs | 60.5 µs | 73.9 µs | 2.07× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 69 µs | 75.2 µs | 52.8 µs | 57.9 µs | 1.31× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 71.8 µs | 93.6 µs | 43.8 µs | 47.8 µs | 1.64× |  |
| `notebook` | Operation p95 | 133 µs | 176 µs | 75.4 µs | 82.2 µs | 1.76× |  |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 62.7 µs | 64.1 µs | 55.6 µs | 59.8 µs | 1.13× |  |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 86.9 µs | 97.4 µs | 43.3 µs | 51 µs | 2.01× |  |
| `wire` | Operation p95 | 117 µs | 138 µs | 63.7 µs | 150 µs | 1.84× |  |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 549 µs | 596 µs | 673 µs | 705 µs | 0.816× |  |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 16.8 µs | 17.8 µs | 12.1 µs | 12.4 µs | 1.39× | Yjs |
| `crdt` | Operation p95 | 23.3 µs | 24.6 µs | 15.6 µs | 20 µs | 1.49× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 29.4 µs | 31.3 µs | 8.92 µs | 9.29 µs | 3.3× | Yjs |
| `crdt` | Delivery p95 | 39.2 µs | 42.3 µs | 11.9 µs | 14.3 µs | 3.31× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 34 µs | 37 µs | 23.9 µs | 25.4 µs | 1.42× | Yjs |
| `notebook` | Operation p95 | 86.9 µs | 138 µs | 70.9 µs | 89.6 µs | 1.23× |  |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 31.6 µs | 34.5 µs | 14.6 µs | 15.1 µs | 2.17× | Yjs |
| `notebook` | Delivery p95 | 68 µs | 115 µs | 28.8 µs | 38.8 µs | 2.37× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 54.8 µs | 81.9 µs | 35.8 µs | 44.2 µs | 1.53× | Yjs |
| `wire` | Operation p95 | 190 µs | 214 µs | 51.2 µs | 107 µs | 3.71× |  |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 351 µs | 596 µs | 430 µs | 473 µs | 0.816× |  |
| `wire` | Delivery p95 | 943 µs | 2.76 ms | 508 µs | 704 µs | 1.85× |  |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.96 µs | 4.33 µs | 5.58 µs | 5.92 µs | 0.709× | Loro |
| `crdt` | Operation p95 | 6.38 µs | 12.9 µs | 7.62 µs | 8.12 µs | 0.836× |  |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 23.7 µs | 25.3 µs | 10.3 µs | 10.7 µs | 2.29× | Yjs |
| `crdt` | Delivery p95 | 66.5 µs | 76.6 µs | 14.2 µs | 14.6 µs | 4.7× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 5.67 µs | 6.33 µs | 5.33 µs | 6.25 µs | 1.06× |  |
| `notebook` | Operation p95 | 8.88 µs | 15.8 µs | 7.71 µs | 12.9 µs | 1.15× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 13.9 µs | 15.6 µs | 8.96 µs | 10.9 µs | 1.55× | Yjs |
| `notebook` | Delivery p95 | 23.3 µs | 30 µs | 11.7 µs | 19.3 µs | 1.99× |  |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 11.5 µs | 12 µs | 8.46 µs | 8.67 µs | 1.36× | Yjs |
| `wire` | Operation p95 | 19.2 µs | 36.8 µs | 15.7 µs | 25.5 µs | 1.23× |  |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 340 µs | 351 µs | 433 µs | 444 µs | 0.786× | Loro |
| `wire` | Delivery p95 | 472 µs | 624 µs | 645 µs | 881 µs | 0.732× |  |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.04 µs | 3.12 µs | 22.8 µs | 23 µs | 0.134× | Loro |
| `crdt` | Operation p95 | 4.38 µs | 5 µs | 27.8 µs | 29 µs | 0.158× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 27.3 µs | 28.4 µs | 12.5 µs | 12.8 µs | 2.18× | Yjs |
| `crdt` | Delivery p95 | 35.6 µs | 42 µs | 16.3 µs | 16.7 µs | 2.18× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 7.67 µs | 7.71 µs | 56.3 µs | 60.4 µs | 0.136× | Loro |
| `notebook` | Operation p95 | 11.5 µs | 22.8 µs | 103 µs | 111 µs | 0.111× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 15 µs | 15.4 µs | 19.2 µs | 20.4 µs | 0.785× | Loro |
| `notebook` | Delivery p95 | 21 µs | 46.8 µs | 37.5 µs | 49.5 µs | 0.56× |  |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 13.8 µs | 14.4 µs | 78.6 µs | 80.7 µs | 0.175× | Loro |
| `wire` | Operation p95 | 21.5 µs | 39.7 µs | 133 µs | 154 µs | 0.161× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 338 µs | 352 µs | 454 µs | 455 µs | 0.745× | Loro |
| `wire` | Delivery p95 | 441 µs | 1.11 ms | 679 µs | 722 µs | 0.65× |  |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 20.8 ms | 24.5 ms | 178 ms | 193 ms | 0.117× | Loro |
| `crdt` | Operation p50 | 3.88 µs | 4.5 µs | 62 µs | 64.3 µs | 0.0625× | Loro |
| `crdt` | Operation p95 | 14.6 µs | 16.7 µs | 136 µs | 138 µs | 0.107× | Loro |
| `crdt` | Delivery p50 | 8.33 µs | 9.67 µs | 101 µs | 103 µs | 0.0822× | Loro |
| `crdt` | Delivery p95 | 31 µs | 35.8 µs | 209 µs | 219 µs | 0.148× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 17.4 ms | 19.4 ms | 184 ms | 225 ms | 0.0944× | Loro |
| `notebook` | Operation p50 | 5.54 µs | 5.75 µs | 65.3 µs | 74.7 µs | 0.0849× | Loro |
| `notebook` | Operation p95 | 10.4 µs | 17.6 µs | 139 µs | 189 µs | 0.0747× | Loro |
| `notebook` | Delivery p50 | 8.25 µs | 8.46 µs | 100 µs | 115 µs | 0.0823× | Loro |
| `notebook` | Delivery p95 | 13 µs | 21.2 µs | 206 µs | 290 µs | 0.0633× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 346 ms | 432 ms | 602 ms | 685 ms | 0.576× | Loro |
| `wire` | Operation p50 | 12.8 µs | 13.7 µs | 76.6 µs | 80 µs | 0.166× | Loro |
| `wire` | Operation p95 | 26.5 µs | 36.4 µs | 150 µs | 157 µs | 0.176× | Loro |
| `wire` | Delivery p50 | 314 µs | 331 µs | 487 µs | 504 µs | 0.645× | Loro |
| `wire` | Delivery p95 | 486 µs | 540 µs | 779 µs | 978 µs | 0.624× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 1.77 ms | 2.03 ms | 16.1 ms | 19.1 ms | 0.11× | Loro |
| `crdt` | Delivery p50 | 106 µs | 127 µs | 125 µs | 163 µs | 0.843× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.02 ms | 4.68 ms | 18.4 ms | 20.8 ms | 0.219× | Loro |
| `notebook` | Delivery p50 | 121 µs | 284 µs | 143 µs | 274 µs | 0.843× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 4.56 ms | 4.75 ms | 21.5 ms | 24.7 ms | 0.212× | Loro |
| `wire` | Delivery p50 | 601 µs | 704 µs | 982 µs | 1.34 ms | 0.612× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 253 ms | 293 ms | 15.2 s | 16.8 s | 0.0166× | Loro |
| `crdt` | Operation p50 | 4.54 µs | 4.71 µs | 493 µs | 525 µs | 0.00921× | Loro |
| `crdt` | Operation p95 | 23 µs | 25 µs | 1.01 ms | 1.38 ms | 0.0229× | Loro |
| `crdt` | Delivery p50 | 9.58 µs | 9.96 µs | 951 µs | 1000 µs | 0.0101× | Loro |
| `crdt` | Delivery p95 | 46.6 µs | 50.5 µs | 1.96 ms | 2.63 ms | 0.0237× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 282 ms | 372 ms | 16.3 s | 18.5 s | 0.0172× | Loro |
| `notebook` | Operation p50 | 6.46 µs | 7.38 µs | 530 µs | 582 µs | 0.0122× | Loro |
| `notebook` | Operation p95 | 29.4 µs | 39.3 µs | 1.12 ms | 1.62 ms | 0.0264× | Loro |
| `notebook` | Delivery p50 | 9.46 µs | 10.2 µs | 1.01 ms | 1.1 ms | 0.00939× | Loro |
| `notebook` | Delivery p95 | 37.7 µs | 50.7 µs | 2.11 ms | 2.99 ms | 0.0178× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 6.42 s | 7.44 s | 25 s | 26 s | 0.256× | Loro |
| `wire` | Operation p50 | 22 µs | 29.1 µs | 516 µs | 538 µs | 0.0425× | Loro |
| `wire` | Operation p95 | 82.2 µs | 84.2 µs | 1.17 ms | 1.49 ms | 0.07× | Loro |
| `wire` | Delivery p50 | 550 µs | 680 µs | 1.71 ms | 1.83 ms | 0.321× | Loro |
| `wire` | Delivery p95 | 1 ms | 1.07 ms | 3.76 ms | 4.27 ms | 0.266× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 19.9 ms | 21.1 ms | 200 ms | 232 ms | 0.0992× | Loro |
| `crdt` | Delivery p50 | 141 µs | 150 µs | 1.11 ms | 1.12 ms | 0.128× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 32.3 ms | 34.4 ms | 213 ms | 223 ms | 0.152× | Loro |
| `notebook` | Delivery p50 | 150 µs | 174 µs | 1.02 ms | 1.12 ms | 0.148× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 47.8 ms | 53.3 ms | 237 ms | 291 ms | 0.202× | Loro |
| `wire` | Delivery p50 | 927 µs | 968 µs | 2.08 ms | 2.41 ms | 0.444× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 4.35 ms | 4.74 ms | 1.18 ms | 1.28 ms | 3.68× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 4.04 ms | 4.52 ms | 1.24 ms | 1.3 ms | 3.26× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 7.74 ms | 7.93 ms | 3.98 ms | 4.15 ms | 1.95× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
