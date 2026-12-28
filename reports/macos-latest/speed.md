# Speed, single consumer: macos-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `d38be46`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `d38be46` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.10.3, loro-sync 2.2.1 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 9 min 15 s |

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
| `crdt` | Load time | 2.61 ms | 7.44 ms | 1.47 ms | 1.86 ms | 1.78× | Yjs |
| `crdt` | Join time | 2.15 ms | 4.1 ms | 540 µs | 955 µs | 3.98× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.56 ms | 2.41 ms | 162 µs | 187 µs | 9.59× | Yjs |
| `crdt` | Decode time | 159 µs | 382 µs | 303 µs | 446 µs | 0.527× |  |
| `notebook` | Load time | 4.21 ms | 4.76 ms | 3.35 ms | 4.61 ms | 1.26× |  |
| `notebook` | Join time | 2.51 ms | 4 ms | 898 µs | 4.15 ms | 2.79× |  |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.17 ms | 3.33 ms | 189 µs | 193 µs | 11.5× | Yjs |
| `notebook` | Decode time | 128 µs | 161 µs | 641 µs | 655 µs | 0.199× | Loro |
| `wire` | Load time | 3.42 ms | 9.02 ms | 3.42 ms | 5.17 ms | 0.999× |  |
| `wire` | Join time | 4.19 ms | 7.95 ms | 2.63 ms | 6.72 ms | 1.59× |  |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.32 ms | 3.76 ms | 203 µs | 480 µs | 11.5× | Yjs |
| `wire` | Decode time | 139 µs | 168 µs | 585 µs | 1.45 ms | 0.237× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 30.5 ms | 51.8 ms | 23.8 ms | 28.4 ms | 1.28× |  |
| `crdt` | Join time | 31 ms | 49.3 ms | 10.8 ms | 20.8 ms | 2.87× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 16.9 ms | 33.6 ms | 1.46 ms | 1.67 ms | 11.5× | Yjs |
| `crdt` | Decode time | 1.35 ms | 4.83 ms | 2.81 ms | 3.06 ms | 0.479× |  |
| `crdt` | Peak memory | 364 MiB | 364 MiB | 129 MiB | 129 MiB | 2.82× | Yjs |
| `notebook` | Load time | 44.2 ms | 77.6 ms | 48.1 ms | 70.3 ms | 0.919× |  |
| `notebook` | Join time | 27.6 ms | 61.8 ms | 10.3 ms | 23.2 ms | 2.69× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 26.9 ms | 33.8 ms | 1.84 ms | 3.47 ms | 14.6× | Yjs |
| `notebook` | Decode time | 1.3 ms | 2.49 ms | 6.36 ms | 8.02 ms | 0.204× | Loro |
| `notebook` | Peak memory | 408 MiB | 408 MiB | 196 MiB | 196 MiB | 2.08× | Yjs |
| `wire` | Load time | 35.9 ms | 43.5 ms | 32.9 ms | 57.4 ms | 1.09× |  |
| `wire` | Join time | 28.8 ms | 30.6 ms | 10.6 ms | 17.1 ms | 2.73× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 19.4 ms | 25 ms | 1.76 ms | 2.08 ms | 11× | Yjs |
| `wire` | Decode time | 827 µs | 1.02 ms | 5.92 ms | 8.83 ms | 0.14× | Loro |
| `wire` | Peak memory | 337 MiB | 337 MiB | 213 MiB | 213 MiB | 1.58× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 7 µs | 7.29 µs | 8.71 µs | 8.83 µs | 0.804× | Loro |
| `crdt` | Operation p95 | 10 µs | 12 µs | 10.6 µs | 11.2 µs | 0.949× |  |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 11.4 µs | 11.9 µs | 8.67 µs | 9.04 µs | 1.31× | Yjs |
| `crdt` | Delivery p95 | 15.6 µs | 19.7 µs | 11 µs | 12 µs | 1.42× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 7.79 µs | 8.08 µs | 9.12 µs | 9.33 µs | 0.854× | Loro |
| `notebook` | Operation p95 | 9.83 µs | 11 µs | 11.4 µs | 14.5 µs | 0.861× |  |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11.2 µs | 11.5 µs | 9.58 µs | 9.96 µs | 1.17× | Yjs |
| `notebook` | Delivery p95 | 14 µs | 15.2 µs | 13.4 µs | 17 µs | 1.05× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 13.2 µs | 14.2 µs | 11 µs | 11.9 µs | 1.2× | Yjs |
| `wire` | Operation p95 | 18.9 µs | 23 µs | 15 µs | 36.5 µs | 1.26× |  |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 252 µs | 263 µs | 313 µs | 377 µs | 0.806× | Loro |
| `wire` | Delivery p95 | 334 µs | 419 µs | 424 µs | 764 µs | 0.788× |  |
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
| `crdt` | Measured time | 2.38 ms | 4.14 ms | 4.78 ms | 6.17 ms | 0.498× | Loro |
| `crdt` | Operation p50 | 30.8 µs | 35.6 µs | 80.4 µs | 88.7 µs | 0.383× | Loro |
| `crdt` | Operation p95 | 44.5 µs | 100 µs | 105 µs | 242 µs | 0.425× |  |
| `crdt` | Delivery p50 | 13.8 µs | 15.1 µs | 9.71 µs | 10.3 µs | 1.42× | Yjs |
| `crdt` | Delivery p95 | 26 µs | 84.9 µs | 13.9 µs | 47.2 µs | 1.87× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.98 ms | 3.46 ms | 5.07 ms | 6.22 ms | 0.588× | Loro |
| `notebook` | Operation p50 | 42.2 µs | 44.8 µs | 87.5 µs | 90.2 µs | 0.482× | Loro |
| `notebook` | Operation p95 | 81.2 µs | 171 µs | 104 µs | 265 µs | 0.779× |  |
| `notebook` | Delivery p50 | 13.2 µs | 14.1 µs | 10.8 µs | 11.6 µs | 1.22× | Yjs |
| `notebook` | Delivery p95 | 23.2 µs | 30 µs | 16.9 µs | 23.5 µs | 1.37× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 17.8 ms | 25.9 ms | 21.8 ms | 22.4 ms | 0.815× |  |
| `wire` | Operation p50 | 49.1 µs | 62.8 µs | 84.2 µs | 86.5 µs | 0.583× | Loro |
| `wire` | Operation p95 | 73.8 µs | 156 µs | 102 µs | 112 µs | 0.724× |  |
| `wire` | Delivery p50 | 277 µs | 394 µs | 325 µs | 349 µs | 0.852× |  |
| `wire` | Delivery p95 | 506 µs | 671 µs | 462 µs | 471 µs | 1.1× |  |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 95.5 µs | 105 µs | 38.3 µs | 41.7 µs | 2.49× | Yjs |
| `crdt` | Operation p95 | 158 µs | 223 µs | 59.2 µs | 109 µs | 2.66× |  |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 97.4 µs | 104 µs | 53.3 µs | 56.2 µs | 1.83× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 94.4 µs | 96.8 µs | 42.8 µs | 45.5 µs | 2.21× | Yjs |
| `notebook` | Operation p95 | 130 µs | 197 µs | 57.3 µs | 80 µs | 2.27× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 90.9 µs | 95.8 µs | 49 µs | 54.1 µs | 1.86× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 124 µs | 136 µs | 45.4 µs | 58.5 µs | 2.74× | Yjs |
| `wire` | Operation p95 | 236 µs | 252 µs | 103 µs | 147 µs | 2.3× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 698 µs | 732 µs | 587 µs | 996 µs | 1.19× |  |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 22.4 µs | 23.4 µs | 13.4 µs | 15 µs | 1.67× | Yjs |
| `crdt` | Operation p95 | 78.1 µs | 85.2 µs | 45.8 µs | 58.3 µs | 1.7× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 29.4 µs | 30.7 µs | 10.1 µs | 11.3 µs | 2.91× | Yjs |
| `crdt` | Delivery p95 | 95.5 µs | 103 µs | 38.4 µs | 39.8 µs | 2.49× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 30 µs | 34 µs | 24.2 µs | 26.4 µs | 1.24× | Yjs |
| `notebook` | Operation p95 | 59.2 µs | 124 µs | 80.5 µs | 91.5 µs | 0.736× |  |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 26.2 µs | 29.6 µs | 15.3 µs | 16.5 µs | 1.71× | Yjs |
| `notebook` | Delivery p95 | 60.8 µs | 112 µs | 52.8 µs | 64.9 µs | 1.15× |  |
| `notebook` | Document growth | 54.5 KiB | 54.5 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 103 µs | 120 µs | 49.8 µs | 53.2 µs | 2.06× | Yjs |
| `wire` | Operation p95 | 217 µs | 283 µs | 148 µs | 168 µs | 1.46× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 629 µs | 726 µs | 513 µs | 551 µs | 1.22× | Yjs |
| `wire` | Delivery p95 | 1.05 ms | 1.3 ms | 1.1 ms | 1.29 ms | 0.955× |  |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 8.38 µs | 9.17 µs | 5.54 µs | 5.67 µs | 1.51× | Yjs |
| `crdt` | Operation p95 | 15.3 µs | 31 µs | 17 µs | 17.3 µs | 0.904× |  |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 17.9 µs | 19.2 µs | 10.4 µs | 10.5 µs | 1.73× | Yjs |
| `crdt` | Delivery p95 | 30 µs | 65.6 µs | 32.2 µs | 35.4 µs | 0.931× |  |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 10.5 µs | 10.9 µs | 5.62 µs | 5.88 µs | 1.87× | Yjs |
| `notebook` | Operation p95 | 35.3 µs | 39.8 µs | 10 µs | 13.4 µs | 3.53× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 13.2 µs | 13.8 µs | 9.58 µs | 9.96 µs | 1.38× | Yjs |
| `notebook` | Delivery p95 | 43.7 µs | 45.8 µs | 12.5 µs | 18.2 µs | 3.49× |  |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 37.5 µs | 46.9 µs | 19 µs | 25.1 µs | 1.97× | Yjs |
| `wire` | Operation p95 | 87.2 µs | 111 µs | 53.5 µs | 60.2 µs | 1.63× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 531 µs | 553 µs | 984 µs | 1.07 ms | 0.54× | Loro |
| `wire` | Delivery p95 | 838 µs | 1.13 ms | 1.72 ms | 2.14 ms | 0.487× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 9.46 µs | 10.8 µs | 29.6 µs | 31.6 µs | 0.32× | Loro |
| `crdt` | Operation p95 | 28.1 µs | 47.9 µs | 141 µs | 155 µs | 0.199× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 36.8 µs | 41.8 µs | 16.7 µs | 17.5 µs | 2.2× | Yjs |
| `crdt` | Delivery p95 | 97.9 µs | 132 µs | 74.4 µs | 93.8 µs | 1.32× |  |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 11.9 µs | 34.3 µs | 64 µs | 68.7 µs | 0.186× | Loro |
| `notebook` | Operation p95 | 42.6 µs | 63 µs | 193 µs | 324 µs | 0.221× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 13 µs | 36.8 µs | 20.6 µs | 23.5 µs | 0.63× |  |
| `notebook` | Delivery p95 | 42.1 µs | 54.1 µs | 73.3 µs | 119 µs | 0.574× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 54.8 µs | 66.4 µs | 98.3 µs | 168 µs | 0.557× | Loro |
| `wire` | Operation p95 | 124 µs | 152 µs | 317 µs | 454 µs | 0.392× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 578 µs | 645 µs | 527 µs | 926 µs | 1.1× |  |
| `wire` | Delivery p95 | 1.16 ms | 1.63 ms | 1.49 ms | 2.21 ms | 0.776× |  |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 53.4 ms | 74.5 ms | 233 ms | 249 ms | 0.229× | Loro |
| `crdt` | Operation p50 | 16.5 µs | 19.4 µs | 80.4 µs | 81.5 µs | 0.205× | Loro |
| `crdt` | Operation p95 | 44.2 µs | 57.2 µs | 220 µs | 224 µs | 0.2× | Loro |
| `crdt` | Delivery p50 | 27.3 µs | 31.6 µs | 126 µs | 130 µs | 0.217× | Loro |
| `crdt` | Delivery p95 | 69.7 µs | 76.5 µs | 341 µs | 365 µs | 0.204× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 86.2 ms | 125 ms | 254 ms | 351 ms | 0.339× | Loro |
| `notebook` | Operation p50 | 22.9 µs | 30.1 µs | 83.5 µs | 93.5 µs | 0.275× | Loro |
| `notebook` | Operation p95 | 85.3 µs | 138 µs | 245 µs | 302 µs | 0.348× | Loro |
| `notebook` | Delivery p50 | 33.8 µs | 39 µs | 128 µs | 135 µs | 0.264× | Loro |
| `notebook` | Delivery p95 | 110 µs | 148 µs | 350 µs | 400 µs | 0.316× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 656 ms | 694 ms | 1.22 s | 1.27 s | 0.539× | Loro |
| `wire` | Operation p50 | 57.8 µs | 66.2 µs | 118 µs | 122 µs | 0.49× | Loro |
| `wire` | Operation p95 | 142 µs | 146 µs | 285 µs | 311 µs | 0.498× | Loro |
| `wire` | Delivery p50 | 590 µs | 609 µs | 967 µs | 1.09 ms | 0.61× | Loro |
| `wire` | Delivery p95 | 885 µs | 1.03 ms | 1.8 ms | 2.04 ms | 0.492× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 4.34 ms | 4.99 ms | 20.4 ms | 53 ms | 0.213× | Loro |
| `crdt` | Delivery p50 | 272 µs | 483 µs | 160 µs | 268 µs | 1.7× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.67 ms | 4.77 ms | 17.9 ms | 22.3 ms | 0.261× | Loro |
| `notebook` | Delivery p50 | 296 µs | 364 µs | 144 µs | 167 µs | 2.06× | Yjs |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 8.15 ms | 10.2 ms | 34.3 ms | 37.2 ms | 0.238× | Loro |
| `wire` | Delivery p50 | 1.03 ms | 1.68 ms | 1.19 ms | 1.33 ms | 0.86× |  |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 3.21 s | 3.31 s | 15.6 s | 17.1 s | 0.206× | Loro |
| `crdt` | Operation p50 | 82.3 µs | 83 µs | 496 µs | 532 µs | 0.166× | Loro |
| `crdt` | Operation p95 | 328 µs | 343 µs | 1.03 ms | 1.37 ms | 0.317× | Loro |
| `crdt` | Delivery p50 | 153 µs | 158 µs | 959 µs | 1.01 ms | 0.16× | Loro |
| `crdt` | Delivery p95 | 600 µs | 617 µs | 2.02 ms | 2.55 ms | 0.297× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 2.44 s | 2.57 s | 15 s | 19.1 s | 0.163× | Loro |
| `notebook` | Operation p50 | 72.7 µs | 74.6 µs | 487 µs | 640 µs | 0.149× | Loro |
| `notebook` | Operation p95 | 183 µs | 209 µs | 1.07 ms | 1.47 ms | 0.171× | Loro |
| `notebook` | Delivery p50 | 134 µs | 136 µs | 934 µs | 1.24 ms | 0.143× | Loro |
| `notebook` | Delivery p95 | 348 µs | 370 µs | 2.06 ms | 2.69 ms | 0.169× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 7.38 s | 8.37 s | 25.4 s | 28 s | 0.291× | Loro |
| `wire` | Operation p50 | 88.9 µs | 99.4 µs | 527 µs | 584 µs | 0.169× | Loro |
| `wire` | Operation p95 | 268 µs | 381 µs | 1.21 ms | 1.52 ms | 0.221× | Loro |
| `wire` | Delivery p50 | 567 µs | 587 µs | 1.87 ms | 2.13 ms | 0.304× | Loro |
| `wire` | Delivery p95 | 1.2 ms | 1.33 ms | 3.72 ms | 4.56 ms | 0.323× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 31.4 ms | 32.6 ms | 191 ms | 228 ms | 0.164× | Loro |
| `crdt` | Delivery p50 | 475 µs | 530 µs | 1.01 ms | 1.12 ms | 0.472× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 53.2 ms | 67 ms | 222 ms | 234 ms | 0.24× | Loro |
| `notebook` | Delivery p50 | 560 µs | 625 µs | 1.1 ms | 1.13 ms | 0.51× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 75.7 ms | 81.1 ms | 248 ms | 264 ms | 0.306× | Loro |
| `wire` | Delivery p50 | 1.46 ms | 1.61 ms | 2.24 ms | 2.3 ms | 0.653× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 6.86 ms | 7.27 ms | 1.03 ms | 1.08 ms | 6.65× | Yjs |
| `crdt` | Catch-up bytes | 9.49 KiB | 9.49 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.7 KiB | 13.7 KiB | 14 KiB | 14 KiB | 0.973× |  |
| `notebook` | Catch-up time | 7.12 ms | 7.92 ms | 1.14 ms | 1.89 ms | 6.23× | Yjs |
| `notebook` | Catch-up bytes | 9.49 KiB | 9.49 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.979× |  |
| `wire` | Catch-up time | 11.2 ms | 16 ms | 5.7 ms | 15.5 ms | 1.96× |  |
| `wire` | Catch-up bytes | 9.52 KiB | 9.52 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.7 KiB | 14.7 KiB | 0.999× |  |
