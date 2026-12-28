# Speed, single consumer: macos-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `c66762b`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `c66762b` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 7 min 14 s |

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
| `crdt` | Load time | 2.15 ms | 2.42 ms | 1.66 ms | 2 ms | 1.29× | Yjs |
| `crdt` | Join time | 1.46 ms | 2.03 ms | 789 µs | 864 µs | 1.86× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.38 ms | 1.57 ms | 186 µs | 210 µs | 7.43× | Yjs |
| `crdt` | Decode time | 179 µs | 194 µs | 332 µs | 407 µs | 0.539× | Loro |
| `notebook` | Load time | 3.18 ms | 3.54 ms | 3.13 ms | 3.9 ms | 1.02× |  |
| `notebook` | Join time | 1.6 ms | 2.45 ms | 943 µs | 1.05 ms | 1.7× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.62 ms | 1.88 ms | 194 µs | 214 µs | 8.36× | Yjs |
| `notebook` | Decode time | 155 µs | 169 µs | 552 µs | 593 µs | 0.281× | Loro |
| `wire` | Load time | 3.2 ms | 3.31 ms | 3.19 ms | 3.55 ms | 1× |  |
| `wire` | Join time | 3.58 ms | 3.97 ms | 2.55 ms | 2.62 ms | 1.4× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 1.66 ms | 1.72 ms | 206 µs | 211 µs | 8.04× | Yjs |
| `wire` | Decode time | 157 µs | 161 µs | 568 µs | 728 µs | 0.276× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 23.1 ms | 30.1 ms | 18 ms | 19.2 ms | 1.28× |  |
| `crdt` | Join time | 15.3 ms | 15.9 ms | 5.07 ms | 5.42 ms | 3.01× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 13.8 ms | 15.5 ms | 1.39 ms | 1.6 ms | 9.91× | Yjs |
| `crdt` | Decode time | 1.12 ms | 1.65 ms | 2.5 ms | 2.71 ms | 0.445× | Loro |
| `crdt` | Peak memory | 215 MiB | 215 MiB | 129 MiB | 129 MiB | 1.67× | Yjs |
| `notebook` | Load time | 35.5 ms | 37.1 ms | 31.5 ms | 53.9 ms | 1.13× |  |
| `notebook` | Join time | 21.1 ms | 24.5 ms | 7.39 ms | 10.3 ms | 2.85× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 17.3 ms | 18.9 ms | 1.61 ms | 2.08 ms | 10.7× | Yjs |
| `notebook` | Decode time | 1.42 ms | 1.58 ms | 4.68 ms | 4.87 ms | 0.304× | Loro |
| `notebook` | Peak memory | 275 MiB | 275 MiB | 196 MiB | 196 MiB | 1.41× | Yjs |
| `wire` | Load time | 33 ms | 37.2 ms | 34.1 ms | 34.7 ms | 0.967× |  |
| `wire` | Join time | 21 ms | 31.3 ms | 9.88 ms | 10.3 ms | 2.12× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 18.1 ms | 24.1 ms | 1.73 ms | 2.28 ms | 10.5× | Yjs |
| `wire` | Decode time | 1.48 ms | 1.69 ms | 4.81 ms | 5.13 ms | 0.307× | Loro |
| `wire` | Peak memory | 245 MiB | 245 MiB | 214 MiB | 214 MiB | 1.15× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.04 µs | 3.5 µs | 9.33 µs | 9.83 µs | 0.326× | Loro |
| `crdt` | Operation p95 | 10.4 µs | 13.6 µs | 31.5 µs | 41.3 µs | 0.329× |  |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 12.4 µs | 12.7 µs | 9.5 µs | 9.92 µs | 1.31× | Yjs |
| `crdt` | Delivery p95 | 34.3 µs | 47 µs | 33.4 µs | 43.2 µs | 1.03× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 3.62 µs | 3.79 µs | 9.58 µs | 9.79 µs | 0.378× | Loro |
| `notebook` | Operation p95 | 9.38 µs | 12.2 µs | 29 µs | 31.9 µs | 0.324× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11.5 µs | 11.8 µs | 10.5 µs | 10.6 µs | 1.1× |  |
| `notebook` | Delivery p95 | 26.2 µs | 35.5 µs | 30.5 µs | 35.5 µs | 0.859× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 7.38 µs | 8.17 µs | 12 µs | 12.1 µs | 0.617× | Loro |
| `wire` | Operation p95 | 14.3 µs | 29.6 µs | 32.7 µs | 38.4 µs | 0.437× |  |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 282 µs | 299 µs | 384 µs | 391 µs | 0.735× | Loro |
| `wire` | Delivery p95 | 510 µs | 659 µs | 794 µs | 963 µs | 0.643× |  |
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
| `crdt` | Measured time | 1.86 ms | 1.92 ms | 5.77 ms | 7.04 ms | 0.322× | Loro |
| `crdt` | Operation p50 | 20.9 µs | 21.8 µs | 88.5 µs | 92.8 µs | 0.236× | Loro |
| `crdt` | Operation p95 | 41.2 µs | 67.8 µs | 172 µs | 235 µs | 0.239× | Loro |
| `crdt` | Delivery p50 | 9.12 µs | 9.88 µs | 10.8 µs | 10.9 µs | 0.842× | Loro |
| `crdt` | Delivery p95 | 16.8 µs | 17.8 µs | 23.8 µs | 47.4 µs | 0.705× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.06 ms | 3.15 ms | 4.84 ms | 6.42 ms | 0.426× | Loro |
| `notebook` | Operation p50 | 27.9 µs | 30 µs | 81.7 µs | 83 µs | 0.341× | Loro |
| `notebook` | Operation p95 | 42.5 µs | 112 µs | 100 µs | 208 µs | 0.424× |  |
| `notebook` | Delivery p50 | 8.71 µs | 10.4 µs | 10.6 µs | 11.8 µs | 0.82× | Loro |
| `notebook` | Delivery p95 | 14.5 µs | 35.1 µs | 18 µs | 31 µs | 0.803× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 19.2 ms | 26 ms | 34.6 ms | 42.8 ms | 0.556× |  |
| `wire` | Operation p50 | 33.8 µs | 38 µs | 96.2 µs | 102 µs | 0.351× | Loro |
| `wire` | Operation p95 | 102 µs | 141 µs | 279 µs | 300 µs | 0.364× |  |
| `wire` | Delivery p50 | 295 µs | 343 µs | 425 µs | 603 µs | 0.694× | Loro |
| `wire` | Delivery p95 | 613 µs | 819 µs | 1.08 ms | 1.12 ms | 0.568× |  |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 81 µs | 82.7 µs | 46.5 µs | 51.2 µs | 1.74× | Yjs |
| `crdt` | Operation p95 | 106 µs | 127 µs | 91.4 µs | 121 µs | 1.16× |  |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 72 µs | 74 µs | 55.8 µs | 64.1 µs | 1.29× |  |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 74.6 µs | 83 µs | 49.3 µs | 53.8 µs | 1.51× |  |
| `notebook` | Operation p95 | 91.4 µs | 130 µs | 63.9 µs | 146 µs | 1.43× |  |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 65.3 µs | 73.5 µs | 58.3 µs | 59.3 µs | 1.12× |  |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 64.2 µs | 70.5 µs | 39.7 µs | 44.6 µs | 1.62× | Yjs |
| `wire` | Operation p95 | 90.4 µs | 95 µs | 54.9 µs | 61.9 µs | 1.65× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 478 µs | 489 µs | 551 µs | 611 µs | 0.868× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 16.6 µs | 17.7 µs | 12.8 µs | 13.6 µs | 1.3× | Yjs |
| `crdt` | Operation p95 | 25.7 µs | 32.9 µs | 17.8 µs | 24.2 µs | 1.44× |  |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 29.2 µs | 31 µs | 9.58 µs | 10.4 µs | 3.05× | Yjs |
| `crdt` | Delivery p95 | 40.2 µs | 53.5 µs | 15.1 µs | 19.3 µs | 2.66× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 27 µs | 27.5 µs | 21 µs | 21.2 µs | 1.29× | Yjs |
| `notebook` | Operation p95 | 37 µs | 43.4 µs | 26.1 µs | 28.8 µs | 1.42× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 26.2 µs | 26.9 µs | 11.9 µs | 12.1 µs | 2.2× | Yjs |
| `notebook` | Delivery p95 | 36.7 µs | 39.7 µs | 17 µs | 17.8 µs | 2.16× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 43.3 µs | 45.5 µs | 39.3 µs | 43.5 µs | 1.1× |  |
| `wire` | Operation p95 | 70.8 µs | 107 µs | 77 µs | 106 µs | 0.92× |  |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 315 µs | 360 µs | 401 µs | 459 µs | 0.785× |  |
| `wire` | Delivery p95 | 485 µs | 710 µs | 538 µs | 729 µs | 0.901× |  |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.71 µs | 3.83 µs | 5.12 µs | 5.25 µs | 0.724× | Loro |
| `crdt` | Operation p95 | 5.79 µs | 8.04 µs | 6.54 µs | 6.67 µs | 0.885× |  |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 23.3 µs | 24.3 µs | 8.96 µs | 9.04 µs | 2.6× | Yjs |
| `crdt` | Delivery p95 | 34.1 µs | 41.1 µs | 11.3 µs | 11.4 µs | 3.02× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 5.96 µs | 6 µs | 5.38 µs | 5.62 µs | 1.11× |  |
| `notebook` | Operation p95 | 8.46 µs | 12.2 µs | 7.67 µs | 9.54 µs | 1.1× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 15.2 µs | 15.2 µs | 8.75 µs | 9.58 µs | 1.73× | Yjs |
| `notebook` | Delivery p95 | 21 µs | 31.8 µs | 10.5 µs | 12.1 µs | 2× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 10.4 µs | 11 µs | 7.71 µs | 9.38 µs | 1.35× | Yjs |
| `wire` | Operation p95 | 14.4 µs | 16.5 µs | 13 µs | 24.9 µs | 1.1× |  |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 275 µs | 317 µs | 375 µs | 459 µs | 0.735× | Loro |
| `wire` | Delivery p95 | 379 µs | 385 µs | 478 µs | 801 µs | 0.793× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.08 µs | 3.17 µs | 23.2 µs | 23.8 µs | 0.133× | Loro |
| `crdt` | Operation p95 | 4 µs | 4.29 µs | 34.3 µs | 42.1 µs | 0.117× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 28.4 µs | 28.5 µs | 12.9 µs | 13.1 µs | 2.2× | Yjs |
| `crdt` | Delivery p95 | 32 µs | 36.1 µs | 18 µs | 27.2 µs | 1.77× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 6.83 µs | 7.42 µs | 53.4 µs | 54.9 µs | 0.128× | Loro |
| `notebook` | Operation p95 | 8.88 µs | 10.8 µs | 67.8 µs | 86.2 µs | 0.131× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 13.8 µs | 14.8 µs | 18 µs | 18.8 µs | 0.768× | Loro |
| `notebook` | Delivery p95 | 17.9 µs | 21 µs | 25.9 µs | 28 µs | 0.69× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 14.1 µs | 15 µs | 68.5 µs | 69.8 µs | 0.206× | Loro |
| `wire` | Operation p95 | 19.8 µs | 28.3 µs | 88 µs | 98 µs | 0.225× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 346 µs | 361 µs | 387 µs | 409 µs | 0.894× | Loro |
| `wire` | Delivery p95 | 425 µs | 585 µs | 493 µs | 508 µs | 0.861× |  |
| `wire` | Document growth | 2.63 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 11.9 ms | 12.1 ms | 152 ms | 158 ms | 0.0783× | Loro |
| `crdt` | Operation p50 | 3.5 µs | 3.54 µs | 57.8 µs | 59.6 µs | 0.0606× | Loro |
| `crdt` | Operation p95 | 4.5 µs | 4.62 µs | 99.1 µs | 110 µs | 0.0454× | Loro |
| `crdt` | Delivery p50 | 7.79 µs | 8.04 µs | 91.8 µs | 98.5 µs | 0.0849× | Loro |
| `crdt` | Delivery p95 | 10 µs | 10.4 µs | 177 µs | 189 µs | 0.0564× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 13.9 ms | 14.1 ms | 152 ms | 156 ms | 0.0918× | Loro |
| `notebook` | Operation p50 | 5.25 µs | 5.33 µs | 58.8 µs | 60.5 µs | 0.0894× | Loro |
| `notebook` | Operation p95 | 6.83 µs | 6.96 µs | 96.6 µs | 98 µs | 0.0707× | Loro |
| `notebook` | Delivery p50 | 7.88 µs | 8.04 µs | 92.2 µs | 94.3 µs | 0.0854× | Loro |
| `notebook` | Delivery p95 | 10.1 µs | 10.4 µs | 169 µs | 171 µs | 0.0597× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 359 ms | 416 ms | 552 ms | 680 ms | 0.65× | Loro |
| `wire` | Operation p50 | 11.2 µs | 11.9 µs | 68.6 µs | 78 µs | 0.163× | Loro |
| `wire` | Operation p95 | 30.2 µs | 53.1 µs | 110 µs | 138 µs | 0.274× | Loro |
| `wire` | Delivery p50 | 327 µs | 338 µs | 473 µs | 507 µs | 0.69× | Loro |
| `wire` | Delivery p95 | 592 µs | 750 µs | 606 µs | 841 µs | 0.977× |  |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 1.81 ms | 1.91 ms | 15.8 ms | 38.1 ms | 0.115× | Loro |
| `crdt` | Delivery p50 | 110 µs | 145 µs | 137 µs | 140 µs | 0.805× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 3.15 ms | 3.32 ms | 17.6 ms | 17.9 ms | 0.179× | Loro |
| `notebook` | Delivery p50 | 116 µs | 146 µs | 135 µs | 143 µs | 0.86× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 4.19 ms | 4.29 ms | 18.7 ms | 19.2 ms | 0.224× | Loro |
| `wire` | Delivery p50 | 576 µs | 615 µs | 734 µs | 850 µs | 0.785× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 207 ms | 262 ms | 13.6 s | 15.7 s | 0.0152× | Loro |
| `crdt` | Operation p50 | 3.79 µs | 4.21 µs | 460 µs | 538 µs | 0.00824× | Loro |
| `crdt` | Operation p95 | 20.2 µs | 24.8 µs | 847 µs | 1.06 ms | 0.0238× | Loro |
| `crdt` | Delivery p50 | 8.38 µs | 9.25 µs | 888 µs | 1.04 ms | 0.00943× | Loro |
| `crdt` | Delivery p95 | 38.8 µs | 51.4 µs | 1.65 ms | 2.03 ms | 0.0235× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 268 ms | 361 ms | 14.8 s | 16.9 s | 0.0182× | Loro |
| `notebook` | Operation p50 | 6 µs | 6.88 µs | 498 µs | 517 µs | 0.0121× | Loro |
| `notebook` | Operation p95 | 26.3 µs | 40.8 µs | 924 µs | 1.49 ms | 0.0285× | Loro |
| `notebook` | Delivery p50 | 8.75 µs | 9.83 µs | 956 µs | 980 µs | 0.00916× | Loro |
| `notebook` | Delivery p95 | 36.9 µs | 57.7 µs | 1.79 ms | 2.74 ms | 0.0205× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 3.4 s | 3.8 s | 20.6 s | 21.3 s | 0.165× | Loro |
| `wire` | Operation p50 | 10.8 µs | 11.3 µs | 485 µs | 523 µs | 0.0222× | Loro |
| `wire` | Operation p95 | 17.2 µs | 26 µs | 947 µs | 958 µs | 0.0182× | Loro |
| `wire` | Delivery p50 | 324 µs | 336 µs | 1.49 ms | 1.54 ms | 0.218× | Loro |
| `wire` | Delivery p95 | 395 µs | 600 µs | 2.82 ms | 2.96 ms | 0.14× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 14.8 ms | 15 ms | 181 ms | 199 ms | 0.0817× | Loro |
| `crdt` | Delivery p50 | 95 µs | 99.6 µs | 980 µs | 1.08 ms | 0.097× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 30.2 ms | 30.5 ms | 188 ms | 213 ms | 0.161× | Loro |
| `notebook` | Delivery p50 | 141 µs | 146 µs | 903 µs | 1.02 ms | 0.156× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 38.8 ms | 41.2 ms | 219 ms | 236 ms | 0.177× | Loro |
| `wire` | Delivery p50 | 613 µs | 638 µs | 1.79 ms | 2.07 ms | 0.343× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 4.03 ms | 4.08 ms | 1.06 ms | 1.29 ms | 3.81× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 4.18 ms | 5.4 ms | 960 µs | 1.05 ms | 4.36× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 8.82 ms | 10.9 ms | 3.02 ms | 4.3 ms | 2.92× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.391× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.994× |  |
