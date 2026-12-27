# Speed, single consumer: windows-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `bf68664`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `bf68664` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.1.0 |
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
| `crdt` | Load time | 3.82 ms | 4.5 ms | 2.61 ms | 2.67 ms | 1.46× | Yjs |
| `crdt` | Join time | 3.3 ms | 3.42 ms | 736 µs | 843 µs | 4.48× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 2.28 ms | 2.31 ms | 138 µs | 156 µs | 16.5× | Yjs |
| `crdt` | Decode time | 183 µs | 231 µs | 530 µs | 677 µs | 0.345× | Loro |
| `notebook` | Load time | 9.88 ms | 13.8 ms | 7.32 ms | 8.66 ms | 1.35× |  |
| `notebook` | Join time | 4.33 ms | 6.84 ms | 1.52 ms | 2.36 ms | 2.84× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 3.25 ms | 9.73 ms | 270 µs | 536 µs | 12× | Yjs |
| `notebook` | Decode time | 177 µs | 240 µs | 1.27 ms | 1.61 ms | 0.14× | Loro |
| `wire` | Load time | 7.06 ms | 11.8 ms | 7.21 ms | 7.45 ms | 0.98× |  |
| `wire` | Join time | 6.87 ms | 9.57 ms | 3.98 ms | 5.21 ms | 1.73× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 4.05 ms | 5.19 ms | 320 µs | 454 µs | 12.7× | Yjs |
| `wire` | Decode time | 251 µs | 346 µs | 1.29 ms | 1.66 ms | 0.195× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 34.6 ms | 57.7 ms | 31.1 ms | 32.3 ms | 1.11× | Yjs |
| `crdt` | Join time | 33.1 ms | 35.8 ms | 7.35 ms | 7.73 ms | 4.51× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 21 ms | 21.5 ms | 2.08 ms | 2.23 ms | 10.1× | Yjs |
| `crdt` | Decode time | 1.24 ms | 1.28 ms | 5.08 ms | 5.93 ms | 0.244× | Loro |
| `crdt` | Peak memory | 190 MiB | 190 MiB | 126 MiB | 126 MiB | 1.5× | Yjs |
| `notebook` | Load time | 59.2 ms | 62.5 ms | 71.9 ms | 74.2 ms | 0.824× | Loro |
| `notebook` | Join time | 42.4 ms | 47.7 ms | 13.8 ms | 15.7 ms | 3.07× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 30.3 ms | 30.8 ms | 3.02 ms | 3.09 ms | 10× | Yjs |
| `notebook` | Decode time | 1.33 ms | 1.33 ms | 11.4 ms | 11.4 ms | 0.117× | Loro |
| `notebook` | Peak memory | 249 MiB | 249 MiB | 200 MiB | 200 MiB | 1.25× | Yjs |
| `wire` | Load time | 58.7 ms | 66.1 ms | 72.9 ms | 73.4 ms | 0.805× | Loro |
| `wire` | Join time | 39 ms | 39.5 ms | 18.6 ms | 19.2 ms | 2.1× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 28.1 ms | 28.5 ms | 2.99 ms | 4.21 ms | 9.39× | Yjs |
| `wire` | Decode time | 1.25 ms | 1.29 ms | 12.6 ms | 16.7 ms | 0.0993× | Loro |
| `wire` | Peak memory | 217 MiB | 217 MiB | 213 MiB | 213 MiB | 1.02× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 21.2 µs | 22.1 µs | 17.3 µs | 17.8 µs | 1.23× | Yjs |
| `crdt` | Operation p95 | 28.2 µs | 30 µs | 19.5 µs | 28.3 µs | 1.45× |  |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 34.3 µs | 37.3 µs | 16.3 µs | 16.9 µs | 2.1× | Yjs |
| `crdt` | Delivery p95 | 47.5 µs | 50.5 µs | 19.1 µs | 27.1 µs | 2.49× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 23.3 µs | 23.8 µs | 18.4 µs | 19.2 µs | 1.27× | Yjs |
| `notebook` | Operation p95 | 31 µs | 34.6 µs | 23.4 µs | 30.8 µs | 1.32× |  |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 34 µs | 35.7 µs | 18.5 µs | 19.6 µs | 1.84× | Yjs |
| `notebook` | Delivery p95 | 44.2 µs | 50.9 µs | 23.7 µs | 31.5 µs | 1.86× | Yjs |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 31.1 µs | 31.6 µs | 23.4 µs | 24 µs | 1.33× | Yjs |
| `wire` | Operation p95 | 42.1 µs | 44 µs | 32.7 µs | 34.3 µs | 1.29× | Yjs |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 354 µs | 357 µs | 490 µs | 493 µs | 0.721× | Loro |
| `wire` | Delivery p95 | 433 µs | 450 µs | 572 µs | 598 µs | 0.757× | Loro |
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
| `crdt` | Measured time | 5.21 ms | 5.38 ms | 9.56 ms | 9.8 ms | 0.545× | Loro |
| `crdt` | Operation p50 | 57.6 µs | 59 µs | 166 µs | 167 µs | 0.347× | Loro |
| `crdt` | Operation p95 | 74.1 µs | 110 µs | 215 µs | 229 µs | 0.345× | Loro |
| `crdt` | Delivery p50 | 40.2 µs | 42.8 µs | 18.9 µs | 19.2 µs | 2.13× | Yjs |
| `crdt` | Delivery p95 | 58.4 µs | 77.5 µs | 25.3 µs | 33 µs | 2.31× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 5.85 ms | 7.51 ms | 9.84 ms | 9.95 ms | 0.594× | Loro |
| `notebook` | Operation p50 | 70.3 µs | 107 µs | 168 µs | 168 µs | 0.42× | Loro |
| `notebook` | Operation p95 | 108 µs | 132 µs | 218 µs | 226 µs | 0.494× | Loro |
| `notebook` | Delivery p50 | 40.6 µs | 51.7 µs | 21.5 µs | 21.7 µs | 1.89× | Yjs |
| `notebook` | Delivery p95 | 65 µs | 72.5 µs | 30.5 µs | 43.7 µs | 2.13× | Yjs |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 23.2 ms | 27.3 ms | 37 ms | 39.8 ms | 0.626× | Loro |
| `wire` | Operation p50 | 78.2 µs | 115 µs | 182 µs | 184 µs | 0.428× | Loro |
| `wire` | Operation p95 | 107 µs | 122 µs | 303 µs | 371 µs | 0.353× | Loro |
| `wire` | Delivery p50 | 371 µs | 437 µs | 510 µs | 533 µs | 0.727× | Loro |
| `wire` | Delivery p95 | 436 µs | 508 µs | 654 µs | 794 µs | 0.667× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 60.7 µs | 65.8 µs | 37.6 µs | 38.2 µs | 1.61× | Yjs |
| `crdt` | Operation p95 | 93.2 µs | 123 µs | 50.7 µs | 60.3 µs | 1.84× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 68.9 µs | 76.5 µs | 45.6 µs | 46.5 µs | 1.51× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 64.8 µs | 66 µs | 38.5 µs | 41.9 µs | 1.68× | Yjs |
| `notebook` | Operation p95 | 97.7 µs | 113 µs | 44.7 µs | 56.5 µs | 2.19× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 71 µs | 73.3 µs | 48.2 µs | 49.2 µs | 1.47× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 67.8 µs | 78.3 µs | 42.7 µs | 44.8 µs | 1.59× | Yjs |
| `wire` | Operation p95 | 104 µs | 116 µs | 51.2 µs | 58.7 µs | 2.04× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 448 µs | 502 µs | 616 µs | 637 µs | 0.727× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 63.4 µs | 64.5 µs | 32.5 µs | 38 µs | 1.95× | Yjs |
| `crdt` | Operation p95 | 97.1 µs | 108 µs | 45.2 µs | 81.4 µs | 2.15× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 92.8 µs | 96.9 µs | 22.5 µs | 25.8 µs | 4.12× | Yjs |
| `crdt` | Delivery p95 | 144 µs | 149 µs | 42.1 µs | 57.5 µs | 3.42× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 84.4 µs | 85.2 µs | 57.8 µs | 58.8 µs | 1.46× | Yjs |
| `notebook` | Operation p95 | 131 µs | 135 µs | 90 µs | 97.4 µs | 1.45× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 77.8 µs | 79.1 µs | 30.2 µs | 31.2 µs | 2.58× | Yjs |
| `notebook` | Delivery p95 | 126 µs | 132 µs | 66.5 µs | 77 µs | 1.9× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 94.9 µs | 95.2 µs | 74.9 µs | 75.4 µs | 1.27× | Yjs |
| `wire` | Operation p95 | 142 µs | 144 µs | 106 µs | 110 µs | 1.34× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 450 µs | 465 µs | 542 µs | 546 µs | 0.83× | Loro |
| `wire` | Delivery p95 | 565 µs | 622 µs | 629 µs | 684 µs | 0.897× |  |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 24.6 µs | 26.4 µs | 10.4 µs | 10.5 µs | 2.37× | Yjs |
| `crdt` | Operation p95 | 33.2 µs | 43.7 µs | 12.1 µs | 14.2 µs | 2.74× | Yjs |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 60.2 µs | 64.7 µs | 17.5 µs | 17.8 µs | 3.44× | Yjs |
| `crdt` | Delivery p95 | 93.6 µs | 117 µs | 20.5 µs | 21.3 µs | 4.57× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 23.3 µs | 24.4 µs | 11.5 µs | 12 µs | 2.03× | Yjs |
| `notebook` | Operation p95 | 32 µs | 38.7 µs | 16.2 µs | 25.4 µs | 1.98× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 33 µs | 34.1 µs | 18.9 µs | 19.6 µs | 1.75× | Yjs |
| `notebook` | Delivery p95 | 45.4 µs | 56.7 µs | 25.1 µs | 41 µs | 1.81× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 33.5 µs | 33.7 µs | 17.6 µs | 17.8 µs | 1.9× | Yjs |
| `wire` | Operation p95 | 43 µs | 48.6 µs | 23 µs | 25 µs | 1.87× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 362 µs | 370 µs | 539 µs | 540 µs | 0.671× | Loro |
| `wire` | Delivery p95 | 429 µs | 454 µs | 622 µs | 653 µs | 0.69× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 23.7 µs | 25.3 µs | 57.7 µs | 57.9 µs | 0.411× | Loro |
| `crdt` | Operation p95 | 29.9 µs | 36.2 µs | 71.6 µs | 89.4 µs | 0.418× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 77.8 µs | 79.8 µs | 28.2 µs | 28.8 µs | 2.76× | Yjs |
| `crdt` | Delivery p95 | 113 µs | 117 µs | 35.4 µs | 42.3 µs | 3.18× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 26.4 µs | 27.5 µs | 131 µs | 137 µs | 0.202× | Loro |
| `notebook` | Operation p95 | 34.7 µs | 39.5 µs | 183 µs | 208 µs | 0.19× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 35 µs | 37.6 µs | 38.3 µs | 40.3 µs | 0.914× |  |
| `notebook` | Delivery p95 | 50.3 µs | 58.5 µs | 78 µs | 88.9 µs | 0.645× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 36.3 µs | 36.5 µs | 156 µs | 157 µs | 0.232× | Loro |
| `wire` | Operation p95 | 49.5 µs | 56.7 µs | 212 µs | 218 µs | 0.234× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 365 µs | 370 µs | 587 µs | 590 µs | 0.622× | Loro |
| `wire` | Delivery p95 | 436 µs | 469 µs | 680 µs | 706 µs | 0.641× | Loro |
| `wire` | Document growth | 2.63 KiB | 2.63 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 62.1 ms | 64.1 ms | 126 ms | 136 ms | 0.492× | Loro |
| `crdt` | Operation p50 | 23.8 µs | 24.5 µs | 58.4 µs | 58.4 µs | 0.408× | Loro |
| `crdt` | Operation p95 | 34 µs | 34.4 µs | 82 µs | 110 µs | 0.415× | Loro |
| `crdt` | Delivery p50 | 33.9 µs | 35 µs | 67.2 µs | 67.6 µs | 0.504× | Loro |
| `crdt` | Delivery p95 | 46.9 µs | 50.8 µs | 113 µs | 145 µs | 0.416× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 68.6 ms | 70.7 ms | 136 ms | 142 ms | 0.504× | Loro |
| `notebook` | Operation p50 | 30.3 µs | 30.6 µs | 64.3 µs | 67.8 µs | 0.471× | Loro |
| `notebook` | Operation p95 | 40.9 µs | 48.7 µs | 89.4 µs | 108 µs | 0.457× | Loro |
| `notebook` | Delivery p50 | 33.8 µs | 35.3 µs | 69.6 µs | 73.8 µs | 0.486× | Loro |
| `notebook` | Delivery p95 | 43.8 µs | 53.4 µs | 116 µs | 124 µs | 0.377× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 419 ms | 428 ms | 649 ms | 659 ms | 0.646× | Loro |
| `wire` | Operation p50 | 42.5 µs | 42.7 µs | 80.8 µs | 82.3 µs | 0.526× | Loro |
| `wire` | Operation p95 | 56.1 µs | 65.8 µs | 116 µs | 130 µs | 0.486× | Loro |
| `wire` | Delivery p50 | 360 µs | 362 µs | 563 µs | 569 µs | 0.639× | Loro |
| `wire` | Delivery p95 | 430 µs | 519 µs | 658 µs | 684 µs | 0.653× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.73 ms | 2.8 ms | 23.2 ms | 24.7 ms | 0.118× | Loro |
| `crdt` | Delivery p50 | 132 µs | 157 µs | 124 µs | 150 µs | 1.06× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 5.01 ms | 6.1 ms | 26.5 ms | 26.6 ms | 0.189× | Loro |
| `notebook` | Delivery p50 | 151 µs | 176 µs | 136 µs | 147 µs | 1.11× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 5.99 ms | 6.19 ms | 28.5 ms | 29.2 ms | 0.21× | Loro |
| `wire` | Delivery p50 | 569 µs | 646 µs | 883 µs | 922 µs | 0.644× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 621 ms | 652 ms | 8.27 s | 8.28 s | 0.0751× | Loro |
| `crdt` | Operation p50 | 23.5 µs | 24.3 µs | 292 µs | 293 µs | 0.0805× | Loro |
| `crdt` | Operation p95 | 33.3 µs | 36.6 µs | 523 µs | 525 µs | 0.0637× | Loro |
| `crdt` | Delivery p50 | 34.5 µs | 35.6 µs | 531 µs | 533 µs | 0.0649× | Loro |
| `crdt` | Delivery p95 | 47.7 µs | 54.9 µs | 994 µs | 995 µs | 0.048× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 713 ms | 719 ms | 8.42 s | 8.44 s | 0.0847× | Loro |
| `notebook` | Operation p50 | 30.6 µs | 31 µs | 300 µs | 302 µs | 0.102× | Loro |
| `notebook` | Operation p95 | 42.5 µs | 43.2 µs | 533 µs | 534 µs | 0.0797× | Loro |
| `notebook` | Delivery p50 | 35.5 µs | 36.4 µs | 536 µs | 537 µs | 0.0663× | Loro |
| `notebook` | Delivery p95 | 51.6 µs | 53.1 µs | 998 µs | 1 ms | 0.0517× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 4.21 s | 4.27 s | 14.3 s | 15.3 s | 0.294× | Loro |
| `wire` | Operation p50 | 42.5 µs | 42.9 µs | 318 µs | 348 µs | 0.134× | Loro |
| `wire` | Operation p95 | 55.9 µs | 56.4 µs | 569 µs | 580 µs | 0.0983× | Loro |
| `wire` | Delivery p50 | 362 µs | 367 µs | 1.08 ms | 1.19 ms | 0.335× | Loro |
| `wire` | Delivery p95 | 435 µs | 441 µs | 1.58 ms | 1.71 ms | 0.276× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 28.9 ms | 29.8 ms | 250 ms | 253 ms | 0.116× | Loro |
| `crdt` | Delivery p50 | 167 µs | 170 µs | 656 µs | 712 µs | 0.255× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 50.4 ms | 51 ms | 281 ms | 288 ms | 0.179× | Loro |
| `notebook` | Delivery p50 | 168 µs | 178 µs | 617 µs | 653 µs | 0.273× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 63 ms | 63.1 ms | 305 ms | 306 ms | 0.207× | Loro |
| `wire` | Delivery p50 | 782 µs | 788 µs | 1.55 ms | 1.62 ms | 0.503× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 7.19 ms | 8.78 ms | 1.74 ms | 1.77 ms | 4.13× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 7.11 ms | 7.25 ms | 1.73 ms | 2.2 ms | 4.1× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 10.1 ms | 14.4 ms | 4.69 ms | 4.73 ms | 2.15× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.391× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.994× |  |
