# Speed, single consumer: macos-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `fe0a5f1`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `fe0a5f1` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 7 min 36 s |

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
| `crdt` | Load time | 2.21 ms | 2.45 ms | 1.59 ms | 3.77 ms | 1.39× |  |
| `crdt` | Join time | 1.52 ms | 1.56 ms | 615 µs | 704 µs | 2.46× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.4 ms | 1.62 ms | 186 µs | 371 µs | 7.51× | Yjs |
| `crdt` | Decode time | 181 µs | 194 µs | 329 µs | 364 µs | 0.55× | Loro |
| `notebook` | Load time | 3.29 ms | 4.64 ms | 3.25 ms | 4.61 ms | 1.01× |  |
| `notebook` | Join time | 1.66 ms | 1.9 ms | 838 µs | 1.05 ms | 1.98× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.62 ms | 2.59 ms | 197 µs | 215 µs | 8.22× | Yjs |
| `notebook` | Decode time | 153 µs | 240 µs | 569 µs | 652 µs | 0.269× | Loro |
| `wire` | Load time | 4.17 ms | 9.82 ms | 3.31 ms | 3.71 ms | 1.26× |  |
| `wire` | Join time | 3.85 ms | 7.91 ms | 2.51 ms | 3.54 ms | 1.53× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 1.81 ms | 2.57 ms | 208 µs | 232 µs | 8.72× | Yjs |
| `wire` | Decode time | 171 µs | 284 µs | 653 µs | 668 µs | 0.262× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 22.2 ms | 25 ms | 20.3 ms | 21.8 ms | 1.09× |  |
| `crdt` | Join time | 19 ms | 24.2 ms | 5.67 ms | 6.12 ms | 3.36× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 18.9 ms | 19.9 ms | 1.49 ms | 1.74 ms | 12.7× | Yjs |
| `crdt` | Decode time | 1.04 ms | 1.28 ms | 2.73 ms | 2.95 ms | 0.38× | Loro |
| `crdt` | Peak memory | 215 MiB | 215 MiB | 129 MiB | 129 MiB | 1.66× | Yjs |
| `notebook` | Load time | 34.7 ms | 37.4 ms | 34.8 ms | 36.7 ms | 0.997× |  |
| `notebook` | Join time | 20.2 ms | 28.4 ms | 7.86 ms | 8.58 ms | 2.57× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 17.4 ms | 18.3 ms | 1.64 ms | 1.98 ms | 10.6× | Yjs |
| `notebook` | Decode time | 1.29 ms | 1.39 ms | 5.2 ms | 8.88 ms | 0.248× | Loro |
| `notebook` | Peak memory | 275 MiB | 275 MiB | 196 MiB | 196 MiB | 1.41× | Yjs |
| `wire` | Load time | 29.7 ms | 30.7 ms | 34.8 ms | 71.3 ms | 0.852× | Loro |
| `wire` | Join time | 19.4 ms | 22.3 ms | 10.6 ms | 21.5 ms | 1.82× |  |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 16 ms | 22.2 ms | 1.73 ms | 1.88 ms | 9.25× | Yjs |
| `wire` | Decode time | 1.14 ms | 1.27 ms | 4.65 ms | 5.75 ms | 0.246× | Loro |
| `wire` | Peak memory | 245 MiB | 245 MiB | 213 MiB | 213 MiB | 1.15× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.92 µs | 3 µs | 8.92 µs | 9.33 µs | 0.327× | Loro |
| `crdt` | Operation p95 | 4.88 µs | 7.75 µs | 11.8 µs | 16.2 µs | 0.415× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 11.4 µs | 11.6 µs | 9.08 µs | 9.88 µs | 1.26× | Yjs |
| `crdt` | Delivery p95 | 21.2 µs | 31 µs | 12.5 µs | 16.7 µs | 1.7× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 3.54 µs | 3.54 µs | 9.54 µs | 9.67 µs | 0.371× | Loro |
| `notebook` | Operation p95 | 4.62 µs | 6.67 µs | 17.6 µs | 29 µs | 0.262× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 10.7 µs | 10.9 µs | 10.4 µs | 10.4 µs | 1.03× |  |
| `notebook` | Delivery p95 | 14.8 µs | 17.5 µs | 23.4 µs | 31.8 µs | 0.631× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 7.04 µs | 7.54 µs | 11.8 µs | 11.8 µs | 0.599× | Loro |
| `wire` | Operation p95 | 24 µs | 29.4 µs | 16.3 µs | 16.8 µs | 1.48× |  |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 264 µs | 287 µs | 326 µs | 331 µs | 0.811× | Loro |
| `wire` | Delivery p95 | 566 µs | 649 µs | 437 µs | 474 µs | 1.3× | Yjs |
| `wire` | Bytes on the wire | 164 KiB | 164 KiB | 43.3 KiB | 43.3 KiB | 3.78× | Yjs |
| `wire` | Document growth | 2.06 KiB | 2.07 KiB | 1006 B | 1006 B | 2.1× | Yjs |

