# Speed, single consumer: macos-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `eaede86`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `eaede86` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 8 min 37 s |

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
| `crdt` | Load time | 1.92 ms | 3.29 ms | 2.67 ms | 3.18 ms | 1.4× |  |
| `crdt` | Join time | 1.09 ms | 1.61 ms | 1.71 ms | 5.79 ms | 1.56× |  |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 227 µs | 414 µs | 1.72 ms | 3.43 ms | 7.59× | Yjs |
| `crdt` | Decode time | 368 µs | 737 µs | 220 µs | 316 µs | 0.599× |  |
| `notebook` | Load time | 3.94 ms | 8.79 ms | 6.37 ms | 15.7 ms | 1.62× |  |
| `notebook` | Join time | 1.14 ms | 3.15 ms | 2.24 ms | 4.54 ms | 1.96× |  |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 200 µs | 426 µs | 2.84 ms | 3.59 ms | 14.2× | Yjs |
| `notebook` | Decode time | 674 µs | 1.39 ms | 215 µs | 341 µs | 0.319× | Loro |
| `wire` | Load time | 4.72 ms | 12.1 ms | 4.3 ms | 8.39 ms | 0.91× |  |
| `wire` | Join time | 3.81 ms | 7.4 ms | 5.81 ms | 8.21 ms | 1.52× |  |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 242 µs | 466 µs | 2.22 ms | 4.9 ms | 9.14× | Yjs |
| `wire` | Decode time | 964 µs | 1.5 ms | 208 µs | 366 µs | 0.216× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 26 ms | 33.3 ms | 35.5 ms | 55 ms | 1.36× |  |
| `crdt` | Join time | 7.67 ms | 13.9 ms | 25.3 ms | 27.9 ms | 3.3× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 2.34 ms | 3.76 ms | 17.2 ms | 25.9 ms | 7.36× | Yjs |
| `crdt` | Decode time | 4.43 ms | 7.21 ms | 1.18 ms | 1.75 ms | 0.266× | Loro |
| `crdt` | Peak memory | 129 MiB | 129 MiB | 215 MiB | 215 MiB | 1.67× | Yjs |
| `notebook` | Load time | 49.2 ms | 89.4 ms | 63.5 ms | 89.1 ms | 1.29× |  |
| `notebook` | Join time | 12.2 ms | 18.7 ms | 31.4 ms | 32.3 ms | 2.58× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 1.87 ms | 2.1 ms | 25.9 ms | 31.9 ms | 13.8× | Yjs |
| `notebook` | Decode time | 8.58 ms | 15.4 ms | 1.72 ms | 1.94 ms | 0.2× | Loro |
| `notebook` | Peak memory | 196 MiB | 196 MiB | 275 MiB | 275 MiB | 1.4× | Yjs |
| `wire` | Load time | 47.4 ms | 66.3 ms | 57.5 ms | 60.5 ms | 1.21× |  |
| `wire` | Join time | 17.1 ms | 23.1 ms | 32.7 ms | 35.6 ms | 1.91× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1.96 MiB | 1.85 MiB | 1.85 MiB | 1.89× |  |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 3.04 ms | 4.27 ms | 28.4 ms | 52.3 ms | 9.35× | Yjs |
| `wire` | Decode time | 8.43 ms | 12.4 ms | 1.11 ms | 1.49 ms | 0.132× | Loro |
| `wire` | Peak memory | 213 MiB | 213 MiB | 244 MiB | 244 MiB | 1.15× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 9.5 µs | 9.88 µs | 2.79 µs | 3.12 µs | 0.294× | Loro |
| `crdt` | Operation p95 | 27.3 µs | 29.4 µs | 9.25 µs | 9.58 µs | 0.338× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 9.29 µs | 9.38 µs | 10.8 µs | 11.6 µs | 1.16× | Yjs |
| `crdt` | Delivery p95 | 29.2 µs | 32 µs | 34.5 µs | 38.1 µs | 1.18× |  |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 9.58 µs | 11.5 µs | 3.79 µs | 4.33 µs | 0.396× | Loro |
| `notebook` | Operation p95 | 29.5 µs | 31.8 µs | 12.8 µs | 13.7 µs | 0.432× | Loro |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 10 µs | 12.2 µs | 11.8 µs | 13.3 µs | 1.18× |  |
| `notebook` | Delivery p95 | 35.1 µs | 41.9 µs | 39.4 µs | 40.8 µs | 1.12× |  |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 14.3 µs | 15.3 µs | 20.8 µs | 23.2 µs | 1.46× | Yjs |
| `wire` | Operation p95 | 46.7 µs | 51 µs | 48.2 µs | 50.8 µs | 1.03× |  |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 635 µs | 715 µs | 616 µs | 645 µs | 0.97× |  |
| `wire` | Delivery p95 | 1.35 ms | 1.37 ms | 968 µs | 1.05 ms | 0.718× | Loro |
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
| `crdt` | Measured time | 7.42 ms | 9.55 ms | 4.09 ms | 5.38 ms | 0.551× |  |
| `crdt` | Operation p50 | 82.9 µs | 104 µs | 27.3 µs | 58.7 µs | 0.329× | Loro |
| `crdt` | Operation p95 | 275 µs | 461 µs | 83.8 µs | 173 µs | 0.305× |  |
| `crdt` | Delivery p50 | 9.83 µs | 11.9 µs | 11.8 µs | 31.7 µs | 1.2× |  |
| `crdt` | Delivery p95 | 36.5 µs | 60.7 µs | 54.8 µs | 395 µs | 1.5× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 7.44 ms | 10.6 ms | 2.14 ms | 2.44 ms | 0.288× | Loro |
| `notebook` | Operation p50 | 89.2 µs | 167 µs | 27.3 µs | 36.2 µs | 0.306× | Loro |
| `notebook` | Operation p95 | 279 µs | 382 µs | 44.3 µs | 45.3 µs | 0.159× | Loro |
| `notebook` | Delivery p50 | 11.8 µs | 24.5 µs | 8.29 µs | 9.54 µs | 0.703× | Loro |
| `notebook` | Delivery p95 | 59.5 µs | 81.9 µs | 14.5 µs | 18.5 µs | 0.243× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 43 ms | 53 ms | 30 ms | 36.7 ms | 0.698× | Loro |
| `wire` | Operation p50 | 107 µs | 109 µs | 47.8 µs | 102 µs | 0.449× |  |
| `wire` | Operation p95 | 291 µs | 339 µs | 128 µs | 171 µs | 0.439× | Loro |
| `wire` | Delivery p50 | 491 µs | 581 µs | 536 µs | 701 µs | 1.09× |  |
| `wire` | Delivery p95 | 1.31 ms | 1.87 ms | 870 µs | 915 µs | 0.665× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 49.8 µs | 53.9 µs | 97.7 µs | 113 µs | 1.96× | Yjs |
| `crdt` | Operation p95 | 114 µs | 138 µs | 198 µs | 225 µs | 1.74× | Yjs |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 56.2 µs | 59.5 µs | 75.9 µs | 99.8 µs | 1.35× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 52.5 µs | 72.6 µs | 90.7 µs | 101 µs | 1.73× | Yjs |
| `notebook` | Operation p95 | 120 µs | 136 µs | 191 µs | 197 µs | 1.59× | Yjs |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 59.6 µs | 65.1 µs | 65.4 µs | 86.1 µs | 1.1× |  |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 59.8 µs | 64.1 µs | 103 µs | 105 µs | 1.73× | Yjs |
| `wire` | Operation p95 | 135 µs | 144 µs | 198 µs | 256 µs | 1.47× | Yjs |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 823 µs | 1.41 ms | 693 µs | 1.03 ms | 0.842× |  |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 14 µs | 41.7 µs | 20.1 µs | 49.7 µs | 1.43× |  |
| `crdt` | Operation p95 | 46.5 µs | 74.4 µs | 78.9 µs | 87.7 µs | 1.7× |  |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 10.3 µs | 33 µs | 36.2 µs | 93 µs | 3.52× |  |
| `crdt` | Delivery p95 | 34.8 µs | 54.2 µs | 129 µs | 135 µs | 3.7× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 27.9 µs | 32.6 µs | 37.2 µs | 41.9 µs | 1.33× | Yjs |
| `notebook` | Operation p95 | 103 µs | 117 µs | 155 µs | 184 µs | 1.51× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 16.7 µs | 19.5 µs | 37 µs | 40.4 µs | 2.22× | Yjs |
| `notebook` | Delivery p95 | 66.8 µs | 71.8 µs | 173 µs | 200 µs | 2.59× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 59.7 µs | 82.3 µs | 92.8 µs | 118 µs | 1.55× |  |
| `wire` | Operation p95 | 180 µs | 210 µs | 235 µs | 282 µs | 1.31× |  |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 906 µs | 1.21 ms | 784 µs | 899 µs | 0.866× |  |
| `wire` | Delivery p95 | 2 ms | 2.4 ms | 1.22 ms | 1.35 ms | 0.61× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.75 µs | 16.3 µs | 4.5 µs | 5.58 µs | 0.667× | Loro |
| `crdt` | Operation p95 | 18.8 µs | 26.1 µs | 16.4 µs | 18.8 µs | 0.874× |  |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 10.1 µs | 28.2 µs | 26.1 µs | 30.2 µs | 2.59× |  |
| `crdt` | Delivery p95 | 31.4 µs | 46.8 µs | 94.5 µs | 108 µs | 3.01× |  |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 7.17 µs | 16.3 µs | 6.88 µs | 12.6 µs | 0.959× |  |
| `notebook` | Operation p95 | 35.7 µs | 54.6 µs | 24.2 µs | 27.1 µs | 0.678× |  |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 10.9 µs | 16.8 µs | 15.8 µs | 34 µs | 1.45× |  |
| `notebook` | Delivery p95 | 48.5 µs | 82.5 µs | 59.9 µs | 73.6 µs | 1.23× |  |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 16.5 µs | 18.8 µs | 26.8 µs | 32.7 µs | 1.63× | Yjs |
| `wire` | Operation p95 | 61 µs | 69.1 µs | 73.2 µs | 83.1 µs | 1.2× |  |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 1.08 ms | 1.23 ms | 667 µs | 687 µs | 0.616× | Loro |
| `wire` | Delivery p95 | 3.02 ms | 3.17 ms | 1.1 ms | 1.3 ms | 0.364× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.63 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 32.2 µs | 75.6 µs | 3.17 µs | 8.92 µs | 0.0982× | Loro |
| `crdt` | Operation p95 | 105 µs | 112 µs | 10.8 µs | 13.1 µs | 0.102× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 18.1 µs | 43.1 µs | 28.3 µs | 82.2 µs | 1.56× |  |
| `crdt` | Delivery p95 | 55.4 µs | 67.2 µs | 89 µs | 99.9 µs | 1.61× |  |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 60 µs | 65.1 µs | 6.83 µs | 7.96 µs | 0.114× | Loro |
| `notebook` | Operation p95 | 200 µs | 253 µs | 20.2 µs | 31.8 µs | 0.101× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 19.3 µs | 23.2 µs | 14.2 µs | 15.4 µs | 0.739× | Loro |
| `notebook` | Delivery p95 | 79.6 µs | 87.1 µs | 45.6 µs | 77.3 µs | 0.573× |  |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 97.9 µs | 103 µs | 19.4 µs | 25.2 µs | 0.198× | Loro |
| `wire` | Operation p95 | 325 µs | 414 µs | 76.2 µs | 80.2 µs | 0.234× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 772 µs | 804 µs | 515 µs | 623 µs | 0.667× | Loro |
| `wire` | Delivery p95 | 2.32 ms | 2.61 ms | 933 µs | 1.35 ms | 0.403× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.63 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 216 ms | 223 ms | 17.7 ms | 80.1 ms | 0.0817× | Loro |
| `crdt` | Operation p50 | 65.5 µs | 70.1 µs | 3.54 µs | 3.96 µs | 0.0541× | Loro |
| `crdt` | Operation p95 | 215 µs | 217 µs | 14.9 µs | 21.5 µs | 0.0692× | Loro |
| `crdt` | Delivery p50 | 105 µs | 112 µs | 7.83 µs | 8.58 µs | 0.0743× | Loro |
| `crdt` | Delivery p95 | 323 µs | 346 µs | 29.4 µs | 40.7 µs | 0.0909× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 209 ms | 242 ms | 23.7 ms | 25.5 ms | 0.114× | Loro |
| `notebook` | Operation p50 | 68.8 µs | 86.5 µs | 5.54 µs | 5.62 µs | 0.0805× | Loro |
| `notebook` | Operation p95 | 223 µs | 226 µs | 21.7 µs | 24 µs | 0.0971× | Loro |
| `notebook` | Delivery p50 | 107 µs | 122 µs | 8.25 µs | 8.38 µs | 0.0771× | Loro |
| `notebook` | Delivery p95 | 327 µs | 347 µs | 31.7 µs | 32 µs | 0.0971× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 1.05 s | 1.21 s | 608 ms | 688 ms | 0.58× | Loro |
| `wire` | Operation p50 | 98.2 µs | 102 µs | 24.3 µs | 42.9 µs | 0.248× | Loro |
| `wire` | Operation p95 | 262 µs | 267 µs | 64.4 µs | 77.1 µs | 0.245× | Loro |
| `wire` | Delivery p50 | 837 µs | 918 µs | 574 µs | 622 µs | 0.686× | Loro |
| `wire` | Delivery p95 | 1.6 ms | 2.08 ms | 885 µs | 910 µs | 0.554× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 20.3 ms | 23.8 ms | 1.91 ms | 4.42 ms | 0.0944× | Loro |
| `crdt` | Delivery p50 | 129 µs | 236 µs | 127 µs | 192 µs | 0.98× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 23.5 ms | 24.7 ms | 4.89 ms | 5.93 ms | 0.208× | Loro |
| `notebook` | Delivery p50 | 150 µs | 176 µs | 156 µs | 321 µs | 1.04× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 23 ms | 31.9 ms | 6.69 ms | 7.53 ms | 0.291× | Loro |
| `wire` | Delivery p50 | 872 µs | 1.09 ms | 695 µs | 753 µs | 0.797× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 15.6 s | 16.3 s | 184 ms | 214 ms | 0.0118× | Loro |
| `crdt` | Operation p50 | 504 µs | 514 µs | 4.04 µs | 4.12 µs | 0.00802× | Loro |
| `crdt` | Operation p95 | 1.11 ms | 1.27 ms | 13.1 µs | 17.8 µs | 0.0118× | Loro |
| `crdt` | Delivery p50 | 962 µs | 991 µs | 8.75 µs | 8.96 µs | 0.00909× | Loro |
| `crdt` | Delivery p95 | 2.1 ms | 2.45 ms | 29 µs | 35.1 µs | 0.0138× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 16.7 s | 18.2 s | 199 ms | 284 ms | 0.0119× | Loro |
| `notebook` | Operation p50 | 531 µs | 577 µs | 5.5 µs | 5.83 µs | 0.0104× | Loro |
| `notebook` | Operation p95 | 1.14 ms | 1.67 ms | 18.9 µs | 32.1 µs | 0.0165× | Loro |
| `notebook` | Delivery p50 | 1.03 ms | 1.1 ms | 7.96 µs | 8.54 µs | 0.00775× | Loro |
| `notebook` | Delivery p95 | 2.08 ms | 3.14 ms | 27.8 µs | 42.8 µs | 0.0133× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 23.2 s | 24.7 s | 5.85 s | 7.43 s | 0.252× | Loro |
| `wire` | Operation p50 | 517 µs | 522 µs | 20.4 µs | 29 µs | 0.0394× | Loro |
| `wire` | Operation p95 | 964 µs | 1.22 ms | 67.5 µs | 82.3 µs | 0.07× | Loro |
| `wire` | Delivery p50 | 1.71 ms | 1.76 ms | 519 µs | 694 µs | 0.303× | Loro |
| `wire` | Delivery p95 | 3.15 ms | 3.62 ms | 892 µs | 1.06 ms | 0.283× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 206 ms | 218 ms | 20.2 ms | 23 ms | 0.0979× | Loro |
| `crdt` | Delivery p50 | 1.11 ms | 1.22 ms | 165 µs | 188 µs | 0.148× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 217 ms | 231 ms | 33.4 ms | 35.5 ms | 0.154× | Loro |
| `notebook` | Delivery p50 | 941 µs | 1.52 ms | 157 µs | 175 µs | 0.166× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 253 ms | 264 ms | 48.7 ms | 50.6 ms | 0.193× | Loro |
| `wire` | Delivery p50 | 2.32 ms | 2.35 ms | 907 µs | 979 µs | 0.392× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.06 ms | 1.11 ms | 4.2 ms | 4.83 ms | 3.95× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.09 ms | 1.34 ms | 4.14 ms | 4.27 ms | 3.8× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 4.84 ms | 6.95 ms | 9.34 ms | 12.1 ms | 1.93× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
