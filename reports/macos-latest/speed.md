# Speed, single consumer: macos-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `74da74a`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `74da74a` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.0.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 6 min 12 s |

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
| `crdt` | Load time | 1.43 ms | 1.66 ms | 1.91 ms | 2.41 ms | 1.34× | Yjs |
| `crdt` | Join time | 553 µs | 1.03 ms | 1.22 ms | 1.92 ms | 2.2× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 140 µs | 148 µs | 1.28 ms | 1.7 ms | 9.13× | Yjs |
| `crdt` | Decode time | 251 µs | 317 µs | 162 µs | 188 µs | 0.645× | Loro |
| `notebook` | Load time | 2.97 ms | 3.34 ms | 3.26 ms | 3.4 ms | 1.1× |  |
| `notebook` | Join time | 850 µs | 1.04 ms | 1.57 ms | 2.26 ms | 1.85× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 165 µs | 209 µs | 1.56 ms | 2.14 ms | 9.46× | Yjs |
| `notebook` | Decode time | 545 µs | 584 µs | 159 µs | 177 µs | 0.291× | Loro |
| `wire` | Load time | 3.09 ms | 3.27 ms | 3.84 ms | 8.78 ms | 1.24× |  |
| `wire` | Join time | 2.44 ms | 2.9 ms | 3.98 ms | 7.41 ms | 1.63× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 173 µs | 185 µs | 1.67 ms | 1.86 ms | 9.68× | Yjs |
| `wire` | Decode time | 502 µs | 544 µs | 182 µs | 195 µs | 0.363× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 19.3 ms | 22.9 ms | 19.7 ms | 23.7 ms | 1.02× |  |
| `crdt` | Join time | 4.75 ms | 6.14 ms | 19.1 ms | 23.9 ms | 4.03× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.57 ms | 1.65 ms | 13.5 ms | 14 ms | 8.6× | Yjs |
| `crdt` | Decode time | 2.88 ms | 3.08 ms | 1.38 ms | 28.2 ms | 0.48× |  |
| `crdt` | Peak memory | 128 MiB | 128 MiB | 214 MiB | 214 MiB | 1.67× | Yjs |
| `notebook` | Load time | 34.3 ms | 38.3 ms | 34.3 ms | 49.6 ms | 0.999× |  |
| `notebook` | Join time | 8.37 ms | 10.7 ms | 20.8 ms | 26.8 ms | 2.48× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 1.61 ms | 2.82 ms | 16.9 ms | 21.8 ms | 10.5× | Yjs |
| `notebook` | Decode time | 7.19 ms | 8.47 ms | 1.51 ms | 1.56 ms | 0.21× | Loro |
| `notebook` | Peak memory | 195 MiB | 195 MiB | 273 MiB | 273 MiB | 1.4× | Yjs |
| `wire` | Load time | 35 ms | 59.7 ms | 30.9 ms | 32.5 ms | 0.881× |  |
| `wire` | Join time | 11.5 ms | 23.5 ms | 20.5 ms | 25.5 ms | 1.79× |  |
| `wire` | Join bytes | 1005 KiB | 1.96 MiB | 1.85 MiB | 1.85 MiB | 1.89× |  |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 1.66 ms | 1.86 ms | 17.3 ms | 17.7 ms | 10.4× | Yjs |
| `wire` | Decode time | 4.62 ms | 6.82 ms | 1.08 ms | 1.15 ms | 0.234× | Loro |
| `wire` | Peak memory | 212 MiB | 212 MiB | 241 MiB | 241 MiB | 1.14× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 8.58 µs | 8.83 µs | 2.71 µs | 2.75 µs | 0.315× | Loro |
| `crdt` | Operation p95 | 10.9 µs | 13.1 µs | 3.33 µs | 11.2 µs | 0.306× |  |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 8.29 µs | 8.75 µs | 9.83 µs | 10.9 µs | 1.19× | Yjs |
| `crdt` | Delivery p95 | 11 µs | 12.8 µs | 12.6 µs | 29.1 µs | 1.14× |  |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 8.83 µs | 8.96 µs | 3.92 µs | 4.33 µs | 0.443× | Loro |
| `notebook` | Operation p95 | 11.8 µs | 12.4 µs | 12.5 µs | 17.1 µs | 1.07× |  |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 9.08 µs | 9.21 µs | 11.8 µs | 12.1 µs | 1.3× | Yjs |
| `notebook` | Delivery p95 | 13.9 µs | 16 µs | 29.7 µs | 41.8 µs | 2.13× | Yjs |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 11.5 µs | 13.3 µs | 7.17 µs | 7.67 µs | 0.621× | Loro |
| `wire` | Operation p95 | 17.9 µs | 28.1 µs | 16.5 µs | 20.5 µs | 0.923× |  |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 376 µs | 431 µs | 227 µs | 241 µs | 0.603× | Loro |
| `wire` | Delivery p95 | 599 µs | 928 µs | 463 µs | 527 µs | 0.773× |  |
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
| `crdt` | Measured time | 4.39 ms | 5.13 ms | 1.47 ms | 1.55 ms | 0.335× | Loro |
| `crdt` | Operation p50 | 77.2 µs | 79.9 µs | 19.5 µs | 19.6 µs | 0.253× | Loro |
| `crdt` | Operation p95 | 92 µs | 188 µs | 26.2 µs | 37.9 µs | 0.285× | Loro |
| `crdt` | Delivery p50 | 8.83 µs | 9.12 µs | 7.67 µs | 7.83 µs | 0.868× | Loro |
| `crdt` | Delivery p95 | 10.4 µs | 20.1 µs | 12.1 µs | 13.8 µs | 1.17× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 4.88 ms | 5.68 ms | 1.96 ms | 2.06 ms | 0.401× | Loro |
| `notebook` | Operation p50 | 81.9 µs | 87.3 µs | 29.1 µs | 29.5 µs | 0.356× | Loro |
| `notebook` | Operation p95 | 107 µs | 178 µs | 36.5 µs | 45.5 µs | 0.342× | Loro |
| `notebook` | Delivery p50 | 10.3 µs | 11.5 µs | 7.75 µs | 7.83 µs | 0.75× | Loro |
| `notebook` | Delivery p95 | 16.5 µs | 23.6 µs | 12 µs | 14.6 µs | 0.732× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 24.4 ms | 31.8 ms | 16.7 ms | 23.3 ms | 0.685× | Loro |
| `wire` | Operation p50 | 86.7 µs | 92.7 µs | 37.8 µs | 41.8 µs | 0.436× | Loro |
| `wire` | Operation p95 | 109 µs | 305 µs | 101 µs | 133 µs | 0.928× |  |
| `wire` | Delivery p50 | 380 µs | 390 µs | 232 µs | 330 µs | 0.61× | Loro |
| `wire` | Delivery p95 | 494 µs | 1.2 ms | 617 µs | 721 µs | 1.25× |  |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 69.8 µs | 82.8 µs | 70.6 µs | 87.2 µs | 1.01× |  |
| `crdt` | Operation p95 | 123 µs | 141 µs | 105 µs | 208 µs | 0.858× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 45.8 µs | 55.9 µs | 57.3 µs | 66 µs | 1.25× |  |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 86 µs | 104 µs | 86.4 µs | 114 µs | 1× |  |
| `notebook` | Operation p95 | 123 µs | 160 µs | 167 µs | 256 µs | 1.35× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 49.9 µs | 55.6 µs | 57.8 µs | 72.1 µs | 1.16× |  |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 78.4 µs | 103 µs | 90.5 µs | 105 µs | 1.15× |  |
| `wire` | Operation p95 | 204 µs | 230 µs | 132 µs | 159 µs | 0.646× |  |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 692 µs | 746 µs | 444 µs | 494 µs | 0.642× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 13 µs | 14.1 µs | 17.7 µs | 18.5 µs | 1.36× | Yjs |
| `crdt` | Operation p95 | 20 µs | 25.7 µs | 26.9 µs | 56 µs | 1.34× |  |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 9.42 µs | 10.5 µs | 31 µs | 32 µs | 3.29× | Yjs |
| `crdt` | Delivery p95 | 13.9 µs | 18.5 µs | 45 µs | 77.2 µs | 3.23× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 22.6 µs | 23 µs | 27.4 µs | 30 µs | 1.21× | Yjs |
| `notebook` | Operation p95 | 38.5 µs | 44.4 µs | 48.8 µs | 72.9 µs | 1.27× |  |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 13.4 µs | 13.9 µs | 26.5 µs | 28.5 µs | 1.98× | Yjs |
| `notebook` | Delivery p95 | 22.4 µs | 24 µs | 45 µs | 63.4 µs | 2.01× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 33.7 µs | 35 µs | 41.8 µs | 43.2 µs | 1.24× | Yjs |
| `wire` | Operation p95 | 53.8 µs | 57.6 µs | 65.1 µs | 104 µs | 1.21× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 404 µs | 417 µs | 266 µs | 271 µs | 0.659× | Loro |
| `wire` | Delivery p95 | 579 µs | 693 µs | 378 µs | 593 µs | 0.653× |  |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.25 µs | 6.46 µs | 4 µs | 4.38 µs | 0.64× | Loro |
| `crdt` | Operation p95 | 8.04 µs | 9.46 µs | 11.6 µs | 11.9 µs | 1.45× |  |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 9.29 µs | 9.75 µs | 24 µs | 26.3 µs | 2.58× | Yjs |
| `crdt` | Delivery p95 | 11.8 µs | 14 µs | 59.8 µs | 85.7 µs | 5.07× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 6.21 µs | 6.83 µs | 13.3 µs | 13.6 µs | 2.15× | Yjs |
| `notebook` | Operation p95 | 9.17 µs | 23.3 µs | 19.4 µs | 22.9 µs | 2.11× |  |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 9.42 µs | 10.6 µs | 14.5 µs | 15 µs | 1.54× | Yjs |
| `notebook` | Delivery p95 | 17.2 µs | 41.5 µs | 25 µs | 26.1 µs | 1.45× |  |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 11.2 µs | 11.5 µs | 20 µs | 20.7 µs | 1.79× | Yjs |
| `wire` | Operation p95 | 18.9 µs | 23.5 µs | 31.9 µs | 32.6 µs | 1.69× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 782 µs | 797 µs | 233 µs | 237 µs | 0.298× | Loro |
| `wire` | Delivery p95 | 1.02 ms | 1.4 ms | 355 µs | 369 µs | 0.348× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 22.8 µs | 24.4 µs | 2.96 µs | 3.04 µs | 0.13× | Loro |
| `crdt` | Operation p95 | 28.3 µs | 32 µs | 4 µs | 4.79 µs | 0.141× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 12.2 µs | 12.8 µs | 27.2 µs | 27.9 µs | 2.24× | Yjs |
| `crdt` | Delivery p95 | 15.6 µs | 17.8 µs | 33.8 µs | 37.5 µs | 2.17× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 54 µs | 59.3 µs | 8.08 µs | 8.21 µs | 0.15× | Loro |
| `notebook` | Operation p95 | 73.8 µs | 103 µs | 9.33 µs | 9.42 µs | 0.126× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 17.5 µs | 18 µs | 12.7 µs | 12.9 µs | 0.724× | Loro |
| `notebook` | Delivery p95 | 29 µs | 31.8 µs | 15.2 µs | 15.9 µs | 0.522× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 79.1 µs | 84.3 µs | 14.6 µs | 15.5 µs | 0.185× | Loro |
| `wire` | Operation p95 | 122 µs | 173 µs | 22.2 µs | 30.6 µs | 0.182× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 597 µs | 613 µs | 236 µs | 259 µs | 0.396× | Loro |
| `wire` | Delivery p95 | 1.11 ms | 1.15 ms | 322 µs | 534 µs | 0.291× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.64 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 147 ms | 149 ms | 12.2 ms | 21.2 ms | 0.0832× | Loro |
| `crdt` | Operation p50 | 56.8 µs | 59.5 µs | 3.5 µs | 3.58 µs | 0.0616× | Loro |
| `crdt` | Operation p95 | 90 µs | 95.9 µs | 4.58 µs | 7.54 µs | 0.0509× | Loro |
| `crdt` | Delivery p50 | 93.3 µs | 97.8 µs | 7.71 µs | 7.83 µs | 0.0826× | Loro |
| `crdt` | Delivery p95 | 160 µs | 167 µs | 10.2 µs | 16.7 µs | 0.0639× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 150 ms | 153 ms | 14.2 ms | 16.1 ms | 0.0946× | Loro |
| `notebook` | Operation p50 | 59 µs | 64.1 µs | 5.5 µs | 5.67 µs | 0.0932× | Loro |
| `notebook` | Operation p95 | 93.9 µs | 102 µs | 7.12 µs | 8.08 µs | 0.0759× | Loro |
| `notebook` | Delivery p50 | 92.2 µs | 99.8 µs | 7.79 µs | 8.17 µs | 0.0845× | Loro |
| `notebook` | Delivery p95 | 163 µs | 174 µs | 10.1 µs | 12.5 µs | 0.0623× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 516 ms | 522 ms | 248 ms | 283 ms | 0.48× | Loro |
| `wire` | Operation p50 | 63.4 µs | 70 µs | 11 µs | 11.9 µs | 0.174× | Loro |
| `wire` | Operation p95 | 102 µs | 106 µs | 22 µs | 31.9 µs | 0.215× | Loro |
| `wire` | Delivery p50 | 443 µs | 459 µs | 215 µs | 228 µs | 0.486× | Loro |
| `wire` | Delivery p95 | 562 µs | 584 µs | 364 µs | 546 µs | 0.648× |  |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 15.9 ms | 18.2 ms | 1.99 ms | 2.81 ms | 0.125× | Loro |
| `crdt` | Delivery p50 | 122 µs | 146 µs | 126 µs | 127 µs | 1.04× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 17.8 ms | 24 ms | 3.83 ms | 4.41 ms | 0.215× | Loro |
| `notebook` | Delivery p50 | 144 µs | 149 µs | 173 µs | 199 µs | 1.2× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 19 ms | 23.9 ms | 4.01 ms | 4.49 ms | 0.211× | Loro |
| `wire` | Delivery p50 | 840 µs | 1.3 ms | 524 µs | 670 µs | 0.623× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 13.6 s | 14.3 s | 129 ms | 141 ms | 0.00954× | Loro |
| `crdt` | Operation p50 | 451 µs | 463 µs | 3.46 µs | 3.71 µs | 0.00768× | Loro |
| `crdt` | Operation p95 | 867 µs | 921 µs | 7.58 µs | 9.71 µs | 0.00874× | Loro |
| `crdt` | Delivery p50 | 873 µs | 896 µs | 7.42 µs | 7.88 µs | 0.0085× | Loro |
| `crdt` | Delivery p95 | 1.7 ms | 1.8 ms | 12.9 µs | 15.3 µs | 0.0076× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 12.6 s | 12.7 s | 130 ms | 131 ms | 0.0103× | Loro |
| `notebook` | Operation p50 | 422 µs | 455 µs | 5.29 µs | 5.33 µs | 0.0125× | Loro |
| `notebook` | Operation p95 | 802 µs | 811 µs | 5.75 µs | 5.92 µs | 0.00717× | Loro |
| `notebook` | Delivery p50 | 824 µs | 877 µs | 7.42 µs | 7.46 µs | 0.009× | Loro |
| `notebook` | Delivery p95 | 1.57 ms | 1.6 ms | 8.62 µs | 8.75 µs | 0.00548× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 16.8 s | 20.2 s | 2.51 s | 2.58 s | 0.149× | Loro |
| `wire` | Operation p50 | 450 µs | 516 µs | 8.67 µs | 9.04 µs | 0.0192× | Loro |
| `wire` | Operation p95 | 801 µs | 839 µs | 15.3 µs | 17 µs | 0.0192× | Loro |
| `wire` | Delivery p50 | 1.26 ms | 1.55 ms | 230 µs | 233 µs | 0.182× | Loro |
| `wire` | Delivery p95 | 2.06 ms | 2.28 ms | 305 µs | 317 µs | 0.148× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 166 ms | 170 ms | 21 ms | 25.3 ms | 0.126× | Loro |
| `crdt` | Delivery p50 | 849 µs | 889 µs | 153 µs | 169 µs | 0.181× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 217 ms | 231 ms | 33 ms | 34.3 ms | 0.152× | Loro |
| `notebook` | Delivery p50 | 1.01 ms | 1.16 ms | 131 µs | 161 µs | 0.13× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 198 ms | 206 ms | 36.7 ms | 37.2 ms | 0.186× | Loro |
| `wire` | Delivery p50 | 1.54 ms | 1.64 ms | 512 µs | 530 µs | 0.333× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 876 µs | 948 µs | 3.82 ms | 4.1 ms | 4.36× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 907 µs | 938 µs | 3.38 ms | 3.7 ms | 3.73× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 2.59 ms | 2.86 ms | 5.36 ms | 6.7 ms | 2.07× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
