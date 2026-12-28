# Speed, single consumer: macos-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `dda4c8d`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `dda4c8d` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 6 min 48 s |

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
| `crdt` | Load time | 2.16 ms | 2.97 ms | 1.41 ms | 6.24 ms | 1.53× |  |
| `crdt` | Join time | 1.36 ms | 2.74 ms | 803 µs | 1.6 ms | 1.69× |  |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.33 ms | 19.3 ms | 164 µs | 183 µs | 8.1× | Yjs |
| `crdt` | Decode time | 159 µs | 199 µs | 281 µs | 474 µs | 0.564× | Loro |
| `notebook` | Load time | 4.13 ms | 7.73 ms | 4.05 ms | 5.04 ms | 1.02× |  |
| `notebook` | Join time | 2.25 ms | 3.44 ms | 1.12 ms | 1.32 ms | 2× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.02 ms | 2.58 ms | 199 µs | 215 µs | 10.2× | Yjs |
| `notebook` | Decode time | 180 µs | 215 µs | 690 µs | 866 µs | 0.261× | Loro |
| `wire` | Load time | 5.56 ms | 11 ms | 3.54 ms | 7.38 ms | 1.57× |  |
| `wire` | Join time | 5.67 ms | 8.94 ms | 3.67 ms | 9.89 ms | 1.54× |  |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.58 ms | 3.61 ms | 251 µs | 749 µs | 10.3× | Yjs |
| `wire` | Decode time | 190 µs | 237 µs | 687 µs | 2.2 ms | 0.276× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 27.2 ms | 45.2 ms | 26.1 ms | 30.4 ms | 1.04× |  |
| `crdt` | Join time | 24.7 ms | 113 ms | 6.22 ms | 7.13 ms | 3.97× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 17.2 ms | 36.4 ms | 1.45 ms | 1.85 ms | 11.9× | Yjs |
| `crdt` | Decode time | 1.19 ms | 1.82 ms | 2.83 ms | 4.91 ms | 0.419× | Loro |
| `crdt` | Peak memory | 215 MiB | 215 MiB | 129 MiB | 129 MiB | 1.67× | Yjs |
| `notebook` | Load time | 39.2 ms | 46.8 ms | 37.7 ms | 74.9 ms | 1.04× |  |
| `notebook` | Join time | 22.2 ms | 27.5 ms | 7.98 ms | 8.83 ms | 2.78× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 20.2 ms | 35.7 ms | 1.73 ms | 2.07 ms | 11.7× | Yjs |
| `notebook` | Decode time | 1.59 ms | 2.07 ms | 5.99 ms | 11.1 ms | 0.266× | Loro |
| `notebook` | Peak memory | 275 MiB | 275 MiB | 196 MiB | 196 MiB | 1.4× | Yjs |
| `wire` | Load time | 32.8 ms | 41 ms | 34.5 ms | 46.2 ms | 0.951× |  |
| `wire` | Join time | 19.4 ms | 30.9 ms | 9.96 ms | 16.7 ms | 1.94× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1.96 MiB | 1.89× |  |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 20.8 ms | 24.9 ms | 1.65 ms | 1.8 ms | 12.6× | Yjs |
| `wire` | Decode time | 1.08 ms | 1.45 ms | 6.37 ms | 13.9 ms | 0.17× | Loro |
| `wire` | Peak memory | 246 MiB | 246 MiB | 213 MiB | 213 MiB | 1.16× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.75 µs | 2.83 µs | 8.67 µs | 8.75 µs | 0.317× | Loro |
| `crdt` | Operation p95 | 3.08 µs | 5.67 µs | 11.8 µs | 14.3 µs | 0.261× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 10.2 µs | 11.5 µs | 8.67 µs | 8.71 µs | 1.18× | Yjs |
| `crdt` | Delivery p95 | 13 µs | 17 µs | 12.8 µs | 18.2 µs | 1.02× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 4.04 µs | 4.46 µs | 10.8 µs | 10.9 µs | 0.375× | Loro |
| `notebook` | Operation p95 | 7.38 µs | 13 µs | 23 µs | 29.8 µs | 0.321× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11.6 µs | 11.8 µs | 11.5 µs | 11.7 µs | 1.01× |  |
| `notebook` | Delivery p95 | 22.7 µs | 38.5 µs | 25.5 µs | 33.5 µs | 0.891× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 6.33 µs | 6.38 µs | 10.8 µs | 11 µs | 0.585× | Loro |
| `wire` | Operation p95 | 8.21 µs | 8.42 µs | 14.4 µs | 14.7 µs | 0.571× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 243 µs | 246 µs | 320 µs | 331 µs | 0.759× | Loro |
| `wire` | Delivery p95 | 305 µs | 324 µs | 435 µs | 517 µs | 0.701× | Loro |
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
| `crdt` | Measured time | 1.52 ms | 1.59 ms | 4.66 ms | 4.74 ms | 0.326× | Loro |
| `crdt` | Operation p50 | 20.2 µs | 20.7 µs | 81.3 µs | 82.1 µs | 0.249× | Loro |
| `crdt` | Operation p95 | 26.5 µs | 29.6 µs | 97.5 µs | 103 µs | 0.272× | Loro |
| `crdt` | Delivery p50 | 8.46 µs | 8.5 µs | 9.58 µs | 10 µs | 0.883× | Loro |
| `crdt` | Delivery p95 | 13.1 µs | 15.4 µs | 12.1 µs | 15.2 µs | 1.09× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 1.9 ms | 2.05 ms | 4.74 ms | 4.91 ms | 0.4× | Loro |
| `notebook` | Operation p50 | 25.4 µs | 28 µs | 81.8 µs | 82.6 µs | 0.31× | Loro |
| `notebook` | Operation p95 | 39.5 µs | 42.3 µs | 93.2 µs | 109 µs | 0.424× | Loro |
| `notebook` | Delivery p50 | 7.83 µs | 8.75 µs | 10.5 µs | 11.2 µs | 0.746× | Loro |
| `notebook` | Delivery p95 | 14.2 µs | 20 µs | 15.8 µs | 19.9 µs | 0.899× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 14.4 ms | 15.6 ms | 21.6 ms | 23.2 ms | 0.666× | Loro |
| `wire` | Operation p50 | 30.2 µs | 33 µs | 87.3 µs | 88.1 µs | 0.345× | Loro |
| `wire` | Operation p95 | 45.2 µs | 51.9 µs | 105 µs | 119 µs | 0.431× | Loro |
| `wire` | Delivery p50 | 244 µs | 274 µs | 329 µs | 344 µs | 0.74× | Loro |
| `wire` | Delivery p95 | 316 µs | 378 µs | 443 µs | 536 µs | 0.713× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 58.2 µs | 61.9 µs | 31.3 µs | 40.7 µs | 1.86× | Yjs |
| `crdt` | Operation p95 | 82.9 µs | 109 µs | 44.1 µs | 55.8 µs | 1.88× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 53.5 µs | 57.9 µs | 43.2 µs | 51.4 µs | 1.24× |  |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 70.6 µs | 92.8 µs | 35.4 µs | 38.3 µs | 1.99× | Yjs |
| `notebook` | Operation p95 | 106 µs | 160 µs | 51 µs | 56.7 µs | 2.07× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 64.9 µs | 75.9 µs | 45.3 µs | 50.8 µs | 1.43× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 92.3 µs | 94.7 µs | 49.2 µs | 54.8 µs | 1.88× | Yjs |
| `wire` | Operation p95 | 112 µs | 138 µs | 96.6 µs | 157 µs | 1.16× |  |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 537 µs | 554 µs | 647 µs | 715 µs | 0.829× |  |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 17.4 µs | 17.8 µs | 12.5 µs | 13 µs | 1.39× | Yjs |
| `crdt` | Operation p95 | 27.4 µs | 29.9 µs | 16.8 µs | 21 µs | 1.63× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 30.3 µs | 31 µs | 9.08 µs | 9.46 µs | 3.34× | Yjs |
| `crdt` | Delivery p95 | 44.8 µs | 47.2 µs | 14 µs | 16.1 µs | 3.2× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 29.4 µs | 29.6 µs | 22.6 µs | 23.7 µs | 1.3× | Yjs |
| `notebook` | Operation p95 | 45.8 µs | 65.9 µs | 33.7 µs | 42.2 µs | 1.36× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 28.5 µs | 28.7 µs | 12.9 µs | 14 µs | 2.21× | Yjs |
| `notebook` | Delivery p95 | 46.4 µs | 62 µs | 24.1 µs | 28.1 µs | 1.92× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 39.6 µs | 40.8 µs | 32 µs | 32.7 µs | 1.24× |  |
| `wire` | Operation p95 | 55.4 µs | 57.5 µs | 46.3 µs | 51.8 µs | 1.2× |  |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 285 µs | 291 µs | 333 µs | 342 µs | 0.856× | Loro |
| `wire` | Delivery p95 | 348 µs | 377 µs | 437 µs | 518 µs | 0.797× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.21 µs | 3.29 µs | 4.83 µs | 4.92 µs | 0.664× | Loro |
| `crdt` | Operation p95 | 4.12 µs | 4.21 µs | 5.67 µs | 6.67 µs | 0.728× | Loro |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 21 µs | 21.8 µs | 8.25 µs | 8.54 µs | 2.54× | Yjs |
| `crdt` | Delivery p95 | 23.3 µs | 24.8 µs | 9.83 µs | 11.5 µs | 2.37× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 5.08 µs | 6.5 µs | 4.71 µs | 4.88 µs | 1.08× |  |
| `notebook` | Operation p95 | 6.25 µs | 15.4 µs | 6.38 µs | 6.62 µs | 0.98× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 12.6 µs | 16.5 µs | 7.79 µs | 8.08 µs | 1.62× | Yjs |
| `notebook` | Delivery p95 | 15.8 µs | 33.3 µs | 9.5 µs | 9.83 µs | 1.66× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 11.5 µs | 12.4 µs | 6.92 µs | 7.75 µs | 1.66× | Yjs |
| `wire` | Operation p95 | 50.2 µs | 53.6 µs | 9.5 µs | 14.6 µs | 5.29× |  |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 282 µs | 295 µs | 315 µs | 381 µs | 0.896× | Loro |
| `wire` | Delivery p95 | 797 µs | 821 µs | 457 µs | 525 µs | 1.75× |  |
| `wire` | Document growth | 1.62 KiB | 1.63 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.96 µs | 3 µs | 22 µs | 22.6 µs | 0.134× | Loro |
| `crdt` | Operation p95 | 3.88 µs | 4.08 µs | 25.9 µs | 28 µs | 0.15× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 26.9 µs | 28 µs | 12.2 µs | 12.5 µs | 2.21× | Yjs |
| `crdt` | Delivery p95 | 31.5 µs | 36.4 µs | 14.6 µs | 15.8 µs | 2.16× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 7.33 µs | 10.1 µs | 54.5 µs | 56.9 µs | 0.135× | Loro |
| `notebook` | Operation p95 | 9.96 µs | 63.4 µs | 68.2 µs | 77.7 µs | 0.146× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 14.6 µs | 21.2 µs | 17.5 µs | 18.4 µs | 0.838× |  |
| `notebook` | Delivery p95 | 23.6 µs | 112 µs | 22.8 µs | 35.4 µs | 1.03× |  |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 15.6 µs | 20.2 µs | 78.7 µs | 91.5 µs | 0.199× | Loro |
| `wire` | Operation p95 | 77.1 µs | 85.4 µs | 145 µs | 307 µs | 0.533× |  |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 310 µs | 416 µs | 439 µs | 527 µs | 0.708× |  |
| `wire` | Delivery p95 | 872 µs | 1.02 ms | 837 µs | 1.59 ms | 1.04× |  |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 12.1 ms | 13 ms | 180 ms | 215 ms | 0.0675× | Loro |
| `crdt` | Operation p50 | 3.54 µs | 3.67 µs | 63.9 µs | 68.2 µs | 0.0555× | Loro |
| `crdt` | Operation p95 | 4.92 µs | 5.5 µs | 151 µs | 224 µs | 0.0326× | Loro |
| `crdt` | Delivery p50 | 7.83 µs | 8.25 µs | 99.9 µs | 112 µs | 0.0784× | Loro |
| `crdt` | Delivery p95 | 9.88 µs | 10.9 µs | 216 µs | 330 µs | 0.0458× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 13.4 ms | 15.3 ms | 148 ms | 171 ms | 0.0903× | Loro |
| `notebook` | Operation p50 | 4.92 µs | 5.38 µs | 57.1 µs | 63.7 µs | 0.0861× | Loro |
| `notebook` | Operation p95 | 6.38 µs | 11.1 µs | 98.3 µs | 114 µs | 0.0649× | Loro |
| `notebook` | Delivery p50 | 7.54 µs | 8.12 µs | 89.8 µs | 96.7 µs | 0.084× | Loro |
| `notebook` | Delivery p95 | 9.96 µs | 13.2 µs | 162 µs | 187 µs | 0.0615× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 268 ms | 376 ms | 570 ms | 632 ms | 0.471× | Loro |
| `wire` | Operation p50 | 9.04 µs | 12.8 µs | 70.5 µs | 74.9 µs | 0.128× | Loro |
| `wire` | Operation p95 | 14.9 µs | 50.9 µs | 115 µs | 121 µs | 0.129× | Loro |
| `wire` | Delivery p50 | 248 µs | 302 µs | 457 µs | 468 µs | 0.543× | Loro |
| `wire` | Delivery p95 | 314 µs | 660 µs | 768 µs | 814 µs | 0.409× |  |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 1.9 ms | 4.1 ms | 18 ms | 27.7 ms | 0.105× | Loro |
| `crdt` | Delivery p50 | 118 µs | 173 µs | 143 µs | 250 µs | 0.829× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 3.78 ms | 6.19 ms | 17.7 ms | 20 ms | 0.213× | Loro |
| `notebook` | Delivery p50 | 129 µs | 282 µs | 139 µs | 164 µs | 0.928× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 3.66 ms | 4.15 ms | 19.6 ms | 38.6 ms | 0.187× | Loro |
| `wire` | Delivery p50 | 542 µs | 605 µs | 857 µs | 2.25 ms | 0.632× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 115 ms | 173 ms | 14 s | 14.4 s | 0.00823× | Loro |
| `crdt` | Operation p50 | 3.38 µs | 3.83 µs | 441 µs | 463 µs | 0.00765× | Loro |
| `crdt` | Operation p95 | 4.54 µs | 11.8 µs | 893 µs | 973 µs | 0.00509× | Loro |
| `crdt` | Delivery p50 | 7.42 µs | 8.42 µs | 857 µs | 899 µs | 0.00865× | Loro |
| `crdt` | Delivery p95 | 9.96 µs | 20.3 µs | 1.74 ms | 1.89 ms | 0.00573× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 154 ms | 177 ms | 13 s | 13.1 s | 0.0118× | Loro |
| `notebook` | Operation p50 | 5.38 µs | 5.46 µs | 441 µs | 446 µs | 0.0122× | Loro |
| `notebook` | Operation p95 | 7.29 µs | 14.2 µs | 850 µs | 862 µs | 0.00858× | Loro |
| `notebook` | Delivery p50 | 8.12 µs | 8.21 µs | 859 µs | 866 µs | 0.00945× | Loro |
| `notebook` | Delivery p95 | 11.7 µs | 20.5 µs | 1.66 ms | 1.68 ms | 0.00705× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 3.8 s | 5.46 s | 19.7 s | 20.5 s | 0.193× | Loro |
| `wire` | Operation p50 | 11.9 µs | 18.8 µs | 479 µs | 510 µs | 0.0248× | Loro |
| `wire` | Operation p95 | 31.6 µs | 69.9 µs | 975 µs | 1.01 ms | 0.0324× | Loro |
| `wire` | Delivery p50 | 344 µs | 449 µs | 1.37 ms | 1.48 ms | 0.251× | Loro |
| `wire` | Delivery p95 | 598 µs | 923 µs | 2.72 ms | 3.05 ms | 0.22× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 17.6 ms | 18.5 ms | 187 ms | 201 ms | 0.0943× | Loro |
| `crdt` | Delivery p50 | 143 µs | 170 µs | 978 µs | 1.02 ms | 0.147× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 30 ms | 35.4 ms | 196 ms | 200 ms | 0.153× | Loro |
| `notebook` | Delivery p50 | 138 µs | 152 µs | 959 µs | 996 µs | 0.144× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 39.6 ms | 40.7 ms | 219 ms | 223 ms | 0.181× | Loro |
| `wire` | Delivery p50 | 648 µs | 652 µs | 1.75 ms | 1.8 ms | 0.37× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 3.7 ms | 3.87 ms | 1.09 ms | 1.63 ms | 3.41× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 3.77 ms | 3.79 ms | 949 µs | 1.05 ms | 3.98× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 6.12 ms | 6.7 ms | 2.79 ms | 3.17 ms | 2.19× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.391× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