## Typing, coalesced

The same 1,000 keystrokes written 20 at a time in one transaction (Yjs) or one commit (Loro), as a binding or a server that coalesces a burst does. An operation is one batch of 20.

Scenario `sequential-typing` with batch=20, ops=1000, round=20.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `crdt` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.32× | Yjs |
| `crdt` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3 KiB | 3 KiB | 3.32× | Yjs |
| `crdt` | Measured time | 1.76 ms | 3.11 ms | 4.65 ms | 4.96 ms | 0.378× | Loro |
| `crdt` | Operation p50 | 20.3 µs | 28.9 µs | 80.2 µs | 82 µs | 0.253× | Loro |
| `crdt` | Operation p95 | 34.8 µs | 74.4 µs | 96.2 µs | 98.9 µs | 0.361× | Loro |
| `crdt` | Delivery p50 | 9.25 µs | 11.9 µs | 9.46 µs | 9.71 µs | 0.978× |  |
| `crdt` | Delivery p95 | 16.8 µs | 44.7 µs | 12.9 µs | 14 µs | 1.31× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.26 ms | 3.99 ms | 5.22 ms | 6.36 ms | 0.434× | Loro |
| `notebook` | Operation p50 | 28 µs | 36.3 µs | 90.5 µs | 94.2 µs | 0.31× | Loro |
| `notebook` | Operation p95 | 69 µs | 130 µs | 107 µs | 240 µs | 0.643× |  |
| `notebook` | Delivery p50 | 9.33 µs | 14 µs | 11.5 µs | 12.9 µs | 0.809× |  |
| `notebook` | Delivery p95 | 21.8 µs | 97 µs | 18.7 µs | 36.5 µs | 1.16× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 15.3 ms | 29.8 ms | 28.9 ms | 47.4 ms | 0.53× |  |
| `wire` | Operation p50 | 31.6 µs | 46.8 µs | 89 µs | 110 µs | 0.355× | Loro |
| `wire` | Operation p95 | 45.3 µs | 146 µs | 261 µs | 349 µs | 0.174× | Loro |
| `wire` | Delivery p50 | 267 µs | 446 µs | 404 µs | 673 µs | 0.661× |  |
| `wire` | Delivery p95 | 375 µs | 928 µs | 904 µs | 1.52 ms | 0.415× |  |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 85.5 µs | 91.9 µs | 33.8 µs | 44 µs | 2.53× | Yjs |
| `crdt` | Operation p95 | 163 µs | 255 µs | 52.4 µs | 61 µs | 3.1× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 79.8 µs | 80.5 µs | 46.6 µs | 51.3 µs | 1.71× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 78.5 µs | 93.8 µs | 54.9 µs | 57.9 µs | 1.43× | Yjs |
| `notebook` | Operation p95 | 106 µs | 122 µs | 117 µs | 182 µs | 0.906× |  |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 68.4 µs | 78.7 µs | 63 µs | 74.8 µs | 1.09× |  |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 53.6 µs | 88.2 µs | 53.5 µs | 57.6 µs | 1× |  |
| `wire` | Operation p95 | 98.1 µs | 154 µs | 67 µs | 78.8 µs | 1.46× |  |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 409 µs | 543 µs | 648 µs | 710 µs | 0.631× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 19.2 µs | 19.2 µs | 12.5 µs | 13.2 µs | 1.53× | Yjs |
| `crdt` | Operation p95 | 31.3 µs | 41.8 µs | 17.5 µs | 22.2 µs | 1.79× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 32.7 µs | 33.4 µs | 9.25 µs | 9.46 µs | 3.53× | Yjs |
| `crdt` | Delivery p95 | 50.8 µs | 60.9 µs | 13.4 µs | 15 µs | 3.79× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 29.7 µs | 30.3 µs | 22 µs | 24.5 µs | 1.35× | Yjs |
| `notebook` | Operation p95 | 49 µs | 59.8 µs | 34.7 µs | 44 µs | 1.41× |  |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 28.5 µs | 30 µs | 13 µs | 15.2 µs | 2.19× | Yjs |
| `notebook` | Delivery p95 | 50.3 µs | 55.9 µs | 23.9 µs | 35.8 µs | 2.11× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 42 µs | 42.8 µs | 32.8 µs | 36.5 µs | 1.28× | Yjs |
| `wire` | Operation p95 | 60.2 µs | 61.8 µs | 48.8 µs | 97.4 µs | 1.23× |  |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 298 µs | 303 µs | 337 µs | 380 µs | 0.884× | Loro |
| `wire` | Delivery p95 | 381 µs | 390 µs | 447 µs | 623 µs | 0.853× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.33 µs | 4.42 µs | 5.46 µs | 5.62 µs | 0.611× | Loro |
| `crdt` | Operation p95 | 4.33 µs | 15.6 µs | 7 µs | 7.29 µs | 0.619× |  |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 21 µs | 26.8 µs | 9.62 µs | 10.1 µs | 2.19× | Yjs |
| `crdt` | Delivery p95 | 24.3 µs | 119 µs | 12.3 µs | 14.3 µs | 1.98× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 5.46 µs | 5.67 µs | 5.92 µs | 6.83 µs | 0.923× |  |
| `notebook` | Operation p95 | 6.75 µs | 7.33 µs | 8.88 µs | 21 µs | 0.761× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 13.4 µs | 14.1 µs | 9.67 µs | 11.7 µs | 1.38× | Yjs |
| `notebook` | Delivery p95 | 17.2 µs | 18 µs | 15.2 µs | 41.2 µs | 1.14× |  |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 10.3 µs | 10.5 µs | 8.33 µs | 8.46 µs | 1.24× |  |
| `wire` | Operation p95 | 14 µs | 16 µs | 12.7 µs | 13.8 µs | 1.1× |  |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 286 µs | 302 µs | 389 µs | 404 µs | 0.735× | Loro |
| `wire` | Delivery p95 | 410 µs | 452 µs | 498 µs | 527 µs | 0.824× |  |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.08 µs | 3.17 µs | 22.4 µs | 22.6 µs | 0.138× | Loro |
| `crdt` | Operation p95 | 4.38 µs | 4.96 µs | 27.9 µs | 28.8 µs | 0.157× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 28.1 µs | 28.5 µs | 12.4 µs | 12.6 µs | 2.26× | Yjs |
| `crdt` | Delivery p95 | 36.1 µs | 37.5 µs | 16 µs | 16.7 µs | 2.26× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 7.5 µs | 8.04 µs | 58.4 µs | 61.1 µs | 0.128× | Loro |
| `notebook` | Operation p95 | 11 µs | 12.7 µs | 92.4 µs | 102 µs | 0.119× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 15.1 µs | 16.6 µs | 18.8 µs | 19.8 µs | 0.805× | Loro |
| `notebook` | Delivery p95 | 21.8 µs | 26.1 µs | 30.5 µs | 31.9 µs | 0.714× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 12.7 µs | 13.4 µs | 77.7 µs | 87.3 µs | 0.163× | Loro |
| `wire` | Operation p95 | 18 µs | 19.5 µs | 114 µs | 219 µs | 0.157× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 308 µs | 322 µs | 388 µs | 469 µs | 0.794× | Loro |
| `wire` | Delivery p95 | 377 µs | 382 µs | 686 µs | 1.87 ms | 0.55× | Loro |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 17.3 ms | 23.7 ms | 201 ms | 249 ms | 0.0858× | Loro |
| `crdt` | Operation p50 | 3.67 µs | 4 µs | 69.5 µs | 73 µs | 0.0528× | Loro |
| `crdt` | Operation p95 | 12.4 µs | 16.6 µs | 189 µs | 196 µs | 0.0658× | Loro |
| `crdt` | Delivery p50 | 7.96 µs | 8.75 µs | 111 µs | 121 µs | 0.0715× | Loro |
| `crdt` | Delivery p95 | 21.7 µs | 33.8 µs | 289 µs | 315 µs | 0.075× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 19.7 ms | 30.2 ms | 193 ms | 200 ms | 0.102× | Loro |
| `notebook` | Operation p50 | 5.46 µs | 6.5 µs | 67.9 µs | 71.2 µs | 0.0804× | Loro |
| `notebook` | Operation p95 | 19.7 µs | 23.2 µs | 165 µs | 196 µs | 0.119× | Loro |
| `notebook` | Delivery p50 | 8.42 µs | 9.58 µs | 102 µs | 107 µs | 0.0829× | Loro |
| `notebook` | Delivery p95 | 29.9 µs | 36.4 µs | 257 µs | 277 µs | 0.117× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 581 ms | 780 ms | 903 ms | 1.12 s | 0.644× | Loro |
| `wire` | Operation p50 | 31.4 µs | 50.4 µs | 91.2 µs | 108 µs | 0.344× | Loro |
| `wire` | Operation p95 | 74.3 µs | 110 µs | 246 µs | 270 µs | 0.302× | Loro |
| `wire` | Delivery p50 | 545 µs | 689 µs | 666 µs | 912 µs | 0.818× |  |
| `wire` | Delivery p95 | 837 µs | 1.33 ms | 1.41 ms | 1.76 ms | 0.592× |  |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 3.93 ms | 7.03 ms | 28.8 ms | 39.5 ms | 0.137× | Loro |
| `crdt` | Delivery p50 | 152 µs | 173 µs | 168 µs | 297 µs | 0.907× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 9.36 ms | 12.3 ms | 32.1 ms | 42.1 ms | 0.291× | Loro |
| `notebook` | Delivery p50 | 187 µs | 395 µs | 180 µs | 371 µs | 1.04× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 7.08 ms | 7.33 ms | 37.9 ms | 53.1 ms | 0.187× | Loro |
| `wire` | Delivery p50 | 753 µs | 809 µs | 1.84 ms | 2.13 ms | 0.41× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 143 ms | 228 ms | 16.3 s | 16.7 s | 0.00876× | Loro |
| `crdt` | Operation p50 | 3.71 µs | 4 µs | 526 µs | 538 µs | 0.00706× | Loro |
| `crdt` | Operation p95 | 6.83 µs | 20.2 µs | 1.18 ms | 1.29 ms | 0.00579× | Loro |
| `crdt` | Delivery p50 | 7.96 µs | 8.71 µs | 1.02 ms | 1.04 ms | 0.00782× | Loro |
| `crdt` | Delivery p95 | 13.6 µs | 40.8 µs | 2.25 ms | 2.4 ms | 0.00603× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 159 ms | 179 ms | 17.1 s | 19.2 s | 0.00931× | Loro |
| `notebook` | Operation p50 | 5.54 µs | 5.67 µs | 538 µs | 586 µs | 0.0103× | Loro |
| `notebook` | Operation p95 | 10.2 µs | 18.2 µs | 1.27 ms | 1.56 ms | 0.00803× | Loro |
| `notebook` | Delivery p50 | 8.21 µs | 8.33 µs | 1.03 ms | 1.13 ms | 0.00798× | Loro |
| `notebook` | Delivery p95 | 13.8 µs | 27.1 µs | 2.38 ms | 2.92 ms | 0.00577× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 3.06 s | 4.3 s | 19 s | 22.2 s | 0.161× | Loro |
| `wire` | Operation p50 | 8.62 µs | 13.1 µs | 483 µs | 521 µs | 0.0179× | Loro |
| `wire` | Operation p95 | 18.5 µs | 44 µs | 933 µs | 989 µs | 0.0198× | Loro |
| `wire` | Delivery p50 | 262 µs | 358 µs | 1.37 ms | 1.63 ms | 0.191× | Loro |
| `wire` | Delivery p95 | 442 µs | 697 µs | 2.47 ms | 3.07 ms | 0.179× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 16.8 ms | 16.9 ms | 175 ms | 195 ms | 0.096× | Loro |
| `crdt` | Delivery p50 | 112 µs | 119 µs | 898 µs | 948 µs | 0.124× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 35.7 ms | 51.4 ms | 205 ms | 220 ms | 0.174× | Loro |
| `notebook` | Delivery p50 | 153 µs | 171 µs | 956 µs | 1.06 ms | 0.16× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 43.1 ms | 44.9 ms | 214 ms | 227 ms | 0.201× | Loro |
| `wire` | Delivery p50 | 742 µs | 773 µs | 1.7 ms | 2.11 ms | 0.436× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 4 ms | 4.18 ms | 1.01 ms | 1.07 ms | 3.96× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 3.77 ms | 3.9 ms | 1.03 ms | 1.07 ms | 3.66× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 10.6 ms | 13.6 ms | 3.06 ms | 4.55 ms | 3.44× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
