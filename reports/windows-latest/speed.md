# Speed, single consumer: windows-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `c66c33f`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `c66c33f` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 1.1.2 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 4 min 59 s |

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
| `crdt` | Load time | 2.18 ms | 2.26 ms | 2.88 ms | 3 ms | 1.32× | Yjs |
| `crdt` | Join time | 736 µs | 838 µs | 2.57 ms | 2.78 ms | 3.49× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 171 µs | 226 µs | 1.73 ms | 1.97 ms | 10.1× | Yjs |
| `crdt` | Decode time | 420 µs | 499 µs | 159 µs | 186 µs | 0.378× | Loro |
| `notebook` | Load time | 4.41 ms | 4.48 ms | 4.54 ms | 5.05 ms | 1.03× |  |
| `notebook` | Join time | 1.29 ms | 1.45 ms | 3.05 ms | 3.47 ms | 2.36× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 245 µs | 293 µs | 2.26 ms | 2.44 ms | 9.23× | Yjs |
| `notebook` | Decode time | 942 µs | 1.01 ms | 147 µs | 161 µs | 0.157× | Loro |
| `wire` | Load time | 4.72 ms | 4.81 ms | 4.81 ms | 4.87 ms | 1.02× |  |
| `wire` | Join time | 3.07 ms | 3.29 ms | 4.7 ms | 4.88 ms | 1.53× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 286 µs | 293 µs | 2.35 ms | 2.42 ms | 8.22× | Yjs |
| `wire` | Decode time | 996 µs | 1.22 ms | 144 µs | 151 µs | 0.145× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 25.1 ms | 25.6 ms | 26.5 ms | 28.4 ms | 1.05× |  |
| `crdt` | Join time | 6.75 ms | 7.75 ms | 28.9 ms | 31.1 ms | 4.29× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 2.1 ms | 2.15 ms | 16.5 ms | 17.3 ms | 7.85× | Yjs |
| `crdt` | Decode time | 4.4 ms | 5.62 ms | 1.01 ms | 1.04 ms | 0.23× | Loro |
| `crdt` | Peak memory | 125 MiB | 125 MiB | 188 MiB | 188 MiB | 1.51× | Yjs |
| `notebook` | Load time | 45.6 ms | 47 ms | 44 ms | 44.9 ms | 0.964× |  |
| `notebook` | Join time | 13 ms | 15.3 ms | 34.9 ms | 39.5 ms | 2.68× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 3.16 ms | 3.23 ms | 24.3 ms | 25 ms | 7.68× | Yjs |
| `notebook` | Decode time | 10.6 ms | 11.7 ms | 1.13 ms | 1.2 ms | 0.106× | Loro |
| `notebook` | Peak memory | 198 MiB | 198 MiB | 247 MiB | 247 MiB | 1.25× | Yjs |
| `wire` | Load time | 46.5 ms | 47 ms | 45.2 ms | 46.1 ms | 0.971× |  |
| `wire` | Join time | 19.4 ms | 21 ms | 32.8 ms | 33.9 ms | 1.69× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 3.21 ms | 3.26 ms | 23.9 ms | 24.6 ms | 7.45× | Yjs |
| `wire` | Decode time | 11.2 ms | 11.8 ms | 1.07 ms | 1.15 ms | 0.0961× | Loro |
| `wire` | Peak memory | 212 MiB | 212 MiB | 213 MiB | 213 MiB | 1.01× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 11.5 µs | 11.5 µs | 9.3 µs | 9.7 µs | 0.809× | Loro |
| `crdt` | Operation p95 | 12.3 µs | 12.4 µs | 12 µs | 12.6 µs | 0.976× |  |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 9.9 µs | 10.1 µs | 15.7 µs | 16 µs | 1.59× | Yjs |
| `crdt` | Delivery p95 | 11.2 µs | 11.6 µs | 20.3 µs | 20.9 µs | 1.81× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 12.1 µs | 12.2 µs | 10.5 µs | 10.9 µs | 0.868× | Loro |
| `notebook` | Operation p95 | 13.2 µs | 13.5 µs | 12.9 µs | 14 µs | 0.977× |  |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11.2 µs | 11.3 µs | 16.4 µs | 17 µs | 1.46× | Yjs |
| `notebook` | Delivery p95 | 13.1 µs | 13.5 µs | 21 µs | 22.6 µs | 1.6× | Yjs |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 15.8 µs | 15.9 µs | 21.6 µs | 21.7 µs | 1.37× | Yjs |
| `wire` | Operation p95 | 21.7 µs | 22.6 µs | 27.6 µs | 28.2 µs | 1.27× | Yjs |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 318 µs | 321 µs | 214 µs | 215 µs | 0.673× | Loro |
| `wire` | Delivery p95 | 395 µs | 412 µs | 274 µs | 283 µs | 0.692× | Loro |
| `wire` | Bytes on the wire | 43.3 KiB | 43.3 KiB | 164 KiB | 164 KiB | 3.78× | Yjs |
| `wire` | Document growth | 1006 B | 1006 B | 2.06 KiB | 2.06 KiB | 2.1× | Yjs |

