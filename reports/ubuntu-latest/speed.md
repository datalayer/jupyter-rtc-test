# Speed, single consumer: ubuntu-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `9a0e4a3`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `9a0e4a3` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 5 min 43 s |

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
| `crdt` | Load time | 3.05 ms | 3.1 ms | 2.35 ms | 2.48 ms | 1.3× | Yjs |
| `crdt` | Join time | 1.88 ms | 1.89 ms | 671 µs | 701 µs | 2.81× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.54 ms | 1.56 ms | 120 µs | 124 µs | 12.8× | Yjs |
| `crdt` | Decode time | 128 µs | 139 µs | 359 µs | 366 µs | 0.356× | Loro |
| `notebook` | Load time | 5.49 ms | 5.57 ms | 6.05 ms | 6.13 ms | 0.907× |  |
| `notebook` | Join time | 2.65 ms | 2.69 ms | 1.18 ms | 1.21 ms | 2.24× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.07 ms | 2.1 ms | 147 µs | 147 µs | 14.1× | Yjs |
| `notebook` | Decode time | 154 µs | 154 µs | 793 µs | 797 µs | 0.194× | Loro |
| `wire` | Load time | 5.25 ms | 7.94 ms | 6.07 ms | 6.2 ms | 0.866× |  |
| `wire` | Join time | 3.94 ms | 4.07 ms | 2.5 ms | 2.66 ms | 1.58× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.1 ms | 2.41 ms | 151 µs | 169 µs | 13.9× | Yjs |
| `wire` | Decode time | 150 µs | 156 µs | 806 µs | 817 µs | 0.186× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 28.7 ms | 28.8 ms | 28.2 ms | 28.3 ms | 1.02× |  |
| `crdt` | Join time | 18.5 ms | 18.8 ms | 5.86 ms | 6.12 ms | 3.16× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 15.9 ms | 16.7 ms | 1.26 ms | 1.37 ms | 12.6× | Yjs |
| `crdt` | Decode time | 801 µs | 822 µs | 3.4 ms | 3.42 ms | 0.236× | Loro |
| `crdt` | Peak memory | 194 MiB | 194 MiB | 124 MiB | 124 MiB | 1.56× | Yjs |
| `notebook` | Load time | 55 ms | 58.8 ms | 61.5 ms | 61.8 ms | 0.894× | Loro |
| `notebook` | Join time | 25.3 ms | 25.9 ms | 11.1 ms | 13.7 ms | 2.27× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 25.3 ms | 25.8 ms | 2.05 ms | 2.19 ms | 12.4× | Yjs |
| `notebook` | Decode time | 864 µs | 874 µs | 8.46 ms | 8.49 ms | 0.102× | Loro |
| `notebook` | Peak memory | 253 MiB | 253 MiB | 196 MiB | 196 MiB | 1.29× | Yjs |
| `wire` | Load time | 53.2 ms | 53.9 ms | 62.4 ms | 63.2 ms | 0.852× | Loro |
| `wire` | Join time | 28 ms | 28.2 ms | 14 ms | 14.4 ms | 1.99× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 25.3 ms | 26.3 ms | 1.63 ms | 1.85 ms | 15.5× | Yjs |
| `wire` | Decode time | 852 µs | 883 µs | 7.62 ms | 7.75 ms | 0.112× | Loro |
| `wire` | Peak memory | 223 MiB | 223 MiB | 211 MiB | 211 MiB | 1.06× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.76 µs | 6.77 µs | 17.2 µs | 17.4 µs | 0.392× | Loro |
| `crdt` | Operation p95 | 8.25 µs | 8.68 µs | 19.1 µs | 19.4 µs | 0.431× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 20.1 µs | 20.2 µs | 15.3 µs | 15.4 µs | 1.32× | Yjs |
| `crdt` | Delivery p95 | 25.7 µs | 26.2 µs | 17.5 µs | 17.7 µs | 1.47× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 8.94 µs | 9.02 µs | 18.6 µs | 18.7 µs | 0.48× | Loro |
| `notebook` | Operation p95 | 10.8 µs | 10.9 µs | 23.5 µs | 23.9 µs | 0.459× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 20.2 µs | 20.3 µs | 18 µs | 18.1 µs | 1.12× | Yjs |
| `notebook` | Delivery p95 | 25.6 µs | 29.2 µs | 23.8 µs | 26.3 µs | 1.08× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 15.4 µs | 15.5 µs | 22.5 µs | 22.7 µs | 0.687× | Loro |
| `wire` | Operation p95 | 16.7 µs | 21.5 µs | 28.5 µs | 28.6 µs | 0.586× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 257 µs | 258 µs | 404 µs | 405 µs | 0.636× | Loro |
| `wire` | Delivery p95 | 286 µs | 299 µs | 434 µs | 436 µs | 0.659× | Loro |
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
| `crdt` | Measured time | 3.3 ms | 3.43 ms | 9.99 ms | 10.8 ms | 0.33× | Loro |
| `crdt` | Operation p50 | 42.5 µs | 43 µs | 178 µs | 178 µs | 0.239× | Loro |
| `crdt` | Operation p95 | 58.8 µs | 68 µs | 195 µs | 312 µs | 0.301× | Loro |
| `crdt` | Delivery p50 | 19.7 µs | 20 µs | 18.1 µs | 18.3 µs | 1.09× |  |
| `crdt` | Delivery p95 | 29.7 µs | 30.5 µs | 21.1 µs | 33 µs | 1.4× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 3.97 ms | 3.99 ms | 9.99 ms | 10.1 ms | 0.397× | Loro |
| `notebook` | Operation p50 | 55.3 µs | 55.5 µs | 175 µs | 176 µs | 0.317× | Loro |
| `notebook` | Operation p95 | 73.5 µs | 77.8 µs | 193 µs | 196 µs | 0.38× | Loro |
| `notebook` | Delivery p50 | 19.7 µs | 19.9 µs | 20.3 µs | 20.6 µs | 0.971× |  |
| `notebook` | Delivery p95 | 30.8 µs | 32.8 µs | 29.7 µs | 31.8 µs | 1.04× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 16.6 ms | 17 ms | 30.6 ms | 31.4 ms | 0.544× | Loro |
| `wire` | Operation p50 | 61.8 µs | 62.1 µs | 187 µs | 189 µs | 0.329× | Loro |
| `wire` | Operation p95 | 85 µs | 91.5 µs | 214 µs | 234 µs | 0.398× | Loro |
| `wire` | Delivery p50 | 263 µs | 266 µs | 418 µs | 419 µs | 0.63× | Loro |
| `wire` | Delivery p95 | 304 µs | 355 µs | 451 µs | 520 µs | 0.675× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 35.5 µs | 37.2 µs | 31.6 µs | 32.8 µs | 1.13× | Yjs |
| `crdt` | Operation p95 | 48.3 µs | 49 µs | 37.5 µs | 41.3 µs | 1.29× |  |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 41 µs | 43.7 µs | 38.7 µs | 39.3 µs | 1.06× |  |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 39.3 µs | 40.4 µs | 33.3 µs | 33.4 µs | 1.18× | Yjs |
| `notebook` | Operation p95 | 49.3 µs | 71.1 µs | 39 µs | 44 µs | 1.26× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 41.2 µs | 42.2 µs | 40.1 µs | 40.3 µs | 1.03× |  |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 44.5 µs | 44.7 µs | 36.5 µs | 38.1 µs | 1.22× | Yjs |
| `wire` | Operation p95 | 52.8 µs | 61.3 µs | 41.5 µs | 45.6 µs | 1.27× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 309 µs | 316 µs | 482 µs | 501 µs | 0.641× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 49.4 µs | 49.6 µs | 33.6 µs | 34.3 µs | 1.47× | Yjs |
| `crdt` | Operation p95 | 67.2 µs | 67.8 µs | 43.3 µs | 65.7 µs | 1.55× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 91.6 µs | 92 µs | 23.3 µs | 23.5 µs | 3.93× | Yjs |
| `crdt` | Delivery p95 | 117 µs | 120 µs | 27.7 µs | 41 µs | 4.22× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 83.3 µs | 83.5 µs | 62.8 µs | 63.5 µs | 1.33× | Yjs |
| `notebook` | Operation p95 | 102 µs | 103 µs | 79.7 µs | 80.5 µs | 1.28× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 82.2 µs | 82.5 µs | 33.6 µs | 33.7 µs | 2.45× | Yjs |
| `notebook` | Delivery p95 | 105 µs | 107 µs | 44.4 µs | 46.6 µs | 2.35× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 88.2 µs | 88.6 µs | 70.9 µs | 71.4 µs | 1.24× | Yjs |
| `wire` | Operation p95 | 109 µs | 112 µs | 88.6 µs | 90.3 µs | 1.23× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 379 µs | 381 µs | 448 µs | 448 µs | 0.847× | Loro |
| `wire` | Delivery p95 | 409 µs | 415 µs | 479 µs | 482 µs | 0.854× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 10.2 µs | 10.3 µs | 9.58 µs | 9.66 µs | 1.06× |  |
| `crdt` | Operation p95 | 12.4 µs | 12.8 µs | 11.5 µs | 17 µs | 1.08× |  |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 52.5 µs | 53.2 µs | 15.4 µs | 15.6 µs | 3.4× | Yjs |
| `crdt` | Delivery p95 | 71.3 µs | 72.9 µs | 17.1 µs | 30.6 µs | 4.18× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 13.8 µs | 14.1 µs | 9.79 µs | 10.1 µs | 1.41× | Yjs |
| `notebook` | Operation p95 | 17.1 µs | 20.1 µs | 12.9 µs | 13.6 µs | 1.32× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 30.4 µs | 30.8 µs | 16.7 µs | 16.7 µs | 1.82× | Yjs |
| `notebook` | Delivery p95 | 42.7 µs | 45.6 µs | 21.2 µs | 24.8 µs | 2.01× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 21.4 µs | 21.6 µs | 15.3 µs | 15.4 µs | 1.4× | Yjs |
| `wire` | Operation p95 | 27.9 µs | 30.6 µs | 18 µs | 19.6 µs | 1.54× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 303 µs | 304 µs | 425 µs | 427 µs | 0.712× | Loro |
| `wire` | Delivery p95 | 352 µs | 357 µs | 456 µs | 467 µs | 0.771× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.63 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 10 µs | 10.1 µs | 58.9 µs | 59.3 µs | 0.171× | Loro |
| `crdt` | Operation p95 | 11.8 µs | 12.1 µs | 76 µs | 88.9 µs | 0.155× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 67.3 µs | 67.3 µs | 25 µs | 25.2 µs | 2.69× | Yjs |
| `crdt` | Delivery p95 | 88 µs | 88.6 µs | 35.2 µs | 40.4 µs | 2.5× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 18.7 µs | 19 µs | 141 µs | 142 µs | 0.133× | Loro |
| `notebook` | Operation p95 | 22.6 µs | 30.2 µs | 162 µs | 168 µs | 0.14× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 32.5 µs | 32.6 µs | 42 µs | 42 µs | 0.773× | Loro |
| `notebook` | Delivery p95 | 41.1 µs | 51.4 µs | 57 µs | 59 µs | 0.72× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 26.9 µs | 27 µs | 156 µs | 160 µs | 0.172× | Loro |
| `wire` | Operation p95 | 32.2 µs | 34.1 µs | 193 µs | 195 µs | 0.167× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 296 µs | 298 µs | 500 µs | 514 µs | 0.593× | Loro |
| `wire` | Delivery p95 | 330 µs | 340 µs | 542 µs | 552 µs | 0.61× | Loro |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 25.6 ms | 26.1 ms | 130 ms | 130 ms | 0.197× | Loro |
| `crdt` | Operation p50 | 8.6 µs | 8.61 µs | 59 µs | 59.1 µs | 0.146× | Loro |
| `crdt` | Operation p95 | 11.2 µs | 11.5 µs | 84.5 µs | 84.8 µs | 0.133× | Loro |
| `crdt` | Delivery p50 | 15.9 µs | 16 µs | 70.5 µs | 70.8 µs | 0.225× | Loro |
| `crdt` | Delivery p95 | 19.3 µs | 20.2 µs | 122 µs | 122 µs | 0.158× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 32.8 ms | 33.2 ms | 141 ms | 142 ms | 0.233× | Loro |
| `notebook` | Operation p50 | 14 µs | 14 µs | 67 µs | 67.1 µs | 0.209× | Loro |
| `notebook` | Operation p95 | 17.8 µs | 17.9 µs | 92 µs | 92.2 µs | 0.193× | Loro |
| `notebook` | Delivery p50 | 17.4 µs | 17.4 µs | 73.8 µs | 74.7 µs | 0.235× | Loro |
| `notebook` | Delivery p95 | 20.7 µs | 21.8 µs | 126 µs | 126 µs | 0.165× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 285 ms | 290 ms | 551 ms | 555 ms | 0.518× | Loro |
| `wire` | Operation p50 | 24.6 µs | 24.8 µs | 80.5 µs | 81.4 µs | 0.306× | Loro |
| `wire` | Operation p95 | 30.5 µs | 31.5 µs | 107 µs | 108 µs | 0.284× | Loro |
| `wire` | Delivery p50 | 254 µs | 256 µs | 468 µs | 472 µs | 0.542× | Loro |
| `wire` | Delivery p95 | 284 µs | 297 µs | 532 µs | 536 µs | 0.534× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.65 ms | 2.71 ms | 20 ms | 20.2 ms | 0.133× | Loro |
| `crdt` | Delivery p50 | 80.9 µs | 91.7 µs | 92.7 µs | 95.6 µs | 0.872× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.74 ms | 4.85 ms | 23.5 ms | 24 ms | 0.202× | Loro |
| `notebook` | Delivery p50 | 81.4 µs | 90.8 µs | 100 µs | 106 µs | 0.814× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 5.54 ms | 5.57 ms | 24.7 ms | 24.9 ms | 0.225× | Loro |
| `wire` | Delivery p50 | 403 µs | 436 µs | 654 µs | 752 µs | 0.616× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 267 ms | 269 ms | 8.99 s | 9.03 s | 0.0298× | Loro |
| `crdt` | Operation p50 | 8.9 µs | 8.97 µs | 315 µs | 315 µs | 0.0283× | Loro |
| `crdt` | Operation p95 | 11.2 µs | 11.6 µs | 572 µs | 576 µs | 0.0196× | Loro |
| `crdt` | Delivery p50 | 16.7 µs | 16.8 µs | 582 µs | 584 µs | 0.0286× | Loro |
| `crdt` | Delivery p95 | 19.9 µs | 21.5 µs | 1.09 ms | 1.09 ms | 0.0182× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 334 ms | 338 ms | 9.12 s | 9.21 s | 0.0366× | Loro |
| `notebook` | Operation p50 | 14.2 µs | 14.4 µs | 324 µs | 325 µs | 0.044× | Loro |
| `notebook` | Operation p95 | 17.8 µs | 18.1 µs | 580 µs | 582 µs | 0.0307× | Loro |
| `notebook` | Delivery p50 | 17.7 µs | 18 µs | 587 µs | 588 µs | 0.0302× | Loro |
| `notebook` | Delivery p95 | 21.5 µs | 22 µs | 1.1 ms | 1.1 ms | 0.0196× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 2.88 s | 2.93 s | 13.5 s | 13.6 s | 0.214× | Loro |
| `wire` | Operation p50 | 24.9 µs | 25 µs | 340 µs | 340 µs | 0.0732× | Loro |
| `wire` | Operation p95 | 30.6 µs | 31.3 µs | 595 µs | 596 µs | 0.0514× | Loro |
| `wire` | Delivery p50 | 257 µs | 259 µs | 1.01 ms | 1.02 ms | 0.254× | Loro |
| `wire` | Delivery p95 | 286 µs | 300 µs | 1.53 ms | 1.54 ms | 0.187× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 24.6 ms | 24.9 ms | 211 ms | 214 ms | 0.116× | Loro |
| `crdt` | Delivery p50 | 73.6 µs | 75.6 µs | 613 µs | 636 µs | 0.12× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 44.9 ms | 45.3 ms | 249 ms | 252 ms | 0.181× | Loro |
| `notebook` | Delivery p50 | 74.5 µs | 76.8 µs | 618 µs | 632 µs | 0.121× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 56.5 ms | 56.8 ms | 263 ms | 264 ms | 0.215× | Loro |
| `wire` | Delivery p50 | 381 µs | 385 µs | 1.12 ms | 1.15 ms | 0.34× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 5.64 ms | 5.68 ms | 1.47 ms | 1.51 ms | 3.83× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 5.71 ms | 5.84 ms | 1.49 ms | 1.52 ms | 3.83× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 7.75 ms | 7.79 ms | 3.41 ms | 3.43 ms | 2.27× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
