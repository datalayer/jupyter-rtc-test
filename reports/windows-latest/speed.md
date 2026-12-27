# Speed, single consumer: windows-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `74da74a`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `74da74a` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 2.0.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 6 min 3 s |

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
| `crdt` | Load time | 2.6 ms | 2.7 ms | 3.51 ms | 3.61 ms | 1.35× | Yjs |
| `crdt` | Join time | 796 µs | 914 µs | 3.23 ms | 3.47 ms | 4.05× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 125 µs | 156 µs | 2 ms | 2.15 ms | 16.1× | Yjs |
| `crdt` | Decode time | 456 µs | 564 µs | 160 µs | 170 µs | 0.352× | Loro |
| `notebook` | Load time | 6.7 ms | 6.8 ms | 6.13 ms | 7.29 ms | 0.915× |  |
| `notebook` | Join time | 1.43 ms | 1.5 ms | 3.7 ms | 4.16 ms | 2.6× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 176 µs | 189 µs | 2.79 ms | 2.83 ms | 15.8× | Yjs |
| `notebook` | Decode time | 1.02 ms | 1.1 ms | 156 µs | 173 µs | 0.153× | Loro |
| `wire` | Load time | 6.83 ms | 7.29 ms | 6.33 ms | 6.5 ms | 0.927× |  |
| `wire` | Join time | 3.6 ms | 3.66 ms | 5.53 ms | 5.71 ms | 1.53× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 241 µs | 246 µs | 2.74 ms | 2.8 ms | 11.4× | Yjs |
| `wire` | Decode time | 986 µs | 1.12 ms | 157 µs | 158 µs | 0.16× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 33 ms | 94.4 ms | 34.7 ms | 40.1 ms | 1.05× |  |
| `crdt` | Join time | 7.96 ms | 14 ms | 33.3 ms | 44.2 ms | 4.18× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 2.04 ms | 2.17 ms | 21.1 ms | 22.1 ms | 10.3× | Yjs |
| `crdt` | Decode time | 4.61 ms | 5.23 ms | 1.26 ms | 1.3 ms | 0.274× | Loro |
| `crdt` | Peak memory | 125 MiB | 125 MiB | 194 MiB | 194 MiB | 1.55× | Yjs |
| `notebook` | Load time | 70.4 ms | 71.6 ms | 56.3 ms | 62.1 ms | 0.8× | Loro |
| `notebook` | Join time | 13.5 ms | 13.8 ms | 38 ms | 39.6 ms | 2.82× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 2.95 ms | 3.03 ms | 28.5 ms | 29.1 ms | 9.65× | Yjs |
| `notebook` | Decode time | 11.4 ms | 12.2 ms | 1.27 ms | 1.33 ms | 0.112× | Loro |
| `notebook` | Peak memory | 198 MiB | 198 MiB | 246 MiB | 246 MiB | 1.24× | Yjs |
| `wire` | Load time | 70.9 ms | 77.5 ms | 57.2 ms | 57.8 ms | 0.807× | Loro |
| `wire` | Join time | 19 ms | 19.5 ms | 38.4 ms | 38.8 ms | 2.02× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 2.96 ms | 3.26 ms | 27.9 ms | 28.6 ms | 9.41× | Yjs |
| `wire` | Decode time | 11.4 ms | 12.2 ms | 1.28 ms | 1.28 ms | 0.112× | Loro |
| `wire` | Peak memory | 213 MiB | 213 MiB | 215 MiB | 215 MiB | 1.01× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 18.2 µs | 18.5 µs | 19.9 µs | 20.8 µs | 1.09× |  |
| `crdt` | Operation p95 | 19.9 µs | 20.9 µs | 26.1 µs | 30.8 µs | 1.31× | Yjs |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 15.4 µs | 15.6 µs | 31.7 µs | 32.3 µs | 2.06× | Yjs |
| `crdt` | Delivery p95 | 17.3 µs | 17.8 µs | 44 µs | 49.7 µs | 2.54× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 19.2 µs | 19.3 µs | 22.9 µs | 23.5 µs | 1.19× | Yjs |
| `notebook` | Operation p95 | 22.8 µs | 29.7 µs | 30.7 µs | 34.4 µs | 1.35× |  |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 17.2 µs | 17.4 µs | 32.6 µs | 33.9 µs | 1.9× | Yjs |
| `notebook` | Delivery p95 | 21.4 µs | 25.9 µs | 45.4 µs | 50.3 µs | 2.12× | Yjs |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 24 µs | 24.5 µs | 31.4 µs | 32.5 µs | 1.31× | Yjs |
| `wire` | Operation p95 | 32.9 µs | 34 µs | 41.8 µs | 43.2 µs | 1.27× | Yjs |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 527 µs | 531 µs | 352 µs | 354 µs | 0.668× | Loro |
| `wire` | Delivery p95 | 608 µs | 634 µs | 422 µs | 426 µs | 0.694× | Loro |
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
| `crdt` | Measured time | 9.71 ms | 9.84 ms | 5.07 ms | 5.37 ms | 0.522× | Loro |
| `crdt` | Operation p50 | 168 µs | 169 µs | 57.4 µs | 58.5 µs | 0.341× | Loro |
| `crdt` | Operation p95 | 209 µs | 231 µs | 74.3 µs | 110 µs | 0.356× | Loro |
| `crdt` | Delivery p50 | 18.4 µs | 18.9 µs | 38 µs | 39.7 µs | 2.07× | Yjs |
| `crdt` | Delivery p95 | 24.9 µs | 40.3 µs | 60.6 µs | 86.5 µs | 2.43× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 9.92 ms | 10.4 ms | 5.98 ms | 6.01 ms | 0.603× | Loro |
| `notebook` | Operation p50 | 169 µs | 171 µs | 74 µs | 74.2 µs | 0.439× | Loro |
| `notebook` | Operation p95 | 206 µs | 242 µs | 121 µs | 124 µs | 0.586× | Loro |
| `notebook` | Delivery p50 | 20.6 µs | 21.5 µs | 38.1 µs | 38.9 µs | 1.85× | Yjs |
| `notebook` | Delivery p95 | 37.4 µs | 41.2 µs | 49.8 µs | 57.5 µs | 1.33× | Yjs |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 37.9 ms | 39.2 ms | 23.7 ms | 23.9 ms | 0.626× | Loro |
| `wire` | Operation p50 | 177 µs | 178 µs | 84.1 µs | 85.2 µs | 0.475× | Loro |
| `wire` | Operation p95 | 217 µs | 249 µs | 122 µs | 137 µs | 0.562× | Loro |
| `wire` | Delivery p50 | 559 µs | 570 µs | 372 µs | 372 µs | 0.665× | Loro |
| `wire` | Delivery p95 | 625 µs | 688 µs | 451 µs | 464 µs | 0.722× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 47.4 µs | 49.8 µs | 63.7 µs | 65.1 µs | 1.34× | Yjs |
| `crdt` | Operation p95 | 55.5 µs | 73.6 µs | 94.4 µs | 114 µs | 1.7× | Yjs |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 44.9 µs | 47.3 µs | 69.5 µs | 70.2 µs | 1.55× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 51.5 µs | 59.6 µs | 68.7 µs | 73.6 µs | 1.33× | Yjs |
| `notebook` | Operation p95 | 64.9 µs | 92.3 µs | 95.1 µs | 129 µs | 1.47× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 48.6 µs | 51.9 µs | 70.9 µs | 73.5 µs | 1.46× | Yjs |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 56.1 µs | 59.8 µs | 69.6 µs | 74.3 µs | 1.24× | Yjs |
| `wire` | Operation p95 | 75.2 µs | 86.3 µs | 93 µs | 146 µs | 1.24× |  |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 689 µs | 694 µs | 442 µs | 465 µs | 0.642× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 32.4 µs | 33.2 µs | 62.8 µs | 63.6 µs | 1.94× | Yjs |
| `crdt` | Operation p95 | 44.4 µs | 55.1 µs | 106 µs | 109 µs | 2.39× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 21.9 µs | 22.5 µs | 90.9 µs | 92.7 µs | 4.15× | Yjs |
| `crdt` | Delivery p95 | 33.3 µs | 48.3 µs | 142 µs | 143 µs | 4.26× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 57 µs | 75.1 µs | 82.9 µs | 83.5 µs | 1.45× | Yjs |
| `notebook` | Operation p95 | 83.9 µs | 111 µs | 125 µs | 129 µs | 1.49× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 29.6 µs | 39.2 µs | 76.8 µs | 81.7 µs | 2.59× | Yjs |
| `notebook` | Delivery p95 | 75 µs | 80.9 µs | 129 µs | 136 µs | 1.72× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 73.3 µs | 73.7 µs | 93.5 µs | 95.9 µs | 1.28× | Yjs |
| `wire` | Operation p95 | 104 µs | 108 µs | 141 µs | 156 µs | 1.35× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 637 µs | 647 µs | 442 µs | 462 µs | 0.694× | Loro |
| `wire` | Delivery p95 | 734 µs | 814 µs | 514 µs | 642 µs | 0.7× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 11 µs | 11.3 µs | 24.3 µs | 24.8 µs | 2.21× | Yjs |
| `crdt` | Operation p95 | 13.8 µs | 14.7 µs | 30.8 µs | 38.7 µs | 2.23× | Yjs |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 16.7 µs | 17.3 µs | 59.7 µs | 60.2 µs | 3.57× | Yjs |
| `crdt` | Delivery p95 | 19.3 µs | 22.9 µs | 89.7 µs | 93.7 µs | 4.65× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 10.9 µs | 11.2 µs | 36.1 µs | 36.5 µs | 3.31× | Yjs |
| `notebook` | Operation p95 | 14.5 µs | 17.6 µs | 50.3 µs | 60.9 µs | 3.47× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 16.4 µs | 17.6 µs | 33.3 µs | 33.4 µs | 2.03× | Yjs |
| `notebook` | Delivery p95 | 21.1 µs | 29.8 µs | 45.8 µs | 51.2 µs | 2.17× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 19.7 µs | 20.4 µs | 47.8 µs | 49.5 µs | 2.43× | Yjs |
| `wire` | Operation p95 | 27.1 µs | 32.1 µs | 64.9 µs | 75.8 µs | 2.39× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 1.2 ms | 1.24 ms | 362 µs | 363 µs | 0.3× | Loro |
| `wire` | Delivery p95 | 1.39 ms | 1.41 ms | 429 µs | 439 µs | 0.309× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 61.2 µs | 61.5 µs | 23.3 µs | 25.8 µs | 0.381× | Loro |
| `crdt` | Operation p95 | 91 µs | 106 µs | 31.3 µs | 40.7 µs | 0.344× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 27.7 µs | 28.1 µs | 74.8 µs | 79 µs | 2.7× | Yjs |
| `crdt` | Delivery p95 | 37.7 µs | 46.1 µs | 111 µs | 131 µs | 2.95× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 136 µs | 140 µs | 31 µs | 31.5 µs | 0.228× | Loro |
| `notebook` | Operation p95 | 191 µs | 229 µs | 39.7 µs | 43.2 µs | 0.208× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 38.9 µs | 39.9 µs | 35.5 µs | 36.5 µs | 0.913× |  |
| `notebook` | Delivery p95 | 72.6 µs | 89.9 µs | 45.9 µs | 46.9 µs | 0.632× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 166 µs | 167 µs | 41.6 µs | 43.5 µs | 0.251× | Loro |
| `wire` | Operation p95 | 222 µs | 225 µs | 58.7 µs | 72.2 µs | 0.265× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 941 µs | 951 µs | 362 µs | 391 µs | 0.384× | Loro |
| `wire` | Delivery p95 | 1.12 ms | 1.29 ms | 430 µs | 600 µs | 0.382× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.64 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 168 ms | 214 ms | 60.6 ms | 63.6 ms | 0.36× | Loro |
| `crdt` | Operation p50 | 61.1 µs | 67.3 µs | 23.7 µs | 25 µs | 0.388× | Loro |
| `crdt` | Operation p95 | 153 µs | 174 µs | 33.6 µs | 36.1 µs | 0.22× | Loro |
| `crdt` | Delivery p50 | 72.6 µs | 82.4 µs | 32.7 µs | 34.8 µs | 0.45× | Loro |
| `crdt` | Delivery p95 | 216 µs | 247 µs | 45.1 µs | 55.9 µs | 0.209× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 138 ms | 140 ms | 71 ms | 73.8 ms | 0.516× | Loro |
| `notebook` | Operation p50 | 64.9 µs | 65.5 µs | 31.1 µs | 31.5 µs | 0.479× | Loro |
| `notebook` | Operation p95 | 91.2 µs | 116 µs | 42.1 µs | 43.9 µs | 0.462× | Loro |
| `notebook` | Delivery p50 | 68.9 µs | 70.7 µs | 35.3 µs | 35.8 µs | 0.512× | Loro |
| `notebook` | Delivery p95 | 117 µs | 125 µs | 46.6 µs | 55.9 µs | 0.398× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 696 ms | 705 ms | 417 ms | 423 ms | 0.599× | Loro |
| `wire` | Operation p50 | 79.3 µs | 81.6 µs | 42.7 µs | 43 µs | 0.538× | Loro |
| `wire` | Operation p95 | 117 µs | 121 µs | 56.8 µs | 58.9 µs | 0.485× | Loro |
| `wire` | Delivery p50 | 611 µs | 618 µs | 356 µs | 361 µs | 0.583× | Loro |
| `wire` | Delivery p95 | 709 µs | 745 µs | 432 µs | 436 µs | 0.61× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 22.7 ms | 29 ms | 2.8 ms | 4.33 ms | 0.123× | Loro |
| `crdt` | Delivery p50 | 106 µs | 117 µs | 114 µs | 166 µs | 1.07× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 26.4 ms | 26.9 ms | 5.3 ms | 5.56 ms | 0.201× | Loro |
| `notebook` | Delivery p50 | 160 µs | 194 µs | 114 µs | 117 µs | 0.71× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 27.9 ms | 29.2 ms | 6.31 ms | 6.35 ms | 0.226× | Loro |
| `wire` | Delivery p50 | 913 µs | 945 µs | 530 µs | 622 µs | 0.581× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 8.27 s | 8.29 s | 629 ms | 644 ms | 0.0761× | Loro |
| `crdt` | Operation p50 | 291 µs | 293 µs | 24 µs | 24.8 µs | 0.0825× | Loro |
| `crdt` | Operation p95 | 524 µs | 525 µs | 33.2 µs | 33.7 µs | 0.0633× | Loro |
| `crdt` | Delivery p50 | 530 µs | 532 µs | 35.2 µs | 35.8 µs | 0.0665× | Loro |
| `crdt` | Delivery p95 | 993 µs | 994 µs | 48.5 µs | 49.4 µs | 0.0489× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 8.35 s | 8.39 s | 707 ms | 720 ms | 0.0847× | Loro |
| `notebook` | Operation p50 | 299 µs | 301 µs | 31.1 µs | 31.4 µs | 0.104× | Loro |
| `notebook` | Operation p95 | 530 µs | 534 µs | 42 µs | 43.6 µs | 0.0792× | Loro |
| `notebook` | Delivery p50 | 532 µs | 534 µs | 35 µs | 36 µs | 0.0657× | Loro |
| `notebook` | Delivery p95 | 993 µs | 998 µs | 48.1 µs | 53.6 µs | 0.0484× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 14.3 s | 14.5 s | 4.15 s | 4.2 s | 0.291× | Loro |
| `wire` | Operation p50 | 316 µs | 316 µs | 42.8 µs | 43.1 µs | 0.136× | Loro |
| `wire` | Operation p95 | 548 µs | 550 µs | 54.2 µs | 54.5 µs | 0.0989× | Loro |
| `wire` | Delivery p50 | 1.11 ms | 1.11 ms | 356 µs | 360 µs | 0.32× | Loro |
| `wire` | Delivery p95 | 1.58 ms | 1.61 ms | 425 µs | 430 µs | 0.268× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 239 ms | 242 ms | 26 ms | 26.4 ms | 0.109× | Loro |
| `crdt` | Delivery p50 | 571 µs | 601 µs | 104 µs | 108 µs | 0.182× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 273 ms | 278 ms | 51.6 ms | 51.8 ms | 0.189× | Loro |
| `notebook` | Delivery p50 | 578 µs | 611 µs | 106 µs | 109 µs | 0.184× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 287 ms | 294 ms | 59.3 ms | 59.7 ms | 0.207× | Loro |
| `wire` | Delivery p50 | 1.45 ms | 1.48 ms | 521 µs | 543 µs | 0.36× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.64 ms | 1.74 ms | 6.73 ms | 6.9 ms | 4.1× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.67 ms | 1.69 ms | 6.76 ms | 7.41 ms | 4.05× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 4.45 ms | 4.55 ms | 9.45 ms | 9.64 ms | 2.12× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