## Typing, coalesced

The same 1,000 keystrokes written 20 at a time in one transaction (Yjs) or one commit (Loro), as a binding or a server that coalesces a burst does. An operation is one batch of 20.

Scenario `sequential-typing` with batch=20, ops=1000, round=20.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `crdt` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.32× | Yjs |
| `crdt` | Bytes on the wire | 3 KiB | 3 KiB | 9.96 KiB | 9.96 KiB | 3.32× | Yjs |
| `crdt` | Measured time | 6.89 ms | 7.05 ms | 3.06 ms | 3.15 ms | 0.444× | Loro |
| `crdt` | Operation p50 | 122 µs | 124 µs | 36.7 µs | 37.3 µs | 0.3× | Loro |
| `crdt` | Operation p95 | 140 µs | 151 µs | 61.9 µs | 66.2 µs | 0.444× | Loro |
| `crdt` | Delivery p50 | 11.4 µs | 12.4 µs | 19.8 µs | 20.4 µs | 1.74× | Yjs |
| `crdt` | Delivery p95 | 14 µs | 21.2 µs | 32.2 µs | 37.1 µs | 2.3× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 6.95 ms | 7 ms | 3.77 ms | 3.84 ms | 0.542× | Loro |
| `notebook` | Operation p50 | 123 µs | 123 µs | 51.6 µs | 51.9 µs | 0.421× | Loro |
| `notebook` | Operation p95 | 151 µs | 158 µs | 76.1 µs | 79.2 µs | 0.503× | Loro |
| `notebook` | Delivery p50 | 12.2 µs | 12.3 µs | 19.3 µs | 20.1 µs | 1.58× | Yjs |
| `notebook` | Delivery p95 | 16.7 µs | 17.4 µs | 35 µs | 42.2 µs | 2.1× | Yjs |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 24.2 ms | 26.2 ms | 15 ms | 15.2 ms | 0.618× | Loro |
| `wire` | Operation p50 | 132 µs | 132 µs | 61.6 µs | 61.8 µs | 0.466× | Loro |
| `wire` | Operation p95 | 161 µs | 210 µs | 69.6 µs | 93.2 µs | 0.432× | Loro |
| `wire` | Delivery p50 | 337 µs | 347 µs | 224 µs | 228 µs | 0.666× | Loro |
| `wire` | Delivery p95 | 411 µs | 468 µs | 279 µs | 293 µs | 0.678× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 37.4 µs | 39.2 µs | 54.8 µs | 58.9 µs | 1.47× | Yjs |
| `crdt` | Operation p95 | 53.4 µs | 65.8 µs | 90 µs | 111 µs | 1.69× | Yjs |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 37.4 µs | 39 µs | 54.2 µs | 57 µs | 1.45× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 38.2 µs | 39.5 µs | 58.7 µs | 60.6 µs | 1.54× | Yjs |
| `notebook` | Operation p95 | 49.2 µs | 79.1 µs | 76.7 µs | 103 µs | 1.56× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 39.5 µs | 42.3 µs | 57.6 µs | 58 µs | 1.46× | Yjs |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 48.3 µs | 54.3 µs | 57.4 µs | 58.4 µs | 1.19× | Yjs |
| `wire` | Operation p95 | 57.3 µs | 61.6 µs | 77.4 µs | 87.1 µs | 1.35× | Yjs |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 563 µs | 627 µs | 312 µs | 334 µs | 0.553× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 18.1 µs | 18.2 µs | 39.3 µs | 40.9 µs | 2.17× | Yjs |
| `crdt` | Operation p95 | 22.5 µs | 27.7 µs | 62 µs | 67.5 µs | 2.76× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 13.4 µs | 13.6 µs | 52.2 µs | 56.4 µs | 3.9× | Yjs |
| `crdt` | Delivery p95 | 18.7 µs | 23.8 µs | 85.8 µs | 98.5 µs | 4.59× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 31.8 µs | 31.9 µs | 53.6 µs | 54.2 µs | 1.69× | Yjs |
| `notebook` | Operation p95 | 43 µs | 44.3 µs | 85.1 µs | 90.2 µs | 1.98× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 19.3 µs | 19.8 µs | 48.6 µs | 49.2 µs | 2.52× | Yjs |
| `notebook` | Delivery p95 | 47.3 µs | 51.3 µs | 81.5 µs | 92.3 µs | 1.72× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 52.2 µs | 53.4 µs | 70.3 µs | 71.5 µs | 1.35× | Yjs |
| `wire` | Operation p95 | 71.1 µs | 78.8 µs | 104 µs | 109 µs | 1.46× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 402 µs | 406 µs | 298 µs | 300 µs | 0.742× | Loro |
| `wire` | Delivery p95 | 485 µs | 506 µs | 361 µs | 386 µs | 0.745× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 7.2 µs | 7.8 µs | 12.7 µs | 13.6 µs | 1.76× | Yjs |
| `crdt` | Operation p95 | 8.5 µs | 9.1 µs | 18.1 µs | 18.8 µs | 2.13× | Yjs |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 11.7 µs | 12.5 µs | 30.5 µs | 31.8 µs | 2.61× | Yjs |
| `crdt` | Delivery p95 | 13.7 µs | 14 µs | 40.4 µs | 43.9 µs | 2.95× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 7.3 µs | 7.6 µs | 21.2 µs | 21.5 µs | 2.9× | Yjs |
| `notebook` | Operation p95 | 9.3 µs | 9.5 µs | 30.1 µs | 31.5 µs | 3.24× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 11.6 µs | 12.4 µs | 17.6 µs | 17.9 µs | 1.52× | Yjs |
| `notebook` | Delivery p95 | 13.6 µs | 14.1 µs | 27.1 µs | 28.4 µs | 1.99× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 15 µs | 15.3 µs | 35 µs | 36.3 µs | 2.33× | Yjs |
| `wire` | Operation p95 | 20.4 µs | 22.3 µs | 44.2 µs | 47.5 µs | 2.17× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 867 µs | 869 µs | 217 µs | 220 µs | 0.25× | Loro |
| `wire` | Delivery p95 | 1.01 ms | 1.02 ms | 275 µs | 282 µs | 0.272× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 33.8 µs | 34.2 µs | 12.4 µs | 13.6 µs | 0.367× | Loro |
| `crdt` | Operation p95 | 45.2 µs | 53.4 µs | 18.1 µs | 23.2 µs | 0.4× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 16.6 µs | 17.1 µs | 39 µs | 42 µs | 2.35× | Yjs |
| `crdt` | Delivery p95 | 19.9 µs | 24.4 µs | 53.9 µs | 69.5 µs | 2.71× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 80.3 µs | 82 µs | 16.3 µs | 17.1 µs | 0.203× | Loro |
| `notebook` | Operation p95 | 114 µs | 118 µs | 19.9 µs | 36.7 µs | 0.174× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 24.4 µs | 25.1 µs | 17.7 µs | 18.7 µs | 0.725× | Loro |
| `notebook` | Delivery p95 | 46.2 µs | 59.6 µs | 21.2 µs | 42.2 µs | 0.459× |  |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 119 µs | 120 µs | 29.5 µs | 30.6 µs | 0.248× | Loro |
| `wire` | Operation p95 | 152 µs | 172 µs | 36.5 µs | 43.5 µs | 0.24× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 655 µs | 674 µs | 221 µs | 226 µs | 0.338× | Loro |
| `wire` | Delivery p95 | 748 µs | 910 µs | 275 µs | 320 µs | 0.368× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.64 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 114 ms | 120 ms | 29.5 ms | 34.7 ms | 0.259× | Loro |
| `crdt` | Operation p50 | 47.6 µs | 51.9 µs | 11.3 µs | 11.9 µs | 0.237× | Loro |
| `crdt` | Operation p95 | 73.2 µs | 79.4 µs | 16.1 µs | 20.1 µs | 0.22× | Loro |
| `crdt` | Delivery p50 | 65.4 µs | 73.7 µs | 16.4 µs | 17.6 µs | 0.251× | Loro |
| `crdt` | Delivery p95 | 116 µs | 118 µs | 22.4 µs | 29.8 µs | 0.193× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 121 ms | 123 ms | 34.8 ms | 37.5 ms | 0.287× | Loro |
| `notebook` | Operation p50 | 52.3 µs | 55.9 µs | 14.9 µs | 15.2 µs | 0.285× | Loro |
| `notebook` | Operation p95 | 77.9 µs | 78.2 µs | 22.3 µs | 25 µs | 0.286× | Loro |
| `notebook` | Delivery p50 | 67.4 µs | 72.5 µs | 17.8 µs | 17.9 µs | 0.264× | Loro |
| `notebook` | Delivery p95 | 118 µs | 119 µs | 24.7 µs | 28.9 µs | 0.21× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 464 ms | 464 ms | 260 ms | 264 ms | 0.561× | Loro |
| `wire` | Operation p50 | 63.2 µs | 64.7 µs | 30 µs | 30.4 µs | 0.475× | Loro |
| `wire` | Operation p95 | 89.4 µs | 90.9 µs | 37.1 µs | 39.5 µs | 0.415× | Loro |
| `wire` | Delivery p50 | 398 µs | 400 µs | 218 µs | 220 µs | 0.548× | Loro |
| `wire` | Delivery p95 | 472 µs | 479 µs | 278 µs | 282 µs | 0.59× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 19.4 ms | 19.5 ms | 2.4 ms | 2.47 ms | 0.124× | Loro |
| `crdt` | Delivery p50 | 124 µs | 140 µs | 115 µs | 142 µs | 0.93× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 21.6 ms | 22.1 ms | 4.21 ms | 4.29 ms | 0.194× | Loro |
| `notebook` | Delivery p50 | 130 µs | 132 µs | 100 µs | 111 µs | 0.775× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 23.6 ms | 26.8 ms | 5.27 ms | 5.5 ms | 0.223× | Loro |
| `wire` | Delivery p50 | 826 µs | 938 µs | 492 µs | 641 µs | 0.596× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 8.47 s | 8.49 s | 329 ms | 343 ms | 0.0388× | Loro |
| `crdt` | Operation p50 | 288 µs | 291 µs | 12.7 µs | 13.1 µs | 0.0441× | Loro |
| `crdt` | Operation p95 | 546 µs | 548 µs | 18.5 µs | 19.7 µs | 0.0339× | Loro |
| `crdt` | Delivery p50 | 552 µs | 555 µs | 18.5 µs | 19.3 µs | 0.0335× | Loro |
| `crdt` | Delivery p95 | 1.05 ms | 1.05 ms | 26.3 µs | 27.4 µs | 0.0251× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 8.63 s | 8.66 s | 371 ms | 376 ms | 0.043× | Loro |
| `notebook` | Operation p50 | 296 µs | 299 µs | 16.4 µs | 16.6 µs | 0.0554× | Loro |
| `notebook` | Operation p95 | 555 µs | 555 µs | 24.3 µs | 24.6 µs | 0.0438× | Loro |
| `notebook` | Delivery p50 | 561 µs | 563 µs | 19.1 µs | 19.3 µs | 0.0341× | Loro |
| `notebook` | Delivery p95 | 1.06 ms | 1.06 ms | 26.5 µs | 28.3 µs | 0.025× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 11.6 s | 12.3 s | 2.6 s | 2.61 s | 0.224× | Loro |
| `wire` | Operation p50 | 292 µs | 302 µs | 30.2 µs | 30.2 µs | 0.103× | Loro |
| `wire` | Operation p95 | 532 µs | 548 µs | 37.9 µs | 38.6 µs | 0.0713× | Loro |
| `wire` | Delivery p50 | 872 µs | 907 µs | 218 µs | 220 µs | 0.25× | Loro |
| `wire` | Delivery p95 | 1.32 ms | 1.42 ms | 274 µs | 277 µs | 0.208× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 202 ms | 205 ms | 21.9 ms | 22.4 ms | 0.108× | Loro |
| `crdt` | Delivery p50 | 621 µs | 634 µs | 98.4 µs | 104 µs | 0.159× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 224 ms | 228 ms | 40.7 ms | 40.9 ms | 0.181× | Loro |
| `notebook` | Delivery p50 | 597 µs | 615 µs | 104 µs | 109 µs | 0.175× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 239 ms | 241 ms | 48.4 ms | 50.7 ms | 0.203× | Loro |
| `wire` | Delivery p50 | 1.28 ms | 1.43 ms | 480 µs | 486 µs | 0.374× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.49 ms | 1.53 ms | 5.76 ms | 6.46 ms | 3.86× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.51 ms | 1.68 ms | 5.77 ms | 6.67 ms | 3.83× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 3.7 ms | 3.79 ms | 8 ms | 8.13 ms | 2.16× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
