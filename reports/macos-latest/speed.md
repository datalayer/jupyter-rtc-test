# Speed, single consumer: macos-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `d178db3`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `d178db3` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 8 min 14 s |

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

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 1.52 ms | 3 ms | 2.73 ms | 4.14 ms | 1.8× |  |
| `crdt` | Join time | 713 µs | 1.6 ms | 1.75 ms | 2.53 ms | 2.46× |  |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 199 µs | 417 µs | 3.46 ms | 3.96 ms | 17.4× | Yjs |
| `crdt` | Decode time | 423 µs | 781 µs | 296 µs | 438 µs | 0.699× |  |
| `notebook` | Load time | 4.57 ms | 14.9 ms | 9.47 ms | 12.6 ms | 2.07× |  |
| `notebook` | Join time | 1.57 ms | 2.41 ms | 2.78 ms | 6.27 ms | 1.77× |  |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 201 µs | 524 µs | 4.17 ms | 5.21 ms | 20.7× | Yjs |
| `notebook` | Decode time | 670 µs | 1.73 ms | 215 µs | 321 µs | 0.321× | Loro |
| `wire` | Load time | 5.41 ms | 7.04 ms | 3.8 ms | 7.9 ms | 0.702× |  |
| `wire` | Join time | 3.44 ms | 5.27 ms | 5.11 ms | 5.59 ms | 1.49× |  |
| `wire` | Join bytes | 100 KiB | 200 KiB | 191 KiB | 191 KiB | 1.91× |  |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 226 µs | 320 µs | 1.98 ms | 2.8 ms | 8.77× | Yjs |
| `wire` | Decode time | 703 µs | 1.35 ms | 212 µs | 335 µs | 0.302× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 48.1 ms | 60.8 ms | 28.5 ms | 36 ms | 0.593× |  |
| `crdt` | Join time | 8.5 ms | 22.4 ms | 24.3 ms | 28 ms | 2.85× |  |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.69 ms | 3.07 ms | 18.1 ms | 27.3 ms | 10.7× | Yjs |
| `crdt` | Decode time | 4.12 ms | 5.53 ms | 1.3 ms | 1.58 ms | 0.315× | Loro |
| `crdt` | Peak memory | 129 MiB | 129 MiB | 215 MiB | 215 MiB | 1.67× | Yjs |
| `notebook` | Load time | 43.9 ms | 46 ms | 50.7 ms | 72.2 ms | 1.15× |  |
| `notebook` | Join time | 8.49 ms | 12.4 ms | 23.8 ms | 45.1 ms | 2.81× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 2.43 ms | 3.17 ms | 25.2 ms | 28.2 ms | 10.4× | Yjs |
| `notebook` | Decode time | 5.75 ms | 8.71 ms | 1.43 ms | 1.5 ms | 0.249× | Loro |
| `notebook` | Peak memory | 195 MiB | 195 MiB | 273 MiB | 273 MiB | 1.4× | Yjs |
| `wire` | Load time | 48.8 ms | 56.9 ms | 41.4 ms | 50.8 ms | 0.849× |  |
| `wire` | Join time | 16.7 ms | 17.4 ms | 31.3 ms | 57.3 ms | 1.87× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 1.99 ms | 3.92 ms | 26.8 ms | 29.3 ms | 13.5× | Yjs |
| `wire` | Decode time | 8.36 ms | 9.97 ms | 1.25 ms | 1.74 ms | 0.149× | Loro |
| `wire` | Peak memory | 212 MiB | 212 MiB | 240 MiB | 240 MiB | 1.13× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 9.38 µs | 9.42 µs | 2.92 µs | 3.17 µs | 0.311× | Loro |
| `crdt` | Operation p95 | 26.6 µs | 28.1 µs | 9.46 µs | 9.54 µs | 0.355× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 9.58 µs | 9.79 µs | 11.7 µs | 12 µs | 1.22× | Yjs |
| `crdt` | Delivery p95 | 26.9 µs | 29.3 µs | 37.5 µs | 39.3 µs | 1.39× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 9.67 µs | 10 µs | 3.67 µs | 3.88 µs | 0.379× | Loro |
| `notebook` | Operation p95 | 29.5 µs | 30.5 µs | 12 µs | 12.8 µs | 0.407× | Loro |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 10.3 µs | 11 µs | 10.9 µs | 12.1 µs | 1.06× |  |
| `notebook` | Delivery p95 | 33 µs | 35 µs | 37.9 µs | 38.7 µs | 1.15× |  |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 13.2 µs | 14.1 µs | 8.08 µs | 8.71 µs | 0.612× | Loro |
| `wire` | Operation p95 | 44.5 µs | 47.3 µs | 35.4 µs | 38 µs | 0.797× |  |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 497 µs | 558 µs | 307 µs | 366 µs | 0.617× | Loro |
| `wire` | Delivery p95 | 1.27 ms | 1.29 ms | 800 µs | 820 µs | 0.631× | Loro |
| `wire` | Bytes on the wire | 43.3 KiB | 43.3 KiB | 164 KiB | 164 KiB | 3.78× | Yjs |
| `wire` | Document growth | 1006 B | 1006 B | 2.06 KiB | 2.07 KiB | 2.1× | Yjs |

