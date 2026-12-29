# Speed, single consumer: macos-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-29, commit `13ff81f`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-29, commit `13ff81f` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 6 min 24 s |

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
| `crdt` | Load time | 2.23 ms | 2.58 ms | 1.6 ms | 1.82 ms | 1.4× | Yjs |
| `crdt` | Join time | 1.13 ms | 1.86 ms | 638 µs | 1.05 ms | 1.77× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 178 KiB | 178 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.21 ms | 1.29 ms | 202 µs | 215 µs | 5.97× | Yjs |
| `crdt` | Decode time | 199 µs | 222 µs | 314 µs | 344 µs | 0.633× | Loro |
| `notebook` | Load time | 4.36 ms | 4.87 ms | 3.63 ms | 3.64 ms | 1.2× | Yjs |
| `notebook` | Join time | 1.85 ms | 2.1 ms | 987 µs | 1.64 ms | 1.88× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.82 ms | 1.85 ms | 210 µs | 250 µs | 8.63× | Yjs |
| `notebook` | Decode time | 237 µs | 252 µs | 666 µs | 865 µs | 0.356× | Loro |
| `wire` | Load time | 4.26 ms | 4.78 ms | 3.23 ms | 3.4 ms | 1.32× | Yjs |
| `wire` | Join time | 3.97 ms | 4.24 ms | 2.9 ms | 4.21 ms | 1.37× |  |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `wire` | Encode time | 1.86 ms | 1.87 ms | 203 µs | 232 µs | 9.14× | Yjs |
| `wire` | Decode time | 247 µs | 254 µs | 613 µs | 678 µs | 0.403× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 25.5 ms | 45 ms | 21.1 ms | 41.8 ms | 1.2× |  |
| `crdt` | Join time | 21.3 ms | 24.3 ms | 5.63 ms | 6.87 ms | 3.77× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.08× | Yjs |
| `crdt` | Encode time | 11.6 ms | 25.7 ms | 1.62 ms | 1.66 ms | 7.14× | Yjs |
| `crdt` | Decode time | 1.38 ms | 1.93 ms | 3.65 ms | 4.04 ms | 0.379× | Loro |
| `crdt` | Peak memory | 223 MiB | 223 MiB | 129 MiB | 129 MiB | 1.73× | Yjs |
| `notebook` | Load time | 30.6 ms | 37 ms | 37.8 ms | 53.2 ms | 0.81× |  |
| `notebook` | Join time | 15.3 ms | 17.3 ms | 9.57 ms | 17.4 ms | 1.6× |  |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 13.8 ms | 17.2 ms | 1.54 ms | 1.7 ms | 8.99× | Yjs |
| `notebook` | Decode time | 1.63 ms | 1.72 ms | 4.81 ms | 5.21 ms | 0.34× | Loro |
| `notebook` | Peak memory | 281 MiB | 281 MiB | 196 MiB | 196 MiB | 1.43× | Yjs |
| `wire` | Load time | 35.5 ms | 53 ms | 34.1 ms | 41.8 ms | 1.04× |  |
| `wire` | Join time | 22 ms | 25.2 ms | 10.2 ms | 12.9 ms | 2.15× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1.96 MiB | 1.89× |  |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 15.8 ms | 19.7 ms | 1.69 ms | 1.79 ms | 9.34× | Yjs |
| `wire` | Decode time | 1.54 ms | 1.99 ms | 5.35 ms | 7.97 ms | 0.288× | Loro |
| `wire` | Peak memory | 249 MiB | 249 MiB | 213 MiB | 213 MiB | 1.17× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.67 µs | 2.83 µs | 9.04 µs | 9.17 µs | 0.295× | Loro |
| `crdt` | Operation p95 | 3.21 µs | 7.12 µs | 11.6 µs | 12.9 µs | 0.276× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 7.71 µs | 8.25 µs | 9.17 µs | 9.25 µs | 0.841× | Loro |
| `crdt` | Delivery p95 | 9.42 µs | 17.5 µs | 12.5 µs | 16.1 µs | 0.751× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.06× | Yjs |
| `notebook` | Operation p50 | 3.83 µs | 3.92 µs | 9.17 µs | 9.42 µs | 0.418× | Loro |
| `notebook` | Operation p95 | 4.88 µs | 5.08 µs | 11.3 µs | 12.2 µs | 0.432× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 8.33 µs | 8.46 µs | 9.58 µs | 9.92 µs | 0.87× | Loro |
| `notebook` | Delivery p95 | 10.4 µs | 10.5 µs | 12.9 µs | 14 µs | 0.806× | Loro |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.07× | Yjs |
| `wire` | Operation p50 | 7.88 µs | 10.8 µs | 11 µs | 11.1 µs | 0.713× | Loro |
| `wire` | Operation p95 | 17.2 µs | 66.3 µs | 14.1 µs | 15.2 µs | 1.22× |  |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 274 µs | 373 µs | 310 µs | 315 µs | 0.885× |  |
| `wire` | Delivery p95 | 529 µs | 1.15 ms | 402 µs | 428 µs | 1.32× |  |
| `wire` | Bytes on the wire | 164 KiB | 164 KiB | 43.3 KiB | 43.3 KiB | 3.78× | Yjs |
| `wire` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |

