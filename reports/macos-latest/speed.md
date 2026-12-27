# Speed, single consumer: macos-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `2c59516`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `2c59516` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.0.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 8 min 39 s |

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
| `crdt` | Load time | 2.12 ms | 3.75 ms | 3.42 ms | 5.65 ms | 1.61× |  |
| `crdt` | Join time | 661 µs | 1.31 ms | 2.03 ms | 4.47 ms | 3.06× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 194 µs | 331 µs | 1.67 ms | 5.05 ms | 8.64× | Yjs |
| `crdt` | Decode time | 379 µs | 633 µs | 199 µs | 304 µs | 0.526× | Loro |
| `notebook` | Load time | 4.54 ms | 5.66 ms | 5.65 ms | 8.38 ms | 1.24× |  |
| `notebook` | Join time | 1 ms | 2.11 ms | 3.48 ms | 4.73 ms | 3.47× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 183 µs | 420 µs | 2.9 ms | 4.8 ms | 15.8× | Yjs |
| `notebook` | Decode time | 714 µs | 1.17 ms | 226 µs | 276 µs | 0.316× | Loro |
| `wire` | Load time | 4.15 ms | 7.56 ms | 5.21 ms | 9.08 ms | 1.26× |  |
| `wire` | Join time | 3.73 ms | 4.96 ms | 7.15 ms | 9.26 ms | 1.92× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 207 µs | 391 µs | 4.55 ms | 5.52 ms | 21.9× | Yjs |
| `wire` | Decode time | 669 µs | 1.52 ms | 226 µs | 410 µs | 0.338× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 27.4 ms | 31.1 ms | 39.6 ms | 55.5 ms | 1.45× |  |
| `crdt` | Join time | 6.13 ms | 41.4 ms | 28.2 ms | 32.6 ms | 4.6× |  |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 2.26 ms | 3.97 ms | 23.7 ms | 26.7 ms | 10.5× | Yjs |
| `crdt` | Decode time | 4.36 ms | 5.95 ms | 1.13 ms | 1.43 ms | 0.259× | Loro |
| `crdt` | Peak memory | 128 MiB | 128 MiB | 214 MiB | 214 MiB | 1.67× | Yjs |
| `notebook` | Load time | 66.5 ms | 74.2 ms | 60.2 ms | 69.4 ms | 0.905× |  |
| `notebook` | Join time | 14.5 ms | 24.5 ms | 36.8 ms | 47.2 ms | 2.53× |  |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 3.28 ms | 3.88 ms | 27.3 ms | 35.8 ms | 8.32× | Yjs |
| `notebook` | Decode time | 10.4 ms | 12.1 ms | 2.03 ms | 5.49 ms | 0.194× | Loro |
| `notebook` | Peak memory | 195 MiB | 195 MiB | 273 MiB | 273 MiB | 1.4× | Yjs |
| `wire` | Load time | 51.8 ms | 57.1 ms | 64.2 ms | 75.2 ms | 1.24× |  |
| `wire` | Join time | 16.6 ms | 21.8 ms | 36.8 ms | 47.4 ms | 2.22× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 2.94 ms | 6.94 ms | 29.7 ms | 35.6 ms | 10.1× | Yjs |
| `wire` | Decode time | 10.3 ms | 11.4 ms | 1.76 ms | 2.3 ms | 0.171× | Loro |
| `wire` | Peak memory | 211 MiB | 211 MiB | 240 MiB | 240 MiB | 1.14× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 9.42 µs | 11.2 µs | 3 µs | 4.25 µs | 0.319× | Loro |
| `crdt` | Operation p95 | 36.6 µs | 45.2 µs | 10.2 µs | 14.9 µs | 0.28× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 9.62 µs | 10.6 µs | 11.5 µs | 15.3 µs | 1.2× |  |
| `crdt` | Delivery p95 | 33.9 µs | 41.1 µs | 37.8 µs | 46.9 µs | 1.11× |  |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 10.8 µs | 11.4 µs | 3.96 µs | 4.42 µs | 0.367× | Loro |
| `notebook` | Operation p95 | 35 µs | 38.5 µs | 12.3 µs | 13.7 µs | 0.351× | Loro |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11.4 µs | 12.2 µs | 11.3 µs | 12.2 µs | 0.996× |  |
| `notebook` | Delivery p95 | 42.2 µs | 45.7 µs | 36.4 µs | 41.9 µs | 0.864× |  |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 14.6 µs | 15.9 µs | 16.9 µs | 18.6 µs | 1.16× |  |
| `wire` | Operation p95 | 47.5 µs | 52.1 µs | 46.6 µs | 55.2 µs | 0.981× |  |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 623 µs | 773 µs | 507 µs | 538 µs | 0.813× | Loro |
| `wire` | Delivery p95 | 1.24 ms | 1.29 ms | 854 µs | 1.09 ms | 0.688× | Loro |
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
| `crdt` | Measured time | 7.92 ms | 11.7 ms | 2.16 ms | 3.38 ms | 0.272× | Loro |
| `crdt` | Operation p50 | 90.1 µs | 168 µs | 20.7 µs | 27.7 µs | 0.23× | Loro |
| `crdt` | Operation p95 | 296 µs | 384 µs | 60.2 µs | 110 µs | 0.203× | Loro |
| `crdt` | Delivery p50 | 11.2 µs | 24.2 µs | 8.38 µs | 12.8 µs | 0.75× |  |
| `crdt` | Delivery p95 | 43.2 µs | 96.4 µs | 31 µs | 46.6 µs | 0.717× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 7.23 ms | 8.37 ms | 2.58 ms | 5.12 ms | 0.356× | Loro |
| `notebook` | Operation p50 | 85.2 µs | 90.9 µs | 30.5 µs | 87.3 µs | 0.358× |  |
| `notebook` | Operation p95 | 254 µs | 297 µs | 85.3 µs | 142 µs | 0.335× |  |
| `notebook` | Delivery p50 | 11.5 µs | 12.1 µs | 8.62 µs | 28.9 µs | 0.747× |  |
| `notebook` | Delivery p95 | 33.8 µs | 104 µs | 28.7 µs | 56.4 µs | 0.849× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 50.6 ms | 61.5 ms | 29.1 ms | 31.3 ms | 0.575× | Loro |
| `wire` | Operation p50 | 107 µs | 265 µs | 46 µs | 73.9 µs | 0.429× | Loro |
| `wire` | Operation p95 | 325 µs | 400 µs | 137 µs | 184 µs | 0.422× | Loro |
| `wire` | Delivery p50 | 801 µs | 1.16 ms | 550 µs | 571 µs | 0.686× | Loro |
| `wire` | Delivery p95 | 1.37 ms | 1.67 ms | 792 µs | 961 µs | 0.577× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 101 µs | 104 µs | 117 µs | 124 µs | 1.16× | Yjs |
| `crdt` | Operation p95 | 253 µs | 281 µs | 211 µs | 244 µs | 0.834× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 56.8 µs | 60.9 µs | 88.5 µs | 89.9 µs | 1.56× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 101 µs | 134 µs | 124 µs | 148 µs | 1.23× |  |
| `notebook` | Operation p95 | 237 µs | 427 µs | 234 µs | 282 µs | 0.988× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 60.6 µs | 74.7 µs | 73 µs | 93.1 µs | 1.2× |  |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 133 µs | 211 µs | 120 µs | 139 µs | 0.903× |  |
| `wire` | Operation p95 | 248 µs | 348 µs | 240 µs | 343 µs | 0.968× |  |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 1.03 ms | 1.54 ms | 536 µs | 787 µs | 0.518× |  |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 13.6 µs | 41.5 µs | 20.5 µs | 23.7 µs | 1.51× |  |
| `crdt` | Operation p95 | 72.4 µs | 114 µs | 79.9 µs | 132 µs | 1.1× |  |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 10.2 µs | 26 µs | 36 µs | 40.1 µs | 3.51× | Yjs |
| `crdt` | Delivery p95 | 35.5 µs | 80.5 µs | 120 µs | 188 µs | 3.38× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 24.2 µs | 76.5 µs | 31.3 µs | 33.3 µs | 1.29× |  |
| `notebook` | Operation p95 | 87.3 µs | 154 µs | 77.3 µs | 123 µs | 0.886× |  |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 14.5 µs | 45.4 µs | 30.1 µs | 32.2 µs | 2.08× |  |
| `notebook` | Delivery p95 | 51 µs | 109 µs | 69.1 µs | 117 µs | 1.35× |  |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 44.4 µs | 49.7 µs | 49.1 µs | 51.7 µs | 1.11× |  |
| `wire` | Operation p95 | 178 µs | 189 µs | 113 µs | 213 µs | 0.635× |  |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 582 µs | 624 µs | 341 µs | 383 µs | 0.587× | Loro |
| `wire` | Delivery p95 | 1.48 ms | 1.63 ms | 688 µs | 1.02 ms | 0.466× |  |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.67 µs | 7.92 µs | 3.88 µs | 4.17 µs | 0.581× | Loro |
| `crdt` | Operation p95 | 20.1 µs | 23.6 µs | 6.96 µs | 10.3 µs | 0.347× | Loro |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 10.1 µs | 11.8 µs | 23.5 µs | 25.4 µs | 2.33× | Yjs |
| `crdt` | Delivery p95 | 32.3 µs | 38.8 µs | 44.4 µs | 71.2 µs | 1.37× |  |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 6.67 µs | 6.71 µs | 15.5 µs | 38.3 µs | 2.32× | Yjs |
| `notebook` | Operation p95 | 11.1 µs | 17.8 µs | 51.6 µs | 67.5 µs | 4.64× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 9.88 µs | 10.9 µs | 17.3 µs | 44.9 µs | 1.76× | Yjs |
| `notebook` | Delivery p95 | 21.6 µs | 33.4 µs | 60.5 µs | 74.5 µs | 2.8× |  |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 14 µs | 15.9 µs | 23.3 µs | 31.4 µs | 1.66× | Yjs |
| `wire` | Operation p95 | 56.5 µs | 62.2 µs | 77.2 µs | 101 µs | 1.37× |  |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 954 µs | 1.12 ms | 289 µs | 425 µs | 0.302× | Loro |
| `wire` | Delivery p95 | 2.29 ms | 2.84 ms | 813 µs | 957 µs | 0.355× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 24.8 µs | 27.1 µs | 3.12 µs | 3.67 µs | 0.126× | Loro |
| `crdt` | Operation p95 | 35.5 µs | 75.6 µs | 4.42 µs | 16.5 µs | 0.124× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 13.2 µs | 14.4 µs | 27.5 µs | 31.6 µs | 2.07× | Yjs |
| `crdt` | Delivery p95 | 22.7 µs | 32.5 µs | 41.2 µs | 141 µs | 1.82× |  |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 59.2 µs | 62.3 µs | 9.88 µs | 10.3 µs | 0.167× | Loro |
| `notebook` | Operation p95 | 219 µs | 289 µs | 33.7 µs | 46.5 µs | 0.153× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 19.2 µs | 19.9 µs | 15.4 µs | 16 µs | 0.803× | Loro |
| `notebook` | Delivery p95 | 85.4 µs | 115 µs | 54.5 µs | 67.8 µs | 0.639× |  |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 95.5 µs | 100 µs | 18.3 µs | 25.5 µs | 0.192× | Loro |
| `wire` | Operation p95 | 216 µs | 289 µs | 73 µs | 87.3 µs | 0.338× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 727 µs | 749 µs | 316 µs | 434 µs | 0.435× | Loro |
| `wire` | Delivery p95 | 1.33 ms | 1.55 ms | 776 µs | 892 µs | 0.584× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.63 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 192 ms | 217 ms | 26.8 ms | 33.3 ms | 0.14× | Loro |
| `crdt` | Operation p50 | 63.3 µs | 68.1 µs | 4.12 µs | 4.67 µs | 0.0651× | Loro |
| `crdt` | Operation p95 | 162 µs | 213 µs | 22.5 µs | 33.3 µs | 0.139× | Loro |
| `crdt` | Delivery p50 | 102 µs | 109 µs | 8.92 µs | 9.71 µs | 0.0873× | Loro |
| `crdt` | Delivery p95 | 244 µs | 319 µs | 40 µs | 49.1 µs | 0.164× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 211 ms | 243 ms | 29.5 ms | 34 ms | 0.14× | Loro |
| `notebook` | Operation p50 | 67.5 µs | 81.2 µs | 6.25 µs | 6.83 µs | 0.0926× | Loro |
| `notebook` | Operation p95 | 211 µs | 244 µs | 30.5 µs | 36.2 µs | 0.144× | Loro |
| `notebook` | Delivery p50 | 102 µs | 120 µs | 8.79 µs | 9.25 µs | 0.086× | Loro |
| `notebook` | Delivery p95 | 305 µs | 355 µs | 36.5 µs | 47.6 µs | 0.12× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 954 ms | 993 ms | 431 ms | 456 ms | 0.451× | Loro |
| `wire` | Operation p50 | 94.5 µs | 97.3 µs | 17.1 µs | 18.1 µs | 0.181× | Loro |
| `wire` | Operation p95 | 246 µs | 274 µs | 72.1 µs | 79.8 µs | 0.293× | Loro |
| `wire` | Delivery p50 | 664 µs | 763 µs | 342 µs | 395 µs | 0.516× | Loro |
| `wire` | Delivery p95 | 1.55 ms | 1.61 ms | 764 µs | 800 µs | 0.493× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 18 ms | 24.2 ms | 2.23 ms | 2.97 ms | 0.124× | Loro |
| `crdt` | Delivery p50 | 133 µs | 143 µs | 138 µs | 170 µs | 1.04× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 26.7 ms | 33.9 ms | 3.92 ms | 4.4 ms | 0.147× | Loro |
| `notebook` | Delivery p50 | 160 µs | 295 µs | 136 µs | 175 µs | 0.846× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 34.2 ms | 52.5 ms | 5.64 ms | 8.34 ms | 0.165× | Loro |
| `wire` | Delivery p50 | 1.24 ms | 1.67 ms | 734 µs | 1.02 ms | 0.59× |  |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 16.6 s | 19.5 s | 228 ms | 277 ms | 0.0138× | Loro |
| `crdt` | Operation p50 | 536 µs | 587 µs | 4 µs | 4.46 µs | 0.00746× | Loro |
| `crdt` | Operation p95 | 1.17 ms | 1.6 ms | 17.1 µs | 24.4 µs | 0.0146× | Loro |
| `crdt` | Delivery p50 | 1.03 ms | 1.13 ms | 8.71 µs | 9.54 µs | 0.00843× | Loro |
| `crdt` | Delivery p95 | 2.21 ms | 2.93 ms | 34.8 µs | 47.4 µs | 0.0158× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 18 s | 20.3 s | 251 ms | 292 ms | 0.014× | Loro |
| `notebook` | Operation p50 | 576 µs | 598 µs | 5.88 µs | 5.96 µs | 0.0102× | Loro |
| `notebook` | Operation p95 | 1.38 ms | 1.68 ms | 24.8 µs | 27.6 µs | 0.018× | Loro |
| `notebook` | Delivery p50 | 1.1 ms | 1.15 ms | 8.21 µs | 8.25 µs | 0.00746× | Loro |
| `notebook` | Delivery p95 | 2.48 ms | 3.08 ms | 33.1 µs | 36.5 µs | 0.0134× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 25.3 s | 27.6 s | 5.05 s | 5.49 s | 0.199× | Loro |
| `wire` | Operation p50 | 533 µs | 594 µs | 18.4 µs | 19.8 µs | 0.0345× | Loro |
| `wire` | Operation p95 | 1.22 ms | 1.26 ms | 82.4 µs | 92.7 µs | 0.0675× | Loro |
| `wire` | Delivery p50 | 1.81 ms | 2.02 ms | 376 µs | 420 µs | 0.208× | Loro |
| `wire` | Delivery p95 | 3.73 ms | 3.86 ms | 878 µs | 979 µs | 0.235× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 187 ms | 192 ms | 18.5 ms | 19.5 ms | 0.0985× | Loro |
| `crdt` | Delivery p50 | 966 µs | 1.1 ms | 145 µs | 161 µs | 0.15× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 213 ms | 220 ms | 31 ms | 34.7 ms | 0.146× | Loro |
| `notebook` | Delivery p50 | 1 ms | 1.1 ms | 121 µs | 153 µs | 0.12× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 213 ms | 220 ms | 43.7 ms | 44.6 ms | 0.205× | Loro |
| `wire` | Delivery p50 | 1.79 ms | 1.83 ms | 656 µs | 682 µs | 0.367× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 941 µs | 1.04 ms | 3.64 ms | 4.32 ms | 3.87× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 939 µs | 1.07 ms | 4.28 ms | 6.15 ms | 4.55× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 2.95 ms | 3.12 ms | 6.71 ms | 8.13 ms | 2.28× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.391× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
