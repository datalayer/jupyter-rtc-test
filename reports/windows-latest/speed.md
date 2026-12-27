# Speed, single consumer: windows-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `fe0a5f1`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `fe0a5f1` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 6 min 14 s |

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
| `crdt` | Load time | 5.69 ms | 9.3 ms | 2.65 ms | 2.75 ms | 2.15× | Yjs |
| `crdt` | Join time | 3.54 ms | 3.93 ms | 814 µs | 898 µs | 4.35× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 2.25 ms | 2.41 ms | 166 µs | 191 µs | 13.6× | Yjs |
| `crdt` | Decode time | 187 µs | 201 µs | 507 µs | 548 µs | 0.369× | Loro |
| `notebook` | Load time | 6.57 ms | 15.8 ms | 7.58 ms | 14 ms | 0.867× |  |
| `notebook` | Join time | 4.94 ms | 8.05 ms | 1.6 ms | 2.9 ms | 3.08× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 5.04 ms | 7.21 ms | 338 µs | 365 µs | 14.9× | Yjs |
| `notebook` | Decode time | 201 µs | 1.26 ms | 1.3 ms | 1.4 ms | 0.155× |  |
| `wire` | Load time | 6.26 ms | 6.93 ms | 7.18 ms | 7.73 ms | 0.872× | Loro |
| `wire` | Join time | 5.6 ms | 5.81 ms | 4.14 ms | 34 ms | 1.35× |  |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.95 ms | 3.11 ms | 329 µs | 511 µs | 8.96× | Yjs |
| `wire` | Decode time | 178 µs | 185 µs | 1.26 ms | 1.77 ms | 0.141× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 33.9 ms | 35.2 ms | 32.6 ms | 34.2 ms | 1.04× |  |
| `crdt` | Join time | 34.9 ms | 35 ms | 7.89 ms | 14.3 ms | 4.43× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 21 ms | 21.8 ms | 2.04 ms | 2.31 ms | 10.3× | Yjs |
| `crdt` | Decode time | 1.23 ms | 1.28 ms | 5.27 ms | 6.11 ms | 0.233× | Loro |
| `crdt` | Peak memory | 190 MiB | 190 MiB | 127 MiB | 127 MiB | 1.5× | Yjs |
| `notebook` | Load time | 57.6 ms | 61.1 ms | 72 ms | 73.2 ms | 0.8× | Loro |
| `notebook` | Join time | 41.2 ms | 43.1 ms | 14.9 ms | 16.3 ms | 2.77× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 28.6 ms | 30.3 ms | 2.97 ms | 4.63 ms | 9.63× | Yjs |
| `notebook` | Decode time | 1.29 ms | 1.31 ms | 11.2 ms | 14.2 ms | 0.115× | Loro |
| `notebook` | Peak memory | 249 MiB | 249 MiB | 199 MiB | 199 MiB | 1.25× | Yjs |
| `wire` | Load time | 57.1 ms | 58.6 ms | 73 ms | 75.4 ms | 0.783× | Loro |
| `wire` | Join time | 37.9 ms | 40.4 ms | 18.1 ms | 19.6 ms | 2.1× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 28.3 ms | 29.2 ms | 2.97 ms | 3.19 ms | 9.53× | Yjs |
| `wire` | Decode time | 1.28 ms | 1.36 ms | 10.6 ms | 11.9 ms | 0.12× | Loro |
| `wire` | Peak memory | 216 MiB | 216 MiB | 212 MiB | 212 MiB | 1.02× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 22.1 µs | 22.5 µs | 17.7 µs | 18.1 µs | 1.25× | Yjs |
| `crdt` | Operation p95 | 27.9 µs | 31.1 µs | 20.6 µs | 28.6 µs | 1.35× |  |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 36.9 µs | 37.7 µs | 16.9 µs | 17.7 µs | 2.18× | Yjs |
| `crdt` | Delivery p95 | 54.2 µs | 57.7 µs | 19.9 µs | 27.2 µs | 2.72× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 23.8 µs | 24 µs | 18.6 µs | 18.8 µs | 1.28× | Yjs |
| `notebook` | Operation p95 | 31.5 µs | 37.1 µs | 22.5 µs | 31.4 µs | 1.4× |  |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 35.4 µs | 36.6 µs | 19.2 µs | 19.5 µs | 1.84× | Yjs |
| `notebook` | Delivery p95 | 44.7 µs | 60.9 µs | 24.7 µs | 31.8 µs | 1.81× | Yjs |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 31.3 µs | 31.5 µs | 23.5 µs | 24.1 µs | 1.33× | Yjs |
| `wire` | Operation p95 | 41.8 µs | 42.9 µs | 33 µs | 34.9 µs | 1.27× | Yjs |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 352 µs | 354 µs | 488 µs | 496 µs | 0.721× | Loro |
| `wire` | Delivery p95 | 427 µs | 429 µs | 580 µs | 602 µs | 0.736× | Loro |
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
| `crdt` | Measured time | 5.25 ms | 5.42 ms | 9.72 ms | 9.76 ms | 0.54× | Loro |
| `crdt` | Operation p50 | 59.1 µs | 60.1 µs | 168 µs | 170 µs | 0.351× | Loro |
| `crdt` | Operation p95 | 74.7 µs | 105 µs | 217 µs | 223 µs | 0.344× | Loro |
| `crdt` | Delivery p50 | 40 µs | 43.7 µs | 20.2 µs | 20.8 µs | 1.98× | Yjs |
| `crdt` | Delivery p95 | 54.1 µs | 56 µs | 24.9 µs | 29.2 µs | 2.17× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 5.85 ms | 5.97 ms | 10 ms | 10.3 ms | 0.582× | Loro |
| `notebook` | Operation p50 | 71.1 µs | 71.9 µs | 169 µs | 170 µs | 0.421× | Loro |
| `notebook` | Operation p95 | 84.9 µs | 99.8 µs | 206 µs | 216 µs | 0.413× | Loro |
| `notebook` | Delivery p50 | 40 µs | 42.4 µs | 22.8 µs | 23 µs | 1.75× | Yjs |
| `notebook` | Delivery p95 | 53.7 µs | 80.9 µs | 39.4 µs | 55.7 µs | 1.36× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 23 ms | 24.5 ms | 35.4 ms | 40.3 ms | 0.649× | Loro |
| `wire` | Operation p50 | 78.3 µs | 79.5 µs | 176 µs | 213 µs | 0.444× | Loro |
| `wire` | Operation p95 | 110 µs | 129 µs | 226 µs | 314 µs | 0.487× | Loro |
| `wire` | Delivery p50 | 365 µs | 377 µs | 507 µs | 551 µs | 0.719× | Loro |
| `wire` | Delivery p95 | 427 µs | 498 µs | 580 µs | 680 µs | 0.736× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 59.3 µs | 61.6 µs | 36.7 µs | 38.4 µs | 1.62× | Yjs |
| `crdt` | Operation p95 | 74.3 µs | 88.5 µs | 43 µs | 56 µs | 1.73× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 68.4 µs | 72.3 µs | 45 µs | 46 µs | 1.52× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 63.1 µs | 65.9 µs | 39.7 µs | 40.1 µs | 1.59× | Yjs |
| `notebook` | Operation p95 | 93.1 µs | 101 µs | 50 µs | 60.6 µs | 1.86× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 68.7 µs | 70.3 µs | 50.5 µs | 52.7 µs | 1.36× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 65.4 µs | 67.4 µs | 45.1 µs | 46.1 µs | 1.45× | Yjs |
| `wire` | Operation p95 | 82.6 µs | 99.8 µs | 51.4 µs | 63.5 µs | 1.61× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 444 µs | 458 µs | 630 µs | 643 µs | 0.705× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 63.7 µs | 64.8 µs | 32.6 µs | 32.9 µs | 1.95× | Yjs |
| `crdt` | Operation p95 | 105 µs | 108 µs | 44.4 µs | 52.3 µs | 2.37× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 93.4 µs | 96.4 µs | 22.9 µs | 23.2 µs | 4.08× | Yjs |
| `crdt` | Delivery p95 | 145 µs | 152 µs | 34.8 µs | 50.7 µs | 4.17× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 86.8 µs | 87.8 µs | 58.7 µs | 60.5 µs | 1.48× | Yjs |
| `notebook` | Operation p95 | 136 µs | 141 µs | 91.1 µs | 125 µs | 1.49× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 77.8 µs | 82.2 µs | 31.4 µs | 31.9 µs | 2.48× | Yjs |
| `notebook` | Delivery p95 | 129 µs | 140 µs | 77 µs | 90.9 µs | 1.67× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 97.5 µs | 99.2 µs | 74.6 µs | 76 µs | 1.31× | Yjs |
| `wire` | Operation p95 | 135 µs | 143 µs | 106 µs | 112 µs | 1.26× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 448 µs | 463 µs | 535 µs | 561 µs | 0.837× | Loro |
| `wire` | Delivery p95 | 545 µs | 574 µs | 610 µs | 701 µs | 0.893× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 24.9 µs | 31.7 µs | 10.9 µs | 11.5 µs | 2.28× | Yjs |
| `crdt` | Operation p95 | 33.3 µs | 37.4 µs | 14.8 µs | 15.3 µs | 2.25× | Yjs |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 60.7 µs | 79.6 µs | 18.6 µs | 19.7 µs | 3.26× | Yjs |
| `crdt` | Delivery p95 | 95.1 µs | 102 µs | 23.5 µs | 26.6 µs | 4.05× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 23.8 µs | 24.5 µs | 11.1 µs | 11.7 µs | 2.14× | Yjs |
| `notebook` | Operation p95 | 32.2 µs | 35.9 µs | 14.3 µs | 22.3 µs | 2.25× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 33.4 µs | 33.8 µs | 18.7 µs | 19.7 µs | 1.79× | Yjs |
| `notebook` | Delivery p95 | 46.2 µs | 48.9 µs | 22.7 µs | 37.1 µs | 2.04× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 33.4 µs | 33.7 µs | 17.3 µs | 18 µs | 1.93× | Yjs |
| `wire` | Operation p95 | 45 µs | 47.9 µs | 22.3 µs | 22.7 µs | 2.02× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 360 µs | 366 µs | 532 µs | 536 µs | 0.677× | Loro |
| `wire` | Delivery p95 | 428 µs | 481 µs | 597 µs | 639 µs | 0.718× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 23.8 µs | 24.9 µs | 58.1 µs | 58.9 µs | 0.41× | Loro |
| `crdt` | Operation p95 | 29.2 µs | 41 µs | 75.7 µs | 93 µs | 0.386× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 79.1 µs | 79.3 µs | 29.2 µs | 29.5 µs | 2.71× | Yjs |
| `crdt` | Delivery p95 | 97.9 µs | 124 µs | 35.5 µs | 46.7 µs | 2.76× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 29.2 µs | 29.7 µs | 130 µs | 139 µs | 0.225× | Loro |
| `notebook` | Operation p95 | 37.1 µs | 41.5 µs | 186 µs | 225 µs | 0.199× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 36.5 µs | 38.1 µs | 39.6 µs | 43.2 µs | 0.922× |  |
| `notebook` | Delivery p95 | 51.2 µs | 57.9 µs | 88.8 µs | 91.1 µs | 0.577× |  |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 39.3 µs | 39.4 µs | 158 µs | 160 µs | 0.248× | Loro |
| `wire` | Operation p95 | 52.4 µs | 54.1 µs | 212 µs | 230 µs | 0.247× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 360 µs | 364 µs | 579 µs | 590 µs | 0.622× | Loro |
| `wire` | Delivery p95 | 427 µs | 467 µs | 659 µs | 720 µs | 0.648× | Loro |
| `wire` | Document growth | 2.63 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 63.6 ms | 66 ms | 128 ms | 133 ms | 0.496× | Loro |
| `crdt` | Operation p50 | 23.9 µs | 25 µs | 57.3 µs | 58 µs | 0.417× | Loro |
| `crdt` | Operation p95 | 34.1 µs | 35.7 µs | 84.5 µs | 94.5 µs | 0.404× | Loro |
| `crdt` | Delivery p50 | 33.9 µs | 35.6 µs | 67.2 µs | 68.9 µs | 0.504× | Loro |
| `crdt` | Delivery p95 | 51 µs | 53.9 µs | 115 µs | 125 µs | 0.445× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 70 ms | 73.6 ms | 139 ms | 151 ms | 0.503× | Loro |
| `notebook` | Operation p50 | 30.9 µs | 31.2 µs | 65.7 µs | 66.9 µs | 0.47× | Loro |
| `notebook` | Operation p95 | 41.8 µs | 45 µs | 97.2 µs | 122 µs | 0.43× | Loro |
| `notebook` | Delivery p50 | 34.9 µs | 36.1 µs | 70.7 µs | 71.2 µs | 0.494× | Loro |
| `notebook` | Delivery p95 | 44.6 µs | 55.6 µs | 118 µs | 155 µs | 0.377× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 419 ms | 426 ms | 659 ms | 664 ms | 0.635× | Loro |
| `wire` | Operation p50 | 42.3 µs | 42.8 µs | 81.4 µs | 82.9 µs | 0.52× | Loro |
| `wire` | Operation p95 | 54.4 µs | 65.7 µs | 115 µs | 124 µs | 0.473× | Loro |
| `wire` | Delivery p50 | 359 µs | 361 µs | 571 µs | 573 µs | 0.629× | Loro |
| `wire` | Delivery p95 | 430 µs | 454 µs | 667 µs | 698 µs | 0.645× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.71 ms | 3.7 ms | 22.8 ms | 27.4 ms | 0.119× | Loro |
| `crdt` | Delivery p50 | 114 µs | 128 µs | 116 µs | 122 µs | 0.989× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.91 ms | 4.99 ms | 26.2 ms | 27.7 ms | 0.188× | Loro |
| `notebook` | Delivery p50 | 114 µs | 115 µs | 130 µs | 138 µs | 0.873× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 5.94 ms | 6.25 ms | 28.6 ms | 29 ms | 0.208× | Loro |
| `wire` | Delivery p50 | 540 µs | 592 µs | 918 µs | 1.11 ms | 0.588× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 633 ms | 660 ms | 8.29 s | 8.3 s | 0.0764× | Loro |
| `crdt` | Operation p50 | 24.1 µs | 25.1 µs | 291 µs | 292 µs | 0.0827× | Loro |
| `crdt` | Operation p95 | 34.5 µs | 35.7 µs | 525 µs | 527 µs | 0.0658× | Loro |
| `crdt` | Delivery p50 | 34.4 µs | 36.4 µs | 531 µs | 533 µs | 0.0648× | Loro |
| `crdt` | Delivery p95 | 49.7 µs | 54.6 µs | 995 µs | 996 µs | 0.05× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 800 ms | 1.06 s | 8.44 s | 9.01 s | 0.0948× | Loro |
| `notebook` | Operation p50 | 31.5 µs | 32.6 µs | 301 µs | 310 µs | 0.105× | Loro |
| `notebook` | Operation p95 | 58.1 µs | 86.6 µs | 535 µs | 560 µs | 0.109× | Loro |
| `notebook` | Delivery p50 | 36.8 µs | 37.2 µs | 536 µs | 551 µs | 0.0687× | Loro |
| `notebook` | Delivery p95 | 72.1 µs | 115 µs | 1 ms | 1.04 ms | 0.0718× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 4.17 s | 4.21 s | 14 s | 14 s | 0.298× | Loro |
| `wire` | Operation p50 | 42 µs | 42.6 µs | 316 µs | 319 µs | 0.133× | Loro |
| `wire` | Operation p95 | 53.8 µs | 55.9 µs | 548 µs | 553 µs | 0.0982× | Loro |
| `wire` | Delivery p50 | 357 µs | 363 µs | 1.08 ms | 1.08 ms | 0.331× | Loro |
| `wire` | Delivery p95 | 430 µs | 432 µs | 1.55 ms | 1.57 ms | 0.278× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 25.8 ms | 26.4 ms | 239 ms | 245 ms | 0.108× | Loro |
| `crdt` | Delivery p50 | 104 µs | 110 µs | 593 µs | 610 µs | 0.175× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 48.2 ms | 49.2 ms | 269 ms | 271 ms | 0.179× | Loro |
| `notebook` | Delivery p50 | 104 µs | 109 µs | 569 µs | 606 µs | 0.182× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 56.4 ms | 57 ms | 289 ms | 291 ms | 0.196× | Loro |
| `wire` | Delivery p50 | 515 µs | 524 µs | 1.32 ms | 1.39 ms | 0.389× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 6.87 ms | 7.01 ms | 1.66 ms | 1.68 ms | 4.13× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 6.62 ms | 6.91 ms | 1.68 ms | 1.74 ms | 3.94× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 9.08 ms | 9.35 ms | 4.31 ms | 4.47 ms | 2.11× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.391× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.994× |  |