## Typing, coalesced

The same 1,000 keystrokes written 20 at a time in one transaction (Yjs) or one commit (Loro), as a binding or a server that coalesces a burst does. An operation is one batch of 20.

Scenario `sequential-typing` with batch=20, ops=1000, round=20.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `crdt` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.32× | Yjs |
| `crdt` | Bytes on the wire | 3 KiB | 3 KiB | 9.96 KiB | 9.96 KiB | 3.32× | Yjs |
| `crdt` | Measured time | 5.62 ms | 6.92 ms | 1.77 ms | 6.36 ms | 0.314× |  |
| `crdt` | Operation p50 | 85.1 µs | 89.2 µs | 21.4 µs | 23 µs | 0.252× | Loro |
| `crdt` | Operation p95 | 180 µs | 312 µs | 32 µs | 268 µs | 0.178× |  |
| `crdt` | Delivery p50 | 10.3 µs | 10.6 µs | 9.17 µs | 10.1 µs | 0.891× |  |
| `crdt` | Delivery p95 | 39.8 µs | 47 µs | 19.8 µs | 58.4 µs | 0.498× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 5.55 ms | 8.57 ms | 2.53 ms | 2.84 ms | 0.455× | Loro |
| `notebook` | Operation p50 | 81 µs | 96.1 µs | 32.2 µs | 35.4 µs | 0.398× | Loro |
| `notebook` | Operation p95 | 127 µs | 284 µs | 73.8 µs | 102 µs | 0.579× |  |
| `notebook` | Delivery p50 | 10.8 µs | 14 µs | 9.04 µs | 10.2 µs | 0.835× | Loro |
| `notebook` | Delivery p95 | 23.3 µs | 50.9 µs | 31.5 µs | 34.1 µs | 1.35× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 35.3 ms | 57.8 ms | 17 ms | 23.2 ms | 0.481× | Loro |
| `wire` | Operation p50 | 92.5 µs | 117 µs | 35.1 µs | 35.8 µs | 0.379× | Loro |
| `wire` | Operation p95 | 306 µs | 416 µs | 55.1 µs | 145 µs | 0.18× |  |
| `wire` | Delivery p50 | 439 µs | 1.03 ms | 293 µs | 305 µs | 0.668× | Loro |
| `wire` | Delivery p95 | 1.23 ms | 1.58 ms | 391 µs | 932 µs | 0.318× |  |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 51.6 µs | 55.2 µs | 92.8 µs | 96.3 µs | 1.8× | Yjs |
| `crdt` | Operation p95 | 106 µs | 157 µs | 170 µs | 179 µs | 1.61× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 59.6 µs | 64.6 µs | 76.8 µs | 80.8 µs | 1.29× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 64.5 µs | 70.8 µs | 112 µs | 129 µs | 1.74× | Yjs |
| `notebook` | Operation p95 | 139 µs | 168 µs | 198 µs | 223 µs | 1.42× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 67.3 µs | 69.3 µs | 86.5 µs | 89 µs | 1.28× |  |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 55.3 µs | 61.2 µs | 92.9 µs | 127 µs | 1.68× | Yjs |
| `wire` | Operation p95 | 128 µs | 148 µs | 168 µs | 199 µs | 1.31× |  |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 901 µs | 986 µs | 761 µs | 926 µs | 0.845× |  |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 13.9 µs | 15.5 µs | 21.6 µs | 22.8 µs | 1.55× | Yjs |
| `crdt` | Operation p95 | 27 µs | 63.8 µs | 96.2 µs | 114 µs | 3.57× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 10.2 µs | 11.3 µs | 36.6 µs | 38.3 µs | 3.57× | Yjs |
| `crdt` | Delivery p95 | 23.5 µs | 47 µs | 148 µs | 176 µs | 6.31× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 24.6 µs | 25 µs | 32.6 µs | 34.3 µs | 1.33× | Yjs |
| `notebook` | Operation p95 | 76.9 µs | 156 µs | 93.6 µs | 151 µs | 1.22× |  |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 15.1 µs | 15.4 µs | 31.3 µs | 33.2 µs | 2.07× | Yjs |
| `notebook` | Delivery p95 | 47.9 µs | 89.5 µs | 91 µs | 144 µs | 1.9× |  |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 42.5 µs | 54.5 µs | 57.3 µs | 105 µs | 1.35× | Yjs |
| `wire` | Operation p95 | 159 µs | 204 µs | 200 µs | 261 µs | 1.25× |  |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 563 µs | 659 µs | 505 µs | 846 µs | 0.897× |  |
| `wire` | Delivery p95 | 1.45 ms | 1.71 ms | 1.03 ms | 1.39 ms | 0.708× |  |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.46 µs | 7 µs | 4.29 µs | 4.42 µs | 0.665× | Loro |
| `crdt` | Operation p95 | 8.96 µs | 9.75 µs | 11.9 µs | 14.1 µs | 1.33× |  |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 9.88 µs | 10.8 µs | 25.4 µs | 25.8 µs | 2.57× | Yjs |
| `crdt` | Delivery p95 | 12.6 µs | 14.9 µs | 74.6 µs | 79.6 µs | 5.93× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 6.58 µs | 7.33 µs | 14.6 µs | 19.2 µs | 2.22× | Yjs |
| `notebook` | Operation p95 | 9.42 µs | 22.8 µs | 30 µs | 51.5 µs | 3.19× |  |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 10.3 µs | 11.2 µs | 16.5 µs | 19.3 µs | 1.61× | Yjs |
| `notebook` | Delivery p95 | 14.5 µs | 40.3 µs | 37.2 µs | 83.8 µs | 2.58× |  |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 14.3 µs | 15.4 µs | 26.6 µs | 39.2 µs | 1.86× | Yjs |
| `wire` | Operation p95 | 52.3 µs | 63.2 µs | 117 µs | 120 µs | 2.23× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 1 ms | 1.13 ms | 472 µs | 643 µs | 0.47× | Loro |
| `wire` | Delivery p95 | 2.26 ms | 3.16 ms | 960 µs | 1.12 ms | 0.425× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 24.5 µs | 26.5 µs | 3.54 µs | 4.12 µs | 0.145× | Loro |
| `crdt` | Operation p95 | 35.5 µs | 99.8 µs | 10.8 µs | 12.5 µs | 0.303× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 13.1 µs | 14.7 µs | 31.1 µs | 36 µs | 2.37× | Yjs |
| `crdt` | Delivery p95 | 19.2 µs | 50.9 µs | 91.2 µs | 126 µs | 4.74× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 58 µs | 61 µs | 9.08 µs | 12.8 µs | 0.157× | Loro |
| `notebook` | Operation p95 | 190 µs | 212 µs | 27.2 µs | 127 µs | 0.143× |  |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 18.1 µs | 19.2 µs | 14.4 µs | 20.7 µs | 0.795× |  |
| `notebook` | Delivery p95 | 68.5 µs | 76.6 µs | 49 µs | 161 µs | 0.715× |  |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 97.6 µs | 113 µs | 18.1 µs | 49.1 µs | 0.185× | Loro |
| `wire` | Operation p95 | 304 µs | 334 µs | 77.7 µs | 91.6 µs | 0.256× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 741 µs | 872 µs | 342 µs | 712 µs | 0.462× |  |
| `wire` | Delivery p95 | 1.62 ms | 2.12 ms | 886 µs | 988 µs | 0.547× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.64 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 175 ms | 189 ms | 18 ms | 29.4 ms | 0.103× | Loro |
| `crdt` | Operation p50 | 66.8 µs | 71.8 µs | 3.67 µs | 4.42 µs | 0.0549× | Loro |
| `crdt` | Operation p95 | 139 µs | 188 µs | 13.1 µs | 19.2 µs | 0.0942× | Loro |
| `crdt` | Delivery p50 | 107 µs | 116 µs | 8.04 µs | 9.71 µs | 0.0754× | Loro |
| `crdt` | Delivery p95 | 217 µs | 270 µs | 29.4 µs | 36.6 µs | 0.135× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 206 ms | 278 ms | 21 ms | 24.2 ms | 0.102× | Loro |
| `notebook` | Operation p50 | 72.9 µs | 93.2 µs | 5.75 µs | 6.29 µs | 0.0789× | Loro |
| `notebook` | Operation p95 | 203 µs | 258 µs | 19 µs | 25.7 µs | 0.0936× | Loro |
| `notebook` | Delivery p50 | 108 µs | 140 µs | 8.21 µs | 8.71 µs | 0.0761× | Loro |
| `notebook` | Delivery p95 | 303 µs | 380 µs | 28.4 µs | 30.9 µs | 0.0938× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 828 ms | 931 ms | 456 ms | 701 ms | 0.551× | Loro |
| `wire` | Operation p50 | 85.8 µs | 89.9 µs | 14.4 µs | 19.9 µs | 0.168× | Loro |
| `wire` | Operation p95 | 216 µs | 246 µs | 57.3 µs | 92.5 µs | 0.265× | Loro |
| `wire` | Delivery p50 | 619 µs | 654 µs | 380 µs | 445 µs | 0.615× | Loro |
| `wire` | Delivery p95 | 1.4 ms | 1.57 ms | 745 µs | 1.02 ms | 0.534× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 18.5 ms | 27.5 ms | 1.93 ms | 2.14 ms | 0.104× | Loro |
| `crdt` | Delivery p50 | 138 µs | 147 µs | 117 µs | 136 µs | 0.851× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 19.7 ms | 24.7 ms | 4.22 ms | 5.68 ms | 0.214× | Loro |
| `notebook` | Delivery p50 | 153 µs | 211 µs | 113 µs | 123 µs | 0.741× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 27.7 ms | 38.6 ms | 7.68 ms | 8.13 ms | 0.278× | Loro |
| `wire` | Delivery p50 | 1.05 ms | 1.62 ms | 988 µs | 1.41 ms | 0.937× |  |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 16.6 s | 17.7 s | 151 ms | 185 ms | 0.00911× | Loro |
| `crdt` | Operation p50 | 538 µs | 576 µs | 3.62 µs | 3.71 µs | 0.00674× | Loro |
| `crdt` | Operation p95 | 1.19 ms | 1.4 ms | 8.46 µs | 14 µs | 0.00708× | Loro |
| `crdt` | Delivery p50 | 1.05 ms | 1.09 ms | 7.83 µs | 8 µs | 0.00746× | Loro |
| `crdt` | Delivery p95 | 2.23 ms | 2.62 ms | 24.1 µs | 30.3 µs | 0.0108× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 16 s | 20.1 s | 173 ms | 177 ms | 0.0108× | Loro |
| `notebook` | Operation p50 | 497 µs | 622 µs | 5.88 µs | 6 µs | 0.0118× | Loro |
| `notebook` | Operation p95 | 1.1 ms | 1.56 ms | 9.29 µs | 10.3 µs | 0.00847× | Loro |
| `notebook` | Delivery p50 | 938 µs | 1.2 ms | 8.17 µs | 8.29 µs | 0.00871× | Loro |
| `notebook` | Delivery p95 | 2.12 ms | 2.88 ms | 13 µs | 14 µs | 0.00614× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 21.4 s | 21.7 s | 4.78 s | 5.53 s | 0.223× | Loro |
| `wire` | Operation p50 | 488 µs | 518 µs | 14.7 µs | 18 µs | 0.0301× | Loro |
| `wire` | Operation p95 | 940 µs | 977 µs | 57.9 µs | 63.6 µs | 0.0616× | Loro |
| `wire` | Delivery p50 | 1.59 ms | 1.61 ms | 385 µs | 478 µs | 0.243× | Loro |
| `wire` | Delivery p95 | 2.8 ms | 2.89 ms | 811 µs | 874 µs | 0.289× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 235 ms | 259 ms | 24.4 ms | 40.8 ms | 0.104× | Loro |
| `crdt` | Delivery p50 | 1.14 ms | 1.31 ms | 183 µs | 256 µs | 0.161× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 241 ms | 265 ms | 44.8 ms | 46.7 ms | 0.186× | Loro |
| `notebook` | Delivery p50 | 1.16 ms | 1.23 ms | 178 µs | 211 µs | 0.153× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 276 ms | 314 ms | 58.7 ms | 78.1 ms | 0.213× | Loro |
| `wire` | Delivery p50 | 1.91 ms | 2.46 ms | 1 ms | 1.14 ms | 0.524× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.36 ms | 1.55 ms | 4.83 ms | 6.67 ms | 3.55× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.74 ms | 2.45 ms | 4.69 ms | 4.8 ms | 2.7× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 4.39 ms | 5.88 ms | 7.2 ms | 7.63 ms | 1.64× |  |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
