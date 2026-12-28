# Speed, single consumer: windows-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `18c974e`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `18c974e` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 5 min 37 s |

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
| `crdt` | Load time | 3.86 ms | 3.89 ms | 2.37 ms | 2.65 ms | 1.63× | Yjs |
| `crdt` | Join time | 2.63 ms | 3.03 ms | 854 µs | 1.02 ms | 3.08× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 178 KiB | 178 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 2.1 ms | 2.35 ms | 170 µs | 198 µs | 12.4× | Yjs |
| `crdt` | Decode time | 215 µs | 269 µs | 600 µs | 702 µs | 0.358× | Loro |
| `notebook` | Load time | 6.31 ms | 6.53 ms | 5.19 ms | 5.38 ms | 1.21× | Yjs |
| `notebook` | Join time | 3.59 ms | 3.95 ms | 1.47 ms | 1.55 ms | 2.44× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 3.05 ms | 3.5 ms | 231 µs | 249 µs | 13.2× | Yjs |
| `notebook` | Decode time | 259 µs | 343 µs | 1.16 ms | 1.27 ms | 0.224× | Loro |
| `wire` | Load time | 6.55 ms | 6.76 ms | 5.5 ms | 5.62 ms | 1.19× | Yjs |
| `wire` | Join time | 5.83 ms | 6.18 ms | 3.71 ms | 3.88 ms | 1.57× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `wire` | Encode time | 2.98 ms | 3.11 ms | 233 µs | 290 µs | 12.8× | Yjs |
| `wire` | Decode time | 236 µs | 254 µs | 1.17 ms | 1.2 ms | 0.201× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 36.6 ms | 38.8 ms | 28.2 ms | 29.3 ms | 1.3× | Yjs |
| `crdt` | Join time | 30 ms | 32.7 ms | 8.33 ms | 8.94 ms | 3.6× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.08× | Yjs |
| `crdt` | Encode time | 21 ms | 21.7 ms | 2.09 ms | 2.14 ms | 10× | Yjs |
| `crdt` | Decode time | 1.89 ms | 2.07 ms | 5.26 ms | 5.56 ms | 0.36× | Loro |
| `crdt` | Peak memory | 200 MiB | 200 MiB | 127 MiB | 127 MiB | 1.58× | Yjs |
| `notebook` | Load time | 63.2 ms | 69.4 ms | 55 ms | 56.5 ms | 1.15× | Yjs |
| `notebook` | Join time | 38 ms | 43.9 ms | 14.6 ms | 15 ms | 2.6× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 28.6 ms | 29.2 ms | 2.78 ms | 2.86 ms | 10.3× | Yjs |
| `notebook` | Decode time | 2.01 ms | 2.35 ms | 11.1 ms | 12.2 ms | 0.181× | Loro |
| `notebook` | Peak memory | 258 MiB | 258 MiB | 199 MiB | 199 MiB | 1.3× | Yjs |
| `wire` | Load time | 64.2 ms | 64.8 ms | 55.1 ms | 56 ms | 1.17× | Yjs |
| `wire` | Join time | 43.7 ms | 44.7 ms | 17.3 ms | 19.2 ms | 2.52× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 29.5 ms | 32.7 ms | 2.85 ms | 2.96 ms | 10.4× | Yjs |
| `wire` | Decode time | 2.02 ms | 3.01 ms | 11.1 ms | 11.2 ms | 0.182× | Loro |
| `wire` | Peak memory | 223 MiB | 223 MiB | 213 MiB | 213 MiB | 1.05× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.7 µs | 3.8 µs | 13.7 µs | 13.9 µs | 0.27× | Loro |
| `crdt` | Operation p95 | 4.3 µs | 4.4 µs | 15.3 µs | 16.3 µs | 0.281× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 12.1 µs | 13 µs | 12.8 µs | 13.5 µs | 0.945× |  |
| `crdt` | Delivery p95 | 14.6 µs | 16.2 µs | 14.6 µs | 15.5 µs | 1× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.06× | Yjs |
| `notebook` | Operation p50 | 5 µs | 5.1 µs | 14.5 µs | 14.8 µs | 0.345× | Loro |
| `notebook` | Operation p95 | 5.8 µs | 6.5 µs | 17.1 µs | 24.2 µs | 0.339× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 12.1 µs | 12.9 µs | 14.4 µs | 14.7 µs | 0.84× | Loro |
| `notebook` | Delivery p95 | 14.7 µs | 16.2 µs | 17.3 µs | 22.5 µs | 0.85× | Loro |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.07× | Yjs |
| `wire` | Operation p50 | 9 µs | 9.1 µs | 18.2 µs | 18.4 µs | 0.495× | Loro |
| `wire` | Operation p95 | 14.3 µs | 15.3 µs | 26.2 µs | 29 µs | 0.546× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 185 µs | 186 µs | 352 µs | 354 µs | 0.524× | Loro |
| `wire` | Delivery p95 | 266 µs | 277 µs | 458 µs | 464 µs | 0.581× | Loro |
| `wire` | Bytes on the wire | 164 KiB | 164 KiB | 43.3 KiB | 43.3 KiB | 3.78× | Yjs |
| `wire` | Document growth | 2.04 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |

## Typing, coalesced

The same 1,000 keystrokes written 20 at a time in one transaction (Yjs) or one commit (Loro), as a binding or a server that coalesces a burst does. An operation is one batch of 20.

Scenario `sequential-typing` with batch=20, ops=1000, round=20.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `crdt` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.32× | Yjs |
| `crdt` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3 KiB | 3 KiB | 3.32× | Yjs |
| `crdt` | Measured time | 2.89 ms | 2.92 ms | 8.15 ms | 8.42 ms | 0.354× | Loro |
| `crdt` | Operation p50 | 40.1 µs | 40.7 µs | 141 µs | 144 µs | 0.284× | Loro |
| `crdt` | Operation p95 | 56.8 µs | 67.5 µs | 174 µs | 191 µs | 0.327× | Loro |
| `crdt` | Delivery p50 | 13.4 µs | 13.8 µs | 15.2 µs | 16.1 µs | 0.882× | Loro |
| `crdt` | Delivery p95 | 26.4 µs | 29.3 µs | 20 µs | 25.1 µs | 1.32× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 3.55 ms | 3.71 ms | 8.07 ms | 11.3 ms | 0.44× | Loro |
| `notebook` | Operation p50 | 52.2 µs | 52.8 µs | 138 µs | 230 µs | 0.378× | Loro |
| `notebook` | Operation p95 | 82 µs | 83.4 µs | 182 µs | 253 µs | 0.45× | Loro |
| `notebook` | Delivery p50 | 13.8 µs | 14 µs | 16.7 µs | 21.8 µs | 0.826× | Loro |
| `notebook` | Delivery p95 | 27.7 µs | 39.8 µs | 22.7 µs | 25.8 µs | 1.22× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 14.1 ms | 16.1 ms | 27.3 ms | 28.1 ms | 0.515× | Loro |
| `wire` | Operation p50 | 60.1 µs | 60.5 µs | 148 µs | 150 µs | 0.405× | Loro |
| `wire` | Operation p95 | 96 µs | 120 µs | 198 µs | 210 µs | 0.486× | Loro |
| `wire` | Delivery p50 | 198 µs | 203 µs | 379 µs | 386 µs | 0.523× | Loro |
| `wire` | Delivery p95 | 293 µs | 411 µs | 472 µs | 546 µs | 0.62× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 48.4 µs | 56.9 µs | 31.1 µs | 34.7 µs | 1.56× | Yjs |
| `crdt` | Operation p95 | 87.6 µs | 102 µs | 48.8 µs | 56.1 µs | 1.8× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 61 µs | 67.5 µs | 43.8 µs | 47 µs | 1.39× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 49.4 µs | 52.9 µs | 33.6 µs | 36.3 µs | 1.47× | Yjs |
| `notebook` | Operation p95 | 92.8 µs | 140 µs | 56.2 µs | 64.6 µs | 1.65× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 56.8 µs | 61.3 µs | 44.7 µs | 47.7 µs | 1.27× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 67.2 µs | 68.1 µs | 39.2 µs | 42.2 µs | 1.71× | Yjs |
| `wire` | Operation p95 | 95.6 µs | 107 µs | 46.8 µs | 61.3 µs | 2.04× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 386 µs | 403 µs | 543 µs | 551 µs | 0.711× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 30.7 µs | 35.4 µs | 23.6 µs | 23.8 µs | 1.3× | Yjs |
| `crdt` | Operation p95 | 68.8 µs | 71.4 µs | 31.5 µs | 37.8 µs | 2.18× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 48.5 µs | 53.5 µs | 17.8 µs | 18.6 µs | 2.72× | Yjs |
| `crdt` | Delivery p95 | 87.6 µs | 113 µs | 26.1 µs | 36.9 µs | 3.36× | Yjs |
| `crdt` | Document growth | 40.9 KiB | 40.9 KiB | 23.6 KiB | 23.6 KiB | 1.73× | Yjs |
| `notebook` | Operation p50 | 55.8 µs | 60.8 µs | 44.2 µs | 46.5 µs | 1.26× | Yjs |
| `notebook` | Operation p95 | 113 µs | 129 µs | 69 µs | 85.4 µs | 1.64× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 52.1 µs | 54.8 µs | 27.2 µs | 29.6 µs | 1.92× | Yjs |
| `notebook` | Delivery p95 | 105 µs | 109 µs | 52.9 µs | 77.1 µs | 1.99× | Yjs |
| `notebook` | Document growth | 55 KiB | 55 KiB | 49.4 KiB | 49.4 KiB | 1.11× | Yjs |
| `wire` | Operation p50 | 103 µs | 105 µs | 71.1 µs | 71.6 µs | 1.45× | Yjs |
| `wire` | Operation p95 | 164 µs | 179 µs | 116 µs | 124 µs | 1.42× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 364 µs | 373 µs | 441 µs | 457 µs | 0.826× | Loro |
| `wire` | Delivery p95 | 506 µs | 561 µs | 576 µs | 632 µs | 0.879× |  |
| `wire` | Document growth | 54.7 KiB | 54.7 KiB | 49.4 KiB | 49.4 KiB | 1.11× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 4.5 µs | 4.7 µs | 8.9 µs | 9.2 µs | 0.506× | Loro |
| `crdt` | Operation p95 | 6.7 µs | 7.2 µs | 10.8 µs | 10.9 µs | 0.62× | Loro |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 30.4 µs | 34.8 µs | 16.5 µs | 17.1 µs | 1.84× | Yjs |
| `crdt` | Delivery p95 | 41.8 µs | 45.4 µs | 20.3 µs | 21.5 µs | 2.06× | Yjs |
| `crdt` | Document growth | -62 B | -62 B | -4.54e+04 B | -4.54e+04 B | 0.00137× | Yjs |
| `notebook` | Operation p50 | 9.2 µs | 9.3 µs | 9.3 µs | 9.4 µs | 0.989× |  |
| `notebook` | Operation p95 | 13.2 µs | 13.4 µs | 11.5 µs | 11.9 µs | 1.15× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 22.8 µs | 24.5 µs | 16.9 µs | 17.2 µs | 1.35× | Yjs |
| `notebook` | Delivery p95 | 30.6 µs | 35.1 µs | 22.3 µs | 24 µs | 1.37× | Yjs |
| `notebook` | Document growth | 1.59 KiB | 1.59 KiB | 191 B | 191 B | 8.54× | Yjs |
| `wire` | Operation p50 | 18.1 µs | 18.4 µs | 16.8 µs | 17.4 µs | 1.08× |  |
| `wire` | Operation p95 | 28.9 µs | 30.5 µs | 23.9 µs | 25.4 µs | 1.21× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 224 µs | 227 µs | 489 µs | 495 µs | 0.457× | Loro |
| `wire` | Delivery p95 | 355 µs | 414 µs | 602 µs | 638 µs | 0.59× | Loro |
| `wire` | Document growth | 1.64 KiB | 1.64 KiB | 191 B | 191 B | 8.8× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.6 µs | 3.7 µs | 43.2 µs | 43.6 µs | 0.0833× | Loro |
| `crdt` | Operation p95 | 5.5 µs | 6.1 µs | 57.2 µs | 59.5 µs | 0.0962× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 35.9 µs | 37 µs | 22.6 µs | 23.2 µs | 1.59× | Yjs |
| `crdt` | Delivery p95 | 43.3 µs | 50.7 µs | 25.7 µs | 29.6 µs | 1.68× | Yjs |
| `crdt` | Document growth | 1.56 KiB | 1.56 KiB | 3.49 KiB | 3.49 KiB | 0.447× | Loro |
| `notebook` | Operation p50 | 11.4 µs | 16.9 µs | 102 µs | 103 µs | 0.112× | Loro |
| `notebook` | Operation p95 | 15.7 µs | 21 µs | 147 µs | 160 µs | 0.107× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 22.3 µs | 35.3 µs | 32.9 µs | 34.1 µs | 0.678× |  |
| `notebook` | Delivery p95 | 33.4 µs | 44.2 µs | 66.7 µs | 83.3 µs | 0.501× | Loro |
| `notebook` | Document growth | 2.74 KiB | 2.74 KiB | 74.2 KiB | 74.2 KiB | 0.0369× | Loro |
| `wire` | Operation p50 | 22.6 µs | 23.2 µs | 148 µs | 148 µs | 0.153× | Loro |
| `wire` | Operation p95 | 35.2 µs | 39.3 µs | 210 µs | 219 µs | 0.167× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 221 µs | 225 µs | 522 µs | 525 µs | 0.423× | Loro |
| `wire` | Delivery p95 | 334 µs | 336 µs | 642 µs | 672 µs | 0.519× | Loro |
| `wire` | Document growth | 2.75 KiB | 2.75 KiB | 74.2 KiB | 74.2 KiB | 0.037× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 19.3 ms | 19.7 ms | 121 ms | 125 ms | 0.16× | Loro |
| `crdt` | Operation p50 | 5.1 µs | 5.2 µs | 51.7 µs | 51.9 µs | 0.0986× | Loro |
| `crdt` | Operation p95 | 7.7 µs | 8.2 µs | 77.2 µs | 97.5 µs | 0.0997× | Loro |
| `crdt` | Delivery p50 | 12.9 µs | 12.9 µs | 67.8 µs | 68.5 µs | 0.19× | Loro |
| `crdt` | Delivery p95 | 17.2 µs | 17.5 µs | 117 µs | 147 µs | 0.147× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 22.9 ms | 26.9 ms | 131 ms | 132 ms | 0.175× | Loro |
| `notebook` | Operation p50 | 8.1 µs | 8.6 µs | 57.9 µs | 58.8 µs | 0.14× | Loro |
| `notebook` | Operation p95 | 11.9 µs | 15.4 µs | 84.8 µs | 85.9 µs | 0.14× | Loro |
| `notebook` | Delivery p50 | 12.9 µs | 13.6 µs | 70 µs | 71.6 µs | 0.184× | Loro |
| `notebook` | Delivery p95 | 16.5 µs | 21.6 µs | 121 µs | 121 µs | 0.137× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 227 ms | 236 ms | 510 ms | 512 ms | 0.444× | Loro |
| `wire` | Operation p50 | 16.6 µs | 17.1 µs | 72.5 µs | 73.2 µs | 0.229× | Loro |
| `wire` | Operation p95 | 27.8 µs | 31.2 µs | 114 µs | 120 µs | 0.243× | Loro |
| `wire` | Delivery p50 | 192 µs | 194 µs | 422 µs | 428 µs | 0.454× | Loro |
| `wire` | Delivery p95 | 273 µs | 300 µs | 555 µs | 562 µs | 0.491× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 3.29 ms | 3.32 ms | 23.7 ms | 23.9 ms | 0.139× | Loro |
| `crdt` | Delivery p50 | 107 µs | 116 µs | 119 µs | 146 µs | 0.898× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 5.71 ms | 5.92 ms | 26.5 ms | 28.8 ms | 0.216× | Loro |
| `notebook` | Delivery p50 | 110 µs | 132 µs | 146 µs | 154 µs | 0.752× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 6.91 ms | 8.42 ms | 28.1 ms | 28.4 ms | 0.246× | Loro |
| `wire` | Delivery p50 | 632 µs | 689 µs | 987 µs | 1.03 ms | 0.64× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 290 ms | 371 ms | 8.81 s | 9.38 s | 0.033× | Loro |
| `crdt` | Operation p50 | 5.2 µs | 5.3 µs | 304 µs | 315 µs | 0.0171× | Loro |
| `crdt` | Operation p95 | 19.2 µs | 29.6 µs | 560 µs | 600 µs | 0.0343× | Loro |
| `crdt` | Delivery p50 | 13.2 µs | 13.3 µs | 570 µs | 586 µs | 0.0232× | Loro |
| `crdt` | Delivery p95 | 36.2 µs | 55 µs | 1.08 ms | 1.13 ms | 0.0336× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 233 ms | 236 ms | 8.94 s | 8.99 s | 0.026× | Loro |
| `notebook` | Operation p50 | 8.1 µs | 8.3 µs | 313 µs | 315 µs | 0.0259× | Loro |
| `notebook` | Operation p95 | 12.8 µs | 13 µs | 568 µs | 569 µs | 0.0225× | Loro |
| `notebook` | Delivery p50 | 13.1 µs | 13.2 µs | 576 µs | 576 µs | 0.0227× | Loro |
| `notebook` | Delivery p95 | 18.4 µs | 19.2 µs | 1.08 ms | 1.08 ms | 0.017× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 2.37 s | 2.38 s | 13.3 s | 13.4 s | 0.178× | Loro |
| `wire` | Operation p50 | 19 µs | 19.1 µs | 330 µs | 331 µs | 0.0577× | Loro |
| `wire` | Operation p95 | 30.1 µs | 30.2 µs | 584 µs | 586 µs | 0.0516× | Loro |
| `wire` | Delivery p50 | 200 µs | 201 µs | 1.01 ms | 1.01 ms | 0.198× | Loro |
| `wire` | Delivery p95 | 290 µs | 293 µs | 1.56 ms | 1.56 ms | 0.186× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 787 KiB | 787 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 32.9 ms | 34.7 ms | 247 ms | 249 ms | 0.133× | Loro |
| `crdt` | Delivery p50 | 170 µs | 182 µs | 675 µs | 720 µs | 0.252× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 788 KiB | 788 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 56.5 ms | 56.6 ms | 273 ms | 276 ms | 0.207× | Loro |
| `notebook` | Delivery p50 | 173 µs | 183 µs | 676 µs | 693 µs | 0.255× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 788 KiB | 788 KiB | 1.15 MiB | 1.15 MiB | 0.671× | Loro |
| `wire` | Measured time | 68.8 ms | 72.8 ms | 298 ms | 302 ms | 0.231× | Loro |
| `wire` | Delivery p50 | 712 µs | 737 µs | 1.63 ms | 1.71 ms | 0.438× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 5.83 ms | 6.36 ms | 1.73 ms | 1.82 ms | 3.38× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.4 KiB | 13.4 KiB | 14 KiB | 14 KiB | 0.956× |  |
| `notebook` | Catch-up time | 5.8 ms | 6.1 ms | 1.71 ms | 1.84 ms | 3.4× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 13.9 KiB | 13.9 KiB | 14.7 KiB | 14.7 KiB | 0.947× |  |
| `wire` | Catch-up time | 8.53 ms | 8.66 ms | 4.45 ms | 4.6 ms | 1.92× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.391× | Loro |
| `wire` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.977× |  |