## Typing, coalesced

The same 1,000 keystrokes written 20 at a time in one transaction (Yjs) or one commit (Loro), as a binding or a server that coalesces a burst does. An operation is one batch of 20.

Scenario `sequential-typing` with batch=20, ops=1000, round=20.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `crdt` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.32× | Yjs |
| `crdt` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3 KiB | 3 KiB | 3.32× | Yjs |
| `crdt` | Measured time | 1.87 ms | 1.89 ms | 4.93 ms | 5.58 ms | 0.38× | Loro |
| `crdt` | Operation p50 | 25.4 µs | 25.8 µs | 84.1 µs | 88.3 µs | 0.302× | Loro |
| `crdt` | Operation p95 | 34.5 µs | 37.8 µs | 111 µs | 154 µs | 0.31× | Loro |
| `crdt` | Delivery p50 | 9.17 µs | 10.1 µs | 9.96 µs | 10.6 µs | 0.921× |  |
| `crdt` | Delivery p95 | 15.8 µs | 18 µs | 18.9 µs | 29.5 µs | 0.835× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 3.3 ms | 4.51 ms | 5.27 ms | 6.38 ms | 0.626× | Loro |
| `notebook` | Operation p50 | 37.8 µs | 41.2 µs | 86 µs | 90.8 µs | 0.439× | Loro |
| `notebook` | Operation p95 | 109 µs | 114 µs | 114 µs | 255 µs | 0.958× |  |
| `notebook` | Delivery p50 | 11 µs | 18.9 µs | 11.7 µs | 12.3 µs | 0.943× |  |
| `notebook` | Delivery p95 | 48.2 µs | 77.3 µs | 21.6 µs | 40.8 µs | 2.23× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 22.2 ms | 26.7 ms | 34.4 ms | 43 ms | 0.646× | Loro |
| `wire` | Operation p50 | 45 µs | 48.9 µs | 94.9 µs | 102 µs | 0.475× | Loro |
| `wire` | Operation p95 | 140 µs | 198 µs | 279 µs | 296 µs | 0.501× | Loro |
| `wire` | Delivery p50 | 310 µs | 328 µs | 422 µs | 554 µs | 0.734× | Loro |
| `wire` | Delivery p95 | 801 µs | 1.01 ms | 1.1 ms | 1.31 ms | 0.725× |  |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 36.6 µs | 71.1 µs | 32 µs | 42.5 µs | 1.14× |  |
| `crdt` | Operation p95 | 102 µs | 112 µs | 51.3 µs | 64.7 µs | 1.99× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 47.8 µs | 69.5 µs | 49 µs | 57 µs | 0.976× |  |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 97.4 µs | 115 µs | 28.8 µs | 61 µs | 3.38× |  |
| `notebook` | Operation p95 | 162 µs | 233 µs | 47.8 µs | 139 µs | 3.39× |  |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 88 µs | 91.1 µs | 37.7 µs | 67.9 µs | 2.33× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 31.8 µs | 50.7 µs | 29 µs | 42.3 µs | 1.09× |  |
| `wire` | Operation p95 | 50.9 µs | 71.8 µs | 48.2 µs | 110 µs | 1.06× |  |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 333 µs | 410 µs | 468 µs | 636 µs | 0.71× |  |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 21.8 µs | 22.1 µs | 13.7 µs | 14.6 µs | 1.59× | Yjs |
| `crdt` | Operation p95 | 45.3 µs | 55.2 µs | 34.6 µs | 81.2 µs | 1.31× |  |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 33.8 µs | 34.4 µs | 10.2 µs | 11.1 µs | 3.31× | Yjs |
| `crdt` | Delivery p95 | 60 µs | 73.8 µs | 35 µs | 48.1 µs | 1.71× | Yjs |
| `crdt` | Document growth | 40.9 KiB | 40.9 KiB | 23.6 KiB | 23.6 KiB | 1.73× | Yjs |
| `notebook` | Operation p50 | 31.5 µs | 33.8 µs | 22.5 µs | 25.9 µs | 1.4× | Yjs |
| `notebook` | Operation p95 | 51.4 µs | 69 µs | 36.2 µs | 57.7 µs | 1.42× |  |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 30 µs | 32.5 µs | 13.4 µs | 16.2 µs | 2.23× | Yjs |
| `notebook` | Delivery p95 | 48.5 µs | 63.5 µs | 27.2 µs | 37.2 µs | 1.78× | Yjs |
| `notebook` | Document growth | 55 KiB | 55 KiB | 49.4 KiB | 49.4 KiB | 1.11× | Yjs |
| `wire` | Operation p50 | 42.3 µs | 43.3 µs | 31.1 µs | 32 µs | 1.36× | Yjs |
| `wire` | Operation p95 | 59.8 µs | 78 µs | 43.4 µs | 45.3 µs | 1.38× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 284 µs | 298 µs | 320 µs | 327 µs | 0.887× | Loro |
| `wire` | Delivery p95 | 349 µs | 489 µs | 418 µs | 425 µs | 0.836× |  |
| `wire` | Document growth | 54.7 KiB | 54.7 KiB | 49.4 KiB | 49.4 KiB | 1.11× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.92 µs | 4.08 µs | 5.58 µs | 5.88 µs | 0.702× | Loro |
| `crdt` | Operation p95 | 6.17 µs | 9.92 µs | 7.29 µs | 7.54 µs | 0.846× |  |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 23.2 µs | 24.5 µs | 10 µs | 11.1 µs | 2.32× | Yjs |
| `crdt` | Delivery p95 | 34.2 µs | 54.6 µs | 12.5 µs | 14.2 µs | 2.74× | Yjs |
| `crdt` | Document growth | -62 B | -62 B | -4.54e+04 B | -4.54e+04 B | 0.00137× | Yjs |
| `notebook` | Operation p50 | 6.58 µs | 7.62 µs | 4.96 µs | 5.54 µs | 1.33× | Yjs |
| `notebook` | Operation p95 | 8.88 µs | 10.4 µs | 6.96 µs | 8.75 µs | 1.28× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 16.9 µs | 19.5 µs | 7.83 µs | 9.62 µs | 2.16× | Yjs |
| `notebook` | Delivery p95 | 22.9 µs | 27.9 µs | 8.42 µs | 12.9 µs | 2.72× | Yjs |
| `notebook` | Document growth | 1.59 KiB | 1.59 KiB | 191 B | 191 B | 8.54× | Yjs |
| `wire` | Operation p50 | 8.92 µs | 9.88 µs | 8.42 µs | 9.17 µs | 1.06× |  |
| `wire` | Operation p95 | 14.6 µs | 15.9 µs | 19 µs | 23.7 µs | 0.768× |  |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 257 µs | 260 µs | 371 µs | 425 µs | 0.695× | Loro |
| `wire` | Delivery p95 | 337 µs | 395 µs | 851 µs | 1.05 ms | 0.395× | Loro |
| `wire` | Document growth | 1.64 KiB | 1.64 KiB | 191 B | 191 B | 8.8× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.67 µs | 5.33 µs | 23 µs | 23.4 µs | 0.116× | Loro |
| `crdt` | Operation p95 | 3.46 µs | 10.9 µs | 27.3 µs | 28.2 µs | 0.127× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 23.8 µs | 44.1 µs | 12.6 µs | 13 µs | 1.88× | Yjs |
| `crdt` | Delivery p95 | 27.8 µs | 92.6 µs | 15.5 µs | 16 µs | 1.79× | Yjs |
| `crdt` | Document growth | 1.56 KiB | 1.56 KiB | 3.49 KiB | 3.49 KiB | 0.447× | Loro |
| `notebook` | Operation p50 | 8.58 µs | 9.21 µs | 54.2 µs | 55.6 µs | 0.158× | Loro |
| `notebook` | Operation p95 | 14.9 µs | 22.3 µs | 73.3 µs | 125 µs | 0.203× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 17.7 µs | 19.2 µs | 17.8 µs | 18.5 µs | 0.998× |  |
| `notebook` | Delivery p95 | 27 µs | 45.5 µs | 29.7 µs | 48.4 µs | 0.912× |  |
| `notebook` | Document growth | 2.74 KiB | 2.74 KiB | 74.2 KiB | 74.2 KiB | 0.0369× | Loro |
| `wire` | Operation p50 | 11.9 µs | 13 µs | 78.2 µs | 85.8 µs | 0.152× | Loro |
| `wire` | Operation p95 | 16.1 µs | 19.8 µs | 132 µs | 274 µs | 0.122× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 257 µs | 269 µs | 406 µs | 479 µs | 0.633× | Loro |
| `wire` | Delivery p95 | 317 µs | 353 µs | 781 µs | 1.37 ms | 0.406× | Loro |
| `wire` | Document growth | 2.75 KiB | 2.75 KiB | 74.2 KiB | 74.2 KiB | 0.037× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 13.6 ms | 13.8 ms | 148 ms | 154 ms | 0.0919× | Loro |
| `crdt` | Operation p50 | 3.79 µs | 3.83 µs | 57.8 µs | 59.5 µs | 0.0656× | Loro |
| `crdt` | Operation p95 | 5.38 µs | 5.83 µs | 96.5 µs | 102 µs | 0.0557× | Loro |
| `crdt` | Delivery p50 | 8.75 µs | 8.79 µs | 94.7 µs | 97.3 µs | 0.0924× | Loro |
| `crdt` | Delivery p95 | 11.9 µs | 12.4 µs | 169 µs | 177 µs | 0.0702× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 16.3 ms | 17.4 ms | 172 ms | 213 ms | 0.0949× | Loro |
| `notebook` | Operation p50 | 6.12 µs | 6.21 µs | 63.6 µs | 66.6 µs | 0.0963× | Loro |
| `notebook` | Operation p95 | 8.04 µs | 11.8 µs | 118 µs | 212 µs | 0.0684× | Loro |
| `notebook` | Delivery p50 | 8.88 µs | 9 µs | 96.2 µs | 99.8 µs | 0.0923× | Loro |
| `notebook` | Delivery p95 | 12 µs | 15.1 µs | 187 µs | 303 µs | 0.0641× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 396 ms | 459 ms | 480 ms | 565 ms | 0.825× | Loro |
| `wire` | Operation p50 | 14.3 µs | 15 µs | 63.8 µs | 71.2 µs | 0.225× | Loro |
| `wire` | Operation p95 | 35.6 µs | 68.5 µs | 105 µs | 121 µs | 0.339× | Loro |
| `wire` | Delivery p50 | 298 µs | 312 µs | 415 µs | 464 µs | 0.719× | Loro |
| `wire` | Delivery p95 | 661 µs | 804 µs | 528 µs | 726 µs | 1.25× |  |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.23 ms | 2.47 ms | 15.6 ms | 16.1 ms | 0.143× | Loro |
| `crdt` | Delivery p50 | 93.4 µs | 106 µs | 135 µs | 137 µs | 0.693× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 3.41 ms | 3.81 ms | 16.5 ms | 16.8 ms | 0.206× | Loro |
| `notebook` | Delivery p50 | 93.8 µs | 116 µs | 112 µs | 134 µs | 0.841× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 5.74 ms | 7.83 ms | 19.6 ms | 24.6 ms | 0.294× | Loro |
| `wire` | Delivery p50 | 723 µs | 1.07 ms | 760 µs | 810 µs | 0.952× |  |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 141 ms | 164 ms | 13.6 s | 14.5 s | 0.0104× | Loro |
| `crdt` | Operation p50 | 3.79 µs | 3.88 µs | 434 µs | 517 µs | 0.00875× | Loro |
| `crdt` | Operation p95 | 5.25 µs | 9.54 µs | 868 µs | 935 µs | 0.00605× | Loro |
| `crdt` | Delivery p50 | 8.71 µs | 8.83 µs | 843 µs | 1 ms | 0.0103× | Loro |
| `crdt` | Delivery p95 | 12.2 µs | 21.9 µs | 1.7 ms | 1.81 ms | 0.00718× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 166 ms | 196 ms | 12.9 s | 13.5 s | 0.0128× | Loro |
| `notebook` | Operation p50 | 5.92 µs | 6.38 µs | 428 µs | 481 µs | 0.0138× | Loro |
| `notebook` | Operation p95 | 9.08 µs | 15 µs | 790 µs | 838 µs | 0.0115× | Loro |
| `notebook` | Delivery p50 | 8.46 µs | 9.12 µs | 830 µs | 931 µs | 0.0102× | Loro |
| `notebook` | Delivery p95 | 13.9 µs | 21.4 µs | 1.55 ms | 1.62 ms | 0.00895× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 2.76 s | 3.13 s | 18 s | 21.1 s | 0.153× | Loro |
| `wire` | Operation p50 | 8.17 µs | 8.83 µs | 452 µs | 501 µs | 0.0181× | Loro |
| `wire` | Operation p95 | 16 µs | 29.1 µs | 846 µs | 974 µs | 0.0189× | Loro |
| `wire` | Delivery p50 | 247 µs | 255 µs | 1.29 ms | 1.51 ms | 0.191× | Loro |
| `wire` | Delivery p95 | 357 µs | 585 µs | 2.31 ms | 2.91 ms | 0.155× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 787 KiB | 787 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 17 ms | 17.2 ms | 160 ms | 182 ms | 0.106× | Loro |
| `crdt` | Delivery p50 | 71 µs | 77.9 µs | 816 µs | 1.02 ms | 0.0871× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 788 KiB | 788 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 31.1 ms | 38.5 ms | 178 ms | 208 ms | 0.175× | Loro |
| `notebook` | Delivery p50 | 101 µs | 134 µs | 806 µs | 1.06 ms | 0.125× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 788 KiB | 788 KiB | 1.15 MiB | 1.15 MiB | 0.671× | Loro |
| `wire` | Measured time | 38.4 ms | 47.5 ms | 189 ms | 199 ms | 0.203× | Loro |
| `wire` | Delivery p50 | 498 µs | 751 µs | 1.35 ms | 1.53 ms | 0.37× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 2.77 ms | 3.7 ms | 971 µs | 1.26 ms | 2.85× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.4 KiB | 13.4 KiB | 14 KiB | 14 KiB | 0.956× |  |
| `notebook` | Catch-up time | 3.03 ms | 3.6 ms | 1000 µs | 1.19 ms | 3.03× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 13.9 KiB | 13.9 KiB | 14.7 KiB | 14.7 KiB | 0.947× |  |
| `wire` | Catch-up time | 5.12 ms | 5.42 ms | 2.78 ms | 15.9 ms | 1.84× |  |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.977× |  |
