# Speed, single consumer: ubuntu-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `6710fe9`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `6710fe9` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 3 min 2 s |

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
| `crdt` | Load time | 1.57 ms | 1.98 ms | 1.96 ms | 2 ms | 1.25× |  |
| `crdt` | Join time | 468 µs | 485 µs | 1.18 ms | 1.21 ms | 2.51× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 80 µs | 125 µs | 942 µs | 1.1 ms | 11.8× | Yjs |
| `crdt` | Decode time | 262 µs | 298 µs | 107 µs | 113 µs | 0.409× | Loro |
| `notebook` | Load time | 3.19 ms | 3.31 ms | 3.42 ms | 3.53 ms | 1.07× |  |
| `notebook` | Join time | 797 µs | 836 µs | 1.73 ms | 1.86 ms | 2.17× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 138 µs | 156 µs | 1.52 ms | 1.58 ms | 11× | Yjs |
| `notebook` | Decode time | 548 µs | 576 µs | 133 µs | 151 µs | 0.243× | Loro |
| `wire` | Load time | 3.09 ms | 3.2 ms | 3.31 ms | 3.39 ms | 1.07× |  |
| `wire` | Join time | 1.98 ms | 2.12 ms | 2.74 ms | 2.8 ms | 1.38× | Yjs |
| `wire` | Join bytes | 100 KiB | 200 KiB | 191 KiB | 191 KiB | 1.91× |  |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 104 µs | 107 µs | 1.39 ms | 1.48 ms | 13.3× | Yjs |
| `wire` | Decode time | 527 µs | 531 µs | 93.5 µs | 98.9 µs | 0.177× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 17.6 ms | 20.5 ms | 18.9 ms | 19.3 ms | 1.07× |  |
| `crdt` | Join time | 3.83 ms | 4.1 ms | 14.3 ms | 16.5 ms | 3.74× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 917 µs | 1.02 ms | 12.8 ms | 12.9 ms | 14× | Yjs |
| `crdt` | Decode time | 2.32 ms | 2.4 ms | 547 µs | 585 µs | 0.236× | Loro |
| `crdt` | Peak memory | 125 MiB | 125 MiB | 194 MiB | 194 MiB | 1.56× | Yjs |
| `notebook` | Load time | 30.5 ms | 31.2 ms | 32.9 ms | 34.6 ms | 1.08× |  |
| `notebook` | Join time | 7.88 ms | 8.72 ms | 16.7 ms | 17.1 ms | 2.12× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 1.74 ms | 1.87 ms | 19.1 ms | 20.6 ms | 11× | Yjs |
| `notebook` | Decode time | 5.69 ms | 5.9 ms | 559 µs | 586 µs | 0.0982× | Loro |
| `notebook` | Peak memory | 196 MiB | 196 MiB | 252 MiB | 252 MiB | 1.29× | Yjs |
| `wire` | Load time | 30.6 ms | 43.7 ms | 34.9 ms | 36.2 ms | 1.14× |  |
| `wire` | Join time | 10.2 ms | 14 ms | 21 ms | 24.1 ms | 2.06× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1.96 MiB | 1.85 MiB | 1.85 MiB | 1.89× |  |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 1.08 ms | 1.21 ms | 21.2 ms | 23.1 ms | 19.6× | Yjs |
| `wire` | Decode time | 5.01 ms | 5.07 ms | 566 µs | 593 µs | 0.113× | Loro |
| `wire` | Peak memory | 211 MiB | 211 MiB | 223 MiB | 223 MiB | 1.06× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 7.95 µs | 8.01 µs | 2.07 µs | 2.08 µs | 0.261× | Loro |
| `crdt` | Operation p95 | 8.32 µs | 8.73 µs | 2.14 µs | 2.15 µs | 0.258× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 6.21 µs | 6.27 µs | 7.38 µs | 7.44 µs | 1.19× | Yjs |
| `crdt` | Delivery p95 | 6.81 µs | 7.05 µs | 9.15 µs | 9.18 µs | 1.34× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 8.37 µs | 8.44 µs | 2.6 µs | 2.66 µs | 0.311× | Loro |
| `notebook` | Operation p95 | 10 µs | 10.2 µs | 2.75 µs | 2.8 µs | 0.274× | Loro |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 7 µs | 7.06 µs | 7.89 µs | 7.98 µs | 1.13× | Yjs |
| `notebook` | Delivery p95 | 8.86 µs | 9.41 µs | 9.88 µs | 10 µs | 1.11× | Yjs |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 10.7 µs | 10.9 µs | 4.14 µs | 4.19 µs | 0.386× | Loro |
| `wire` | Operation p95 | 12.7 µs | 14.7 µs | 4.79 µs | 4.86 µs | 0.377× | Loro |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 197 µs | 198 µs | 99 µs | 99.7 µs | 0.503× | Loro |
| `wire` | Delivery p95 | 221 µs | 365 µs | 112 µs | 113 µs | 0.51× | Loro |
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
| `crdt` | Measured time | 4.9 ms | 4.94 ms | 1.39 ms | 1.42 ms | 0.283× | Loro |
| `crdt` | Operation p50 | 89.3 µs | 89.7 µs | 20.4 µs | 20.4 µs | 0.228× | Loro |
| `crdt` | Operation p95 | 97.7 µs | 101 µs | 27.9 µs | 33.4 µs | 0.285× | Loro |
| `crdt` | Delivery p50 | 6.95 µs | 7 µs | 5.84 µs | 5.87 µs | 0.84× | Loro |
| `crdt` | Delivery p95 | 7.9 µs | 7.95 µs | 8.17 µs | 9.82 µs | 1.03× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 5.08 ms | 5.1 ms | 1.76 ms | 1.78 ms | 0.347× | Loro |
| `notebook` | Operation p50 | 91.3 µs | 91.8 µs | 27.2 µs | 27.3 µs | 0.297× | Loro |
| `notebook` | Operation p95 | 103 µs | 108 µs | 36.8 µs | 43.4 µs | 0.358× | Loro |
| `notebook` | Delivery p50 | 7.86 µs | 7.89 µs | 5.89 µs | 6.06 µs | 0.749× | Loro |
| `notebook` | Delivery p95 | 11.3 µs | 14.7 µs | 7.82 µs | 10.2 µs | 0.692× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 15.3 ms | 15.5 ms | 6.98 ms | 7.43 ms | 0.456× | Loro |
| `wire` | Operation p50 | 94.6 µs | 95.4 µs | 29.8 µs | 31.4 µs | 0.315× | Loro |
| `wire` | Operation p95 | 107 µs | 118 µs | 44.1 µs | 51.6 µs | 0.412× | Loro |
| `wire` | Delivery p50 | 206 µs | 209 µs | 103 µs | 106 µs | 0.499× | Loro |
| `wire` | Delivery p95 | 227 µs | 240 µs | 133 µs | 141 µs | 0.584× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 14.9 µs | 15.6 µs | 14.7 µs | 15.5 µs | 0.985× |  |
| `crdt` | Operation p95 | 17.4 µs | 20.6 µs | 26.6 µs | 40.7 µs | 1.53× | Yjs |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 18.2 µs | 19.2 µs | 16.4 µs | 16.9 µs | 0.901× |  |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 15.8 µs | 17.9 µs | 16.3 µs | 21.2 µs | 1.03× |  |
| `notebook` | Operation p95 | 23.8 µs | 86 µs | 29.5 µs | 47.8 µs | 1.24× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 19.4 µs | 22.4 µs | 16.1 µs | 18.1 µs | 0.83× | Loro |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 19.5 µs | 20.4 µs | 24.2 µs | 28 µs | 1.24× | Yjs |
| `wire` | Operation p95 | 23.9 µs | 25.6 µs | 39.3 µs | 69.8 µs | 1.64× | Yjs |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 277 µs | 288 µs | 153 µs | 165 µs | 0.553× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 14 µs | 14.1 µs | 14.2 µs | 14.2 µs | 1.01× |  |
| `crdt` | Operation p95 | 17.3 µs | 19.5 µs | 21.3 µs | 22.9 µs | 1.23× |  |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 9.89 µs | 10.2 µs | 25.9 µs | 26 µs | 2.62× | Yjs |
| `crdt` | Delivery p95 | 13.2 µs | 13.6 µs | 38.2 µs | 39.8 µs | 2.89× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 25.1 µs | 25.5 µs | 35.4 µs | 40 µs | 1.41× |  |
| `notebook` | Operation p95 | 32.2 µs | 34.5 µs | 62.1 µs | 68.5 µs | 1.93× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 14.6 µs | 14.9 µs | 33.9 µs | 39.4 µs | 2.32× | Yjs |
| `notebook` | Delivery p95 | 18.8 µs | 20.7 µs | 62.3 µs | 68.4 µs | 3.31× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 35.8 µs | 36.7 µs | 42.7 µs | 42.9 µs | 1.19× | Yjs |
| `wire` | Operation p95 | 46.1 µs | 48.3 µs | 56.2 µs | 57.8 µs | 1.22× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 247 µs | 254 µs | 173 µs | 174 µs | 0.701× | Loro |
| `wire` | Delivery p95 | 279 µs | 301 µs | 210 µs | 214 µs | 0.755× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 4.97 µs | 5.27 µs | 2.4 µs | 2.44 µs | 0.484× | Loro |
| `crdt` | Operation p95 | 5.95 µs | 6.07 µs | 3.21 µs | 3.27 µs | 0.54× | Loro |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 7.52 µs | 7.81 µs | 14.4 µs | 14.6 µs | 1.91× | Yjs |
| `crdt` | Delivery p95 | 8.4 µs | 9.17 µs | 16 µs | 16.1 µs | 1.9× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 4.5 µs | 4.6 µs | 4.2 µs | 4.3 µs | 0.933× |  |
| `notebook` | Operation p95 | 5.68 µs | 6.06 µs | 5.29 µs | 5.53 µs | 0.931× |  |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 7.69 µs | 7.74 µs | 10.5 µs | 10.6 µs | 1.37× | Yjs |
| `notebook` | Delivery p95 | 9.29 µs | 9.6 µs | 12.9 µs | 13.6 µs | 1.39× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 10.2 µs | 10.2 µs | 7.61 µs | 7.96 µs | 0.749× | Loro |
| `wire` | Operation p95 | 13 µs | 14.4 µs | 11.9 µs | 12.6 µs | 0.912× |  |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 485 µs | 486 µs | 111 µs | 111 µs | 0.229× | Loro |
| `wire` | Delivery p95 | 567 µs | 581 µs | 142 µs | 155 µs | 0.25× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 24.5 µs | 24.7 µs | 1.92 µs | 1.95 µs | 0.0786× | Loro |
| `crdt` | Operation p95 | 27.5 µs | 30.8 µs | 2.56 µs | 2.67 µs | 0.0934× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 9.72 µs | 9.86 µs | 17.6 µs | 17.6 µs | 1.81× | Yjs |
| `crdt` | Delivery p95 | 11.9 µs | 12.8 µs | 19.2 µs | 19.8 µs | 1.62× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 62.5 µs | 63.3 µs | 4.18 µs | 4.21 µs | 0.0668× | Loro |
| `notebook` | Operation p95 | 73.6 µs | 108 µs | 5.16 µs | 7.29 µs | 0.0701× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 17.8 µs | 18.7 µs | 9.98 µs | 10.2 µs | 0.56× | Loro |
| `notebook` | Delivery p95 | 25.9 µs | 29.9 µs | 12 µs | 14.5 µs | 0.463× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 83.5 µs | 84.8 µs | 7.64 µs | 7.76 µs | 0.0915× | Loro |
| `wire` | Operation p95 | 115 µs | 120 µs | 9.97 µs | 16.5 µs | 0.0865× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 389 µs | 394 µs | 108 µs | 111 µs | 0.277× | Loro |
| `wire` | Delivery p95 | 449 µs | 461 µs | 128 µs | 176 µs | 0.284× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.64 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 64.5 ms | 67 ms | 8.9 ms | 9 ms | 0.138× | Loro |
| `crdt` | Operation p50 | 28.5 µs | 29.6 µs | 2.59 µs | 2.6 µs | 0.0909× | Loro |
| `crdt` | Operation p95 | 42.1 µs | 43.6 µs | 2.75 µs | 3.62 µs | 0.0654× | Loro |
| `crdt` | Delivery p50 | 36 µs | 37.3 µs | 5.99 µs | 6 µs | 0.167× | Loro |
| `crdt` | Delivery p95 | 63.2 µs | 65.5 µs | 6.35 µs | 8.34 µs | 0.1× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 69.5 ms | 69.7 ms | 10.4 ms | 10.4 ms | 0.15× | Loro |
| `notebook` | Operation p50 | 32 µs | 32.7 µs | 3.93 µs | 3.98 µs | 0.123× | Loro |
| `notebook` | Operation p95 | 45.5 µs | 45.9 µs | 4.19 µs | 4.22 µs | 0.092× | Loro |
| `notebook` | Delivery p50 | 36.8 µs | 37.6 µs | 6.05 µs | 6.13 µs | 0.164× | Loro |
| `notebook` | Delivery p95 | 64.1 µs | 64.5 µs | 6.45 µs | 6.56 µs | 0.101× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 273 ms | 275 ms | 106 ms | 108 ms | 0.39× | Loro |
| `wire` | Operation p50 | 39.9 µs | 40.4 µs | 7.54 µs | 7.59 µs | 0.189× | Loro |
| `wire` | Operation p95 | 53.1 µs | 53.7 µs | 8.96 µs | 10 µs | 0.169× | Loro |
| `wire` | Delivery p50 | 232 µs | 233 µs | 95.8 µs | 97.6 µs | 0.414× | Loro |
| `wire` | Delivery p95 | 266 µs | 272 µs | 109 µs | 114 µs | 0.411× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 11.2 ms | 11.4 ms | 1.68 ms | 1.88 ms | 0.15× | Loro |
| `crdt` | Delivery p50 | 64.4 µs | 93.8 µs | 56.8 µs | 79 µs | 0.882× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 13.1 ms | 13.2 ms | 2.91 ms | 2.99 ms | 0.221× | Loro |
| `notebook` | Delivery p50 | 70.5 µs | 85.1 µs | 62.6 µs | 70.9 µs | 0.887× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 14.4 ms | 14.6 ms | 3.69 ms | 3.72 ms | 0.256× | Loro |
| `wire` | Delivery p50 | 607 µs | 623 µs | 320 µs | 462 µs | 0.526× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 4.81 s | 5.33 s | 91.9 ms | 92.4 ms | 0.0191× | Loro |
| `crdt` | Operation p50 | 165 µs | 186 µs | 2.7 µs | 2.72 µs | 0.0164× | Loro |
| `crdt` | Operation p95 | 306 µs | 347 µs | 3.02 µs | 3.06 µs | 0.00989× | Loro |
| `crdt` | Delivery p50 | 311 µs | 349 µs | 6.22 µs | 6.28 µs | 0.02× | Loro |
| `crdt` | Delivery p95 | 591 µs | 674 µs | 6.91 µs | 6.93 µs | 0.0117× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 4.8 s | 5.05 s | 107 ms | 109 ms | 0.0223× | Loro |
| `notebook` | Operation p50 | 169 µs | 191 µs | 4.17 µs | 4.18 µs | 0.0246× | Loro |
| `notebook` | Operation p95 | 304 µs | 305 µs | 4.7 µs | 4.72 µs | 0.0155× | Loro |
| `notebook` | Delivery p50 | 311 µs | 350 µs | 6.26 µs | 6.36 µs | 0.0201× | Loro |
| `notebook` | Delivery p95 | 581 µs | 583 µs | 7.06 µs | 7.27 µs | 0.0122× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 6.92 s | 7.03 s | 1.13 s | 1.14 s | 0.163× | Loro |
| `wire` | Operation p50 | 175 µs | 181 µs | 8.01 µs | 8.07 µs | 0.0459× | Loro |
| `wire` | Operation p95 | 311 µs | 316 µs | 9.13 µs | 9.28 µs | 0.0293× | Loro |
| `wire` | Delivery p50 | 511 µs | 529 µs | 102 µs | 103 µs | 0.2× | Loro |
| `wire` | Delivery p95 | 789 µs | 796 µs | 117 µs | 117 µs | 0.148× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 123 ms | 124 ms | 15.7 ms | 15.8 ms | 0.128× | Loro |
| `crdt` | Delivery p50 | 353 µs | 365 µs | 46.5 µs | 54.8 µs | 0.132× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 143 ms | 147 ms | 27.5 ms | 27.8 ms | 0.192× | Loro |
| `notebook` | Delivery p50 | 357 µs | 369 µs | 50.4 µs | 57.7 µs | 0.141× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 156 ms | 173 ms | 35.6 ms | 36.9 ms | 0.228× | Loro |
| `wire` | Delivery p50 | 972 µs | 1.14 ms | 364 µs | 423 µs | 0.374× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 992 µs | 1.02 ms | 3.52 ms | 3.54 ms | 3.55× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1 ms | 1.02 ms | 3.48 ms | 3.6 ms | 3.48× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 2.46 ms | 2.6 ms | 5.18 ms | 5.47 ms | 2.11× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.391× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
