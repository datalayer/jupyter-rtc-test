# Speed, single consumer: windows-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `262a0ea`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `262a0ea` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 5 min 54 s |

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
| `crdt` | Load time | 3.24 ms | 3.44 ms | 2.42 ms | 2.64 ms | 1.34× | Yjs |
| `crdt` | Join time | 3.09 ms | 3.24 ms | 843 µs | 981 µs | 3.67× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.93 ms | 2.03 ms | 181 µs | 237 µs | 10.7× | Yjs |
| `crdt` | Decode time | 162 µs | 168 µs | 509 µs | 569 µs | 0.318× | Loro |
| `notebook` | Load time | 5.38 ms | 5.43 ms | 5.34 ms | 6.77 ms | 1.01× |  |
| `notebook` | Join time | 3.48 ms | 4.09 ms | 1.51 ms | 1.85 ms | 2.3× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.63 ms | 3.12 ms | 262 µs | 343 µs | 10× | Yjs |
| `notebook` | Decode time | 161 µs | 205 µs | 1.04 ms | 1.08 ms | 0.155× | Loro |
| `wire` | Load time | 5.49 ms | 5.75 ms | 5.66 ms | 5.69 ms | 0.97× |  |
| `wire` | Join time | 5.06 ms | 5.47 ms | 3.35 ms | 3.53 ms | 1.51× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.59 ms | 2.84 ms | 257 µs | 289 µs | 10.1× | Yjs |
| `wire` | Decode time | 158 µs | 179 µs | 999 µs | 1.08 ms | 0.158× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 31 ms | 31.4 ms | 27.9 ms | 31.5 ms | 1.11× |  |
| `crdt` | Join time | 31.9 ms | 40 ms | 8.19 ms | 9.17 ms | 3.89× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 20.6 ms | 23.9 ms | 2.46 ms | 2.49 ms | 8.38× | Yjs |
| `crdt` | Decode time | 1.23 ms | 1.58 ms | 4.62 ms | 4.84 ms | 0.266× | Loro |
| `crdt` | Peak memory | 193 MiB | 193 MiB | 126 MiB | 126 MiB | 1.53× | Yjs |
| `notebook` | Load time | 50.3 ms | 52.3 ms | 54.1 ms | 60.7 ms | 0.931× |  |
| `notebook` | Join time | 37.4 ms | 39 ms | 14.6 ms | 15.1 ms | 2.56× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 27.1 ms | 28.2 ms | 3.58 ms | 3.73 ms | 7.57× | Yjs |
| `notebook` | Decode time | 1.23 ms | 1.28 ms | 11 ms | 13.1 ms | 0.111× | Loro |
| `notebook` | Peak memory | 250 MiB | 250 MiB | 199 MiB | 199 MiB | 1.25× | Yjs |
| `wire` | Load time | 52.3 ms | 54.7 ms | 54.4 ms | 56.1 ms | 0.961× |  |
| `wire` | Join time | 36.9 ms | 38.4 ms | 18.7 ms | 24.1 ms | 1.98× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1.96 MiB | 1.89× |  |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 27.2 ms | 35.3 ms | 3.53 ms | 3.55 ms | 7.72× | Yjs |
| `wire` | Decode time | 1.26 ms | 1.27 ms | 10.9 ms | 11.6 ms | 0.116× | Loro |
| `wire` | Peak memory | 216 MiB | 216 MiB | 213 MiB | 213 MiB | 1.01× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 12.1 µs | 12.7 µs | 14.3 µs | 14.3 µs | 0.846× | Loro |
| `crdt` | Operation p95 | 18.5 µs | 18.8 µs | 15.3 µs | 16.2 µs | 1.21× |  |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 20.6 µs | 22.3 µs | 12.7 µs | 13.1 µs | 1.62× | Yjs |
| `crdt` | Delivery p95 | 29.9 µs | 34.1 µs | 14.7 µs | 14.9 µs | 2.03× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 13.7 µs | 14 µs | 14.8 µs | 15.1 µs | 0.926× |  |
| `notebook` | Operation p95 | 18.4 µs | 19.4 µs | 16.2 µs | 17.9 µs | 1.14× |  |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 20.7 µs | 22.4 µs | 14.2 µs | 14.5 µs | 1.46× | Yjs |
| `notebook` | Delivery p95 | 27 µs | 29.7 µs | 16.3 µs | 17.4 µs | 1.66× | Yjs |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 26.3 µs | 26.6 µs | 18.4 µs | 18.8 µs | 1.43× | Yjs |
| `wire` | Operation p95 | 33.4 µs | 34.5 µs | 24.9 µs | 27.7 µs | 1.34× | Yjs |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 256 µs | 260 µs | 350 µs | 352 µs | 0.733× | Loro |
| `wire` | Delivery p95 | 322 µs | 327 µs | 434 µs | 453 µs | 0.742× | Loro |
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
| `crdt` | Measured time | 3.82 ms | 3.91 ms | 8.53 ms | 12.2 ms | 0.448× | Loro |
| `crdt` | Operation p50 | 46.3 µs | 46.5 µs | 151 µs | 231 µs | 0.307× | Loro |
| `crdt` | Operation p95 | 74.8 µs | 87.3 µs | 186 µs | 268 µs | 0.402× | Loro |
| `crdt` | Delivery p50 | 24.2 µs | 25.8 µs | 15.3 µs | 23.4 µs | 1.58× | Yjs |
| `crdt` | Delivery p95 | 41.7 µs | 55.7 µs | 18.8 µs | 33.2 µs | 2.22× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 4.41 ms | 4.46 ms | 8.49 ms | 9.08 ms | 0.519× | Loro |
| `notebook` | Operation p50 | 56.7 µs | 57.7 µs | 148 µs | 151 µs | 0.382× | Loro |
| `notebook` | Operation p95 | 84.4 µs | 110 µs | 178 µs | 232 µs | 0.474× | Loro |
| `notebook` | Delivery p50 | 25.6 µs | 26.3 µs | 16.6 µs | 17.2 µs | 1.54× | Yjs |
| `notebook` | Delivery p95 | 41.4 µs | 58.8 µs | 26.5 µs | 31.2 µs | 1.56× | Yjs |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 18.3 ms | 18.4 ms | 27.5 ms | 28.7 ms | 0.663× | Loro |
| `wire` | Operation p50 | 70.4 µs | 71.5 µs | 156 µs | 158 µs | 0.452× | Loro |
| `wire` | Operation p95 | 108 µs | 117 µs | 192 µs | 206 µs | 0.565× | Loro |
| `wire` | Delivery p50 | 279 µs | 284 µs | 373 µs | 387 µs | 0.747× | Loro |
| `wire` | Delivery p95 | 350 µs | 361 µs | 437 µs | 444 µs | 0.802× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 59.5 µs | 59.9 µs | 33.1 µs | 37.1 µs | 1.8× | Yjs |
| `crdt` | Operation p95 | 93.5 µs | 124 µs | 40.5 µs | 45.2 µs | 2.31× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 64.2 µs | 69.4 µs | 47.1 µs | 49.5 µs | 1.36× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 61.9 µs | 64 µs | 34.5 µs | 36.8 µs | 1.79× | Yjs |
| `notebook` | Operation p95 | 99.4 µs | 102 µs | 40.4 µs | 72.8 µs | 2.46× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 66.2 µs | 69.2 µs | 48.6 µs | 52.2 µs | 1.36× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 69.6 µs | 70 µs | 42.6 µs | 43 µs | 1.63× | Yjs |
| `wire` | Operation p95 | 107 µs | 122 µs | 46.9 µs | 55.3 µs | 2.28× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 402 µs | 421 µs | 511 µs | 534 µs | 0.786× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 50 µs | 51.6 µs | 21.6 µs | 21.9 µs | 2.31× | Yjs |
| `crdt` | Operation p95 | 92.6 µs | 96.8 µs | 29 µs | 34 µs | 3.19× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 66.9 µs | 72.7 µs | 16.7 µs | 16.8 µs | 4.01× | Yjs |
| `crdt` | Delivery p95 | 121 µs | 130 µs | 24.2 µs | 29.3 µs | 4.98× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 66.3 µs | 67.3 µs | 37.5 µs | 38.2 µs | 1.77× | Yjs |
| `notebook` | Operation p95 | 110 µs | 118 µs | 62.8 µs | 72.3 µs | 1.75× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 57.7 µs | 60.7 µs | 22.4 µs | 23.1 µs | 2.58× | Yjs |
| `notebook` | Delivery p95 | 102 µs | 105 µs | 39.7 µs | 61.8 µs | 2.56× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 85.6 µs | 86.8 µs | 62.4 µs | 63.5 µs | 1.37× | Yjs |
| `wire` | Operation p95 | 126 µs | 130 µs | 86 µs | 95.6 µs | 1.47× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 358 µs | 361 µs | 404 µs | 410 µs | 0.888× | Loro |
| `wire` | Delivery p95 | 424 µs | 452 µs | 485 µs | 524 µs | 0.875× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 15.5 µs | 16 µs | 8.8 µs | 9.2 µs | 1.76× | Yjs |
| `crdt` | Operation p95 | 22.4 µs | 22.9 µs | 10.1 µs | 10.4 µs | 2.22× | Yjs |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 37.6 µs | 42.9 µs | 14.6 µs | 16 µs | 2.58× | Yjs |
| `crdt` | Delivery p95 | 63.3 µs | 66.4 µs | 17.8 µs | 18.6 µs | 3.56× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 14.2 µs | 14.6 µs | 8.8 µs | 8.9 µs | 1.61× | Yjs |
| `notebook` | Operation p95 | 19.1 µs | 20.2 µs | 10.7 µs | 11.2 µs | 1.79× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 20.4 µs | 20.6 µs | 14.6 µs | 14.8 µs | 1.4× | Yjs |
| `notebook` | Delivery p95 | 28 µs | 29.9 µs | 17.6 µs | 19.1 µs | 1.59× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 28.5 µs | 28.9 µs | 14.3 µs | 14.6 µs | 1.99× | Yjs |
| `wire` | Operation p95 | 38.1 µs | 41.9 µs | 19 µs | 21.4 µs | 2.01× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 266 µs | 271 µs | 402 µs | 410 µs | 0.664× | Loro |
| `wire` | Delivery p95 | 335 µs | 351 µs | 504 µs | 518 µs | 0.666× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 15.5 µs | 16.8 µs | 40.2 µs | 40.5 µs | 0.386× | Loro |
| `crdt` | Operation p95 | 23.5 µs | 24.5 µs | 47.4 µs | 58.9 µs | 0.496× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 49.5 µs | 52.5 µs | 20.6 µs | 21 µs | 2.4× | Yjs |
| `crdt` | Delivery p95 | 75.1 µs | 85.2 µs | 25.7 µs | 28.7 µs | 2.92× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 17.3 µs | 23.8 µs | 98.3 µs | 101 µs | 0.176× | Loro |
| `notebook` | Operation p95 | 25.1 µs | 30.4 µs | 144 µs | 179 µs | 0.174× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 21.1 µs | 30.8 µs | 30.7 µs | 31.8 µs | 0.687× |  |
| `notebook` | Delivery p95 | 30.3 µs | 38.5 µs | 61.7 µs | 69.9 µs | 0.491× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 32.2 µs | 32.8 µs | 132 µs | 132 µs | 0.244× | Loro |
| `wire` | Operation p95 | 39 µs | 43.9 µs | 172 µs | 185 µs | 0.227× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 263 µs | 267 µs | 451 µs | 454 µs | 0.583× | Loro |
| `wire` | Delivery p95 | 331 µs | 340 µs | 543 µs | 573 µs | 0.61× | Loro |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 36.8 ms | 37.6 ms | 138 ms | 146 ms | 0.267× | Loro |
| `crdt` | Operation p50 | 13.5 µs | 14.1 µs | 56.8 µs | 58.5 µs | 0.238× | Loro |
| `crdt` | Operation p95 | 21.4 µs | 22.8 µs | 88.8 µs | 122 µs | 0.241× | Loro |
| `crdt` | Delivery p50 | 20.2 µs | 20.8 µs | 78.6 µs | 81 µs | 0.257× | Loro |
| `crdt` | Delivery p95 | 29 µs | 29.8 µs | 140 µs | 189 µs | 0.207× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 40.9 ms | 43.8 ms | 144 ms | 149 ms | 0.284× | Loro |
| `notebook` | Operation p50 | 17.5 µs | 18 µs | 62.9 µs | 63.2 µs | 0.278× | Loro |
| `notebook` | Operation p95 | 26.8 µs | 28.8 µs | 93.9 µs | 96.8 µs | 0.285× | Loro |
| `notebook` | Delivery p50 | 20.7 µs | 22.2 µs | 81.6 µs | 82 µs | 0.254× | Loro |
| `notebook` | Delivery p95 | 30 µs | 32.5 µs | 141 µs | 144 µs | 0.213× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 306 ms | 313 ms | 519 ms | 521 ms | 0.59× | Loro |
| `wire` | Operation p50 | 35.2 µs | 35.9 µs | 79 µs | 80.1 µs | 0.446× | Loro |
| `wire` | Operation p95 | 45.1 µs | 47.7 µs | 113 µs | 118 µs | 0.399× | Loro |
| `wire` | Delivery p50 | 258 µs | 263 µs | 438 µs | 444 µs | 0.588× | Loro |
| `wire` | Delivery p95 | 319 µs | 332 µs | 531 µs | 536 µs | 0.601× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.63 ms | 2.72 ms | 22 ms | 25.7 ms | 0.119× | Loro |
| `crdt` | Delivery p50 | 114 µs | 130 µs | 118 µs | 193 µs | 0.972× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.59 ms | 4.7 ms | 25.6 ms | 27.2 ms | 0.179× | Loro |
| `notebook` | Delivery p50 | 121 µs | 170 µs | 141 µs | 162 µs | 0.861× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 5.62 ms | 7.14 ms | 26.8 ms | 28.1 ms | 0.21× | Loro |
| `wire` | Delivery p50 | 535 µs | 644 µs | 865 µs | 894 µs | 0.618× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 410 ms | 425 ms | 10.4 s | 10.5 s | 0.0395× | Loro |
| `crdt` | Operation p50 | 15.4 µs | 15.7 µs | 360 µs | 367 µs | 0.0428× | Loro |
| `crdt` | Operation p95 | 23.6 µs | 26.2 µs | 657 µs | 663 µs | 0.0359× | Loro |
| `crdt` | Delivery p50 | 23.1 µs | 23.6 µs | 681 µs | 694 µs | 0.0339× | Loro |
| `crdt` | Delivery p95 | 32.9 µs | 36.4 µs | 1.28 ms | 1.28 ms | 0.0258× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 443 ms | 451 ms | 9.69 s | 10.1 s | 0.0457× | Loro |
| `notebook` | Operation p50 | 18.9 µs | 19.3 µs | 332 µs | 349 µs | 0.0568× | Loro |
| `notebook` | Operation p95 | 28.8 µs | 29.4 µs | 642 µs | 655 µs | 0.0448× | Loro |
| `notebook` | Delivery p50 | 22.7 µs | 23.7 µs | 623 µs | 641 µs | 0.0364× | Loro |
| `notebook` | Delivery p95 | 32.3 µs | 34.3 µs | 1.18 ms | 1.23 ms | 0.0274× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 3.13 s | 3.53 s | 12.9 s | 13.3 s | 0.243× | Loro |
| `wire` | Operation p50 | 34.6 µs | 35.2 µs | 327 µs | 332 µs | 0.106× | Loro |
| `wire` | Operation p95 | 53.6 µs | 61.2 µs | 590 µs | 610 µs | 0.0908× | Loro |
| `wire` | Delivery p50 | 256 µs | 263 µs | 952 µs | 964 µs | 0.269× | Loro |
| `wire` | Delivery p95 | 366 µs | 492 µs | 1.45 ms | 1.53 ms | 0.252× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 24.9 ms | 25.8 ms | 229 ms | 230 ms | 0.109× | Loro |
| `crdt` | Delivery p50 | 115 µs | 116 µs | 634 µs | 744 µs | 0.181× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 44 ms | 44.2 ms | 257 ms | 262 ms | 0.171× | Loro |
| `notebook` | Delivery p50 | 118 µs | 126 µs | 652 µs | 675 µs | 0.181× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 51.2 ms | 52 ms | 273 ms | 278 ms | 0.187× | Loro |
| `wire` | Delivery p50 | 500 µs | 502 µs | 1.34 ms | 1.36 ms | 0.375× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 6.59 ms | 6.8 ms | 1.65 ms | 2.06 ms | 4× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 6.54 ms | 6.66 ms | 1.75 ms | 1.78 ms | 3.74× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 9.15 ms | 9.78 ms | 4.13 ms | 5.13 ms | 2.21× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.391× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.994× |  |
