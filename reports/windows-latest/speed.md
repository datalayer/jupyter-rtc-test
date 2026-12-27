# Speed, single consumer: windows-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `d178db3`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `d178db3` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 6 min 10 s |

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
| `crdt` | Load time | 2.66 ms | 2.68 ms | 3.52 ms | 3.56 ms | 1.32× | Yjs |
| `crdt` | Join time | 802 µs | 868 µs | 3.16 ms | 3.24 ms | 3.94× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 141 µs | 228 µs | 2.02 ms | 2.32 ms | 14.4× | Yjs |
| `crdt` | Decode time | 532 µs | 591 µs | 183 µs | 233 µs | 0.344× | Loro |
| `notebook` | Load time | 6.46 ms | 7.06 ms | 5.99 ms | 6.45 ms | 0.927× |  |
| `notebook` | Join time | 1.29 ms | 1.38 ms | 3.65 ms | 4.32 ms | 2.84× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 213 µs | 290 µs | 2.79 ms | 3.03 ms | 13.1× | Yjs |
| `notebook` | Decode time | 1.05 ms | 1.21 ms | 171 µs | 267 µs | 0.162× | Loro |
| `wire` | Load time | 6.72 ms | 6.97 ms | 6.47 ms | 6.56 ms | 0.963× |  |
| `wire` | Join time | 3.65 ms | 3.99 ms | 5.45 ms | 5.89 ms | 1.5× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 231 µs | 336 µs | 2.87 ms | 4.07 ms | 12.5× | Yjs |
| `wire` | Decode time | 1.06 ms | 1.2 ms | 164 µs | 166 µs | 0.154× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 31 ms | 33 ms | 33.8 ms | 44.2 ms | 1.09× |  |
| `crdt` | Join time | 7.03 ms | 7.82 ms | 33.4 ms | 34.9 ms | 4.75× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.99 ms | 2.02 ms | 20.9 ms | 21.4 ms | 10.5× | Yjs |
| `crdt` | Decode time | 4.51 ms | 5.66 ms | 1.22 ms | 1.28 ms | 0.27× | Loro |
| `crdt` | Peak memory | 127 MiB | 127 MiB | 189 MiB | 189 MiB | 1.5× | Yjs |
| `notebook` | Load time | 72.3 ms | 72.7 ms | 57.2 ms | 57.5 ms | 0.791× | Loro |
| `notebook` | Join time | 13.5 ms | 20.6 ms | 39.8 ms | 41.3 ms | 2.94× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 3.06 ms | 3.3 ms | 29.4 ms | 31.2 ms | 9.62× | Yjs |
| `notebook` | Decode time | 9.9 ms | 11.8 ms | 1.31 ms | 1.57 ms | 0.132× | Loro |
| `notebook` | Peak memory | 199 MiB | 199 MiB | 248 MiB | 248 MiB | 1.25× | Yjs |
| `wire` | Load time | 73.2 ms | 74 ms | 57.5 ms | 58.7 ms | 0.785× | Loro |
| `wire` | Join time | 18.1 ms | 20.6 ms | 38.7 ms | 39.2 ms | 2.13× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 3.06 ms | 3.17 ms | 28 ms | 28.9 ms | 9.17× | Yjs |
| `wire` | Decode time | 11.7 ms | 12.4 ms | 1.23 ms | 1.26 ms | 0.105× | Loro |
| `wire` | Peak memory | 213 MiB | 213 MiB | 215 MiB | 215 MiB | 1.01× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 17.1 µs | 17.4 µs | 20.8 µs | 21.3 µs | 1.22× | Yjs |
| `crdt` | Operation p95 | 20.5 µs | 28.2 µs | 28.1 µs | 30.9 µs | 1.37× |  |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 16.1 µs | 16.7 µs | 33.5 µs | 36.2 µs | 2.08× | Yjs |
| `crdt` | Delivery p95 | 19.2 µs | 26.7 µs | 48.6 µs | 54.5 µs | 2.53× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 18.5 µs | 19.2 µs | 22.6 µs | 23.9 µs | 1.22× | Yjs |
| `notebook` | Operation p95 | 22.6 µs | 28.8 µs | 30.3 µs | 35.3 µs | 1.34× |  |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 18.4 µs | 20 µs | 33.7 µs | 36.5 µs | 1.83× | Yjs |
| `notebook` | Delivery p95 | 24.4 µs | 26.7 µs | 50.4 µs | 61.5 µs | 2.07× | Yjs |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 23.2 µs | 23.7 µs | 30.7 µs | 30.8 µs | 1.32× | Yjs |
| `wire` | Operation p95 | 33 µs | 39 µs | 39.6 µs | 41.1 µs | 1.2× |  |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 540 µs | 542 µs | 362 µs | 363 µs | 0.671× | Loro |
| `wire` | Delivery p95 | 645 µs | 690 µs | 438 µs | 440 µs | 0.68× | Loro |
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
| `crdt` | Measured time | 9.78 ms | 10.2 ms | 5.15 ms | 5.35 ms | 0.527× | Loro |
| `crdt` | Operation p50 | 166 µs | 168 µs | 58 µs | 60 µs | 0.35× | Loro |
| `crdt` | Operation p95 | 225 µs | 236 µs | 74.1 µs | 102 µs | 0.329× | Loro |
| `crdt` | Delivery p50 | 19.1 µs | 19.7 µs | 40 µs | 41.5 µs | 2.09× | Yjs |
| `crdt` | Delivery p95 | 27.8 µs | 43.6 µs | 51.4 µs | 63.8 µs | 1.85× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 9.91 ms | 10.5 ms | 6.14 ms | 6.14 ms | 0.619× | Loro |
| `notebook` | Operation p50 | 168 µs | 170 µs | 74.8 µs | 74.9 µs | 0.446× | Loro |
| `notebook` | Operation p95 | 211 µs | 240 µs | 109 µs | 112 µs | 0.517× | Loro |
| `notebook` | Delivery p50 | 22.2 µs | 23.5 µs | 40.6 µs | 40.9 µs | 1.83× | Yjs |
| `notebook` | Delivery p95 | 38 µs | 52.1 µs | 54.8 µs | 73.7 µs | 1.44× | Yjs |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 37.3 ms | 37.9 ms | 23.6 ms | 23.8 ms | 0.632× | Loro |
| `wire` | Operation p50 | 178 µs | 179 µs | 81.4 µs | 82.4 µs | 0.457× | Loro |
| `wire` | Operation p95 | 222 µs | 242 µs | 117 µs | 142 µs | 0.525× | Loro |
| `wire` | Delivery p50 | 555 µs | 565 µs | 373 µs | 379 µs | 0.672× | Loro |
| `wire` | Delivery p95 | 628 µs | 652 µs | 445 µs | 458 µs | 0.709× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 36.3 µs | 37.4 µs | 60.9 µs | 64.5 µs | 1.68× | Yjs |
| `crdt` | Operation p95 | 47.5 µs | 64.3 µs | 86.2 µs | 93.5 µs | 1.81× | Yjs |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 44.6 µs | 45.4 µs | 69.3 µs | 73.6 µs | 1.55× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 40.2 µs | 42.9 µs | 64.7 µs | 65.8 µs | 1.61× | Yjs |
| `notebook` | Operation p95 | 46.1 µs | 64.1 µs | 85.5 µs | 120 µs | 1.85× | Yjs |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 49.3 µs | 51.6 µs | 71.5 µs | 74.5 µs | 1.45× | Yjs |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 44.1 µs | 45.4 µs | 65.8 µs | 69.7 µs | 1.49× | Yjs |
| `wire` | Operation p95 | 68.8 µs | 71.4 µs | 83.5 µs | 105 µs | 1.21× | Yjs |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 677 µs | 679 µs | 471 µs | 483 µs | 0.695× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 32.5 µs | 32.8 µs | 63.4 µs | 64.4 µs | 1.95× | Yjs |
| `crdt` | Operation p95 | 50.3 µs | 55 µs | 101 µs | 114 µs | 2.01× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 22.6 µs | 22.7 µs | 92.5 µs | 95.4 µs | 4.09× | Yjs |
| `crdt` | Delivery p95 | 38 µs | 46.3 µs | 145 µs | 153 µs | 3.81× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 59.3 µs | 60.9 µs | 84.5 µs | 85.3 µs | 1.42× | Yjs |
| `notebook` | Operation p95 | 91 µs | 95 µs | 130 µs | 141 µs | 1.43× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 31.3 µs | 32.4 µs | 80.7 µs | 83.6 µs | 2.58× | Yjs |
| `notebook` | Delivery p95 | 65.7 µs | 83.2 µs | 136 µs | 156 µs | 2.06× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 74.2 µs | 74.7 µs | 93.1 µs | 94.2 µs | 1.25× | Yjs |
| `wire` | Operation p95 | 105 µs | 107 µs | 141 µs | 145 µs | 1.34× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 640 µs | 645 µs | 454 µs | 457 µs | 0.709× | Loro |
| `wire` | Delivery p95 | 741 µs | 806 µs | 554 µs | 595 µs | 0.748× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 10.3 µs | 10.6 µs | 23.9 µs | 29.5 µs | 2.32× | Yjs |
| `crdt` | Operation p95 | 13.8 µs | 14.3 µs | 32 µs | 36.8 µs | 2.32× | Yjs |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 16.2 µs | 16.5 µs | 59.8 µs | 74.8 µs | 3.69× | Yjs |
| `crdt` | Delivery p95 | 19.3 µs | 23.8 µs | 88.1 µs | 97.2 µs | 4.56× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 10.9 µs | 11.1 µs | 35.8 µs | 36 µs | 3.28× | Yjs |
| `notebook` | Operation p95 | 14.8 µs | 15.4 µs | 53 µs | 58.4 µs | 3.58× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 17 µs | 17.4 µs | 34.2 µs | 34.8 µs | 2.01× | Yjs |
| `notebook` | Delivery p95 | 20.7 µs | 27.4 µs | 50.8 µs | 67.1 µs | 2.45× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 20.1 µs | 20.2 µs | 46.7 µs | 48 µs | 2.32× | Yjs |
| `wire` | Operation p95 | 26.4 µs | 30.7 µs | 69.3 µs | 75.5 µs | 2.62× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 1.2 ms | 1.24 ms | 370 µs | 371 µs | 0.308× | Loro |
| `wire` | Delivery p95 | 1.38 ms | 1.48 ms | 441 µs | 454 µs | 0.32× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 62.1 µs | 63.3 µs | 22.6 µs | 23 µs | 0.364× | Loro |
| `crdt` | Operation p95 | 82.6 µs | 112 µs | 29 µs | 33.8 µs | 0.351× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 29 µs | 29.8 µs | 73.7 µs | 74.7 µs | 2.54× | Yjs |
| `crdt` | Delivery p95 | 37.2 µs | 53.2 µs | 110 µs | 118 µs | 2.95× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 136 µs | 137 µs | 30 µs | 31.3 µs | 0.221× | Loro |
| `notebook` | Operation p95 | 193 µs | 200 µs | 45.7 µs | 49.1 µs | 0.237× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 38.8 µs | 39.5 µs | 35.1 µs | 36.3 µs | 0.905× |  |
| `notebook` | Delivery p95 | 86.4 µs | 97.4 µs | 53.6 µs | 59.2 µs | 0.62× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 163 µs | 165 µs | 40.7 µs | 41.4 µs | 0.249× | Loro |
| `wire` | Operation p95 | 216 µs | 219 µs | 52.5 µs | 61.8 µs | 0.243× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 929 µs | 936 µs | 364 µs | 374 µs | 0.392× | Loro |
| `wire` | Delivery p95 | 1.09 ms | 1.16 ms | 435 µs | 488 µs | 0.397× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.64 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 125 ms | 130 ms | 61.2 ms | 65.2 ms | 0.488× | Loro |
| `crdt` | Operation p50 | 57.4 µs | 58.3 µs | 23.4 µs | 23.9 µs | 0.408× | Loro |
| `crdt` | Operation p95 | 83.1 µs | 89.1 µs | 32.6 µs | 37.1 µs | 0.392× | Loro |
| `crdt` | Delivery p50 | 66.7 µs | 68.5 µs | 33.7 µs | 34.9 µs | 0.505× | Loro |
| `crdt` | Delivery p95 | 113 µs | 115 µs | 46.4 µs | 56.7 µs | 0.411× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 138 ms | 142 ms | 69.6 ms | 71.6 ms | 0.503× | Loro |
| `notebook` | Operation p50 | 65.3 µs | 67.9 µs | 30.8 µs | 31.2 µs | 0.472× | Loro |
| `notebook` | Operation p95 | 101 µs | 104 µs | 41.7 µs | 43.4 µs | 0.414× | Loro |
| `notebook` | Delivery p50 | 70.5 µs | 72.8 µs | 34.6 µs | 35.3 µs | 0.491× | Loro |
| `notebook` | Delivery p95 | 117 µs | 128 µs | 47.3 µs | 47.7 µs | 0.404× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 700 ms | 711 ms | 428 ms | 433 ms | 0.611× | Loro |
| `wire` | Operation p50 | 79.8 µs | 81.5 µs | 42.7 µs | 42.8 µs | 0.535× | Loro |
| `wire` | Operation p95 | 118 µs | 129 µs | 54.8 µs | 61.8 µs | 0.464× | Loro |
| `wire` | Delivery p50 | 614 µs | 619 µs | 368 µs | 371 µs | 0.599× | Loro |
| `wire` | Delivery p95 | 719 µs | 743 µs | 443 µs | 444 µs | 0.616× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 23.1 ms | 23.2 ms | 2.79 ms | 2.87 ms | 0.121× | Loro |
| `crdt` | Delivery p50 | 128 µs | 154 µs | 122 µs | 136 µs | 0.95× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 26.4 ms | 27.4 ms | 5.4 ms | 5.81 ms | 0.205× | Loro |
| `notebook` | Delivery p50 | 135 µs | 188 µs | 133 µs | 149 µs | 0.984× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 28.4 ms | 29 ms | 6.51 ms | 6.63 ms | 0.229× | Loro |
| `wire` | Delivery p50 | 965 µs | 1.03 ms | 615 µs | 643 µs | 0.638× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 8.28 s | 8.31 s | 603 ms | 633 ms | 0.0728× | Loro |
| `crdt` | Operation p50 | 291 µs | 292 µs | 22.9 µs | 23.8 µs | 0.0786× | Loro |
| `crdt` | Operation p95 | 524 µs | 525 µs | 32.9 µs | 35 µs | 0.0627× | Loro |
| `crdt` | Delivery p50 | 532 µs | 535 µs | 33.2 µs | 34.7 µs | 0.0625× | Loro |
| `crdt` | Delivery p95 | 995 µs | 998 µs | 47.7 µs | 51.7 µs | 0.048× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 8.41 s | 8.42 s | 708 ms | 712 ms | 0.0842× | Loro |
| `notebook` | Operation p50 | 300 µs | 301 µs | 30.8 µs | 31.1 µs | 0.103× | Loro |
| `notebook` | Operation p95 | 533 µs | 534 µs | 42 µs | 42.9 µs | 0.0788× | Loro |
| `notebook` | Delivery p50 | 536 µs | 538 µs | 35.6 µs | 36.1 µs | 0.0665× | Loro |
| `notebook` | Delivery p95 | 1 ms | 1 ms | 49.1 µs | 51 µs | 0.0491× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 14.4 s | 14.5 s | 4.29 s | 4.32 s | 0.299× | Loro |
| `wire` | Operation p50 | 316 µs | 316 µs | 42.5 µs | 42.8 µs | 0.134× | Loro |
| `wire` | Operation p95 | 548 µs | 552 µs | 55.5 µs | 58.3 µs | 0.101× | Loro |
| `wire` | Delivery p50 | 1.12 ms | 1.13 ms | 369 µs | 372 µs | 0.329× | Loro |
| `wire` | Delivery p95 | 1.61 ms | 1.61 ms | 443 µs | 447 µs | 0.276× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 242 ms | 245 ms | 26.5 ms | 28.3 ms | 0.11× | Loro |
| `crdt` | Delivery p50 | 585 µs | 611 µs | 119 µs | 143 µs | 0.204× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 275 ms | 280 ms | 51.6 ms | 52.5 ms | 0.187× | Loro |
| `notebook` | Delivery p50 | 585 µs | 690 µs | 120 µs | 126 µs | 0.205× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 294 ms | 298 ms | 62.6 ms | 63.5 ms | 0.213× | Loro |
| `wire` | Delivery p50 | 1.51 ms | 1.61 ms | 634 µs | 638 µs | 0.42× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.72 ms | 1.84 ms | 6.92 ms | 6.98 ms | 4.02× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.69 ms | 1.73 ms | 6.87 ms | 7.3 ms | 4.06× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 4.62 ms | 4.96 ms | 9.73 ms | 10.2 ms | 2.1× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
