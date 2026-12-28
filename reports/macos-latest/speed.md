# Speed, single consumer: macos-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `bdffdad`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `bdffdad` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.10.3, loro-sync 2.2.1 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 9 min 51 s |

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
| `crdt` | Load time | 4.66 ms | 5.4 ms | 1.63 ms | 2.59 ms | 2.86× | Yjs |
| `crdt` | Join time | 2.87 ms | 3.4 ms | 1.26 ms | 1.57 ms | 2.27× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 3.1 ms | 4.54 ms | 186 µs | 197 µs | 16.6× | Yjs |
| `crdt` | Decode time | 204 µs | 310 µs | 406 µs | 501 µs | 0.503× | Loro |
| `notebook` | Load time | 9.8 ms | 26.3 ms | 4.85 ms | 10.4 ms | 2.02× |  |
| `notebook` | Join time | 3.78 ms | 8.78 ms | 1.23 ms | 1.31 ms | 3.07× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.28 ms | 6.17 ms | 214 µs | 578 µs | 10.6× | Yjs |
| `notebook` | Decode time | 147 µs | 294 µs | 832 µs | 1.04 ms | 0.177× | Loro |
| `wire` | Load time | 4.68 ms | 5.18 ms | 5.61 ms | 7.6 ms | 0.834× |  |
| `wire` | Join time | 8.75 ms | 35.4 ms | 5.94 ms | 6.53 ms | 1.47× |  |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 200 KiB | 1.91× |  |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.38 ms | 6.27 ms | 224 µs | 429 µs | 10.6× | Yjs |
| `wire` | Decode time | 155 µs | 157 µs | 851 µs | 1.52 ms | 0.182× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 51.4 ms | 81.7 ms | 35.1 ms | 39.5 ms | 1.46× | Yjs |
| `crdt` | Join time | 41.1 ms | 62.1 ms | 6.81 ms | 18.5 ms | 6.03× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 24 ms | 34.7 ms | 1.48 ms | 3.45 ms | 16.2× | Yjs |
| `crdt` | Decode time | 1.16 ms | 1.98 ms | 5.43 ms | 6.49 ms | 0.213× | Loro |
| `crdt` | Peak memory | 364 MiB | 364 MiB | 129 MiB | 129 MiB | 2.82× | Yjs |
| `notebook` | Load time | 50.1 ms | 61.8 ms | 41 ms | 67.8 ms | 1.22× |  |
| `notebook` | Join time | 44 ms | 49.4 ms | 10.2 ms | 20.7 ms | 4.3× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 31.7 ms | 44 ms | 1.67 ms | 1.71 ms | 19× | Yjs |
| `notebook` | Decode time | 1.43 ms | 1.61 ms | 7.77 ms | 14 ms | 0.185× | Loro |
| `notebook` | Peak memory | 408 MiB | 408 MiB | 196 MiB | 196 MiB | 2.09× | Yjs |
| `wire` | Load time | 56.6 ms | 61.3 ms | 50.3 ms | 65.1 ms | 1.12× |  |
| `wire` | Join time | 37 ms | 43.9 ms | 19.6 ms | 23.3 ms | 1.89× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1.96 MiB | 1.89× |  |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 33.9 ms | 36 ms | 1.72 ms | 2.52 ms | 19.7× | Yjs |
| `wire` | Decode time | 1.64 ms | 2.14 ms | 7.12 ms | 9.95 ms | 0.23× | Loro |
| `wire` | Peak memory | 334 MiB | 334 MiB | 213 MiB | 213 MiB | 1.57× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 7.25 µs | 7.42 µs | 9.17 µs | 9.29 µs | 0.791× | Loro |
| `crdt` | Operation p95 | 27.2 µs | 29.8 µs | 28 µs | 29.4 µs | 0.973× |  |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 12 µs | 12.2 µs | 9.75 µs | 9.92 µs | 1.23× | Yjs |
| `crdt` | Delivery p95 | 40.1 µs | 42.3 µs | 30.8 µs | 32.8 µs | 1.3× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 8.17 µs | 9.29 µs | 9.5 µs | 10 µs | 0.86× | Loro |
| `notebook` | Operation p95 | 29.5 µs | 34.6 µs | 29.8 µs | 37 µs | 0.99× |  |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11.8 µs | 13.2 µs | 10.4 µs | 11.2 µs | 1.13× | Yjs |
| `notebook` | Delivery p95 | 42 µs | 44.3 µs | 33.5 µs | 51.2 µs | 1.26× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 38.1 µs | 45.8 µs | 15.5 µs | 17 µs | 2.46× | Yjs |
| `wire` | Operation p95 | 93.4 µs | 101 µs | 51.5 µs | 54.9 µs | 1.81× | Yjs |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 611 µs | 647 µs | 646 µs | 774 µs | 0.946× |  |
| `wire` | Delivery p95 | 867 µs | 974 µs | 1.29 ms | 1.35 ms | 0.674× | Loro |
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
| `crdt` | Measured time | 3.27 ms | 5.4 ms | 5.58 ms | 8.14 ms | 0.586× | Loro |
| `crdt` | Operation p50 | 31 µs | 86.1 µs | 88.8 µs | 91.1 µs | 0.349× | Loro |
| `crdt` | Operation p95 | 101 µs | 122 µs | 164 µs | 302 µs | 0.618× | Loro |
| `crdt` | Delivery p50 | 14.2 µs | 38.9 µs | 10.4 µs | 12.2 µs | 1.37× | Yjs |
| `crdt` | Delivery p95 | 55.6 µs | 65.5 µs | 20.5 µs | 41.9 µs | 2.72× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 3.68 ms | 6.11 ms | 6.99 ms | 7.66 ms | 0.526× | Loro |
| `notebook` | Operation p50 | 44.3 µs | 61.3 µs | 89.8 µs | 94 µs | 0.493× | Loro |
| `notebook` | Operation p95 | 131 µs | 191 µs | 263 µs | 273 µs | 0.5× | Loro |
| `notebook` | Delivery p50 | 14.5 µs | 24.4 µs | 11.9 µs | 12.2 µs | 1.22× | Yjs |
| `notebook` | Delivery p95 | 30.6 µs | 95.8 µs | 45 µs | 78.4 µs | 0.681× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 33.3 ms | 41.4 ms | 40.8 ms | 45.2 ms | 0.818× |  |
| `wire` | Operation p50 | 65.4 µs | 157 µs | 98.4 µs | 106 µs | 0.665× |  |
| `wire` | Operation p95 | 194 µs | 216 µs | 278 µs | 343 µs | 0.7× | Loro |
| `wire` | Delivery p50 | 569 µs | 709 µs | 450 µs | 633 µs | 1.26× |  |
| `wire` | Delivery p95 | 893 µs | 984 µs | 1.16 ms | 1.33 ms | 0.77× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 126 µs | 149 µs | 57 µs | 68.2 µs | 2.22× | Yjs |
| `crdt` | Operation p95 | 251 µs | 385 µs | 122 µs | 150 µs | 2.06× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 115 µs | 156 µs | 65.3 µs | 100 µs | 1.77× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 143 µs | 229 µs | 65.8 µs | 79.5 µs | 2.18× | Yjs |
| `notebook` | Operation p95 | 275 µs | 302 µs | 165 µs | 189 µs | 1.67× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 131 µs | 249 µs | 68 µs | 83.1 µs | 1.93× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 136 µs | 138 µs | 54.2 µs | 60.7 µs | 2.5× | Yjs |
| `wire` | Operation p95 | 256 µs | 346 µs | 142 µs | 189 µs | 1.8× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 788 µs | 968 µs | 823 µs | 903 µs | 0.958× |  |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 23.5 µs | 28.8 µs | 14.7 µs | 22.5 µs | 1.6× |  |
| `crdt` | Operation p95 | 83.9 µs | 141 µs | 73.5 µs | 124 µs | 1.14× |  |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 30.1 µs | 35.9 µs | 11.1 µs | 16.1 µs | 2.7× | Yjs |
| `crdt` | Delivery p95 | 105 µs | 168 µs | 54.7 µs | 73.5 µs | 1.93× |  |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 32.7 µs | 34.4 µs | 24.2 µs | 26.1 µs | 1.35× | Yjs |
| `notebook` | Operation p95 | 102 µs | 167 µs | 87.9 µs | 122 µs | 1.16× |  |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 28 µs | 29.9 µs | 14.6 µs | 16.2 µs | 1.91× | Yjs |
| `notebook` | Delivery p95 | 89.3 µs | 124 µs | 49.7 µs | 70.2 µs | 1.8× |  |
| `notebook` | Document growth | 54.5 KiB | 54.5 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 68.3 µs | 75.9 µs | 52.8 µs | 72.8 µs | 1.29× |  |
| `wire` | Operation p95 | 237 µs | 258 µs | 166 µs | 197 µs | 1.43× |  |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 563 µs | 592 µs | 616 µs | 839 µs | 0.915× |  |
| `wire` | Delivery p95 | 972 µs | 1.07 ms | 1.3 ms | 1.69 ms | 0.745× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 8.21 µs | 8.5 µs | 5.58 µs | 5.83 µs | 1.47× | Yjs |
| `crdt` | Operation p95 | 11 µs | 33.6 µs | 7.42 µs | 17.5 µs | 1.49× |  |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 17.8 µs | 18.1 µs | 10.5 µs | 11.4 µs | 1.69× | Yjs |
| `crdt` | Delivery p95 | 25.4 µs | 70 µs | 14.9 µs | 40.5 µs | 1.71× |  |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 10.2 µs | 11.3 µs | 5.79 µs | 5.96 µs | 1.77× | Yjs |
| `notebook` | Operation p95 | 31 µs | 53.5 µs | 9.67 µs | 18.6 µs | 3.21× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 13.2 µs | 14.1 µs | 9.62 µs | 9.92 µs | 1.37× | Yjs |
| `notebook` | Delivery p95 | 42.5 µs | 61 µs | 12.5 µs | 33 µs | 3.41× |  |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 41.4 µs | 64.6 µs | 11.5 µs | 13.1 µs | 3.61× | Yjs |
| `wire` | Operation p95 | 122 µs | 212 µs | 47.5 µs | 66.7 µs | 2.58× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 605 µs | 1.01 ms | 600 µs | 778 µs | 1.01× |  |
| `wire` | Delivery p95 | 1.39 ms | 4.11 ms | 1.7 ms | 2.31 ms | 0.816× |  |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 8.29 µs | 23.9 µs | 24.9 µs | 27.4 µs | 0.333× |  |
| `crdt` | Operation p95 | 32.5 µs | 43 µs | 93.6 µs | 144 µs | 0.347× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 33.1 µs | 81.8 µs | 14.1 µs | 15.7 µs | 2.35× | Yjs |
| `crdt` | Delivery p95 | 114 µs | 136 µs | 52.2 µs | 79.9 µs | 2.18× |  |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 10.8 µs | 12.6 µs | 58.8 µs | 97.5 µs | 0.183× | Loro |
| `notebook` | Operation p95 | 37.4 µs | 57.4 µs | 225 µs | 318 µs | 0.166× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 11.4 µs | 12.9 µs | 19.9 µs | 35 µs | 0.574× | Loro |
| `notebook` | Delivery p95 | 47.5 µs | 64.7 µs | 87.5 µs | 127 µs | 0.543× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 48.2 µs | 56.6 µs | 96.4 µs | 126 µs | 0.5× | Loro |
| `wire` | Operation p95 | 116 µs | 139 µs | 305 µs | 487 µs | 0.381× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 639 µs | 657 µs | 651 µs | 1.09 ms | 0.982× |  |
| `wire` | Delivery p95 | 909 µs | 1.12 ms | 1.55 ms | 3.88 ms | 0.587× | Loro |
| `wire` | Document growth | 2.63 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 68 ms | 73.4 ms | 213 ms | 246 ms | 0.319× | Loro |
| `crdt` | Operation p50 | 17.8 µs | 19.9 µs | 72.8 µs | 76.8 µs | 0.245× | Loro |
| `crdt` | Operation p95 | 77.2 µs | 83.5 µs | 213 µs | 233 µs | 0.363× | Loro |
| `crdt` | Delivery p50 | 28.9 µs | 32.4 µs | 111 µs | 117 µs | 0.259× | Loro |
| `crdt` | Delivery p95 | 107 µs | 118 µs | 330 µs | 348 µs | 0.323× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 61.4 ms | 79.2 ms | 254 ms | 269 ms | 0.241× | Loro |
| `notebook` | Operation p50 | 18.2 µs | 21.8 µs | 76.7 µs | 83.4 µs | 0.238× | Loro |
| `notebook` | Operation p95 | 74.2 µs | 93.9 µs | 261 µs | 290 µs | 0.284× | Loro |
| `notebook` | Delivery p50 | 25.7 µs | 31.6 µs | 117 µs | 127 µs | 0.219× | Loro |
| `notebook` | Delivery p95 | 93.4 µs | 119 µs | 370 µs | 408 µs | 0.253× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 727 ms | 918 ms | 992 ms | 1.09 s | 0.733× | Loro |
| `wire` | Operation p50 | 54.8 µs | 68.7 µs | 98.9 µs | 107 µs | 0.555× | Loro |
| `wire` | Operation p95 | 144 µs | 186 µs | 270 µs | 279 µs | 0.532× | Loro |
| `wire` | Delivery p50 | 619 µs | 673 µs | 758 µs | 884 µs | 0.816× | Loro |
| `wire` | Delivery p95 | 939 µs | 1.3 ms | 1.56 ms | 1.73 ms | 0.603× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 3.35 ms | 4.47 ms | 21.7 ms | 24.1 ms | 0.154× | Loro |
| `crdt` | Delivery p50 | 303 µs | 447 µs | 136 µs | 149 µs | 2.23× | Yjs |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 8.17 ms | 8.45 ms | 27 ms | 30.7 ms | 0.303× | Loro |
| `notebook` | Delivery p50 | 301 µs | 341 µs | 196 µs | 312 µs | 1.53× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 7.1 ms | 7.89 ms | 24 ms | 29.3 ms | 0.296× | Loro |
| `wire` | Delivery p50 | 1.03 ms | 1.49 ms | 979 µs | 1.02 ms | 1.05× |  |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 3.44 s | 3.92 s | 17.1 s | 17.4 s | 0.201× | Loro |
| `crdt` | Operation p50 | 88.6 µs | 92.3 µs | 556 µs | 591 µs | 0.159× | Loro |
| `crdt` | Operation p95 | 358 µs | 415 µs | 1.34 ms | 1.35 ms | 0.267× | Loro |
| `crdt` | Delivery p50 | 166 µs | 169 µs | 1.06 ms | 1.13 ms | 0.156× | Loro |
| `crdt` | Delivery p95 | 643 µs | 726 µs | 2.48 ms | 2.55 ms | 0.259× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 2.54 s | 2.65 s | 15.4 s | 16.1 s | 0.165× | Loro |
| `notebook` | Operation p50 | 74.1 µs | 75.7 µs | 520 µs | 529 µs | 0.143× | Loro |
| `notebook` | Operation p95 | 200 µs | 220 µs | 992 µs | 1.15 ms | 0.201× | Loro |
| `notebook` | Delivery p50 | 136 µs | 138 µs | 978 µs | 1 ms | 0.139× | Loro |
| `notebook` | Delivery p95 | 374 µs | 397 µs | 1.91 ms | 2.25 ms | 0.196× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 8.76 s | 11.8 s | 23.8 s | 27.4 s | 0.368× | Loro |
| `wire` | Operation p50 | 109 µs | 140 µs | 547 µs | 601 µs | 0.2× | Loro |
| `wire` | Operation p95 | 250 µs | 426 µs | 1.05 ms | 1.33 ms | 0.238× | Loro |
| `wire` | Delivery p50 | 717 µs | 933 µs | 1.85 ms | 2.12 ms | 0.388× | Loro |
| `wire` | Delivery p95 | 1.21 ms | 1.74 ms | 3.18 ms | 3.96 ms | 0.381× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 31.6 ms | 34.1 ms | 205 ms | 241 ms | 0.154× | Loro |
| `crdt` | Delivery p50 | 478 µs | 497 µs | 1.03 ms | 1.36 ms | 0.466× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 54 ms | 65 ms | 213 ms | 215 ms | 0.253× | Loro |
| `notebook` | Delivery p50 | 582 µs | 599 µs | 1.06 ms | 1.12 ms | 0.548× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 67.6 ms | 73.4 ms | 241 ms | 277 ms | 0.281× | Loro |
| `wire` | Delivery p50 | 1.35 ms | 1.39 ms | 2.25 ms | 2.44 ms | 0.599× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 7.75 ms | 7.94 ms | 1.12 ms | 1.19 ms | 6.93× | Yjs |
| `crdt` | Catch-up bytes | 9.49 KiB | 9.49 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.7 KiB | 13.7 KiB | 14 KiB | 14 KiB | 0.973× |  |
| `notebook` | Catch-up time | 7.94 ms | 12.4 ms | 1.09 ms | 2.19 ms | 7.25× | Yjs |
| `notebook` | Catch-up bytes | 9.49 KiB | 9.49 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.979× |  |
| `wire` | Catch-up time | 11.6 ms | 13 ms | 3.9 ms | 6.65 ms | 2.97× | Yjs |
| `wire` | Catch-up bytes | 9.52 KiB | 9.52 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.7 KiB | 14.7 KiB | 0.999× |  |
