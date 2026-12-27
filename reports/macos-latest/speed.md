# Speed, single consumer: macos-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `c66c33f`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `c66c33f` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 1.1.2 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 7 min 8 s |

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
| `crdt` | Load time | 1.54 ms | 3.46 ms | 4.82 ms | 7.14 ms | 3.12× | Yjs |
| `crdt` | Join time | 585 µs | 1.39 ms | 1.94 ms | 4.67 ms | 3.32× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 164 µs | 311 µs | 2.37 ms | 4.31 ms | 14.4× | Yjs |
| `crdt` | Decode time | 306 µs | 461 µs | 234 µs | 364 µs | 0.766× |  |
| `notebook` | Load time | 3.26 ms | 6.48 ms | 3.61 ms | 7.04 ms | 1.11× |  |
| `notebook` | Join time | 992 µs | 1.66 ms | 1.71 ms | 1.96 ms | 1.72× |  |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 193 µs | 299 µs | 2.22 ms | 2.73 ms | 11.5× | Yjs |
| `notebook` | Decode time | 666 µs | 1.2 ms | 212 µs | 303 µs | 0.318× | Loro |
| `wire` | Load time | 3.2 ms | 5.01 ms | 6.12 ms | 14.2 ms | 1.91× |  |
| `wire` | Join time | 2.88 ms | 6.41 ms | 5.63 ms | 8.06 ms | 1.95× |  |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 379 µs | 506 µs | 2.05 ms | 4.25 ms | 5.4× | Yjs |
| `wire` | Decode time | 1.33 ms | 1.63 ms | 190 µs | 267 µs | 0.143× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 23.4 ms | 27.3 ms | 38.2 ms | 52.9 ms | 1.63× |  |
| `crdt` | Join time | 7.24 ms | 13.9 ms | 30.8 ms | 39.6 ms | 4.26× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.74 ms | 2.9 ms | 19.2 ms | 30.1 ms | 11× | Yjs |
| `crdt` | Decode time | 3 ms | 3.37 ms | 1.07 ms | 2.14 ms | 0.358× | Loro |
| `crdt` | Peak memory | 128 MiB | 128 MiB | 213 MiB | 213 MiB | 1.67× | Yjs |
| `notebook` | Load time | 44.1 ms | 57.5 ms | 59.2 ms | 64.9 ms | 1.34× |  |
| `notebook` | Join time | 8.93 ms | 10.1 ms | 34.1 ms | 54.5 ms | 3.82× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 1.81 ms | 2.69 ms | 29.6 ms | 37.2 ms | 16.3× | Yjs |
| `notebook` | Decode time | 6.58 ms | 8.35 ms | 4.34 ms | 8.02 ms | 0.66× |  |
| `notebook` | Peak memory | 195 MiB | 195 MiB | 272 MiB | 272 MiB | 1.4× | Yjs |
| `wire` | Load time | 46.5 ms | 81.6 ms | 46.8 ms | 58.2 ms | 1.01× |  |
| `wire` | Join time | 15.8 ms | 18.3 ms | 30.3 ms | 37.9 ms | 1.92× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 1.68 ms | 1.95 ms | 23.1 ms | 25.4 ms | 13.8× | Yjs |
| `wire` | Decode time | 6.61 ms | 10.3 ms | 1.65 ms | 3.59 ms | 0.25× | Loro |
| `wire` | Peak memory | 212 MiB | 212 MiB | 241 MiB | 241 MiB | 1.14× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 8.71 µs | 9.08 µs | 2.67 µs | 3.42 µs | 0.306× | Loro |
| `crdt` | Operation p95 | 26.1 µs | 29.7 µs | 3.38 µs | 12.2 µs | 0.129× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 8.67 µs | 9.42 µs | 9.79 µs | 11.9 µs | 1.13× | Yjs |
| `crdt` | Delivery p95 | 24 µs | 29.3 µs | 13.1 µs | 35.8 µs | 0.548× |  |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 9.46 µs | 9.88 µs | 3.5 µs | 3.54 µs | 0.37× | Loro |
| `notebook` | Operation p95 | 14.9 µs | 35 µs | 4.92 µs | 5.83 µs | 0.331× | Loro |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 9.88 µs | 10.7 µs | 10.2 µs | 10.5 µs | 1.04× |  |
| `notebook` | Delivery p95 | 21.6 µs | 41.2 µs | 15.5 µs | 16.3 µs | 0.717× | Loro |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 15 µs | 16.6 µs | 8.71 µs | 10.1 µs | 0.579× | Loro |
| `wire` | Operation p95 | 52.3 µs | 55 µs | 25.8 µs | 39.8 µs | 0.493× | Loro |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 546 µs | 786 µs | 259 µs | 305 µs | 0.475× | Loro |
| `wire` | Delivery p95 | 1.19 ms | 1.36 ms | 592 µs | 668 µs | 0.495× | Loro |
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
| `crdt` | Measured time | 5.34 ms | 12.9 ms | 1.76 ms | 4.33 ms | 0.328× | Loro |
| `crdt` | Operation p50 | 92 µs | 252 µs | 20.9 µs | 56 µs | 0.227× | Loro |
| `crdt` | Operation p95 | 109 µs | 282 µs | 36.5 µs | 90.9 µs | 0.335× | Loro |
| `crdt` | Delivery p50 | 10.4 µs | 29.1 µs | 9.33 µs | 27.9 µs | 0.896× |  |
| `crdt` | Delivery p95 | 17.5 µs | 43.5 µs | 16.6 µs | 67.8 µs | 0.95× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 4.78 ms | 12.3 ms | 2.01 ms | 5.09 ms | 0.421× |  |
| `notebook` | Operation p50 | 80.6 µs | 193 µs | 29 µs | 84.5 µs | 0.36× |  |
| `notebook` | Operation p95 | 103 µs | 401 µs | 39.7 µs | 152 µs | 0.386× |  |
| `notebook` | Delivery p50 | 10.2 µs | 23.2 µs | 7.75 µs | 27.3 µs | 0.762× |  |
| `notebook` | Delivery p95 | 16.1 µs | 90.6 µs | 14.1 µs | 96.7 µs | 0.876× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 28.8 ms | 32.3 ms | 15.9 ms | 21.8 ms | 0.552× | Loro |
| `wire` | Operation p50 | 85 µs | 93.3 µs | 35.4 µs | 39.8 µs | 0.416× | Loro |
| `wire` | Operation p95 | 163 µs | 300 µs | 64.1 µs | 113 µs | 0.394× |  |
| `wire` | Delivery p50 | 384 µs | 434 µs | 239 µs | 326 µs | 0.624× | Loro |
| `wire` | Delivery p95 | 880 µs | 1.11 ms | 559 µs | 606 µs | 0.635× |  |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 91.8 µs | 118 µs | 79.2 µs | 102 µs | 0.863× |  |
| `crdt` | Operation p95 | 212 µs | 296 µs | 208 µs | 227 µs | 0.98× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 58.3 µs | 59.9 µs | 72.2 µs | 84.1 µs | 1.24× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 105 µs | 112 µs | 86.9 µs | 125 µs | 0.829× |  |
| `notebook` | Operation p95 | 188 µs | 216 µs | 221 µs | 243 µs | 1.18× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 56.9 µs | 68.4 µs | 63 µs | 77.2 µs | 1.11× |  |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 123 µs | 235 µs | 123 µs | 154 µs | 0.997× |  |
| `wire` | Operation p95 | 318 µs | 341 µs | 221 µs | 347 µs | 0.695× |  |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 974 µs | 1.8 ms | 719 µs | 950 µs | 0.737× |  |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 13.8 µs | 18.1 µs | 20.9 µs | 23.5 µs | 1.52× | Yjs |
| `crdt` | Operation p95 | 48.1 µs | 108 µs | 87.7 µs | 117 µs | 1.82× |  |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 10.2 µs | 13.2 µs | 33.8 µs | 38 µs | 3.33× | Yjs |
| `crdt` | Delivery p95 | 38.6 µs | 70.3 µs | 127 µs | 200 µs | 3.28× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 23.2 µs | 28 µs | 29.2 µs | 32.2 µs | 1.26× | Yjs |
| `notebook` | Operation p95 | 76.9 µs | 103 µs | 106 µs | 137 µs | 1.38× |  |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 13.8 µs | 16 µs | 29 µs | 31.3 µs | 2.1× | Yjs |
| `notebook` | Delivery p95 | 44.5 µs | 62.3 µs | 106 µs | 115 µs | 2.38× |  |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 42.6 µs | 51.7 µs | 77.6 µs | 135 µs | 1.82× | Yjs |
| `wire` | Operation p95 | 147 µs | 176 µs | 259 µs | 308 µs | 1.76× |  |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 508 µs | 536 µs | 486 µs | 726 µs | 0.958× |  |
| `wire` | Delivery p95 | 1.35 ms | 1.6 ms | 1.1 ms | 1.36 ms | 0.817× |  |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.75 µs | 15.8 µs | 3.88 µs | 4.25 µs | 0.574× | Loro |
| `crdt` | Operation p95 | 9.38 µs | 32.8 µs | 9.58 µs | 15.6 µs | 1.02× |  |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 10.3 µs | 27.6 µs | 23.7 µs | 26.5 µs | 2.3× |  |
| `crdt` | Delivery p95 | 13.5 µs | 55.8 µs | 44.2 µs | 96.4 µs | 3.26× |  |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 7.38 µs | 17.3 µs | 14.5 µs | 15.7 µs | 1.96× |  |
| `notebook` | Operation p95 | 16.8 µs | 47.8 µs | 33.3 µs | 57.9 µs | 1.99× |  |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 11.4 µs | 30.7 µs | 15.9 µs | 17.2 µs | 1.4× |  |
| `notebook` | Delivery p95 | 25.5 µs | 74.9 µs | 53 µs | 87.5 µs | 2.08× |  |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 14.1 µs | 16.8 µs | 23.8 µs | 41.3 µs | 1.68× | Yjs |
| `wire` | Operation p95 | 55.8 µs | 66.4 µs | 80.2 µs | 128 µs | 1.44× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 983 µs | 995 µs | 304 µs | 559 µs | 0.31× | Loro |
| `wire` | Delivery p95 | 2.65 ms | 2.91 ms | 704 µs | 1.21 ms | 0.266× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 25.9 µs | 76 µs | 3.71 µs | 4.21 µs | 0.143× | Loro |
| `crdt` | Operation p95 | 84.5 µs | 138 µs | 13.9 µs | 18.9 µs | 0.164× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 13.6 µs | 42 µs | 31.6 µs | 36.2 µs | 2.33× |  |
| `crdt` | Delivery p95 | 47.2 µs | 90 µs | 138 µs | 153 µs | 2.93× |  |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 56 µs | 61.8 µs | 9.83 µs | 13.9 µs | 0.176× | Loro |
| `notebook` | Operation p95 | 72.6 µs | 223 µs | 27.2 µs | 46.7 µs | 0.375× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 18.1 µs | 20.9 µs | 15.4 µs | 19.4 µs | 0.852× |  |
| `notebook` | Delivery p95 | 32.2 µs | 94 µs | 44.5 µs | 87 µs | 1.38× |  |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 89 µs | 125 µs | 16.5 µs | 17 µs | 0.186× | Loro |
| `wire` | Operation p95 | 270 µs | 394 µs | 49.7 µs | 63.1 µs | 0.184× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 651 µs | 953 µs | 290 µs | 304 µs | 0.445× | Loro |
| `wire` | Delivery p95 | 1.83 ms | 2.38 ms | 553 µs | 646 µs | 0.302× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.64 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 180 ms | 195 ms | 15.6 ms | 20.8 ms | 0.0864× | Loro |
| `crdt` | Operation p50 | 58 µs | 64.4 µs | 3.75 µs | 3.75 µs | 0.0646× | Loro |
| `crdt` | Operation p95 | 175 µs | 195 µs | 11.9 µs | 13.6 µs | 0.0678× | Loro |
| `crdt` | Delivery p50 | 95.6 µs | 106 µs | 8.04 µs | 8.29 µs | 0.0841× | Loro |
| `crdt` | Delivery p95 | 286 µs | 322 µs | 23.9 µs | 30.2 µs | 0.0836× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 185 ms | 215 ms | 18 ms | 20.4 ms | 0.097× | Loro |
| `notebook` | Operation p50 | 66 µs | 83.8 µs | 5.54 µs | 5.96 µs | 0.084× | Loro |
| `notebook` | Operation p95 | 146 µs | 192 µs | 15.5 µs | 20.9 µs | 0.106× | Loro |
| `notebook` | Delivery p50 | 102 µs | 127 µs | 8.04 µs | 8.79 µs | 0.0792× | Loro |
| `notebook` | Delivery p95 | 209 µs | 272 µs | 23.2 µs | 27.8 µs | 0.111× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 870 ms | 1.14 s | 424 ms | 603 ms | 0.488× | Loro |
| `wire` | Operation p50 | 91 µs | 111 µs | 15.7 µs | 28.3 µs | 0.172× | Loro |
| `wire` | Operation p95 | 247 µs | 269 µs | 60.5 µs | 81.1 µs | 0.244× | Loro |
| `wire` | Delivery p50 | 604 µs | 795 µs | 313 µs | 492 µs | 0.519× | Loro |
| `wire` | Delivery p95 | 1.43 ms | 1.86 ms | 756 µs | 1.18 ms | 0.527× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 24.1 ms | 25.8 ms | 4.97 ms | 7.66 ms | 0.206× | Loro |
| `crdt` | Delivery p50 | 141 µs | 161 µs | 256 µs | 392 µs | 1.81× | Yjs |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 23.3 ms | 29.7 ms | 6.52 ms | 10.2 ms | 0.28× | Loro |
| `notebook` | Delivery p50 | 257 µs | 286 µs | 172 µs | 225 µs | 0.67× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 24 ms | 29.3 ms | 8.16 ms | 12.7 ms | 0.34× | Loro |
| `wire` | Delivery p50 | 881 µs | 990 µs | 723 µs | 1.77 ms | 0.821× |  |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 15.1 s | 15.5 s | 149 ms | 160 ms | 0.00983× | Loro |
| `crdt` | Operation p50 | 475 µs | 520 µs | 3.75 µs | 3.83 µs | 0.0079× | Loro |
| `crdt` | Operation p95 | 1.07 ms | 1.15 ms | 10.4 µs | 11.2 µs | 0.00967× | Loro |
| `crdt` | Delivery p50 | 907 µs | 992 µs | 8.12 µs | 8.33 µs | 0.00895× | Loro |
| `crdt` | Delivery p95 | 2.07 ms | 2.18 ms | 18.5 µs | 19.6 µs | 0.00896× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 14.1 s | 15.5 s | 139 ms | 144 ms | 0.00983× | Loro |
| `notebook` | Operation p50 | 448 µs | 455 µs | 5.33 µs | 5.5 µs | 0.0119× | Loro |
| `notebook` | Operation p95 | 870 µs | 1.13 ms | 7.17 µs | 7.42 µs | 0.00823× | Loro |
| `notebook` | Delivery p50 | 866 µs | 882 µs | 7.54 µs | 7.71 µs | 0.00871× | Loro |
| `notebook` | Delivery p95 | 1.69 ms | 2.22 ms | 10.2 µs | 10.4 µs | 0.00605× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 18.7 s | 21.4 s | 3.54 s | 4.06 s | 0.19× | Loro |
| `wire` | Operation p50 | 456 µs | 505 µs | 13.2 µs | 14.2 µs | 0.0291× | Loro |
| `wire` | Operation p95 | 871 µs | 986 µs | 20.9 µs | 49.8 µs | 0.024× | Loro |
| `wire` | Delivery p50 | 1.34 ms | 1.61 ms | 324 µs | 332 µs | 0.242× | Loro |
| `wire` | Delivery p95 | 2.37 ms | 3 ms | 472 µs | 651 µs | 0.199× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 183 ms | 202 ms | 17.4 ms | 19 ms | 0.0952× | Loro |
| `crdt` | Delivery p50 | 914 µs | 918 µs | 132 µs | 151 µs | 0.144× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 214 ms | 243 ms | 33.2 ms | 35.4 ms | 0.155× | Loro |
| `notebook` | Delivery p50 | 1.01 ms | 1.21 ms | 145 µs | 159 µs | 0.143× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 242 ms | 250 ms | 44.1 ms | 44.6 ms | 0.182× | Loro |
| `wire` | Delivery p50 | 2.14 ms | 2.2 ms | 670 µs | 749 µs | 0.314× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 956 µs | 1.05 ms | 3.68 ms | 3.83 ms | 3.85× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 929 µs | 1 ms | 3.72 ms | 4.03 ms | 4.01× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 2.97 ms | 3.22 ms | 5.78 ms | 6.07 ms | 1.95× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
