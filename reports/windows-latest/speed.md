# Speed, single consumer: windows-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `d38be46`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `d38be46` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 4 min 58 s |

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
| `crdt` | Load time | 3.04 ms | 3.11 ms | 2.29 ms | 2.34 ms | 1.33× | Yjs |
| `crdt` | Join time | 2.02 ms | 2.43 ms | 760 µs | 1 ms | 2.66× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 178 KiB | 178 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.72 ms | 1.91 ms | 221 µs | 227 µs | 7.78× | Yjs |
| `crdt` | Decode time | 201 µs | 234 µs | 470 µs | 658 µs | 0.428× | Loro |
| `notebook` | Load time | 5.39 ms | 5.65 ms | 4.55 ms | 4.79 ms | 1.18× | Yjs |
| `notebook` | Join time | 2.48 ms | 2.88 ms | 1.32 ms | 1.41 ms | 1.88× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.28 ms | 2.43 ms | 221 µs | 337 µs | 10.3× | Yjs |
| `notebook` | Decode time | 196 µs | 265 µs | 916 µs | 1.05 ms | 0.214× | Loro |
| `wire` | Load time | 5.36 ms | 5.52 ms | 4.54 ms | 5.21 ms | 1.18× |  |
| `wire` | Join time | 4.32 ms | 4.62 ms | 2.85 ms | 3.23 ms | 1.52× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `wire` | Encode time | 2.29 ms | 2.55 ms | 237 µs | 326 µs | 9.65× | Yjs |
| `wire` | Decode time | 182 µs | 215 µs | 937 µs | 1.01 ms | 0.195× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 29.5 ms | 33.3 ms | 24.4 ms | 26.3 ms | 1.21× | Yjs |
| `crdt` | Join time | 24.7 ms | 26.9 ms | 7.18 ms | 8.74 ms | 3.44× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.08× | Yjs |
| `crdt` | Encode time | 16.9 ms | 18 ms | 2.3 ms | 3.3 ms | 7.34× | Yjs |
| `crdt` | Decode time | 1.34 ms | 1.37 ms | 4.75 ms | 6.2 ms | 0.281× | Loro |
| `crdt` | Peak memory | 201 MiB | 201 MiB | 127 MiB | 127 MiB | 1.59× | Yjs |
| `notebook` | Load time | 50.5 ms | 52.6 ms | 46.9 ms | 49 ms | 1.08× |  |
| `notebook` | Join time | 29.8 ms | 32.6 ms | 14.1 ms | 14.9 ms | 2.11× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 24.5 ms | 25.1 ms | 3.29 ms | 3.44 ms | 7.44× | Yjs |
| `notebook` | Decode time | 1.45 ms | 1.63 ms | 10.8 ms | 11.4 ms | 0.134× | Loro |
| `notebook` | Peak memory | 258 MiB | 258 MiB | 199 MiB | 199 MiB | 1.3× | Yjs |
| `wire` | Load time | 51 ms | 53.3 ms | 45.8 ms | 49.2 ms | 1.11× | Yjs |
| `wire` | Join time | 31.8 ms | 32.6 ms | 16.1 ms | 16.7 ms | 1.97× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 24.5 ms | 26 ms | 3.17 ms | 3.57 ms | 7.72× | Yjs |
| `wire` | Decode time | 1.48 ms | 1.54 ms | 9.08 ms | 11.3 ms | 0.163× | Loro |
| `wire` | Peak memory | 224 MiB | 224 MiB | 213 MiB | 213 MiB | 1.05× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.3 µs | 3.3 µs | 11.4 µs | 11.5 µs | 0.289× | Loro |
| `crdt` | Operation p95 | 3.8 µs | 4.2 µs | 12.2 µs | 12.4 µs | 0.311× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 10 µs | 10.2 µs | 10.2 µs | 10.5 µs | 0.98× |  |
| `crdt` | Delivery p95 | 11.5 µs | 12.1 µs | 11.5 µs | 11.8 µs | 1× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.06× | Yjs |
| `notebook` | Operation p50 | 4.4 µs | 4.4 µs | 12 µs | 12.5 µs | 0.367× | Loro |
| `notebook` | Operation p95 | 5 µs | 5.4 µs | 13.2 µs | 13.7 µs | 0.379× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 9.8 µs | 9.9 µs | 11.4 µs | 12.5 µs | 0.86× | Loro |
| `notebook` | Delivery p95 | 11.4 µs | 12.8 µs | 13.4 µs | 14.2 µs | 0.851× | Loro |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.07× | Yjs |
| `wire` | Operation p50 | 10.2 µs | 10.2 µs | 15 µs | 15.1 µs | 0.68× | Loro |
| `wire` | Operation p95 | 12.2 µs | 12.9 µs | 22.1 µs | 24.9 µs | 0.552× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 186 µs | 187 µs | 292 µs | 296 µs | 0.636× | Loro |
| `wire` | Delivery p95 | 244 µs | 246 µs | 366 µs | 442 µs | 0.666× | Loro |
| `wire` | Bytes on the wire | 164 KiB | 164 KiB | 43.3 KiB | 43.3 KiB | 3.78× | Yjs |
| `wire` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |

