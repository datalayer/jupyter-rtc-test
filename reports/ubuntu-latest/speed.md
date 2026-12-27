# Speed, single consumer: ubuntu-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `eaede86`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `eaede86` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 5 min 44 s |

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
| `crdt` | Load time | 2.57 ms | 2.62 ms | 3.12 ms | 3.36 ms | 1.22× | Yjs |
| `crdt` | Join time | 689 µs | 701 µs | 1.94 ms | 1.94 ms | 2.81× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 133 µs | 159 µs | 1.59 ms | 1.74 ms | 12× | Yjs |
| `crdt` | Decode time | 369 µs | 403 µs | 134 µs | 144 µs | 0.363× | Loro |
| `notebook` | Load time | 6.35 ms | 6.36 ms | 5.78 ms | 5.79 ms | 0.909× |  |
| `notebook` | Join time | 1.18 ms | 1.21 ms | 2.65 ms | 2.67 ms | 2.25× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 167 µs | 187 µs | 2.22 ms | 2.27 ms | 13.3× | Yjs |
| `notebook` | Decode time | 820 µs | 850 µs | 164 µs | 179 µs | 0.2× | Loro |
| `wire` | Load time | 6.27 ms | 6.38 ms | 5.4 ms | 5.48 ms | 0.861× | Loro |
| `wire` | Join time | 2.8 ms | 2.83 ms | 4.12 ms | 4.14 ms | 1.47× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 175 µs | 180 µs | 2.21 ms | 2.36 ms | 12.6× | Yjs |
| `wire` | Decode time | 820 µs | 840 µs | 133 µs | 172 µs | 0.162× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 28.5 ms | 29.6 ms | 29.6 ms | 30.3 ms | 1.04× |  |
| `crdt` | Join time | 5.86 ms | 5.93 ms | 20.6 ms | 21.6 ms | 3.51× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.31 ms | 1.33 ms | 16.8 ms | 18.4 ms | 12.9× | Yjs |
| `crdt` | Decode time | 3.43 ms | 3.54 ms | 819 µs | 874 µs | 0.238× | Loro |
| `crdt` | Peak memory | 124 MiB | 124 MiB | 194 MiB | 194 MiB | 1.56× | Yjs |
| `notebook` | Load time | 63.5 ms | 65.6 ms | 58.7 ms | 75 ms | 0.925× |  |
| `notebook` | Join time | 11.3 ms | 11.5 ms | 27.6 ms | 31.4 ms | 2.45× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 2.09 ms | 3.4 ms | 26.2 ms | 29.2 ms | 12.5× | Yjs |
| `notebook` | Decode time | 8.06 ms | 8.24 ms | 899 µs | 965 µs | 0.112× | Loro |
| `notebook` | Peak memory | 196 MiB | 196 MiB | 252 MiB | 252 MiB | 1.29× | Yjs |
| `wire` | Load time | 63.3 ms | 63.7 ms | 54.5 ms | 57.2 ms | 0.862× | Loro |
| `wire` | Join time | 14.9 ms | 15.1 ms | 29.8 ms | 32.1 ms | 1.99× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 1.65 ms | 1.7 ms | 26.9 ms | 29.7 ms | 16.3× | Yjs |
| `wire` | Decode time | 7.6 ms | 8.18 ms | 900 µs | 948 µs | 0.118× | Loro |
| `wire` | Peak memory | 210 MiB | 210 MiB | 223 MiB | 223 MiB | 1.06× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 16.8 µs | 17 µs | 6.77 µs | 6.94 µs | 0.402× | Loro |
| `crdt` | Operation p95 | 18.2 µs | 18.4 µs | 8.26 µs | 8.54 µs | 0.454× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 15 µs | 15.1 µs | 20.1 µs | 20.2 µs | 1.34× | Yjs |
| `crdt` | Delivery p95 | 17 µs | 17.1 µs | 25.7 µs | 26.3 µs | 1.51× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 18.8 µs | 18.9 µs | 8.57 µs | 8.61 µs | 0.456× | Loro |
| `notebook` | Operation p95 | 23.3 µs | 24.2 µs | 10.7 µs | 11.1 µs | 0.461× | Loro |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 17.5 µs | 17.6 µs | 19.8 µs | 20 µs | 1.13× | Yjs |
| `notebook` | Delivery p95 | 23.1 µs | 23.9 µs | 25.2 µs | 29.3 µs | 1.09× |  |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 23.1 µs | 23.4 µs | 15.4 µs | 15.5 µs | 0.669× | Loro |
| `wire` | Operation p95 | 28.9 µs | 35.7 µs | 17 µs | 17.6 µs | 0.587× | Loro |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 450 µs | 459 µs | 272 µs | 273 µs | 0.603× | Loro |
| `wire` | Delivery p95 | 481 µs | 513 µs | 303 µs | 305 µs | 0.63× | Loro |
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
| `crdt` | Measured time | 9.98 ms | 10.9 ms | 3.31 ms | 3.38 ms | 0.332× | Loro |
| `crdt` | Operation p50 | 175 µs | 178 µs | 42.6 µs | 43.1 µs | 0.243× | Loro |
| `crdt` | Operation p95 | 199 µs | 311 µs | 60.3 µs | 64.6 µs | 0.302× | Loro |
| `crdt` | Delivery p50 | 17.3 µs | 17.7 µs | 19.7 µs | 19.9 µs | 1.14× | Yjs |
| `crdt` | Delivery p95 | 23.4 µs | 37 µs | 29 µs | 40.1 µs | 1.24× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 10 ms | 11.5 ms | 3.86 ms | 3.89 ms | 0.384× | Loro |
| `notebook` | Operation p50 | 176 µs | 179 µs | 54.5 µs | 55 µs | 0.31× | Loro |
| `notebook` | Operation p95 | 194 µs | 373 µs | 71.4 µs | 73.6 µs | 0.369× | Loro |
| `notebook` | Delivery p50 | 20.2 µs | 20.7 µs | 19 µs | 19.4 µs | 0.941× |  |
| `notebook` | Delivery p95 | 26.7 µs | 51.1 µs | 26.4 µs | 30.6 µs | 0.99× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 33.3 ms | 33.6 ms | 17.7 ms | 17.9 ms | 0.532× | Loro |
| `wire` | Operation p50 | 184 µs | 185 µs | 62.6 µs | 62.9 µs | 0.341× | Loro |
| `wire` | Operation p95 | 220 µs | 232 µs | 80.9 µs | 85.1 µs | 0.367× | Loro |
| `wire` | Delivery p50 | 473 µs | 476 µs | 280 µs | 283 µs | 0.593× | Loro |
| `wire` | Delivery p95 | 524 µs | 544 µs | 340 µs | 345 µs | 0.648× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 36 µs | 37.8 µs | 44.1 µs | 49.5 µs | 1.23× | Yjs |
| `crdt` | Operation p95 | 44.7 µs | 47.7 µs | 65 µs | 79 µs | 1.45× | Yjs |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 43.7 µs | 45.8 µs | 48.1 µs | 55.4 µs | 1.1× |  |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 34.3 µs | 35.9 µs | 49.9 µs | 52.8 µs | 1.45× | Yjs |
| `notebook` | Operation p95 | 38.9 µs | 43.3 µs | 69.6 µs | 82.2 µs | 1.79× | Yjs |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 42.2 µs | 43 µs | 53.5 µs | 53.6 µs | 1.27× | Yjs |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 43.5 µs | 45.9 µs | 47 µs | 48.6 µs | 1.08× |  |
| `wire` | Operation p95 | 49.4 µs | 53.6 µs | 56.6 µs | 64.8 µs | 1.15× | Yjs |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 641 µs | 671 µs | 340 µs | 347 µs | 0.531× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 33.8 µs | 35.2 µs | 51 µs | 51 µs | 1.51× | Yjs |
| `crdt` | Operation p95 | 43.8 µs | 61.3 µs | 68.8 µs | 69.3 µs | 1.57× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 23.2 µs | 23.4 µs | 93 µs | 93.6 µs | 4× | Yjs |
| `crdt` | Delivery p95 | 27.6 µs | 45.6 µs | 117 µs | 117 µs | 4.22× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 62.6 µs | 62.9 µs | 83 µs | 83.6 µs | 1.32× | Yjs |
| `notebook` | Operation p95 | 78.9 µs | 82.6 µs | 104 µs | 105 µs | 1.32× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 34.2 µs | 34.5 µs | 84 µs | 85.2 µs | 2.46× | Yjs |
| `notebook` | Delivery p95 | 46.4 µs | 51.4 µs | 105 µs | 109 µs | 2.26× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 72.7 µs | 73 µs | 87.2 µs | 87.6 µs | 1.2× | Yjs |
| `wire` | Operation p95 | 91.8 µs | 93.4 µs | 108 µs | 109 µs | 1.17× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 553 µs | 556 µs | 394 µs | 396 µs | 0.712× | Loro |
| `wire` | Delivery p95 | 608 µs | 613 µs | 426 µs | 427 µs | 0.7× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 9.9 µs | 10.6 µs | 9.66 µs | 9.8 µs | 0.976× |  |
| `crdt` | Operation p95 | 13.2 µs | 17 µs | 11.9 µs | 12.3 µs | 0.902× |  |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 14.4 µs | 14.6 µs | 49.7 µs | 50.1 µs | 3.46× | Yjs |
| `crdt` | Delivery p95 | 16.4 µs | 26.3 µs | 67.6 µs | 72 µs | 4.12× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 9.7 µs | 9.82 µs | 14 µs | 14.2 µs | 1.45× | Yjs |
| `notebook` | Operation p95 | 13.5 µs | 16.6 µs | 17.3 µs | 21.4 µs | 1.28× |  |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 16.1 µs | 16.3 µs | 28.6 µs | 29 µs | 1.77× | Yjs |
| `notebook` | Delivery p95 | 20.6 µs | 29.9 µs | 40.5 µs | 43.6 µs | 1.97× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 18.3 µs | 18.6 µs | 23.5 µs | 23.5 µs | 1.29× | Yjs |
| `wire` | Operation p95 | 22.4 µs | 22.6 µs | 32.1 µs | 33.9 µs | 1.43× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 1.01 ms | 1.02 ms | 315 µs | 318 µs | 0.312× | Loro |
| `wire` | Delivery p95 | 1.15 ms | 1.16 ms | 366 µs | 410 µs | 0.32× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 60.6 µs | 61.4 µs | 9.76 µs | 9.86 µs | 0.161× | Loro |
| `crdt` | Operation p95 | 77.4 µs | 83.9 µs | 11.4 µs | 12.8 µs | 0.147× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 24 µs | 24.2 µs | 64.8 µs | 65.4 µs | 2.7× | Yjs |
| `crdt` | Delivery p95 | 35.8 µs | 41.9 µs | 86 µs | 86.9 µs | 2.4× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 141 µs | 142 µs | 16.3 µs | 16.4 µs | 0.115× | Loro |
| `notebook` | Operation p95 | 164 µs | 167 µs | 20.2 µs | 25.5 µs | 0.123× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 41.3 µs | 41.8 µs | 30.2 µs | 30.4 µs | 0.73× | Loro |
| `notebook` | Delivery p95 | 56.5 µs | 58.2 µs | 39 µs | 42.7 µs | 0.69× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 164 µs | 165 µs | 25.5 µs | 25.5 µs | 0.155× | Loro |
| `wire` | Operation p95 | 187 µs | 191 µs | 30.1 µs | 33.2 µs | 0.161× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 801 µs | 813 µs | 312 µs | 312 µs | 0.389× | Loro |
| `wire` | Delivery p95 | 883 µs | 897 µs | 345 µs | 347 µs | 0.391× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.63 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 130 ms | 130 ms | 25.3 ms | 25.6 ms | 0.195× | Loro |
| `crdt` | Operation p50 | 58.7 µs | 59.1 µs | 8.35 µs | 8.44 µs | 0.142× | Loro |
| `crdt` | Operation p95 | 84.1 µs | 84.7 µs | 11.4 µs | 11.7 µs | 0.135× | Loro |
| `crdt` | Delivery p50 | 70.1 µs | 71 µs | 15.6 µs | 15.6 µs | 0.222× | Loro |
| `crdt` | Delivery p95 | 122 µs | 122 µs | 19.3 µs | 22.1 µs | 0.159× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 140 ms | 140 ms | 31.6 ms | 32.1 ms | 0.225× | Loro |
| `notebook` | Operation p50 | 66.5 µs | 67.1 µs | 13.4 µs | 13.6 µs | 0.201× | Loro |
| `notebook` | Operation p95 | 92.4 µs | 92.6 µs | 17.2 µs | 17.6 µs | 0.186× | Loro |
| `notebook` | Delivery p50 | 73.3 µs | 73.5 µs | 16.6 µs | 16.8 µs | 0.227× | Loro |
| `notebook` | Delivery p95 | 125 µs | 125 µs | 20.3 µs | 20.5 µs | 0.163× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 609 ms | 610 ms | 302 ms | 304 ms | 0.495× | Loro |
| `wire` | Operation p50 | 81.7 µs | 82.1 µs | 24.8 µs | 24.9 µs | 0.304× | Loro |
| `wire` | Operation p95 | 108 µs | 109 µs | 28.6 µs | 35.7 µs | 0.264× | Loro |
| `wire` | Delivery p50 | 527 µs | 527 µs | 269 µs | 270 µs | 0.511× | Loro |
| `wire` | Delivery p95 | 590 µs | 593 µs | 298 µs | 312 µs | 0.504× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 20 ms | 20.6 ms | 2.64 ms | 2.69 ms | 0.132× | Loro |
| `crdt` | Delivery p50 | 93.3 µs | 111 µs | 85.5 µs | 93.9 µs | 0.917× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 23.8 ms | 24.9 ms | 4.81 ms | 4.86 ms | 0.202× | Loro |
| `notebook` | Delivery p50 | 111 µs | 115 µs | 85.7 µs | 86.6 µs | 0.772× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 25.2 ms | 25.6 ms | 5.83 ms | 5.92 ms | 0.231× | Loro |
| `wire` | Delivery p50 | 858 µs | 927 µs | 476 µs | 512 µs | 0.554× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 8.98 s | 8.99 s | 260 ms | 262 ms | 0.0289× | Loro |
| `crdt` | Operation p50 | 315 µs | 315 µs | 8.48 µs | 8.54 µs | 0.0269× | Loro |
| `crdt` | Operation p95 | 571 µs | 573 µs | 11 µs | 11.2 µs | 0.0193× | Loro |
| `crdt` | Delivery p50 | 582 µs | 583 µs | 16.4 µs | 16.4 µs | 0.0282× | Loro |
| `crdt` | Delivery p95 | 1.09 ms | 1.09 ms | 19.6 µs | 19.9 µs | 0.018× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 9.1 s | 9.13 s | 322 ms | 326 ms | 0.0354× | Loro |
| `notebook` | Operation p50 | 323 µs | 324 µs | 13.5 µs | 13.6 µs | 0.0419× | Loro |
| `notebook` | Operation p95 | 580 µs | 581 µs | 17.2 µs | 17.4 µs | 0.0296× | Loro |
| `notebook` | Delivery p50 | 587 µs | 587 µs | 17.3 µs | 17.6 µs | 0.0295× | Loro |
| `notebook` | Delivery p95 | 1.1 ms | 1.1 ms | 20.7 µs | 21 µs | 0.0189× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 14 s | 14.2 s | 3.04 s | 3.04 s | 0.217× | Loro |
| `wire` | Operation p50 | 340 µs | 341 µs | 25.4 µs | 25.5 µs | 0.0748× | Loro |
| `wire` | Operation p95 | 597 µs | 609 µs | 28.9 µs | 29.1 µs | 0.0485× | Loro |
| `wire` | Delivery p50 | 1.06 ms | 1.06 ms | 271 µs | 272 µs | 0.257× | Loro |
| `wire` | Delivery p95 | 1.58 ms | 1.62 ms | 300 µs | 301 µs | 0.19× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 215 ms | 219 ms | 25.3 ms | 26.7 ms | 0.118× | Loro |
| `crdt` | Delivery p50 | 623 µs | 636 µs | 85.9 µs | 106 µs | 0.138× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 250 ms | 252 ms | 46.3 ms | 46.4 ms | 0.185× | Loro |
| `notebook` | Delivery p50 | 638 µs | 704 µs | 86.1 µs | 88.2 µs | 0.135× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 270 ms | 271 ms | 56.4 ms | 57.4 ms | 0.209× | Loro |
| `wire` | Delivery p50 | 1.36 ms | 1.49 ms | 515 µs | 546 µs | 0.379× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.56 ms | 1.71 ms | 5.82 ms | 6.54 ms | 3.74× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.52 ms | 1.56 ms | 5.75 ms | 5.78 ms | 3.78× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 3.6 ms | 3.66 ms | 7.94 ms | 8.13 ms | 2.21× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.391× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
