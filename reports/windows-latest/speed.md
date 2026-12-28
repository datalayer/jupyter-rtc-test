# Speed, single consumer: windows-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `c66762b`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `c66762b` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 6 min 15 s |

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
| `crdt` | Load time | 3.42 ms | 5.33 ms | 2.57 ms | 2.61 ms | 1.33× | Yjs |
| `crdt` | Join time | 3.03 ms | 3.24 ms | 766 µs | 890 µs | 3.95× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 2.07 ms | 2.99 ms | 129 µs | 133 µs | 16.1× | Yjs |
| `crdt` | Decode time | 176 µs | 196 µs | 485 µs | 620 µs | 0.364× | Loro |
| `notebook` | Load time | 5.98 ms | 7.94 ms | 6.8 ms | 7.52 ms | 0.88× |  |
| `notebook` | Join time | 4.23 ms | 4.54 ms | 1.34 ms | 1.55 ms | 3.15× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.8 ms | 3.08 ms | 214 µs | 238 µs | 13.1× | Yjs |
| `notebook` | Decode time | 157 µs | 186 µs | 1.04 ms | 1.5 ms | 0.151× | Loro |
| `wire` | Load time | 6.28 ms | 6.5 ms | 6.77 ms | 6.82 ms | 0.928× |  |
| `wire` | Join time | 5.45 ms | 6.64 ms | 3.44 ms | 3.61 ms | 1.58× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.84 ms | 2.92 ms | 185 µs | 280 µs | 15.4× | Yjs |
| `wire` | Decode time | 152 µs | 182 µs | 987 µs | 1.04 ms | 0.154× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 32.7 ms | 33.8 ms | 29.2 ms | 30.8 ms | 1.12× | Yjs |
| `crdt` | Join time | 31.6 ms | 33.7 ms | 6.91 ms | 12.3 ms | 4.58× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 20.6 ms | 20.7 ms | 1.99 ms | 2.08 ms | 10.3× | Yjs |
| `crdt` | Decode time | 1.22 ms | 1.24 ms | 4.41 ms | 4.92 ms | 0.277× | Loro |
| `crdt` | Peak memory | 194 MiB | 194 MiB | 126 MiB | 126 MiB | 1.54× | Yjs |
| `notebook` | Load time | 55 ms | 57.6 ms | 71.2 ms | 73.3 ms | 0.772× | Loro |
| `notebook` | Join time | 38.5 ms | 45.4 ms | 12.9 ms | 15.2 ms | 2.99× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 28.3 ms | 29 ms | 2.95 ms | 3.23 ms | 9.58× | Yjs |
| `notebook` | Decode time | 1.27 ms | 1.33 ms | 9.8 ms | 9.9 ms | 0.129× | Loro |
| `notebook` | Peak memory | 249 MiB | 249 MiB | 199 MiB | 199 MiB | 1.25× | Yjs |
| `wire` | Load time | 58.9 ms | 61.7 ms | 71.7 ms | 72.4 ms | 0.821× | Loro |
| `wire` | Join time | 39.1 ms | 40.8 ms | 17.3 ms | 17.8 ms | 2.26× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 28.2 ms | 28.6 ms | 3.12 ms | 3.2 ms | 9.03× | Yjs |
| `wire` | Decode time | 1.25 ms | 1.27 ms | 9.8 ms | 9.93 ms | 0.127× | Loro |
| `wire` | Peak memory | 216 MiB | 216 MiB | 212 MiB | 212 MiB | 1.01× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 20.8 µs | 22.6 µs | 17.5 µs | 17.8 µs | 1.19× | Yjs |
| `crdt` | Operation p95 | 27.1 µs | 28 µs | 20 µs | 20.8 µs | 1.35× | Yjs |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 33.4 µs | 37.5 µs | 16.5 µs | 16.9 µs | 2.02× | Yjs |
| `crdt` | Delivery p95 | 48.6 µs | 55.8 µs | 18.7 µs | 20.4 µs | 2.6× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 23.8 µs | 24.3 µs | 18.7 µs | 18.8 µs | 1.27× | Yjs |
| `notebook` | Operation p95 | 31.5 µs | 34.8 µs | 29.3 µs | 41.3 µs | 1.08× |  |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 35.1 µs | 36.1 µs | 18.9 µs | 19.1 µs | 1.86× | Yjs |
| `notebook` | Delivery p95 | 43.9 µs | 57.1 µs | 27.4 µs | 42.4 µs | 1.6× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 32 µs | 32.7 µs | 23.4 µs | 23.9 µs | 1.37× | Yjs |
| `wire` | Operation p95 | 41.5 µs | 48.4 µs | 32.1 µs | 33.7 µs | 1.29× | Yjs |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 352 µs | 353 µs | 492 µs | 495 µs | 0.716× | Loro |
| `wire` | Delivery p95 | 424 µs | 467 µs | 582 µs | 602 µs | 0.728× | Loro |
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
| `crdt` | Measured time | 5.41 ms | 5.44 ms | 9.8 ms | 9.81 ms | 0.552× | Loro |
| `crdt` | Operation p50 | 58.7 µs | 59.4 µs | 167 µs | 169 µs | 0.351× | Loro |
| `crdt` | Operation p95 | 93.7 µs | 106 µs | 224 µs | 232 µs | 0.419× | Loro |
| `crdt` | Delivery p50 | 40.9 µs | 42.5 µs | 20.2 µs | 20.4 µs | 2.02× | Yjs |
| `crdt` | Delivery p95 | 53 µs | 59.6 µs | 27.7 µs | 30.8 µs | 1.91× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 5.87 ms | 6.03 ms | 9.8 ms | 9.97 ms | 0.599× | Loro |
| `notebook` | Operation p50 | 71.3 µs | 71.7 µs | 167 µs | 169 µs | 0.428× | Loro |
| `notebook` | Operation p95 | 113 µs | 124 µs | 217 µs | 224 µs | 0.522× | Loro |
| `notebook` | Delivery p50 | 40.8 µs | 41 µs | 21 µs | 21.2 µs | 1.94× | Yjs |
| `notebook` | Delivery p95 | 54.8 µs | 93.4 µs | 31.1 µs | 45.2 µs | 1.76× | Yjs |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 23.7 ms | 24.4 ms | 36 ms | 38.8 ms | 0.659× | Loro |
| `wire` | Operation p50 | 79.7 µs | 80.9 µs | 182 µs | 184 µs | 0.439× | Loro |
| `wire` | Operation p95 | 113 µs | 127 µs | 242 µs | 387 µs | 0.468× | Loro |
| `wire` | Delivery p50 | 377 µs | 384 µs | 516 µs | 520 µs | 0.731× | Loro |
| `wire` | Delivery p95 | 443 µs | 508 µs | 600 µs | 789 µs | 0.739× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 59.5 µs | 61.6 µs | 37.3 µs | 38.6 µs | 1.6× | Yjs |
| `crdt` | Operation p95 | 85.9 µs | 119 µs | 55.5 µs | 69.3 µs | 1.55× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 71.5 µs | 73 µs | 46.2 µs | 47.1 µs | 1.55× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 64.3 µs | 70.2 µs | 38.8 µs | 42.9 µs | 1.66× | Yjs |
| `notebook` | Operation p95 | 102 µs | 115 µs | 50.2 µs | 73.3 µs | 2.04× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 70.9 µs | 82.5 µs | 47 µs | 52 µs | 1.51× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 64 µs | 66.2 µs | 42.8 µs | 44.3 µs | 1.5× | Yjs |
| `wire` | Operation p95 | 86.5 µs | 134 µs | 48.6 µs | 75 µs | 1.78× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 446 µs | 458 µs | 622 µs | 628 µs | 0.718× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 63 µs | 65.1 µs | 32.5 µs | 33.4 µs | 1.94× | Yjs |
| `crdt` | Operation p95 | 94.8 µs | 105 µs | 45.8 µs | 58.1 µs | 2.07× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 90.2 µs | 95.7 µs | 21.8 µs | 22.5 µs | 4.14× | Yjs |
| `crdt` | Delivery p95 | 143 µs | 158 µs | 38.7 µs | 44.9 µs | 3.7× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 85.1 µs | 86.4 µs | 58.9 µs | 59.5 µs | 1.44× | Yjs |
| `notebook` | Operation p95 | 126 µs | 135 µs | 90.1 µs | 95.6 µs | 1.4× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 77.8 µs | 82.1 µs | 30.9 µs | 32.4 µs | 2.52× | Yjs |
| `notebook` | Delivery p95 | 124 µs | 134 µs | 66.2 µs | 74.1 µs | 1.87× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 96.1 µs | 96.7 µs | 75.9 µs | 76 µs | 1.27× | Yjs |
| `wire` | Operation p95 | 133 µs | 140 µs | 108 µs | 116 µs | 1.22× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 436 µs | 439 µs | 545 µs | 552 µs | 0.8× | Loro |
| `wire` | Delivery p95 | 509 µs | 521 µs | 626 µs | 640 µs | 0.813× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 24.7 µs | 26 µs | 10.6 µs | 11.1 µs | 2.33× | Yjs |
| `crdt` | Operation p95 | 31.2 µs | 37.1 µs | 13.4 µs | 18.4 µs | 2.33× | Yjs |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 59.3 µs | 63.7 µs | 17.8 µs | 19 µs | 3.33× | Yjs |
| `crdt` | Delivery p95 | 76.8 µs | 96.6 µs | 21.9 µs | 30.8 µs | 3.51× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 24.1 µs | 24.4 µs | 10.5 µs | 11 µs | 2.3× | Yjs |
| `notebook` | Operation p95 | 32 µs | 32.2 µs | 13.5 µs | 14.3 µs | 2.37× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 33.5 µs | 34.9 µs | 17.8 µs | 18.2 µs | 1.88× | Yjs |
| `notebook` | Delivery p95 | 46.3 µs | 52.2 µs | 21 µs | 23.4 µs | 2.2× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 33.2 µs | 33.3 µs | 17.3 µs | 17.9 µs | 1.92× | Yjs |
| `wire` | Operation p95 | 45.4 µs | 49.5 µs | 20.7 µs | 25.5 µs | 2.19× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 356 µs | 362 µs | 534 µs | 538 µs | 0.667× | Loro |
| `wire` | Delivery p95 | 422 µs | 457 µs | 596 µs | 658 µs | 0.709× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 23.7 µs | 25.2 µs | 56.6 µs | 56.8 µs | 0.419× | Loro |
| `crdt` | Operation p95 | 28.4 µs | 39.3 µs | 69.8 µs | 71.9 µs | 0.407× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 74.2 µs | 76.2 µs | 27.8 µs | 28.3 µs | 2.67× | Yjs |
| `crdt` | Delivery p95 | 89.8 µs | 115 µs | 33.7 µs | 36.6 µs | 2.66× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 28.6 µs | 28.9 µs | 131 µs | 133 µs | 0.218× | Loro |
| `notebook` | Operation p95 | 38.8 µs | 40.9 µs | 179 µs | 192 µs | 0.216× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 35.4 µs | 36.9 µs | 39.1 µs | 40.1 µs | 0.905× |  |
| `notebook` | Delivery p95 | 48.2 µs | 56.5 µs | 70.4 µs | 81.7 µs | 0.685× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 38.6 µs | 39.2 µs | 156 µs | 158 µs | 0.247× | Loro |
| `wire` | Operation p95 | 55.9 µs | 59.7 µs | 196 µs | 224 µs | 0.286× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 360 µs | 372 µs | 578 µs | 588 µs | 0.623× | Loro |
| `wire` | Delivery p95 | 426 µs | 477 µs | 662 µs | 721 µs | 0.642× | Loro |
| `wire` | Document growth | 2.63 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 60.6 ms | 64.6 ms | 127 ms | 135 ms | 0.478× | Loro |
| `crdt` | Operation p50 | 23.6 µs | 24.6 µs | 57.4 µs | 59.1 µs | 0.411× | Loro |
| `crdt` | Operation p95 | 32.8 µs | 35.1 µs | 82 µs | 121 µs | 0.4× | Loro |
| `crdt` | Delivery p50 | 32.7 µs | 34.6 µs | 66.7 µs | 68.3 µs | 0.49× | Loro |
| `crdt` | Delivery p95 | 42.6 µs | 51.5 µs | 114 µs | 141 µs | 0.375× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 70.3 ms | 70.6 ms | 137 ms | 138 ms | 0.514× | Loro |
| `notebook` | Operation p50 | 30.9 µs | 31.3 µs | 64.9 µs | 66.4 µs | 0.476× | Loro |
| `notebook` | Operation p95 | 42.5 µs | 43 µs | 94.2 µs | 100 µs | 0.451× | Loro |
| `notebook` | Delivery p50 | 34.7 µs | 35.6 µs | 70 µs | 70.3 µs | 0.496× | Loro |
| `notebook` | Delivery p95 | 46.3 µs | 53.2 µs | 117 µs | 118 µs | 0.395× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 420 ms | 420 ms | 656 ms | 668 ms | 0.639× | Loro |
| `wire` | Operation p50 | 42.4 µs | 43 µs | 81.1 µs | 83.4 µs | 0.523× | Loro |
| `wire` | Operation p95 | 54.4 µs | 58.6 µs | 116 µs | 123 µs | 0.471× | Loro |
| `wire` | Delivery p50 | 360 µs | 363 µs | 568 µs | 577 µs | 0.634× | Loro |
| `wire` | Delivery p95 | 428 µs | 432 µs | 666 µs | 679 µs | 0.642× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.74 ms | 2.8 ms | 22.7 ms | 23.2 ms | 0.121× | Loro |
| `crdt` | Delivery p50 | 115 µs | 145 µs | 124 µs | 167 µs | 0.925× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.87 ms | 5.03 ms | 26.1 ms | 26.3 ms | 0.187× | Loro |
| `notebook` | Delivery p50 | 110 µs | 118 µs | 135 µs | 203 µs | 0.82× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 5.98 ms | 6.11 ms | 28.1 ms | 28.4 ms | 0.212× | Loro |
| `wire` | Delivery p50 | 580 µs | 652 µs | 857 µs | 919 µs | 0.677× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 638 ms | 641 ms | 8.28 s | 8.33 s | 0.0771× | Loro |
| `crdt` | Operation p50 | 23.9 µs | 24.5 µs | 292 µs | 298 µs | 0.0819× | Loro |
| `crdt` | Operation p95 | 33.5 µs | 34.5 µs | 524 µs | 533 µs | 0.0639× | Loro |
| `crdt` | Delivery p50 | 35 µs | 35.8 µs | 530 µs | 532 µs | 0.066× | Loro |
| `crdt` | Delivery p95 | 49.2 µs | 51.8 µs | 992 µs | 994 µs | 0.0496× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 688 ms | 720 ms | 8.38 s | 8.42 s | 0.0821× | Loro |
| `notebook` | Operation p50 | 30.1 µs | 31 µs | 300 µs | 301 µs | 0.1× | Loro |
| `notebook` | Operation p95 | 41 µs | 43.4 µs | 532 µs | 534 µs | 0.077× | Loro |
| `notebook` | Delivery p50 | 34.5 µs | 36.1 µs | 534 µs | 536 µs | 0.0646× | Loro |
| `notebook` | Delivery p95 | 47.4 µs | 53.8 µs | 996 µs | 998 µs | 0.0476× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 4.41 s | 4.71 s | 13.9 s | 15.5 s | 0.318× | Loro |
| `wire` | Operation p50 | 42.5 µs | 43.5 µs | 318 µs | 334 µs | 0.134× | Loro |
| `wire` | Operation p95 | 66.4 µs | 70.9 µs | 549 µs | 665 µs | 0.121× | Loro |
| `wire` | Delivery p50 | 368 µs | 391 µs | 1.07 ms | 1.13 ms | 0.344× | Loro |
| `wire` | Delivery p95 | 514 µs | 590 µs | 1.55 ms | 1.99 ms | 0.332× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 26.3 ms | 27 ms | 243 ms | 250 ms | 0.108× | Loro |
| `crdt` | Delivery p50 | 111 µs | 113 µs | 568 µs | 574 µs | 0.196× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 51.2 ms | 56.3 ms | 282 ms | 296 ms | 0.182× | Loro |
| `notebook` | Delivery p50 | 118 µs | 122 µs | 600 µs | 699 µs | 0.196× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 66 ms | 70.9 ms | 353 ms | 371 ms | 0.187× | Loro |
| `wire` | Delivery p50 | 621 µs | 701 µs | 1.62 ms | 1.64 ms | 0.382× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 9.08 ms | 10.4 ms | 1.65 ms | 1.94 ms | 5.49× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 6.72 ms | 7 ms | 1.68 ms | 2.46 ms | 3.99× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 9.55 ms | 11.8 ms | 4.59 ms | 5.05 ms | 2.08× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
