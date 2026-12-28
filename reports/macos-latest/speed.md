# Speed, single consumer: macos-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `f0e6d40`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `f0e6d40` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.10.3, loro-sync 2.2.1 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 6 min 53 s |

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
| `crdt` | Load time | 2.5 ms | 2.91 ms | 1.33 ms | 1.39 ms | 1.89× | Yjs |
| `crdt` | Join time | 1.82 ms | 1.93 ms | 512 µs | 516 µs | 3.56× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.54 ms | 1.81 ms | 141 µs | 164 µs | 10.9× | Yjs |
| `crdt` | Decode time | 130 µs | 160 µs | 257 µs | 350 µs | 0.507× | Loro |
| `notebook` | Load time | 3.32 ms | 4.59 ms | 2.73 ms | 3.22 ms | 1.22× |  |
| `notebook` | Join time | 1.97 ms | 2.29 ms | 705 µs | 785 µs | 2.8× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.64 ms | 2.23 ms | 147 µs | 174 µs | 11.1× | Yjs |
| `notebook` | Decode time | 101 µs | 129 µs | 452 µs | 491 µs | 0.224× | Loro |
| `wire` | Load time | 3.19 ms | 3.7 ms | 2.98 ms | 3.66 ms | 1.07× |  |
| `wire` | Join time | 3.26 ms | 3.73 ms | 2.82 ms | 3.62 ms | 1.16× |  |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 1.58 ms | 1.86 ms | 171 µs | 244 µs | 9.24× | Yjs |
| `wire` | Decode time | 93.4 µs | 143 µs | 532 µs | 669 µs | 0.176× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 23.6 ms | 26.2 ms | 19.3 ms | 20.6 ms | 1.22× | Yjs |
| `crdt` | Join time | 20.4 ms | 23.7 ms | 4.89 ms | 5.53 ms | 4.16× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 14.3 ms | 17.4 ms | 1.36 ms | 1.45 ms | 10.5× | Yjs |
| `crdt` | Decode time | 930 µs | 1.1 ms | 2.33 ms | 2.61 ms | 0.399× | Loro |
| `crdt` | Peak memory | 364 MiB | 364 MiB | 129 MiB | 129 MiB | 2.82× | Yjs |
| `notebook` | Load time | 32.9 ms | 39.3 ms | 30.7 ms | 31.9 ms | 1.07× |  |
| `notebook` | Join time | 22.9 ms | 24.2 ms | 6.67 ms | 8.42 ms | 3.44× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 18.3 ms | 20.8 ms | 1.54 ms | 1.6 ms | 11.9× | Yjs |
| `notebook` | Decode time | 821 µs | 1.03 ms | 4.39 ms | 4.89 ms | 0.187× | Loro |
| `notebook` | Peak memory | 408 MiB | 408 MiB | 196 MiB | 196 MiB | 2.09× | Yjs |
| `wire` | Load time | 33.7 ms | 39.3 ms | 30.9 ms | 33.5 ms | 1.09× |  |
| `wire` | Join time | 22.9 ms | 27.4 ms | 9.29 ms | 11.1 ms | 2.46× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1.96 MiB | 1.89× |  |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 18.7 ms | 23.7 ms | 1.52 ms | 1.62 ms | 12.3× | Yjs |
| `wire` | Decode time | 889 µs | 1.01 ms | 4.39 ms | 4.6 ms | 0.202× | Loro |
| `wire` | Peak memory | 335 MiB | 335 MiB | 213 MiB | 213 MiB | 1.58× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.92 µs | 7.25 µs | 8.33 µs | 8.92 µs | 0.83× | Loro |
| `crdt` | Operation p95 | 9.54 µs | 10.1 µs | 11.8 µs | 17.7 µs | 0.809× |  |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 11.3 µs | 11.9 µs | 8.42 µs | 9.5 µs | 1.34× | Yjs |
| `crdt` | Delivery p95 | 15.1 µs | 16.4 µs | 12.5 µs | 17.2 µs | 1.21× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 8 µs | 8.04 µs | 9.46 µs | 9.58 µs | 0.846× | Loro |
| `notebook` | Operation p95 | 10.4 µs | 18.2 µs | 12.9 µs | 14.8 µs | 0.807× |  |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11.2 µs | 11.4 µs | 9.67 µs | 9.83 µs | 1.16× | Yjs |
| `notebook` | Delivery p95 | 14.8 µs | 26.6 µs | 13.5 µs | 13.6 µs | 1.1× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 12.8 µs | 13.3 µs | 11.5 µs | 11.7 µs | 1.11× |  |
| `wire` | Operation p95 | 18.2 µs | 24.5 µs | 14 µs | 15.7 µs | 1.3× | Yjs |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 254 µs | 259 µs | 328 µs | 336 µs | 0.776× | Loro |
| `wire` | Delivery p95 | 350 µs | 365 µs | 447 µs | 514 µs | 0.783× | Loro |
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
| `crdt` | Measured time | 2.18 ms | 2.34 ms | 4.8 ms | 5.37 ms | 0.454× | Loro |
| `crdt` | Operation p50 | 28.8 µs | 29.6 µs | 81.7 µs | 84.5 µs | 0.353× | Loro |
| `crdt` | Operation p95 | 39.9 µs | 57.3 µs | 95.8 µs | 222 µs | 0.416× | Loro |
| `crdt` | Delivery p50 | 12 µs | 12.5 µs | 9.62 µs | 9.96 µs | 1.25× | Yjs |
| `crdt` | Delivery p95 | 17.8 µs | 20.6 µs | 17.4 µs | 28.6 µs | 1.03× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.43 ms | 3.29 ms | 4.78 ms | 5.15 ms | 0.509× | Loro |
| `notebook` | Operation p50 | 35.5 µs | 41.2 µs | 79.8 µs | 81.1 µs | 0.445× | Loro |
| `notebook` | Operation p95 | 44.8 µs | 83.8 µs | 95.1 µs | 154 µs | 0.47× | Loro |
| `notebook` | Delivery p50 | 11.1 µs | 13.3 µs | 10.5 µs | 10.7 µs | 1.06× |  |
| `notebook` | Delivery p95 | 16.1 µs | 39.2 µs | 15.7 µs | 21 µs | 1.03× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 16.3 ms | 16.8 ms | 21.9 ms | 22.9 ms | 0.745× | Loro |
| `wire` | Operation p50 | 46.7 µs | 47.4 µs | 86.4 µs | 87.8 µs | 0.541× | Loro |
| `wire` | Operation p95 | 58.1 µs | 84.2 µs | 103 µs | 123 µs | 0.567× | Loro |
| `wire` | Delivery p50 | 265 µs | 278 µs | 336 µs | 361 µs | 0.788× | Loro |
| `wire` | Delivery p95 | 332 µs | 339 µs | 418 µs | 459 µs | 0.794× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 79.5 µs | 94.5 µs | 35.5 µs | 36 µs | 2.24× | Yjs |
| `crdt` | Operation p95 | 106 µs | 126 µs | 51 µs | 56.3 µs | 2.07× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 85 µs | 92.1 µs | 48.6 µs | 51 µs | 1.75× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 73 µs | 84.4 µs | 34.2 µs | 48.4 µs | 2.14× | Yjs |
| `notebook` | Operation p95 | 101 µs | 131 µs | 53.8 µs | 70.2 µs | 1.88× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 76.3 µs | 82.8 µs | 49 µs | 59.2 µs | 1.56× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 83.7 µs | 96.6 µs | 37 µs | 38.3 µs | 2.26× | Yjs |
| `wire` | Operation p95 | 108 µs | 117 µs | 48 µs | 56.3 µs | 2.24× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 449 µs | 512 µs | 510 µs | 536 µs | 0.882× |  |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 20.1 µs | 20.2 µs | 12.5 µs | 12.9 µs | 1.62× | Yjs |
| `crdt` | Operation p95 | 29.3 µs | 32.3 µs | 16.8 µs | 18.2 µs | 1.75× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 26.8 µs | 26.8 µs | 9.12 µs | 9.38 µs | 2.93× | Yjs |
| `crdt` | Delivery p95 | 39.4 µs | 41.4 µs | 12.6 µs | 13.9 µs | 3.13× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 28.5 µs | 29.6 µs | 21.9 µs | 22.4 µs | 1.3× | Yjs |
| `notebook` | Operation p95 | 41.9 µs | 44.2 µs | 28.7 µs | 34.5 µs | 1.46× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 25.5 µs | 25.8 µs | 13.3 µs | 13.7 µs | 1.91× | Yjs |
| `notebook` | Delivery p95 | 36 µs | 41.9 µs | 18.4 µs | 21.2 µs | 1.96× | Yjs |
| `notebook` | Document growth | 54.5 KiB | 54.5 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 42.8 µs | 45 µs | 34.6 µs | 35.8 µs | 1.24× | Yjs |
| `wire` | Operation p95 | 59.9 µs | 116 µs | 61 µs | 131 µs | 0.981× |  |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 302 µs | 307 µs | 354 µs | 362 µs | 0.852× | Loro |
| `wire` | Delivery p95 | 376 µs | 609 µs | 573 µs | 925 µs | 0.657× |  |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 8.12 µs | 8.33 µs | 4.79 µs | 4.88 µs | 1.7× | Yjs |
| `crdt` | Operation p95 | 9.92 µs | 10.5 µs | 5.46 µs | 5.75 µs | 1.82× | Yjs |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 17.4 µs | 17.8 µs | 8.08 µs | 8.33 µs | 2.15× | Yjs |
| `crdt` | Delivery p95 | 21.2 µs | 22.5 µs | 9 µs | 9.42 µs | 2.36× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 7.83 µs | 7.96 µs | 5.38 µs | 5.62 µs | 1.46× | Yjs |
| `notebook` | Operation p95 | 9.08 µs | 9.38 µs | 7.62 µs | 7.92 µs | 1.19× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 9.58 µs | 9.71 µs | 9.54 µs | 9.79 µs | 1× |  |
| `notebook` | Delivery p95 | 12.2 µs | 12.6 µs | 12.7 µs | 13.5 µs | 0.964× |  |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 17.1 µs | 18 µs | 7.21 µs | 7.88 µs | 2.38× | Yjs |
| `wire` | Operation p95 | 28.8 µs | 129 µs | 13.2 µs | 16.9 µs | 2.19× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 278 µs | 284 µs | 320 µs | 363 µs | 0.871× | Loro |
| `wire` | Delivery p95 | 389 µs | 1.17 ms | 550 µs | 610 µs | 0.706× |  |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 7.29 µs | 9.17 µs | 22.8 µs | 23.2 µs | 0.32× | Loro |
| `crdt` | Operation p95 | 9.29 µs | 29.4 µs | 30 µs | 36 µs | 0.31× |  |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 29.7 µs | 35.7 µs | 12.5 µs | 12.8 µs | 2.37× | Yjs |
| `crdt` | Delivery p95 | 38.7 µs | 95 µs | 16.7 µs | 19.2 µs | 2.32× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 10.4 µs | 11 µs | 54.5 µs | 55.3 µs | 0.19× | Loro |
| `notebook` | Operation p95 | 13.2 µs | 22.6 µs | 71.1 µs | 83 µs | 0.186× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 11.2 µs | 11.9 µs | 18.2 µs | 18.4 µs | 0.613× | Loro |
| `notebook` | Delivery p95 | 15.2 µs | 21 µs | 29 µs | 31.2 µs | 0.524× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 16.5 µs | 17.3 µs | 69.3 µs | 72.5 µs | 0.238× | Loro |
| `wire` | Operation p95 | 21.8 µs | 22.2 µs | 93.6 µs | 94.5 µs | 0.232× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 247 µs | 254 µs | 352 µs | 365 µs | 0.703× | Loro |
| `wire` | Delivery p95 | 294 µs | 323 µs | 464 µs | 483 µs | 0.634× | Loro |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 43.7 ms | 45.1 ms | 151 ms | 154 ms | 0.289× | Loro |
| `crdt` | Operation p50 | 14.5 µs | 15 µs | 57.6 µs | 60 µs | 0.251× | Loro |
| `crdt` | Operation p95 | 30 µs | 30.5 µs | 97.2 µs | 97.7 µs | 0.309× | Loro |
| `crdt` | Delivery p50 | 23 µs | 24.3 µs | 93.7 µs | 97.3 µs | 0.246× | Loro |
| `crdt` | Delivery p95 | 51.5 µs | 54.1 µs | 170 µs | 171 µs | 0.303× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 42.7 ms | 45.4 ms | 148 ms | 159 ms | 0.288× | Loro |
| `notebook` | Operation p50 | 15.5 µs | 16.2 µs | 58.5 µs | 63.5 µs | 0.266× | Loro |
| `notebook` | Operation p95 | 30.7 µs | 32.4 µs | 98.3 µs | 104 µs | 0.312× | Loro |
| `notebook` | Delivery p50 | 21.7 µs | 22.5 µs | 91.8 µs | 99.2 µs | 0.236× | Loro |
| `notebook` | Delivery p95 | 49.2 µs | 50.4 µs | 171 µs | 178 µs | 0.287× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 293 ms | 299 ms | 492 ms | 540 ms | 0.595× | Loro |
| `wire` | Operation p50 | 20 µs | 21.3 µs | 67.2 µs | 69.6 µs | 0.298× | Loro |
| `wire` | Operation p95 | 34.7 µs | 35.8 µs | 106 µs | 119 µs | 0.327× | Loro |
| `wire` | Delivery p50 | 263 µs | 270 µs | 421 µs | 454 µs | 0.624× | Loro |
| `wire` | Delivery p95 | 326 µs | 339 µs | 562 µs | 620 µs | 0.579× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.64 ms | 2.67 ms | 14.8 ms | 15.8 ms | 0.179× | Loro |
| `crdt` | Delivery p50 | 239 µs | 248 µs | 119 µs | 133 µs | 2.01× | Yjs |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.2 ms | 7.46 ms | 18.2 ms | 19.7 ms | 0.23× | Loro |
| `notebook` | Delivery p50 | 244 µs | 290 µs | 135 µs | 259 µs | 1.8× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 4.73 ms | 5.48 ms | 16.6 ms | 17.2 ms | 0.285× | Loro |
| `wire` | Delivery p50 | 672 µs | 707 µs | 583 µs | 724 µs | 1.15× |  |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 2.15 s | 2.27 s | 13.2 s | 13.9 s | 0.163× | Loro |
| `crdt` | Operation p50 | 63.9 µs | 66.1 µs | 454 µs | 475 µs | 0.141× | Loro |
| `crdt` | Operation p95 | 162 µs | 168 µs | 846 µs | 907 µs | 0.192× | Loro |
| `crdt` | Delivery p50 | 123 µs | 127 µs | 878 µs | 928 µs | 0.14× | Loro |
| `crdt` | Delivery p95 | 316 µs | 329 µs | 1.65 ms | 1.77 ms | 0.191× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 2.19 s | 2.38 s | 12.7 s | 13.8 s | 0.172× | Loro |
| `notebook` | Operation p50 | 64 µs | 65.8 µs | 420 µs | 459 µs | 0.152× | Loro |
| `notebook` | Operation p95 | 169 µs | 191 µs | 815 µs | 823 µs | 0.208× | Loro |
| `notebook` | Delivery p50 | 119 µs | 122 µs | 816 µs | 882 µs | 0.146× | Loro |
| `notebook` | Delivery p95 | 322 µs | 360 µs | 1.6 ms | 1.61 ms | 0.201× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 5.04 s | 5.74 s | 16.8 s | 17.3 s | 0.299× | Loro |
| `wire` | Operation p50 | 74.8 µs | 76.7 µs | 430 µs | 445 µs | 0.174× | Loro |
| `wire` | Operation p95 | 168 µs | 186 µs | 808 µs | 832 µs | 0.208× | Loro |
| `wire` | Delivery p50 | 405 µs | 422 µs | 1.22 ms | 1.27 ms | 0.333× | Loro |
| `wire` | Delivery p95 | 638 µs | 752 µs | 2.1 ms | 2.18 ms | 0.304× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 29 ms | 29.8 ms | 168 ms | 224 ms | 0.172× | Loro |
| `crdt` | Delivery p50 | 463 µs | 487 µs | 868 µs | 934 µs | 0.533× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 40.6 ms | 42.2 ms | 196 ms | 200 ms | 0.207× | Loro |
| `notebook` | Delivery p50 | 424 µs | 442 µs | 1.01 ms | 1.04 ms | 0.419× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 56.8 ms | 57.4 ms | 201 ms | 204 ms | 0.282× | Loro |
| `wire` | Delivery p50 | 1.04 ms | 1.07 ms | 1.53 ms | 1.58 ms | 0.68× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 6.94 ms | 7.25 ms | 1.03 ms | 1.06 ms | 6.71× | Yjs |
| `crdt` | Catch-up bytes | 9.49 KiB | 9.49 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.7 KiB | 13.7 KiB | 14 KiB | 14 KiB | 0.973× |  |
| `notebook` | Catch-up time | 7.5 ms | 8.32 ms | 1.12 ms | 1.15 ms | 6.68× | Yjs |
| `notebook` | Catch-up bytes | 9.49 KiB | 9.49 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.979× |  |
| `wire` | Catch-up time | 10.2 ms | 12.5 ms | 3.16 ms | 3.52 ms | 3.23× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.52 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.7 KiB | 14.7 KiB | 0.998× |  |