## Typing, coalesced

The same 1,000 keystrokes written 20 at a time in one transaction (Yjs) or one commit (Loro), as a binding or a server that coalesces a burst does. An operation is one batch of 20.

Scenario `sequential-typing` with batch=20, ops=1000, round=20.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `crdt` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.32× | Yjs |
| `crdt` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3 KiB | 3 KiB | 3.32× | Yjs |
| `crdt` | Measured time | 2.62 ms | 2.66 ms | 6.79 ms | 6.92 ms | 0.386× | Loro |
| `crdt` | Operation p50 | 37.2 µs | 37.5 µs | 121 µs | 123 µs | 0.308× | Loro |
| `crdt` | Operation p95 | 47.6 µs | 58 µs | 148 µs | 152 µs | 0.322× | Loro |
| `crdt` | Delivery p50 | 11.9 µs | 12.4 µs | 12.1 µs | 12.1 µs | 0.983× |  |
| `crdt` | Delivery p95 | 19.7 µs | 23.3 µs | 14.5 µs | 15.4 µs | 1.36× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 3.13 ms | 3.17 ms | 6.97 ms | 8.88 ms | 0.448× | Loro |
| `notebook` | Operation p50 | 46.9 µs | 47.6 µs | 121 µs | 123 µs | 0.387× | Loro |
| `notebook` | Operation p95 | 68.5 µs | 69.9 µs | 147 µs | 220 µs | 0.465× | Loro |
| `notebook` | Delivery p50 | 11.6 µs | 12 µs | 13.1 µs | 17.4 µs | 0.885× | Loro |
| `notebook` | Delivery p95 | 19.4 µs | 25.1 µs | 19.4 µs | 37.4 µs | 1× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 13.8 ms | 15.6 ms | 23.1 ms | 23.9 ms | 0.598× | Loro |
| `wire` | Operation p50 | 54.2 µs | 79.5 µs | 129 µs | 130 µs | 0.42× | Loro |
| `wire` | Operation p95 | 79.6 µs | 88.5 µs | 161 µs | 172 µs | 0.495× | Loro |
| `wire` | Delivery p50 | 206 µs | 239 µs | 318 µs | 327 µs | 0.647× | Loro |
| `wire` | Delivery p95 | 263 µs | 338 µs | 374 µs | 386 µs | 0.704× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 40.9 µs | 41.7 µs | 28 µs | 29.2 µs | 1.46× | Yjs |
| `crdt` | Operation p95 | 64.5 µs | 70.6 µs | 35.7 µs | 47.3 µs | 1.81× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 49.7 µs | 51.9 µs | 38.1 µs | 39.2 µs | 1.3× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 42.2 µs | 43.6 µs | 28.5 µs | 31.3 µs | 1.48× | Yjs |
| `notebook` | Operation p95 | 64.5 µs | 108 µs | 34.8 µs | 47.5 µs | 1.85× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 50.4 µs | 51.7 µs | 39.4 µs | 39.9 µs | 1.28× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 49.5 µs | 54.6 µs | 33.2 µs | 35.1 µs | 1.49× | Yjs |
| `wire` | Operation p95 | 72 µs | 85.8 µs | 36.1 µs | 53.7 µs | 1.99× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 314 µs | 328 µs | 426 µs | 468 µs | 0.737× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 37.5 µs | 38.3 µs | 18 µs | 18.5 µs | 2.08× | Yjs |
| `crdt` | Operation p95 | 63.3 µs | 71 µs | 23.1 µs | 25 µs | 2.74× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 57.3 µs | 58.3 µs | 13.6 µs | 13.8 µs | 4.21× | Yjs |
| `crdt` | Delivery p95 | 96.3 µs | 104 µs | 19.3 µs | 21 µs | 4.99× | Yjs |
| `crdt` | Document growth | 40.9 KiB | 40.9 KiB | 23.6 KiB | 23.6 KiB | 1.73× | Yjs |
| `notebook` | Operation p50 | 60 µs | 61.1 µs | 32.7 µs | 35.9 µs | 1.83× | Yjs |
| `notebook` | Operation p95 | 100 µs | 103 µs | 50.9 µs | 74.1 µs | 1.97× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 57.6 µs | 62.4 µs | 19.8 µs | 21.8 µs | 2.91× | Yjs |
| `notebook` | Delivery p95 | 97.3 µs | 102 µs | 41.6 µs | 62 µs | 2.34× | Yjs |
| `notebook` | Document growth | 55 KiB | 55 KiB | 49.4 KiB | 49.4 KiB | 1.11× | Yjs |
| `wire` | Operation p50 | 75.4 µs | 76.6 µs | 52.4 µs | 52.9 µs | 1.44× | Yjs |
| `wire` | Operation p95 | 117 µs | 154 µs | 70.1 µs | 76.4 µs | 1.67× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 316 µs | 325 µs | 342 µs | 344 µs | 0.925× |  |
| `wire` | Delivery p95 | 374 µs | 554 µs | 413 µs | 446 µs | 0.905× |  |
| `wire` | Document growth | 54.7 KiB | 54.7 KiB | 49.4 KiB | 49.4 KiB | 1.11× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 4.4 µs | 4.6 µs | 7.1 µs | 7.9 µs | 0.62× | Loro |
| `crdt` | Operation p95 | 6.5 µs | 6.8 µs | 8.2 µs | 8.7 µs | 0.793× | Loro |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 28.2 µs | 29.4 µs | 11.8 µs | 13.2 µs | 2.39× | Yjs |
| `crdt` | Delivery p95 | 36.8 µs | 44.5 µs | 14.2 µs | 16 µs | 2.59× | Yjs |
| `crdt` | Document growth | -62 B | -62 B | -4.54e+04 B | -4.54e+04 B | 0.00137× | Yjs |
| `notebook` | Operation p50 | 8.8 µs | 8.9 µs | 7.3 µs | 7.4 µs | 1.21× | Yjs |
| `notebook` | Operation p95 | 12.1 µs | 12.7 µs | 9.2 µs | 9.5 µs | 1.32× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 20.9 µs | 23 µs | 12.1 µs | 12.3 µs | 1.73× | Yjs |
| `notebook` | Delivery p95 | 28.6 µs | 29.6 µs | 14.3 µs | 17.5 µs | 2× | Yjs |
| `notebook` | Document growth | 1.59 KiB | 1.59 KiB | 191 B | 191 B | 8.54× | Yjs |
| `wire` | Operation p50 | 18.5 µs | 18.7 µs | 11.5 µs | 12.3 µs | 1.61× | Yjs |
| `wire` | Operation p95 | 22.9 µs | 26.9 µs | 14.3 µs | 20.7 µs | 1.6× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 241 µs | 242 µs | 326 µs | 345 µs | 0.739× | Loro |
| `wire` | Delivery p95 | 312 µs | 374 µs | 411 µs | 656 µs | 0.76× | Loro |
| `wire` | Document growth | 1.64 KiB | 1.64 KiB | 191 B | 191 B | 8.8× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 4 µs | 4.1 µs | 33.1 µs | 33.6 µs | 0.121× | Loro |
| `crdt` | Operation p95 | 5.9 µs | 7.3 µs | 45.5 µs | 50.4 µs | 0.13× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 34.3 µs | 35.4 µs | 17 µs | 17.4 µs | 2.02× | Yjs |
| `crdt` | Delivery p95 | 42.1 µs | 54.2 µs | 21.4 µs | 25.1 µs | 1.97× | Yjs |
| `crdt` | Document growth | 1.56 KiB | 1.56 KiB | 3.49 KiB | 3.49 KiB | 0.447× | Loro |
| `notebook` | Operation p50 | 10.8 µs | 11.2 µs | 81.2 µs | 94.5 µs | 0.133× | Loro |
| `notebook` | Operation p95 | 16 µs | 17.9 µs | 109 µs | 191 µs | 0.147× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 20.3 µs | 22.1 µs | 25.5 µs | 29.6 µs | 0.796× | Loro |
| `notebook` | Delivery p95 | 29.4 µs | 33.9 µs | 53.6 µs | 84.9 µs | 0.549× | Loro |
| `notebook` | Document growth | 2.74 KiB | 2.74 KiB | 74.2 KiB | 74.2 KiB | 0.0369× | Loro |
| `wire` | Operation p50 | 22.7 µs | 22.9 µs | 110 µs | 111 µs | 0.206× | Loro |
| `wire` | Operation p95 | 28.3 µs | 28.8 µs | 147 µs | 151 µs | 0.193× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 239 µs | 240 µs | 377 µs | 378 µs | 0.634× | Loro |
| `wire` | Delivery p95 | 296 µs | 350 µs | 436 µs | 449 µs | 0.679× | Loro |
| `wire` | Document growth | 2.75 KiB | 2.75 KiB | 74.2 KiB | 74.2 KiB | 0.037× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 17.7 ms | 19.4 ms | 114 ms | 124 ms | 0.155× | Loro |
| `crdt` | Operation p50 | 5.1 µs | 5.2 µs | 48 µs | 54.1 µs | 0.106× | Loro |
| `crdt` | Operation p95 | 7 µs | 10.6 µs | 73.6 µs | 85.3 µs | 0.0951× | Loro |
| `crdt` | Delivery p50 | 11 µs | 11.7 µs | 66 µs | 76.9 µs | 0.167× | Loro |
| `crdt` | Delivery p95 | 14.8 µs | 23.5 µs | 116 µs | 124 µs | 0.128× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 20.3 ms | 21.3 ms | 121 ms | 127 ms | 0.167× | Loro |
| `notebook` | Operation p50 | 7.9 µs | 8 µs | 53.1 µs | 58.3 µs | 0.149× | Loro |
| `notebook` | Operation p95 | 10.5 µs | 11.6 µs | 78.5 µs | 78.7 µs | 0.134× | Loro |
| `notebook` | Delivery p50 | 10.9 µs | 11.6 µs | 68.3 µs | 74.4 µs | 0.16× | Loro |
| `notebook` | Delivery p95 | 14.8 µs | 15.8 µs | 118 µs | 118 µs | 0.125× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 223 ms | 226 ms | 434 ms | 436 ms | 0.515× | Loro |
| `wire` | Operation p50 | 18.9 µs | 19.1 µs | 63.9 µs | 64.9 µs | 0.296× | Loro |
| `wire` | Operation p95 | 23.7 µs | 25.4 µs | 91.2 µs | 91.4 µs | 0.26× | Loro |
| `wire` | Delivery p50 | 193 µs | 194 µs | 366 µs | 366 µs | 0.528× | Loro |
| `wire` | Delivery p95 | 248 µs | 253 µs | 445 µs | 452 µs | 0.557× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 3.03 ms | 3.09 ms | 19.5 ms | 19.7 ms | 0.155× | Loro |
| `crdt` | Delivery p50 | 110 µs | 122 µs | 128 µs | 144 µs | 0.855× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.98 ms | 5.18 ms | 21.9 ms | 21.9 ms | 0.228× | Loro |
| `notebook` | Delivery p50 | 107 µs | 144 µs | 134 µs | 178 µs | 0.801× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 6.18 ms | 6.26 ms | 23.8 ms | 24.3 ms | 0.26× | Loro |
| `wire` | Delivery p50 | 594 µs | 656 µs | 942 µs | 1.01 ms | 0.631× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 187 ms | 193 ms | 8.58 s | 8.64 s | 0.0218× | Loro |
| `crdt` | Operation p50 | 5.6 µs | 5.7 µs | 298 µs | 301 µs | 0.0188× | Loro |
| `crdt` | Operation p95 | 7.6 µs | 8.9 µs | 553 µs | 554 µs | 0.0137× | Loro |
| `crdt` | Delivery p50 | 12.2 µs | 12.4 µs | 554 µs | 559 µs | 0.022× | Loro |
| `crdt` | Delivery p95 | 15.8 µs | 17.9 µs | 1.06 ms | 1.06 ms | 0.0149× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 228 ms | 238 ms | 8.48 s | 8.5 s | 0.0269× | Loro |
| `notebook` | Operation p50 | 9 µs | 9.1 µs | 282 µs | 285 µs | 0.0319× | Loro |
| `notebook` | Operation p95 | 13.1 µs | 14.5 µs | 543 µs | 546 µs | 0.0241× | Loro |
| `notebook` | Delivery p50 | 12.6 µs | 13.1 µs | 554 µs | 556 µs | 0.0227× | Loro |
| `notebook` | Delivery p95 | 19 µs | 20.4 µs | 1.05 ms | 1.06 ms | 0.0181× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 2.28 s | 2.29 s | 11.2 s | 11.3 s | 0.204× | Loro |
| `wire` | Operation p50 | 19.3 µs | 19.4 µs | 280 µs | 281 µs | 0.0688× | Loro |
| `wire` | Operation p95 | 24.5 µs | 24.6 µs | 503 µs | 507 µs | 0.0487× | Loro |
| `wire` | Delivery p50 | 197 µs | 198 µs | 838 µs | 847 µs | 0.235× | Loro |
| `wire` | Delivery p95 | 257 µs | 260 µs | 1.28 ms | 1.3 ms | 0.2× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 787 KiB | 787 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 31.2 ms | 36.8 ms | 208 ms | 211 ms | 0.15× | Loro |
| `crdt` | Delivery p50 | 200 µs | 205 µs | 613 µs | 630 µs | 0.327× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 788 KiB | 788 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 50.6 ms | 51.7 ms | 232 ms | 233 ms | 0.218× | Loro |
| `notebook` | Delivery p50 | 196 µs | 212 µs | 635 µs | 669 µs | 0.308× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 788 KiB | 788 KiB | 1.15 MiB | 1.15 MiB | 0.671× | Loro |
| `wire` | Measured time | 63.4 ms | 64.2 ms | 251 ms | 253 ms | 0.252× | Loro |
| `wire` | Delivery p50 | 753 µs | 770 µs | 1.46 ms | 1.47 ms | 0.515× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 4.93 ms | 5.74 ms | 1.58 ms | 2.12 ms | 3.13× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.4 KiB | 13.4 KiB | 14 KiB | 14 KiB | 0.956× |  |
| `notebook` | Catch-up time | 4.99 ms | 5.13 ms | 1.53 ms | 1.71 ms | 3.26× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 13.9 KiB | 13.9 KiB | 14.7 KiB | 14.7 KiB | 0.947× |  |
| `wire` | Catch-up time | 7.25 ms | 7.42 ms | 3.91 ms | 4.51 ms | 1.85× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.977× |  |
