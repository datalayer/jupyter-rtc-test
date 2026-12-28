# Speed, single consumer: macos-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `3675aa0`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `3675aa0` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 8 min 19 s |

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
| `crdt` | Load time | 3.51 ms | 3.97 ms | 1.71 ms | 4.88 ms | 2.05× |  |
| `crdt` | Join time | 1.82 ms | 4.78 ms | 1.46 ms | 1.96 ms | 1.25× |  |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 3.34 ms | 6.93 ms | 203 µs | 354 µs | 16.4× | Yjs |
| `crdt` | Decode time | 377 µs | 510 µs | 437 µs | 2.4 ms | 0.864× |  |
| `notebook` | Load time | 5.52 ms | 12.2 ms | 3.51 ms | 9.23 ms | 1.58× |  |
| `notebook` | Join time | 2.31 ms | 5.37 ms | 3.37 ms | 4.19 ms | 0.686× |  |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.06 ms | 3.57 ms | 259 µs | 619 µs | 7.95× | Yjs |
| `notebook` | Decode time | 212 µs | 387 µs | 798 µs | 3.42 ms | 0.266× | Loro |
| `wire` | Load time | 4.67 ms | 9.38 ms | 8.37 ms | 10.4 ms | 0.558× |  |
| `wire` | Join time | 4.99 ms | 10 ms | 4.82 ms | 5.95 ms | 1.04× |  |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 4.3 ms | 7.08 ms | 208 µs | 233 µs | 20.6× | Yjs |
| `wire` | Decode time | 333 µs | 338 µs | 745 µs | 1.66 ms | 0.447× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 43.5 ms | 79.3 ms | 31.9 ms | 43.2 ms | 1.36× |  |
| `crdt` | Join time | 29 ms | 34.8 ms | 5.43 ms | 7.94 ms | 5.33× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 14.9 ms | 29 ms | 2.68 ms | 3.17 ms | 5.55× | Yjs |
| `crdt` | Decode time | 1.95 ms | 4.51 ms | 3.59 ms | 7.06 ms | 0.543× |  |
| `crdt` | Peak memory | 215 MiB | 215 MiB | 129 MiB | 129 MiB | 1.66× | Yjs |
| `notebook` | Load time | 47.6 ms | 58 ms | 43 ms | 57.8 ms | 1.11× |  |
| `notebook` | Join time | 31.1 ms | 32.4 ms | 13.7 ms | 19.9 ms | 2.27× |  |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 16.8 ms | 21.4 ms | 1.68 ms | 4.47 ms | 10× | Yjs |
| `notebook` | Decode time | 1.95 ms | 2.31 ms | 6.09 ms | 14.6 ms | 0.32× | Loro |
| `notebook` | Peak memory | 275 MiB | 275 MiB | 196 MiB | 196 MiB | 1.41× | Yjs |
| `wire` | Load time | 52.9 ms | 122 ms | 48.9 ms | 86.2 ms | 1.08× |  |
| `wire` | Join time | 33.3 ms | 43.1 ms | 22.2 ms | 28.6 ms | 1.49× |  |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1.96 MiB | 1.89× |  |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 29.3 ms | 40.9 ms | 1.87 ms | 3.9 ms | 15.6× | Yjs |
| `wire` | Decode time | 1.43 ms | 1.75 ms | 6.81 ms | 7.75 ms | 0.21× | Loro |
| `wire` | Peak memory | 246 MiB | 246 MiB | 214 MiB | 214 MiB | 1.15× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.83 µs | 2.83 µs | 8.75 µs | 9.54 µs | 0.324× | Loro |
| `crdt` | Operation p95 | 9.33 µs | 9.71 µs | 26.5 µs | 30.7 µs | 0.352× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 10.8 µs | 11.4 µs | 8.75 µs | 9.96 µs | 1.23× | Yjs |
| `crdt` | Delivery p95 | 33.7 µs | 36.2 µs | 27.7 µs | 33.1 µs | 1.22× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 3.54 µs | 3.58 µs | 9.71 µs | 9.88 µs | 0.365× | Loro |
| `notebook` | Operation p95 | 11.8 µs | 13.9 µs | 34.8 µs | 42 µs | 0.339× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11.1 µs | 11.9 µs | 10.2 µs | 10.4 µs | 1.09× |  |
| `notebook` | Delivery p95 | 39.5 µs | 41.2 µs | 35.8 µs | 41.5 µs | 1.11× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 22.5 µs | 26 µs | 13.6 µs | 13.8 µs | 1.66× |  |
| `wire` | Operation p95 | 53.2 µs | 57 µs | 50 µs | 54.4 µs | 1.07× |  |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 629 µs | 686 µs | 530 µs | 558 µs | 1.19× |  |
| `wire` | Delivery p95 | 1.26 ms | 1.59 ms | 1.56 ms | 1.86 ms | 0.81× |  |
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
| `crdt` | Measured time | 3.63 ms | 6.25 ms | 5.56 ms | 8.85 ms | 0.653× |  |
| `crdt` | Operation p50 | 25.9 µs | 56.5 µs | 81.7 µs | 90.1 µs | 0.317× | Loro |
| `crdt` | Operation p95 | 110 µs | 143 µs | 106 µs | 278 µs | 1.04× |  |
| `crdt` | Delivery p50 | 12.5 µs | 30.3 µs | 10.4 µs | 11.2 µs | 1.2× |  |
| `crdt` | Delivery p95 | 58.5 µs | 103 µs | 27.7 µs | 71.6 µs | 2.11× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.17 ms | 7.41 ms | 6.44 ms | 9.21 ms | 0.337× |  |
| `notebook` | Operation p50 | 26.7 µs | 80.3 µs | 84.3 µs | 85.3 µs | 0.317× |  |
| `notebook` | Operation p95 | 41.3 µs | 285 µs | 248 µs | 345 µs | 0.167× |  |
| `notebook` | Delivery p50 | 8.42 µs | 32.2 µs | 11.3 µs | 13.5 µs | 0.745× |  |
| `notebook` | Delivery p95 | 17.9 µs | 83.2 µs | 58 µs | 77.1 µs | 0.309× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 31.8 ms | 38.2 ms | 54 ms | 70.1 ms | 0.589× | Loro |
| `wire` | Operation p50 | 57 µs | 101 µs | 98 µs | 111 µs | 0.581× |  |
| `wire` | Operation p95 | 148 µs | 176 µs | 366 µs | 496 µs | 0.404× | Loro |
| `wire` | Delivery p50 | 605 µs | 697 µs | 845 µs | 953 µs | 0.716× |  |
| `wire` | Delivery p95 | 946 µs | 1.13 ms | 1.4 ms | 2.38 ms | 0.675× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 94 µs | 105 µs | 50.4 µs | 51.6 µs | 1.87× | Yjs |
| `crdt` | Operation p95 | 171 µs | 226 µs | 118 µs | 131 µs | 1.44× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 82.6 µs | 92.9 µs | 64 µs | 65.8 µs | 1.29× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 94.8 µs | 101 µs | 52.8 µs | 75.8 µs | 1.8× | Yjs |
| `notebook` | Operation p95 | 186 µs | 221 µs | 122 µs | 158 µs | 1.52× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 79.4 µs | 80.3 µs | 68.5 µs | 73.2 µs | 1.16× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 91.8 µs | 105 µs | 49 µs | 61.2 µs | 1.88× | Yjs |
| `wire` | Operation p95 | 198 µs | 224 µs | 118 µs | 294 µs | 1.69× |  |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 711 µs | 818 µs | 704 µs | 1.28 ms | 1.01× |  |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 19.9 µs | 21.1 µs | 13.7 µs | 20.5 µs | 1.45× |  |
| `crdt` | Operation p95 | 81.3 µs | 118 µs | 44.9 µs | 72.5 µs | 1.81× |  |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 34 µs | 36.3 µs | 10.2 µs | 17.2 µs | 3.32× | Yjs |
| `crdt` | Delivery p95 | 129 µs | 144 µs | 35.8 µs | 63.7 µs | 3.61× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 35.5 µs | 41.2 µs | 23.7 µs | 27.2 µs | 1.5× | Yjs |
| `notebook` | Operation p95 | 140 µs | 179 µs | 54.1 µs | 103 µs | 2.59× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 33.3 µs | 39.7 µs | 14.7 µs | 15.9 µs | 2.26× | Yjs |
| `notebook` | Delivery p95 | 133 µs | 196 µs | 46.2 µs | 62.4 µs | 2.87× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 99 µs | 165 µs | 46.2 µs | 62 µs | 2.14× | Yjs |
| `wire` | Operation p95 | 275 µs | 317 µs | 173 µs | 183 µs | 1.58× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 756 µs | 824 µs | 514 µs | 756 µs | 1.47× |  |
| `wire` | Delivery p95 | 1.2 ms | 1.65 ms | 1.39 ms | 1.42 ms | 0.863× |  |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.75 µs | 6.42 µs | 6.04 µs | 16.2 µs | 0.621× |  |
| `crdt` | Operation p95 | 12.1 µs | 20.2 µs | 18.2 µs | 27.7 µs | 0.662× |  |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 24 µs | 38.8 µs | 11.7 µs | 30.7 µs | 2.06× |  |
| `crdt` | Delivery p95 | 76.5 µs | 150 µs | 35.8 µs | 66.8 µs | 2.14× |  |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 6.38 µs | 17.9 µs | 6.88 µs | 7.04 µs | 0.927× |  |
| `notebook` | Operation p95 | 12.8 µs | 34.8 µs | 19.2 µs | 20.9 µs | 0.665× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 15.8 µs | 47.5 µs | 11.1 µs | 11.7 µs | 1.42× | Yjs |
| `notebook` | Delivery p95 | 30.7 µs | 99.1 µs | 33.8 µs | 36.1 µs | 0.909× |  |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 26.7 µs | 33.3 µs | 10.1 µs | 12.6 µs | 2.65× | Yjs |
| `wire` | Operation p95 | 77.1 µs | 78.9 µs | 43.5 µs | 51.6 µs | 1.77× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 605 µs | 631 µs | 432 µs | 576 µs | 1.4× |  |
| `wire` | Delivery p95 | 1.08 ms | 1.25 ms | 1.48 ms | 1.61 ms | 0.728× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 4.04 µs | 9.17 µs | 28.3 µs | 29.2 µs | 0.143× | Loro |
| `crdt` | Operation p95 | 16.6 µs | 16.8 µs | 112 µs | 139 µs | 0.148× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 34.7 µs | 86.5 µs | 15.9 µs | 17.1 µs | 2.18× | Yjs |
| `crdt` | Delivery p95 | 121 µs | 162 µs | 71.2 µs | 81 µs | 1.7× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 8.38 µs | 8.67 µs | 63.5 µs | 78.3 µs | 0.132× | Loro |
| `notebook` | Operation p95 | 24.3 µs | 45.7 µs | 218 µs | 243 µs | 0.112× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 16.8 µs | 17.4 µs | 21.6 µs | 29.3 µs | 0.775× | Loro |
| `notebook` | Delivery p95 | 61.8 µs | 95.2 µs | 87 µs | 110 µs | 0.71× |  |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 37.6 µs | 50.5 µs | 108 µs | 138 µs | 0.35× | Loro |
| `wire` | Operation p95 | 99 µs | 101 µs | 364 µs | 396 µs | 0.272× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 691 µs | 730 µs | 870 µs | 1.08 ms | 0.794× |  |
| `wire` | Delivery p95 | 1.16 ms | 1.26 ms | 1.96 ms | 2.38 ms | 0.595× | Loro |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 24.8 ms | 33.6 ms | 229 ms | 237 ms | 0.108× | Loro |
| `crdt` | Operation p50 | 3.83 µs | 4.67 µs | 74.2 µs | 75.6 µs | 0.0516× | Loro |
| `crdt` | Operation p95 | 20.6 µs | 30.8 µs | 232 µs | 238 µs | 0.0888× | Loro |
| `crdt` | Delivery p50 | 8.21 µs | 10.1 µs | 110 µs | 118 µs | 0.0746× | Loro |
| `crdt` | Delivery p95 | 36.9 µs | 58.5 µs | 345 µs | 366 µs | 0.107× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 26.7 ms | 32.7 ms | 212 ms | 219 ms | 0.126× | Loro |
| `notebook` | Operation p50 | 5.79 µs | 6.58 µs | 71.7 µs | 74.8 µs | 0.0808× | Loro |
| `notebook` | Operation p95 | 25.8 µs | 33.7 µs | 207 µs | 238 µs | 0.125× | Loro |
| `notebook` | Delivery p50 | 8.67 µs | 9.58 µs | 108 µs | 117 µs | 0.0804× | Loro |
| `notebook` | Delivery p95 | 35.2 µs | 44.2 µs | 296 µs | 371 µs | 0.119× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 674 ms | 750 ms | 901 ms | 968 ms | 0.748× | Loro |
| `wire` | Operation p50 | 30.3 µs | 34.2 µs | 95 µs | 97.2 µs | 0.319× | Loro |
| `wire` | Operation p95 | 86.7 µs | 94.1 µs | 242 µs | 252 µs | 0.358× | Loro |
| `wire` | Delivery p50 | 574 µs | 599 µs | 670 µs | 694 µs | 0.857× |  |
| `wire` | Delivery p95 | 1.03 ms | 1.06 ms | 1.38 ms | 1.55 ms | 0.746× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 1.94 ms | 3.99 ms | 19.5 ms | 33.6 ms | 0.0992× | Loro |
| `crdt` | Delivery p50 | 129 µs | 172 µs | 122 µs | 146 µs | 1.06× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 5.16 ms | 8.67 ms | 23.7 ms | 29.7 ms | 0.217× | Loro |
| `notebook` | Delivery p50 | 140 µs | 348 µs | 139 µs | 301 µs | 1.01× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 4.84 ms | 7.72 ms | 24.4 ms | 30.3 ms | 0.199× | Loro |
| `wire` | Delivery p50 | 736 µs | 1.01 ms | 916 µs | 1.81 ms | 0.803× |  |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 323 ms | 381 ms | 15.5 s | 16.1 s | 0.0208× | Loro |
| `crdt` | Operation p50 | 5.08 µs | 5.79 µs | 499 µs | 515 µs | 0.0102× | Loro |
| `crdt` | Operation p95 | 29.3 µs | 32 µs | 1.16 ms | 1.3 ms | 0.0252× | Loro |
| `crdt` | Delivery p50 | 10.2 µs | 11 µs | 959 µs | 998 µs | 0.0106× | Loro |
| `crdt` | Delivery p95 | 56.1 µs | 62.5 µs | 2.16 ms | 2.43 ms | 0.0259× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 151 ms | 195 ms | 14.7 s | 17.7 s | 0.0103× | Loro |
| `notebook` | Operation p50 | 5.42 µs | 5.54 µs | 482 µs | 509 µs | 0.0112× | Loro |
| `notebook` | Operation p95 | 8.62 µs | 19.8 µs | 947 µs | 1.52 ms | 0.00911× | Loro |
| `notebook` | Delivery p50 | 7.88 µs | 8.04 µs | 912 µs | 972 µs | 0.00864× | Loro |
| `notebook` | Delivery p95 | 11.9 µs | 29.5 µs | 1.81 ms | 2.88 ms | 0.00659× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 6.37 s | 6.78 s | 20.9 s | 22.1 s | 0.305× | Loro |
| `wire` | Operation p50 | 25.2 µs | 29.4 µs | 488 µs | 524 µs | 0.0516× | Loro |
| `wire` | Operation p95 | 65.8 µs | 75.8 µs | 924 µs | 1.21 ms | 0.0712× | Loro |
| `wire` | Delivery p50 | 578 µs | 611 µs | 1.51 ms | 1.61 ms | 0.382× | Loro |
| `wire` | Delivery p95 | 949 µs | 1 ms | 2.93 ms | 3.69 ms | 0.324× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 17.1 ms | 18.1 ms | 183 ms | 213 ms | 0.0931× | Loro |
| `crdt` | Delivery p50 | 144 µs | 160 µs | 938 µs | 1.04 ms | 0.154× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 28 ms | 28.4 ms | 197 ms | 233 ms | 0.142× | Loro |
| `notebook` | Delivery p50 | 115 µs | 117 µs | 896 µs | 1.09 ms | 0.128× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 40.4 ms | 43.4 ms | 207 ms | 214 ms | 0.195× | Loro |
| `wire` | Delivery p50 | 699 µs | 807 µs | 1.66 ms | 1.85 ms | 0.422× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 4.09 ms | 9.75 ms | 2.48 ms | 2.78 ms | 1.65× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 4.97 ms | 7.25 ms | 1.07 ms | 1.2 ms | 4.64× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 6.67 ms | 6.86 ms | 3.15 ms | 5.59 ms | 2.12× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.391× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
