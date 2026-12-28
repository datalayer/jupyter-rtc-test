# Speed, single consumer: macos-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `262a0ea`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `262a0ea` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 8 min 23 s |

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
| `crdt` | Load time | 4.11 ms | 8.65 ms | 1.96 ms | 3.84 ms | 2.1× |  |
| `crdt` | Join time | 2.81 ms | 3.75 ms | 688 µs | 4.98 ms | 4.09× |  |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.57 ms | 4.48 ms | 197 µs | 353 µs | 7.95× | Yjs |
| `crdt` | Decode time | 232 µs | 480 µs | 333 µs | 736 µs | 0.699× |  |
| `notebook` | Load time | 8.31 ms | 12.5 ms | 6.69 ms | 8.16 ms | 1.24× |  |
| `notebook` | Join time | 4.05 ms | 5.89 ms | 1.28 ms | 2.81 ms | 3.17× |  |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 3.41 ms | 4.58 ms | 291 µs | 443 µs | 11.7× | Yjs |
| `notebook` | Decode time | 280 µs | 321 µs | 973 µs | 1.64 ms | 0.288× | Loro |
| `wire` | Load time | 5.35 ms | 8.61 ms | 3.95 ms | 5.06 ms | 1.35× |  |
| `wire` | Join time | 7.72 ms | 11.3 ms | 4.36 ms | 5.33 ms | 1.77× |  |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.01 ms | 3.26 ms | 236 µs | 489 µs | 8.52× | Yjs |
| `wire` | Decode time | 230 µs | 346 µs | 900 µs | 971 µs | 0.255× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 23.7 ms | 26.1 ms | 35.1 ms | 41.1 ms | 0.677× |  |
| `crdt` | Join time | 15.5 ms | 22.5 ms | 5.45 ms | 9.45 ms | 2.84× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 15.2 ms | 18.5 ms | 1.55 ms | 1.71 ms | 9.77× | Yjs |
| `crdt` | Decode time | 1.1 ms | 2.02 ms | 2.38 ms | 2.99 ms | 0.463× | Loro |
| `crdt` | Peak memory | 215 MiB | 215 MiB | 129 MiB | 129 MiB | 1.67× | Yjs |
| `notebook` | Load time | 42.5 ms | 56.9 ms | 42.8 ms | 44.3 ms | 0.993× |  |
| `notebook` | Join time | 23.9 ms | 38.5 ms | 8.37 ms | 11.3 ms | 2.86× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 19.5 ms | 30.8 ms | 1.8 ms | 2.16 ms | 10.8× | Yjs |
| `notebook` | Decode time | 1.29 ms | 3.64 ms | 5.28 ms | 5.43 ms | 0.244× | Loro |
| `notebook` | Peak memory | 275 MiB | 275 MiB | 195 MiB | 195 MiB | 1.41× | Yjs |
| `wire` | Load time | 46.4 ms | 58 ms | 39.9 ms | 56.1 ms | 1.16× |  |
| `wire` | Join time | 24.8 ms | 44.2 ms | 13 ms | 51.6 ms | 1.91× |  |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 22.9 ms | 31.3 ms | 1.85 ms | 3.19 ms | 12.4× | Yjs |
| `wire` | Decode time | 1.12 ms | 1.76 ms | 5.77 ms | 6.65 ms | 0.195× | Loro |
| `wire` | Peak memory | 242 MiB | 242 MiB | 213 MiB | 213 MiB | 1.14× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.04 µs | 3.08 µs | 9.58 µs | 10.8 µs | 0.317× | Loro |
| `crdt` | Operation p95 | 9.5 µs | 9.75 µs | 28.4 µs | 31.3 µs | 0.334× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 11.5 µs | 12.5 µs | 9.62 µs | 11.2 µs | 1.19× | Yjs |
| `crdt` | Delivery p95 | 30.9 µs | 38.6 µs | 30.9 µs | 32.4 µs | 1× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 3.67 µs | 3.92 µs | 9.58 µs | 9.62 µs | 0.383× | Loro |
| `notebook` | Operation p95 | 5.96 µs | 11.7 µs | 28.4 µs | 29.8 µs | 0.21× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11.2 µs | 12.2 µs | 10.2 µs | 10.3 µs | 1.1× |  |
| `notebook` | Delivery p95 | 20.4 µs | 37.3 µs | 30.7 µs | 33.6 µs | 0.665× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 9.25 µs | 19.9 µs | 12.2 µs | 12.5 µs | 0.755× |  |
| `wire` | Operation p95 | 37.2 µs | 43.8 µs | 42.9 µs | 43.7 µs | 0.868× |  |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 398 µs | 568 µs | 381 µs | 389 µs | 1.04× |  |
| `wire` | Delivery p95 | 795 µs | 969 µs | 1.09 ms | 1.13 ms | 0.73× | Loro |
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
| `crdt` | Measured time | 1.94 ms | 4.92 ms | 5.81 ms | 6.39 ms | 0.333× | Loro |
| `crdt` | Operation p50 | 23.9 µs | 58.5 µs | 98.2 µs | 104 µs | 0.243× | Loro |
| `crdt` | Operation p95 | 42.1 µs | 95 µs | 121 µs | 260 µs | 0.348× | Loro |
| `crdt` | Delivery p50 | 9.29 µs | 31 µs | 9.83 µs | 10.4 µs | 0.945× |  |
| `crdt` | Delivery p95 | 25.7 µs | 52 µs | 13.4 µs | 30.8 µs | 1.91× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.48 ms | 4.6 ms | 5.93 ms | 7.75 ms | 0.419× | Loro |
| `notebook` | Operation p50 | 35.4 µs | 78.6 µs | 84 µs | 104 µs | 0.421× | Loro |
| `notebook` | Operation p95 | 58.2 µs | 103 µs | 128 µs | 293 µs | 0.456× | Loro |
| `notebook` | Delivery p50 | 9.17 µs | 28.8 µs | 11.2 µs | 12.9 µs | 0.818× |  |
| `notebook` | Delivery p95 | 20.8 µs | 54.8 µs | 19.6 µs | 98 µs | 1.06× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 20.2 ms | 21.9 ms | 28.8 ms | 32.4 ms | 0.7× | Loro |
| `wire` | Operation p50 | 34 µs | 37.7 µs | 96 µs | 109 µs | 0.355× | Loro |
| `wire` | Operation p95 | 108 µs | 122 µs | 261 µs | 283 µs | 0.412× | Loro |
| `wire` | Delivery p50 | 308 µs | 325 µs | 407 µs | 433 µs | 0.756× | Loro |
| `wire` | Delivery p95 | 661 µs | 763 µs | 854 µs | 1.07 ms | 0.775× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 91.4 µs | 103 µs | 46.1 µs | 48 µs | 1.98× | Yjs |
| `crdt` | Operation p95 | 161 µs | 226 µs | 70.9 µs | 174 µs | 2.27× |  |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 78.2 µs | 88.9 µs | 56.3 µs | 63.8 µs | 1.39× |  |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 50.5 µs | 79.2 µs | 39.4 µs | 42.9 µs | 1.28× |  |
| `notebook` | Operation p95 | 87.2 µs | 245 µs | 55.8 µs | 76.5 µs | 1.56× |  |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 56.5 µs | 65.8 µs | 50.6 µs | 54.7 µs | 1.12× |  |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 86 µs | 115 µs | 46.8 µs | 56 µs | 1.84× | Yjs |
| `wire` | Operation p95 | 170 µs | 251 µs | 114 µs | 144 µs | 1.49× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 558 µs | 896 µs | 781 µs | 1.03 ms | 0.715× |  |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 18 µs | 18.5 µs | 13.3 µs | 14.2 µs | 1.35× | Yjs |
| `crdt` | Operation p95 | 39.3 µs | 70.4 µs | 32.7 µs | 48.8 µs | 1.2× |  |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 31.3 µs | 32.2 µs | 9.75 µs | 10.8 µs | 3.21× | Yjs |
| `crdt` | Delivery p95 | 50.1 µs | 109 µs | 24 µs | 36.5 µs | 2.09× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 30.1 µs | 30.6 µs | 23.8 µs | 25.3 µs | 1.26× | Yjs |
| `notebook` | Operation p95 | 47.2 µs | 111 µs | 79.3 µs | 87 µs | 0.595× |  |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 29.6 µs | 29.7 µs | 14.4 µs | 15.2 µs | 2.05× | Yjs |
| `notebook` | Delivery p95 | 50.2 µs | 104 µs | 49.5 µs | 57 µs | 1.01× |  |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 82.2 µs | 115 µs | 38.3 µs | 40.8 µs | 2.14× | Yjs |
| `wire` | Operation p95 | 247 µs | 275 µs | 148 µs | 161 µs | 1.66× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 623 µs | 746 µs | 388 µs | 397 µs | 1.61× | Yjs |
| `wire` | Delivery p95 | 1.16 ms | 1.42 ms | 1.21 ms | 1.28 ms | 0.959× |  |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.83 µs | 4.04 µs | 5.71 µs | 7.17 µs | 0.672× | Loro |
| `crdt` | Operation p95 | 11.1 µs | 15.8 µs | 17.5 µs | 24 µs | 0.632× |  |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 23.9 µs | 24.7 µs | 10.6 µs | 13.5 µs | 2.25× | Yjs |
| `crdt` | Delivery p95 | 75.4 µs | 94.7 µs | 33.2 µs | 43.9 µs | 2.27× |  |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 7 µs | 8.88 µs | 7.08 µs | 7.71 µs | 0.988× |  |
| `notebook` | Operation p95 | 21 µs | 27.4 µs | 20.9 µs | 21.9 µs | 1× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 16.9 µs | 21.3 µs | 11.6 µs | 13.2 µs | 1.46× | Yjs |
| `notebook` | Delivery p95 | 54.4 µs | 80.2 µs | 41.7 µs | 51.9 µs | 1.31× |  |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 14.8 µs | 21.2 µs | 10.2 µs | 13.2 µs | 1.45× |  |
| `wire` | Operation p95 | 75.6 µs | 84.8 µs | 41.5 µs | 63.5 µs | 1.82× |  |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 357 µs | 571 µs | 527 µs | 742 µs | 0.677× |  |
| `wire` | Delivery p95 | 1.03 ms | 1.3 ms | 1.61 ms | 1.88 ms | 0.642× |  |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.5 µs | 3.54 µs | 26.8 µs | 31 µs | 0.131× | Loro |
| `crdt` | Operation p95 | 7.04 µs | 10.6 µs | 84.1 µs | 116 µs | 0.0838× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 31.6 µs | 32.1 µs | 15.4 µs | 18 µs | 2.06× | Yjs |
| `crdt` | Delivery p95 | 65.9 µs | 89 µs | 46.8 µs | 56 µs | 1.41× |  |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 8.42 µs | 24.1 µs | 59.6 µs | 87.8 µs | 0.141× | Loro |
| `notebook` | Operation p95 | 34.5 µs | 48.9 µs | 195 µs | 375 µs | 0.177× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 16.8 µs | 51.7 µs | 19.8 µs | 32.5 µs | 0.852× |  |
| `notebook` | Delivery p95 | 70.4 µs | 94.4 µs | 91.4 µs | 165 µs | 0.771× |  |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 22.5 µs | 27.8 µs | 86.5 µs | 107 µs | 0.261× | Loro |
| `wire` | Operation p95 | 61.7 µs | 97.2 µs | 290 µs | 346 µs | 0.213× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 512 µs | 589 µs | 496 µs | 774 µs | 1.03× |  |
| `wire` | Delivery p95 | 853 µs | 1.43 ms | 1.39 ms | 1.62 ms | 0.612× |  |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 17.9 ms | 19.8 ms | 180 ms | 206 ms | 0.0994× | Loro |
| `crdt` | Operation p50 | 3.88 µs | 4.46 µs | 66 µs | 68 µs | 0.0587× | Loro |
| `crdt` | Operation p95 | 12.6 µs | 13 µs | 138 µs | 158 µs | 0.0909× | Loro |
| `crdt` | Delivery p50 | 8.29 µs | 9.42 µs | 105 µs | 110 µs | 0.0792× | Loro |
| `crdt` | Delivery p95 | 28.7 µs | 29.5 µs | 204 µs | 249 µs | 0.141× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 19 ms | 23 ms | 147 ms | 183 ms | 0.129× | Loro |
| `notebook` | Operation p50 | 5.58 µs | 6.17 µs | 59 µs | 73.9 µs | 0.0947× | Loro |
| `notebook` | Operation p95 | 18.6 µs | 19.2 µs | 90.6 µs | 152 µs | 0.205× | Loro |
| `notebook` | Delivery p50 | 8.38 µs | 9.25 µs | 91.5 µs | 119 µs | 0.0915× | Loro |
| `notebook` | Delivery p95 | 28.8 µs | 29.2 µs | 157 µs | 238 µs | 0.183× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 522 ms | 555 ms | 801 ms | 914 ms | 0.652× | Loro |
| `wire` | Operation p50 | 18.9 µs | 26.5 µs | 86.3 µs | 96.2 µs | 0.219× | Loro |
| `wire` | Operation p95 | 49.2 µs | 55.4 µs | 236 µs | 239 µs | 0.209× | Loro |
| `wire` | Delivery p50 | 440 µs | 493 µs | 572 µs | 646 µs | 0.769× |  |
| `wire` | Delivery p95 | 698 µs | 745 µs | 1.27 ms | 1.45 ms | 0.548× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 1.92 ms | 3.15 ms | 16.7 ms | 20.7 ms | 0.115× | Loro |
| `crdt` | Delivery p50 | 127 µs | 151 µs | 124 µs | 141 µs | 1.02× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.08 ms | 6.01 ms | 22.6 ms | 27.9 ms | 0.18× | Loro |
| `notebook` | Delivery p50 | 140 µs | 141 µs | 158 µs | 286 µs | 0.886× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 6.45 ms | 8.28 ms | 24.6 ms | 55 ms | 0.263× | Loro |
| `wire` | Delivery p50 | 1.23 ms | 1.27 ms | 921 µs | 1.97 ms | 1.34× |  |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 148 ms | 190 ms | 15.3 s | 16.2 s | 0.00969× | Loro |
| `crdt` | Operation p50 | 3.67 µs | 3.88 µs | 504 µs | 510 µs | 0.00728× | Loro |
| `crdt` | Operation p95 | 10.8 µs | 16.1 µs | 1 ms | 1.31 ms | 0.0108× | Loro |
| `crdt` | Delivery p50 | 7.92 µs | 8.46 µs | 967 µs | 989 µs | 0.00819× | Loro |
| `crdt` | Delivery p95 | 24 µs | 31.2 µs | 1.95 ms | 2.46 ms | 0.0123× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 193 ms | 270 ms | 16.9 s | 21.7 s | 0.0114× | Loro |
| `notebook` | Operation p50 | 5.71 µs | 6.75 µs | 515 µs | 636 µs | 0.0111× | Loro |
| `notebook` | Operation p95 | 18.3 µs | 30.9 µs | 1.37 ms | 1.76 ms | 0.0134× | Loro |
| `notebook` | Delivery p50 | 8.5 µs | 9.83 µs | 989 µs | 1.19 ms | 0.0086× | Loro |
| `notebook` | Delivery p95 | 26.8 µs | 38.1 µs | 2.59 ms | 3.26 ms | 0.0103× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 5.13 s | 6.45 s | 21.9 s | 26.4 s | 0.235× | Loro |
| `wire` | Operation p50 | 16 µs | 26 µs | 513 µs | 555 µs | 0.0313× | Loro |
| `wire` | Operation p95 | 62.4 µs | 66.6 µs | 1.16 ms | 1.45 ms | 0.054× | Loro |
| `wire` | Delivery p50 | 405 µs | 581 µs | 1.6 ms | 1.8 ms | 0.253× | Loro |
| `wire` | Delivery p95 | 929 µs | 960 µs | 3.29 ms | 4.28 ms | 0.283× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 24.8 ms | 25 ms | 230 ms | 264 ms | 0.108× | Loro |
| `crdt` | Delivery p50 | 197 µs | 202 µs | 1.17 ms | 1.4 ms | 0.168× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 28 ms | 30.2 ms | 247 ms | 265 ms | 0.113× | Loro |
| `notebook` | Delivery p50 | 105 µs | 128 µs | 1.14 ms | 1.28 ms | 0.0917× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 46.6 ms | 49.8 ms | 223 ms | 231 ms | 0.209× | Loro |
| `wire` | Delivery p50 | 798 µs | 916 µs | 1.91 ms | 2.11 ms | 0.417× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 3.73 ms | 4.29 ms | 1.02 ms | 1.09 ms | 3.64× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 4.84 ms | 5.65 ms | 975 µs | 1.1 ms | 4.96× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 10.2 ms | 14.8 ms | 4.5 ms | 7.12 ms | 2.27× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.391× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.994× |  |
