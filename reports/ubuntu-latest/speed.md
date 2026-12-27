# Speed, single consumer: ubuntu-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `d178db3`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `d178db3` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 5 min 49 s |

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
| `crdt` | Load time | 2.55 ms | 2.61 ms | 3.09 ms | 3.12 ms | 1.21× | Yjs |
| `crdt` | Join time | 681 µs | 699 µs | 1.92 ms | 2.16 ms | 2.81× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 148 µs | 170 µs | 1.63 ms | 2.5 ms | 11.1× | Yjs |
| `crdt` | Decode time | 376 µs | 449 µs | 144 µs | 194 µs | 0.384× | Loro |
| `notebook` | Load time | 6.03 ms | 6.41 ms | 5.49 ms | 5.58 ms | 0.91× |  |
| `notebook` | Join time | 1.19 ms | 1.21 ms | 2.64 ms | 2.74 ms | 2.22× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 180 µs | 193 µs | 2.16 ms | 2.28 ms | 12× | Yjs |
| `notebook` | Decode time | 826 µs | 838 µs | 162 µs | 213 µs | 0.196× | Loro |
| `wire` | Load time | 6.07 ms | 6.2 ms | 5.48 ms | 5.74 ms | 0.903× |  |
| `wire` | Join time | 2.75 ms | 2.88 ms | 4.33 ms | 4.59 ms | 1.58× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 201 µs | 224 µs | 2.44 ms | 2.87 ms | 12.1× | Yjs |
| `wire` | Decode time | 845 µs | 876 µs | 174 µs | 193 µs | 0.206× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 29.1 ms | 29.7 ms | 29 ms | 29.4 ms | 0.997× |  |
| `crdt` | Join time | 5.9 ms | 6.06 ms | 21 ms | 22.3 ms | 3.56× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.32 ms | 1.37 ms | 16.8 ms | 17.5 ms | 12.8× | Yjs |
| `crdt` | Decode time | 3.43 ms | 3.62 ms | 856 µs | 876 µs | 0.25× | Loro |
| `crdt` | Peak memory | 124 MiB | 124 MiB | 194 MiB | 194 MiB | 1.56× | Yjs |
| `notebook` | Load time | 62.4 ms | 63.1 ms | 58.1 ms | 62.3 ms | 0.93× |  |
| `notebook` | Join time | 11.2 ms | 11.6 ms | 27 ms | 29.4 ms | 2.4× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 2.09 ms | 2.18 ms | 26.7 ms | 27.7 ms | 12.8× | Yjs |
| `notebook` | Decode time | 7.87 ms | 8.33 ms | 913 µs | 928 µs | 0.116× | Loro |
| `notebook` | Peak memory | 196 MiB | 196 MiB | 251 MiB | 251 MiB | 1.29× | Yjs |
| `wire` | Load time | 62.7 ms | 63.1 ms | 55.1 ms | 57.2 ms | 0.879× | Loro |
| `wire` | Join time | 14.4 ms | 15.1 ms | 29.5 ms | 31.6 ms | 2.05× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 1.61 ms | 1.65 ms | 28.5 ms | 30 ms | 17.7× | Yjs |
| `wire` | Decode time | 7.49 ms | 7.65 ms | 905 µs | 926 µs | 0.121× | Loro |
| `wire` | Peak memory | 211 MiB | 211 MiB | 222 MiB | 222 MiB | 1.05× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 16.8 µs | 17.1 µs | 6.6 µs | 6.68 µs | 0.393× | Loro |
| `crdt` | Operation p95 | 18.6 µs | 19 µs | 8.28 µs | 8.72 µs | 0.445× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 14.4 µs | 14.8 µs | 19.4 µs | 19.5 µs | 1.34× | Yjs |
| `crdt` | Delivery p95 | 17.1 µs | 17.6 µs | 24.6 µs | 27.5 µs | 1.44× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 18.4 µs | 18.5 µs | 8.89 µs | 8.96 µs | 0.484× | Loro |
| `notebook` | Operation p95 | 23.2 µs | 23.4 µs | 11.8 µs | 16.8 µs | 0.51× | Loro |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 17.5 µs | 17.6 µs | 20.4 µs | 20.8 µs | 1.17× | Yjs |
| `notebook` | Delivery p95 | 23.6 µs | 24.7 µs | 27.8 µs | 41.2 µs | 1.18× | Yjs |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 22.2 µs | 22.3 µs | 15.2 µs | 15.3 µs | 0.686× | Loro |
| `wire` | Operation p95 | 28.3 µs | 28.8 µs | 18.1 µs | 18.6 µs | 0.641× | Loro |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 445 µs | 451 µs | 269 µs | 270 µs | 0.605× | Loro |
| `wire` | Delivery p95 | 491 µs | 501 µs | 307 µs | 312 µs | 0.625× | Loro |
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
| `crdt` | Measured time | 9.87 ms | 10 ms | 3.28 ms | 3.46 ms | 0.332× | Loro |
| `crdt` | Operation p50 | 176 µs | 177 µs | 42 µs | 42.5 µs | 0.239× | Loro |
| `crdt` | Operation p95 | 205 µs | 211 µs | 59 µs | 63.5 µs | 0.288× | Loro |
| `crdt` | Delivery p50 | 17.3 µs | 17.5 µs | 19.2 µs | 20.5 µs | 1.11× |  |
| `crdt` | Delivery p95 | 23.7 µs | 30.7 µs | 32.2 µs | 40.7 µs | 1.36× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 9.85 ms | 9.93 ms | 4.19 ms | 4.22 ms | 0.425× | Loro |
| `notebook` | Operation p50 | 171 µs | 172 µs | 59.8 µs | 60 µs | 0.35× | Loro |
| `notebook` | Operation p95 | 193 µs | 201 µs | 81.3 µs | 96.5 µs | 0.422× | Loro |
| `notebook` | Delivery p50 | 20.2 µs | 20.6 µs | 19.4 µs | 20.5 µs | 0.96× |  |
| `notebook` | Delivery p95 | 27.3 µs | 36.1 µs | 30.6 µs | 36.6 µs | 1.12× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 33 ms | 33.1 ms | 17.8 ms | 18 ms | 0.541× | Loro |
| `wire` | Operation p50 | 183 µs | 186 µs | 67.3 µs | 67.8 µs | 0.367× | Loro |
| `wire` | Operation p95 | 211 µs | 214 µs | 89.2 µs | 93.5 µs | 0.422× | Loro |
| `wire` | Delivery p50 | 467 µs | 471 µs | 275 µs | 281 µs | 0.589× | Loro |
| `wire` | Delivery p95 | 504 µs | 536 µs | 342 µs | 375 µs | 0.679× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 31.4 µs | 33.9 µs | 37.6 µs | 39.5 µs | 1.2× | Yjs |
| `crdt` | Operation p95 | 38.6 µs | 40.9 µs | 52.1 µs | 66.4 µs | 1.35× | Yjs |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 39 µs | 41.2 µs | 43 µs | 43.5 µs | 1.1× |  |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 34.3 µs | 37.4 µs | 42.4 µs | 43.5 µs | 1.24× | Yjs |
| `notebook` | Operation p95 | 41.4 µs | 47.1 µs | 61.4 µs | 70.9 µs | 1.48× | Yjs |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 42.1 µs | 43.6 µs | 42.8 µs | 43.9 µs | 1.02× |  |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 37.1 µs | 38.2 µs | 50.6 µs | 65.7 µs | 1.36× | Yjs |
| `wire` | Operation p95 | 41.9 µs | 44.8 µs | 76.8 µs | 80 µs | 1.83× | Yjs |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 545 µs | 556 µs | 370 µs | 413 µs | 0.678× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 35.9 µs | 36.3 µs | 50.4 µs | 50.7 µs | 1.4× | Yjs |
| `crdt` | Operation p95 | 48.2 µs | 56 µs | 68.9 µs | 73.3 µs | 1.43× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 24.4 µs | 25.1 µs | 93.2 µs | 93.8 µs | 3.82× | Yjs |
| `crdt` | Delivery p95 | 35.3 µs | 43.1 µs | 119 µs | 126 µs | 3.37× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 62 µs | 62.1 µs | 80.5 µs | 80.6 µs | 1.3× | Yjs |
| `notebook` | Operation p95 | 79.4 µs | 81 µs | 102 µs | 106 µs | 1.29× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 33.9 µs | 34 µs | 83.3 µs | 83.8 µs | 2.46× | Yjs |
| `notebook` | Delivery p95 | 45.4 µs | 53 µs | 109 µs | 114 µs | 2.4× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 72.3 µs | 72.5 µs | 86 µs | 86.2 µs | 1.19× | Yjs |
| `wire` | Operation p95 | 92.6 µs | 92.9 µs | 106 µs | 109 µs | 1.14× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 546 µs | 547 µs | 395 µs | 396 µs | 0.724× | Loro |
| `wire` | Delivery p95 | 601 µs | 603 µs | 437 µs | 439 µs | 0.726× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 9.72 µs | 9.74 µs | 9.81 µs | 10.1 µs | 1.01× |  |
| `crdt` | Operation p95 | 12.5 µs | 13 µs | 12.7 µs | 14.2 µs | 1.01× |  |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 14 µs | 14.4 µs | 49.6 µs | 50.9 µs | 3.54× | Yjs |
| `crdt` | Delivery p95 | 16.2 µs | 17.2 µs | 70.9 µs | 71.5 µs | 4.38× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 9.31 µs | 9.45 µs | 26.9 µs | 27.4 µs | 2.89× | Yjs |
| `notebook` | Operation p95 | 12.5 µs | 13.3 µs | 38.2 µs | 39.3 µs | 3.05× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 15.2 µs | 15.3 µs | 29.9 µs | 30.5 µs | 1.97× | Yjs |
| `notebook` | Delivery p95 | 19.7 µs | 21.8 µs | 44.6 µs | 48.7 µs | 2.26× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 18.3 µs | 18.6 µs | 36.1 µs | 36.1 µs | 1.98× | Yjs |
| `wire` | Operation p95 | 22.7 µs | 23.5 µs | 48.3 µs | 49.7 µs | 2.12× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 990 µs | 995 µs | 319 µs | 324 µs | 0.322× | Loro |
| `wire` | Delivery p95 | 1.12 ms | 1.14 ms | 391 µs | 423 µs | 0.349× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 63 µs | 63.6 µs | 9.65 µs | 9.7 µs | 0.153× | Loro |
| `crdt` | Operation p95 | 80.4 µs | 83.2 µs | 12.5 µs | 13.2 µs | 0.155× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 24.6 µs | 24.7 µs | 63.2 µs | 63.3 µs | 2.57× | Yjs |
| `crdt` | Delivery p95 | 32.7 µs | 33.1 µs | 84.6 µs | 86.6 µs | 2.59× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 141 µs | 141 µs | 20.1 µs | 20.6 µs | 0.143× | Loro |
| `notebook` | Operation p95 | 164 µs | 169 µs | 26.6 µs | 31.5 µs | 0.162× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 41.3 µs | 41.7 µs | 30 µs | 30.2 µs | 0.725× | Loro |
| `notebook` | Delivery p95 | 54.6 µs | 58.8 µs | 39.5 µs | 47.6 µs | 0.724× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 162 µs | 163 µs | 29.8 µs | 30.2 µs | 0.184× | Loro |
| `wire` | Operation p95 | 187 µs | 213 µs | 37 µs | 41.2 µs | 0.198× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 780 µs | 793 µs | 313 µs | 315 µs | 0.401× | Loro |
| `wire` | Delivery p95 | 886 µs | 890 µs | 355 µs | 363 µs | 0.401× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.63 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 131 ms | 132 ms | 25.4 ms | 26.7 ms | 0.194× | Loro |
| `crdt` | Operation p50 | 59.5 µs | 60 µs | 8.37 µs | 8.68 µs | 0.141× | Loro |
| `crdt` | Operation p95 | 85.5 µs | 86.5 µs | 11.7 µs | 12.6 µs | 0.137× | Loro |
| `crdt` | Delivery p50 | 70.6 µs | 71.3 µs | 15.5 µs | 15.9 µs | 0.22× | Loro |
| `crdt` | Delivery p95 | 122 µs | 123 µs | 19.7 µs | 24.8 µs | 0.162× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 139 ms | 141 ms | 31.5 ms | 32.1 ms | 0.226× | Loro |
| `notebook` | Operation p50 | 65.5 µs | 66 µs | 13.5 µs | 13.8 µs | 0.207× | Loro |
| `notebook` | Operation p95 | 91.7 µs | 92.3 µs | 18 µs | 18.6 µs | 0.196× | Loro |
| `notebook` | Delivery p50 | 72.9 µs | 74.3 µs | 16.2 µs | 16.4 µs | 0.222× | Loro |
| `notebook` | Delivery p95 | 125 µs | 126 µs | 20.4 µs | 20.9 µs | 0.164× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 598 ms | 610 ms | 306 ms | 313 ms | 0.511× | Loro |
| `wire` | Operation p50 | 80.7 µs | 82.3 µs | 25.6 µs | 25.7 µs | 0.317× | Loro |
| `wire` | Operation p95 | 108 µs | 109 µs | 35.2 µs | 36.6 µs | 0.326× | Loro |
| `wire` | Delivery p50 | 516 µs | 526 µs | 270 µs | 274 µs | 0.524× | Loro |
| `wire` | Delivery p95 | 586 µs | 593 µs | 311 µs | 336 µs | 0.532× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 20.4 ms | 20.7 ms | 2.72 ms | 2.88 ms | 0.133× | Loro |
| `crdt` | Delivery p50 | 113 µs | 120 µs | 105 µs | 129 µs | 0.928× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 23.6 ms | 23.7 ms | 5.38 ms | 5.89 ms | 0.228× | Loro |
| `notebook` | Delivery p50 | 116 µs | 122 µs | 113 µs | 123 µs | 0.979× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 25.1 ms | 25.5 ms | 6.48 ms | 6.76 ms | 0.258× | Loro |
| `wire` | Delivery p50 | 918 µs | 954 µs | 603 µs | 629 µs | 0.657× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 9.01 s | 9.03 s | 259 ms | 264 ms | 0.0288× | Loro |
| `crdt` | Operation p50 | 316 µs | 316 µs | 8.43 µs | 8.49 µs | 0.0267× | Loro |
| `crdt` | Operation p95 | 574 µs | 575 µs | 11.5 µs | 11.6 µs | 0.02× | Loro |
| `crdt` | Delivery p50 | 584 µs | 584 µs | 16.3 µs | 16.5 µs | 0.0279× | Loro |
| `crdt` | Delivery p95 | 1.09 ms | 1.1 ms | 20.2 µs | 21.2 µs | 0.0184× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 9.16 s | 9.3 s | 327 ms | 330 ms | 0.0357× | Loro |
| `notebook` | Operation p50 | 326 µs | 335 µs | 14 µs | 14 µs | 0.0429× | Loro |
| `notebook` | Operation p95 | 584 µs | 588 µs | 18 µs | 18.3 µs | 0.0308× | Loro |
| `notebook` | Delivery p50 | 589 µs | 615 µs | 17.1 µs | 17.1 µs | 0.029× | Loro |
| `notebook` | Delivery p95 | 1.1 ms | 1.11 ms | 21.9 µs | 23.4 µs | 0.0199× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 14.2 s | 14.6 s | 3.05 s | 3.08 s | 0.214× | Loro |
| `wire` | Operation p50 | 344 µs | 350 µs | 25.6 µs | 25.8 µs | 0.0744× | Loro |
| `wire` | Operation p95 | 607 µs | 612 µs | 34.3 µs | 35.3 µs | 0.0566× | Loro |
| `wire` | Delivery p50 | 1.08 ms | 1.09 ms | 271 µs | 274 µs | 0.252× | Loro |
| `wire` | Delivery p95 | 1.63 ms | 1.66 ms | 315 µs | 318 µs | 0.194× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 217 ms | 220 ms | 27 ms | 27.7 ms | 0.125× | Loro |
| `crdt` | Delivery p50 | 660 µs | 668 µs | 128 µs | 129 µs | 0.193× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 254 ms | 258 ms | 54.3 ms | 54.4 ms | 0.214× | Loro |
| `notebook` | Delivery p50 | 670 µs | 673 µs | 126 µs | 130 µs | 0.187× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 271 ms | 276 ms | 63.3 ms | 64.1 ms | 0.233× | Loro |
| `wire` | Delivery p50 | 1.51 ms | 1.54 ms | 625 µs | 645 µs | 0.414× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.53 ms | 1.56 ms | 5.94 ms | 7.03 ms | 3.88× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.61 ms | 1.79 ms | 5.87 ms | 5.91 ms | 3.66× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 3.69 ms | 3.84 ms | 8.32 ms | 8.77 ms | 2.26× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
