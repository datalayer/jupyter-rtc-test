# Speed, single consumer: macos-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `7b5f0f2`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `7b5f0f2` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 8 min 7 s |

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
| `crdt` | Load time | 2.16 ms | 2.28 ms | 1.64 ms | 3.95 ms | 1.32× |  |
| `crdt` | Join time | 1.73 ms | 2.12 ms | 604 µs | 1.39 ms | 2.86× |  |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.38 ms | 2.21 ms | 183 µs | 246 µs | 7.56× | Yjs |
| `crdt` | Decode time | 166 µs | 210 µs | 311 µs | 688 µs | 0.533× | Loro |
| `notebook` | Load time | 4.64 ms | 5.45 ms | 3.46 ms | 4.98 ms | 1.34× |  |
| `notebook` | Join time | 2.85 ms | 5.1 ms | 972 µs | 2.23 ms | 2.94× |  |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.97 ms | 2.53 ms | 193 µs | 201 µs | 10.2× | Yjs |
| `notebook` | Decode time | 210 µs | 329 µs | 591 µs | 673 µs | 0.355× | Loro |
| `wire` | Load time | 3.99 ms | 7.2 ms | 3.4 ms | 5.97 ms | 1.17× |  |
| `wire` | Join time | 5.54 ms | 6.27 ms | 4.92 ms | 5.42 ms | 1.13× |  |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 1.88 ms | 2.17 ms | 202 µs | 275 µs | 9.31× | Yjs |
| `wire` | Decode time | 170 µs | 179 µs | 699 µs | 1.43 ms | 0.244× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 28.6 ms | 34.5 ms | 31.6 ms | 41.4 ms | 0.905× |  |
| `crdt` | Join time | 27.1 ms | 32.6 ms | 6.93 ms | 12.8 ms | 3.92× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 16.4 ms | 31 ms | 1.87 ms | 3.28 ms | 8.79× | Yjs |
| `crdt` | Decode time | 1.63 ms | 1.8 ms | 4.57 ms | 5.53 ms | 0.357× | Loro |
| `crdt` | Peak memory | 215 MiB | 215 MiB | 129 MiB | 129 MiB | 1.67× | Yjs |
| `notebook` | Load time | 41.4 ms | 57.3 ms | 42.4 ms | 51.6 ms | 0.976× |  |
| `notebook` | Join time | 22.5 ms | 25.6 ms | 7.96 ms | 13.2 ms | 2.83× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 21 ms | 24.5 ms | 1.68 ms | 1.82 ms | 12.5× | Yjs |
| `notebook` | Decode time | 1.63 ms | 2.17 ms | 6.42 ms | 7.73 ms | 0.254× | Loro |
| `notebook` | Peak memory | 275 MiB | 275 MiB | 196 MiB | 196 MiB | 1.41× | Yjs |
| `wire` | Load time | 41.2 ms | 54.6 ms | 49.8 ms | 52.5 ms | 0.827× |  |
| `wire` | Join time | 31.8 ms | 41.4 ms | 20.3 ms | 24.7 ms | 1.56× |  |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1.96 MiB | 1.89× |  |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 25.5 ms | 40.6 ms | 1.66 ms | 3.19 ms | 15.4× | Yjs |
| `wire` | Decode time | 1.2 ms | 2.44 ms | 5.28 ms | 19 ms | 0.227× | Loro |
| `wire` | Peak memory | 245 MiB | 245 MiB | 214 MiB | 214 MiB | 1.15× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.83 µs | 2.88 µs | 9 µs | 9.21 µs | 0.315× | Loro |
| `crdt` | Operation p95 | 9.33 µs | 9.54 µs | 12.4 µs | 27.5 µs | 0.752× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 11.7 µs | 12 µs | 9.29 µs | 9.42 µs | 1.26× | Yjs |
| `crdt` | Delivery p95 | 33.9 µs | 36.5 µs | 14.4 µs | 30.1 µs | 2.35× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 3.46 µs | 3.54 µs | 9.54 µs | 9.62 µs | 0.363× | Loro |
| `notebook` | Operation p95 | 11.5 µs | 12.4 µs | 29 µs | 29.5 µs | 0.397× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 10.9 µs | 11.1 µs | 10.3 µs | 10.6 µs | 1.06× |  |
| `notebook` | Delivery p95 | 31 µs | 39.1 µs | 32 µs | 33.5 µs | 0.97× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 12.5 µs | 14.8 µs | 13.1 µs | 13.7 µs | 0.956× |  |
| `wire` | Operation p95 | 32.5 µs | 36.4 µs | 44.7 µs | 49.3 µs | 0.728× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 482 µs | 511 µs | 483 µs | 553 µs | 0.999× |  |
| `wire` | Delivery p95 | 732 µs | 813 µs | 1.19 ms | 1.26 ms | 0.617× | Loro |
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
| `crdt` | Measured time | 1.79 ms | 2.55 ms | 5.1 ms | 8.59 ms | 0.352× | Loro |
| `crdt` | Operation p50 | 22.1 µs | 23.8 µs | 79.8 µs | 91.5 µs | 0.277× | Loro |
| `crdt` | Operation p95 | 43 µs | 80.1 µs | 146 µs | 471 µs | 0.295× | Loro |
| `crdt` | Delivery p50 | 9.62 µs | 10.5 µs | 9.5 µs | 12.6 µs | 1.01× |  |
| `crdt` | Delivery p95 | 17.7 µs | 38.8 µs | 17.2 µs | 72.8 µs | 1.02× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 3.64 ms | 3.72 ms | 8.57 ms | 10.6 ms | 0.425× | Loro |
| `notebook` | Operation p50 | 29.4 µs | 33 µs | 86.8 µs | 236 µs | 0.339× | Loro |
| `notebook` | Operation p95 | 92.4 µs | 108 µs | 270 µs | 308 µs | 0.342× |  |
| `notebook` | Delivery p50 | 9.92 µs | 10.7 µs | 14.4 µs | 32.4 µs | 0.688× | Loro |
| `notebook` | Delivery p95 | 45.8 µs | 61.3 µs | 47.3 µs | 77.2 µs | 0.967× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 27 ms | 28.5 ms | 40.1 ms | 45.3 ms | 0.673× | Loro |
| `wire` | Operation p50 | 45.6 µs | 63.1 µs | 97.2 µs | 103 µs | 0.469× | Loro |
| `wire` | Operation p95 | 112 µs | 122 µs | 314 µs | 322 µs | 0.358× | Loro |
| `wire` | Delivery p50 | 474 µs | 507 µs | 559 µs | 675 µs | 0.847× |  |
| `wire` | Delivery p95 | 763 µs | 784 µs | 1.08 ms | 1.21 ms | 0.707× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 87.5 µs | 96 µs | 43.7 µs | 53.7 µs | 2× | Yjs |
| `crdt` | Operation p95 | 196 µs | 395 µs | 109 µs | 121 µs | 1.79× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 76 µs | 89.4 µs | 55.5 µs | 67.8 µs | 1.37× |  |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 74.5 µs | 96.2 µs | 51.8 µs | 76.9 µs | 1.44× |  |
| `notebook` | Operation p95 | 125 µs | 179 µs | 118 µs | 165 µs | 1.06× |  |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 61.3 µs | 76.1 µs | 61.2 µs | 125 µs | 1× |  |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 103 µs | 142 µs | 48.8 µs | 72.3 µs | 2.1× | Yjs |
| `wire` | Operation p95 | 173 µs | 182 µs | 104 µs | 133 µs | 1.66× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 996 µs | 1.06 ms | 991 µs | 1.28 ms | 1× |  |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 18.3 µs | 18.8 µs | 12.8 µs | 13.8 µs | 1.44× | Yjs |
| `crdt` | Operation p95 | 33.2 µs | 59 µs | 24.3 µs | 41.9 µs | 1.36× |  |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 31.8 µs | 32.7 µs | 9.54 µs | 11.2 µs | 3.34× | Yjs |
| `crdt` | Delivery p95 | 53.8 µs | 96 µs | 20.5 µs | 32.2 µs | 2.62× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 36.9 µs | 51 µs | 23.3 µs | 26 µs | 1.59× | Yjs |
| `notebook` | Operation p95 | 109 µs | 267 µs | 78.6 µs | 99.2 µs | 1.39× |  |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 33.8 µs | 47.1 µs | 14.6 µs | 15.7 µs | 2.31× | Yjs |
| `notebook` | Delivery p95 | 103 µs | 240 µs | 45.2 µs | 67.4 µs | 2.27× |  |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 77.5 µs | 117 µs | 36.2 µs | 43.7 µs | 2.14× | Yjs |
| `wire` | Operation p95 | 210 µs | 242 µs | 140 µs | 160 µs | 1.5× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 608 µs | 663 µs | 365 µs | 418 µs | 1.67× | Yjs |
| `wire` | Delivery p95 | 943 µs | 1.09 ms | 1.13 ms | 1.19 ms | 0.833× |  |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.83 µs | 4.21 µs | 5.67 µs | 5.88 µs | 0.676× | Loro |
| `crdt` | Operation p95 | 7.67 µs | 11.4 µs | 17.2 µs | 18.2 µs | 0.446× |  |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 24.2 µs | 27.2 µs | 10.7 µs | 11.4 µs | 2.26× | Yjs |
| `crdt` | Delivery p95 | 46.7 µs | 77 µs | 32.1 µs | 34.4 µs | 1.46× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 6.58 µs | 8.21 µs | 6.17 µs | 7.5 µs | 1.07× |  |
| `notebook` | Operation p95 | 20.8 µs | 23.3 µs | 17.8 µs | 21.2 µs | 1.17× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 16.2 µs | 19.8 µs | 10.2 µs | 12.4 µs | 1.58× | Yjs |
| `notebook` | Delivery p95 | 50.4 µs | 68.8 µs | 32 µs | 49.6 µs | 1.57× |  |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 23 µs | 28.4 µs | 9 µs | 10.1 µs | 2.56× | Yjs |
| `wire` | Operation p95 | 52.3 µs | 58.8 µs | 34.4 µs | 40.9 µs | 1.52× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 538 µs | 579 µs | 404 µs | 461 µs | 1.33× |  |
| `wire` | Delivery p95 | 885 µs | 963 µs | 1.14 ms | 1.26 ms | 0.775× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.83 µs | 3.17 µs | 21.5 µs | 28.7 µs | 0.132× | Loro |
| `crdt` | Operation p95 | 3.67 µs | 4.79 µs | 29 µs | 78.5 µs | 0.127× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 25.7 µs | 28.8 µs | 12 µs | 14.8 µs | 2.15× | Yjs |
| `crdt` | Delivery p95 | 31 µs | 43.2 µs | 15 µs | 44.8 µs | 2.06× |  |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 7 µs | 7.21 µs | 50.4 µs | 59.8 µs | 0.139× | Loro |
| `notebook` | Operation p95 | 10 µs | 10.8 µs | 74.8 µs | 197 µs | 0.134× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 14 µs | 14.2 µs | 16.5 µs | 20.2 µs | 0.851× | Loro |
| `notebook` | Delivery p95 | 18.6 µs | 18.9 µs | 24.4 µs | 75.6 µs | 0.764× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 19.5 µs | 33 µs | 78.2 µs | 94.6 µs | 0.249× | Loro |
| `wire` | Operation p95 | 59.4 µs | 94.4 µs | 264 µs | 296 µs | 0.225× |  |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 501 µs | 564 µs | 433 µs | 520 µs | 1.16× |  |
| `wire` | Delivery p95 | 817 µs | 1.03 ms | 1.18 ms | 2.2 ms | 0.691× |  |
| `wire` | Document growth | 2.63 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 12.5 ms | 15.7 ms | 176 ms | 221 ms | 0.0712× | Loro |
| `crdt` | Operation p50 | 3.5 µs | 3.58 µs | 63.7 µs | 69 µs | 0.0549× | Loro |
| `crdt` | Operation p95 | 4.83 µs | 11.8 µs | 117 µs | 160 µs | 0.0412× | Loro |
| `crdt` | Delivery p50 | 7.75 µs | 7.88 µs | 104 µs | 108 µs | 0.0742× | Loro |
| `crdt` | Delivery p95 | 10.5 µs | 27.8 µs | 192 µs | 263 µs | 0.0548× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 19.2 ms | 21.7 ms | 180 ms | 210 ms | 0.106× | Loro |
| `notebook` | Operation p50 | 5.54 µs | 5.58 µs | 68 µs | 72.9 µs | 0.0815× | Loro |
| `notebook` | Operation p95 | 18.7 µs | 19.8 µs | 158 µs | 194 µs | 0.118× | Loro |
| `notebook` | Delivery p50 | 8.33 µs | 8.54 µs | 105 µs | 113 µs | 0.0792× | Loro |
| `notebook` | Delivery p95 | 28.9 µs | 30.6 µs | 229 µs | 300 µs | 0.126× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 576 ms | 631 ms | 826 ms | 981 ms | 0.698× | Loro |
| `wire` | Operation p50 | 14.7 µs | 20.8 µs | 85.1 µs | 89.8 µs | 0.172× | Loro |
| `wire` | Operation p95 | 77.7 µs | 88.8 µs | 230 µs | 302 µs | 0.337× | Loro |
| `wire` | Delivery p50 | 428 µs | 522 µs | 590 µs | 663 µs | 0.725× | Loro |
| `wire` | Delivery p95 | 1.04 ms | 1.08 ms | 1.34 ms | 1.96 ms | 0.778× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.25 ms | 3.31 ms | 20.6 ms | 28.2 ms | 0.109× | Loro |
| `crdt` | Delivery p50 | 139 µs | 156 µs | 142 µs | 264 µs | 0.978× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 3.81 ms | 5.59 ms | 23.7 ms | 25.4 ms | 0.161× | Loro |
| `notebook` | Delivery p50 | 136 µs | 150 µs | 183 µs | 429 µs | 0.741× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 5.36 ms | 8.15 ms | 21.4 ms | 32.7 ms | 0.25× | Loro |
| `wire` | Delivery p50 | 1.21 ms | 1.31 ms | 1.01 ms | 1.06 ms | 1.21× |  |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 138 ms | 164 ms | 16.9 s | 18.4 s | 0.00816× | Loro |
| `crdt` | Operation p50 | 3.62 µs | 3.71 µs | 524 µs | 578 µs | 0.00692× | Loro |
| `crdt` | Operation p95 | 6.46 µs | 12.8 µs | 1.4 ms | 1.44 ms | 0.0046× | Loro |
| `crdt` | Delivery p50 | 7.79 µs | 7.96 µs | 1 ms | 1.11 ms | 0.00778× | Loro |
| `crdt` | Delivery p95 | 14 µs | 29 µs | 2.59 ms | 2.7 ms | 0.00541× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 167 ms | 220 ms | 14.9 s | 18.9 s | 0.0112× | Loro |
| `notebook` | Operation p50 | 5.38 µs | 5.46 µs | 479 µs | 606 µs | 0.0112× | Loro |
| `notebook` | Operation p95 | 13.2 µs | 24 µs | 993 µs | 1.35 ms | 0.0133× | Loro |
| `notebook` | Delivery p50 | 7.96 µs | 8.08 µs | 920 µs | 1.18 ms | 0.00865× | Loro |
| `notebook` | Delivery p95 | 17.6 µs | 32.1 µs | 1.92 ms | 2.53 ms | 0.00918× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 5.76 s | 6.32 s | 21.1 s | 22.1 s | 0.273× | Loro |
| `wire` | Operation p50 | 18.2 µs | 23.5 µs | 467 µs | 482 µs | 0.0391× | Loro |
| `wire` | Operation p95 | 61.9 µs | 68.2 µs | 1.02 ms | 1.08 ms | 0.0606× | Loro |
| `wire` | Delivery p50 | 522 µs | 580 µs | 1.43 ms | 1.52 ms | 0.366× | Loro |
| `wire` | Delivery p95 | 896 µs | 934 µs | 3.21 ms | 3.34 ms | 0.279× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 17.9 ms | 20.8 ms | 179 ms | 191 ms | 0.1× | Loro |
| `crdt` | Delivery p50 | 153 µs | 167 µs | 906 µs | 918 µs | 0.168× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 31.8 ms | 43.3 ms | 201 ms | 220 ms | 0.158× | Loro |
| `notebook` | Delivery p50 | 167 µs | 178 µs | 1.05 ms | 1.18 ms | 0.16× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 43.1 ms | 44.6 ms | 226 ms | 250 ms | 0.191× | Loro |
| `wire` | Delivery p50 | 758 µs | 794 µs | 1.76 ms | 2.24 ms | 0.432× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 3.75 ms | 7.07 ms | 1.02 ms | 2.17 ms | 3.68× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 4.04 ms | 4.34 ms | 1 ms | 1.06 ms | 4.02× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 6.16 ms | 7.06 ms | 3.03 ms | 3.7 ms | 2.04× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
