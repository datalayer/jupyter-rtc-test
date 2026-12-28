# Speed, single consumer: ubuntu-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `f0e6d40`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `f0e6d40` |
| OS | Linux-7.0.0-1021-aws-x86_64-with-glibc2.43 |
| CPU | Intel(R) Xeon(R) 6975P-C, 4 logical CPUs, x86_64 |
| Memory | 15.3 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.10.3, loro-sync 2.2.1 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 4 min 1 s |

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
| `crdt` | Load time | 2.39 ms | 2.4 ms | 1.48 ms | 1.97 ms | 1.61× | Yjs |
| `crdt` | Join time | 2.01 ms | 2.03 ms | 478 µs | 500 µs | 4.21× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.21 ms | 1.31 ms | 97.1 µs | 129 µs | 12.5× | Yjs |
| `crdt` | Decode time | 119 µs | 122 µs | 262 µs | 289 µs | 0.454× | Loro |
| `notebook` | Load time | 3.69 ms | 3.76 ms | 3.38 ms | 3.67 ms | 1.09× |  |
| `notebook` | Join time | 2.49 ms | 2.54 ms | 843 µs | 857 µs | 2.96× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.89 ms | 1.91 ms | 124 µs | 134 µs | 15.2× | Yjs |
| `notebook` | Decode time | 92.3 µs | 106 µs | 557 µs | 604 µs | 0.166× | Loro |
| `wire` | Load time | 3.46 ms | 3.51 ms | 3.48 ms | 3.51 ms | 0.992× |  |
| `wire` | Join time | 3.22 ms | 3.29 ms | 1.7 ms | 1.79 ms | 1.9× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 1.95 ms | 2.09 ms | 123 µs | 136 µs | 15.9× | Yjs |
| `wire` | Decode time | 100 µs | 102 µs | 573 µs | 589 µs | 0.175× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 24.5 ms | 25.4 ms | 19.1 ms | 19.6 ms | 1.28× | Yjs |
| `crdt` | Join time | 21 ms | 21.3 ms | 4.51 ms | 4.8 ms | 4.65× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 13.5 ms | 13.6 ms | 954 µs | 1.1 ms | 14.2× | Yjs |
| `crdt` | Decode time | 878 µs | 991 µs | 2.61 ms | 2.95 ms | 0.336× | Loro |
| `crdt` | Peak memory | 333 MiB | 333 MiB | 125 MiB | 125 MiB | 2.67× | Yjs |
| `notebook` | Load time | 36.9 ms | 38.3 ms | 36 ms | 36.1 ms | 1.02× |  |
| `notebook` | Join time | 25.6 ms | 25.8 ms | 8.49 ms | 8.79 ms | 3.02× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 20.5 ms | 21 ms | 1.43 ms | 1.62 ms | 14.3× | Yjs |
| `notebook` | Decode time | 972 µs | 1.04 ms | 6.15 ms | 6.53 ms | 0.158× | Loro |
| `notebook` | Peak memory | 379 MiB | 379 MiB | 196 MiB | 196 MiB | 1.93× | Yjs |
| `wire` | Load time | 37.6 ms | 38.9 ms | 36.2 ms | 36.4 ms | 1.04× |  |
| `wire` | Join time | 24.1 ms | 24.3 ms | 10 ms | 10.3 ms | 2.41× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 22.3 ms | 22.8 ms | 1.28 ms | 1.32 ms | 17.4× | Yjs |
| `wire` | Decode time | 904 µs | 982 µs | 5.59 ms | 5.73 ms | 0.162× | Loro |
| `wire` | Peak memory | 301 MiB | 301 MiB | 211 MiB | 211 MiB | 1.43× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.35 µs | 6.4 µs | 9.38 µs | 9.48 µs | 0.677× | Loro |
| `crdt` | Operation p95 | 7.25 µs | 7.3 µs | 10.5 µs | 10.7 µs | 0.689× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 9.87 µs | 9.91 µs | 8.35 µs | 8.43 µs | 1.18× | Yjs |
| `crdt` | Delivery p95 | 11.1 µs | 11.8 µs | 9.75 µs | 9.84 µs | 1.14× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 7.23 µs | 7.27 µs | 10 µs | 10.1 µs | 0.723× | Loro |
| `notebook` | Operation p95 | 8.03 µs | 8.27 µs | 11.9 µs | 12.1 µs | 0.676× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 9.85 µs | 9.88 µs | 9.39 µs | 9.46 µs | 1.05× |  |
| `notebook` | Delivery p95 | 10.9 µs | 11.1 µs | 11.4 µs | 11.5 µs | 0.958× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 11.4 µs | 11.5 µs | 11.7 µs | 11.8 µs | 0.973× |  |
| `wire` | Operation p95 | 16.9 µs | 17.1 µs | 14.6 µs | 14.8 µs | 1.16× | Yjs |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 106 µs | 107 µs | 188 µs | 189 µs | 0.565× | Loro |
| `wire` | Delivery p95 | 132 µs | 134 µs | 222 µs | 222 µs | 0.597× | Loro |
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
| `crdt` | Measured time | 2.33 ms | 2.41 ms | 5.82 ms | 5.83 ms | 0.401× | Loro |
| `crdt` | Operation p50 | 33.2 µs | 33.4 µs | 104 µs | 105 µs | 0.319× | Loro |
| `crdt` | Operation p95 | 50.3 µs | 52.7 µs | 117 µs | 121 µs | 0.429× | Loro |
| `crdt` | Delivery p50 | 10.8 µs | 11 µs | 9.94 µs | 10 µs | 1.08× |  |
| `crdt` | Delivery p95 | 15.8 µs | 17 µs | 12.6 µs | 13.7 µs | 1.25× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 3.02 ms | 3.05 ms | 5.85 ms | 5.89 ms | 0.517× | Loro |
| `notebook` | Operation p50 | 46.2 µs | 46.5 µs | 103 µs | 105 µs | 0.447× | Loro |
| `notebook` | Operation p95 | 63.1 µs | 64.7 µs | 118 µs | 120 µs | 0.537× | Loro |
| `notebook` | Delivery p50 | 10.8 µs | 10.8 µs | 10.9 µs | 11 µs | 0.985× |  |
| `notebook` | Delivery p95 | 22.2 µs | 25 µs | 15.5 µs | 17 µs | 1.43× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 8.69 ms | 8.82 ms | 15.5 ms | 15.6 ms | 0.562× | Loro |
| `wire` | Operation p50 | 51 µs | 51.3 µs | 107 µs | 108 µs | 0.476× | Loro |
| `wire` | Operation p95 | 74.4 µs | 75.8 µs | 125 µs | 132 µs | 0.594× | Loro |
| `wire` | Delivery p50 | 112 µs | 112 µs | 194 µs | 196 µs | 0.576× | Loro |
| `wire` | Delivery p95 | 166 µs | 170 µs | 229 µs | 238 µs | 0.726× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 37.1 µs | 37.9 µs | 19.4 µs | 19.6 µs | 1.91× | Yjs |
| `crdt` | Operation p95 | 42.8 µs | 51.2 µs | 22.8 µs | 23.3 µs | 1.88× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 49.1 µs | 49.3 µs | 24.2 µs | 24.9 µs | 2.03× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 39.6 µs | 40.3 µs | 20.9 µs | 21 µs | 1.89× | Yjs |
| `notebook` | Operation p95 | 51.1 µs | 63.3 µs | 24.3 µs | 24.7 µs | 2.11× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 48.9 µs | 50 µs | 25.5 µs | 25.6 µs | 1.92× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 50.5 µs | 51.4 µs | 23.4 µs | 23.6 µs | 2.16× | Yjs |
| `wire` | Operation p95 | 57.2 µs | 69.5 µs | 25.8 µs | 27 µs | 2.21× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 199 µs | 210 µs | 265 µs | 271 µs | 0.751× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 19.4 µs | 19.6 µs | 16 µs | 16.5 µs | 1.22× | Yjs |
| `crdt` | Operation p95 | 30 µs | 34.6 µs | 20.9 µs | 22.6 µs | 1.44× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 26.9 µs | 27.1 µs | 11.4 µs | 11.7 µs | 2.36× | Yjs |
| `crdt` | Delivery p95 | 43.3 µs | 47.1 µs | 14.1 µs | 15.9 µs | 3.07× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 31.2 µs | 31.4 µs | 30.4 µs | 30.7 µs | 1.02× |  |
| `notebook` | Operation p95 | 48.1 µs | 52.4 µs | 39.2 µs | 45.4 µs | 1.23× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 27.2 µs | 27.4 µs | 17 µs | 17.1 µs | 1.6× | Yjs |
| `notebook` | Delivery p95 | 42.8 µs | 44.2 µs | 21.1 µs | 26.8 µs | 2.03× | Yjs |
| `notebook` | Document growth | 54.5 KiB | 54.5 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 45.8 µs | 46.3 µs | 46.3 µs | 46.6 µs | 0.989× |  |
| `wire` | Operation p95 | 69.9 µs | 76 µs | 65.1 µs | 69.6 µs | 1.07× |  |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 150 µs | 152 µs | 248 µs | 250 µs | 0.606× | Loro |
| `wire` | Delivery p95 | 194 µs | 196 µs | 299 µs | 303 µs | 0.65× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 7.76 µs | 7.81 µs | 6.2 µs | 6.24 µs | 1.25× | Yjs |
| `crdt` | Operation p95 | 10.6 µs | 11.6 µs | 7.47 µs | 7.59 µs | 1.42× | Yjs |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 15.7 µs | 15.7 µs | 10.2 µs | 10.2 µs | 1.55× | Yjs |
| `crdt` | Delivery p95 | 19.7 µs | 20.1 µs | 11.5 µs | 11.7 µs | 1.71× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 8.88 µs | 8.95 µs | 5.99 µs | 6.09 µs | 1.48× | Yjs |
| `notebook` | Operation p95 | 12.3 µs | 12.5 µs | 7.39 µs | 7.66 µs | 1.67× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 11.2 µs | 11.3 µs | 11.1 µs | 11.4 µs | 1× |  |
| `notebook` | Delivery p95 | 14.4 µs | 15.8 µs | 14.1 µs | 14.7 µs | 1.02× |  |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 13 µs | 13.1 µs | 11.4 µs | 11.5 µs | 1.14× | Yjs |
| `wire` | Operation p95 | 19.5 µs | 21.4 µs | 14.8 µs | 15.3 µs | 1.32× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 110 µs | 110 µs | 289 µs | 297 µs | 0.379× | Loro |
| `wire` | Delivery p95 | 139 µs | 145 µs | 332 µs | 333 µs | 0.419× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.56 µs | 6.58 µs | 30.2 µs | 30.4 µs | 0.217× | Loro |
| `crdt` | Operation p95 | 8.49 µs | 11.2 µs | 36.7 µs | 40.7 µs | 0.232× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 24.6 µs | 24.7 µs | 13.3 µs | 13.3 µs | 1.85× | Yjs |
| `crdt` | Delivery p95 | 29.6 µs | 30.1 µs | 16.1 µs | 16.7 µs | 1.84× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 10 µs | 10.1 µs | 74.6 µs | 75.1 µs | 0.134× | Loro |
| `notebook` | Operation p95 | 12.6 µs | 13.2 µs | 93 µs | 94.5 µs | 0.135× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 10.6 µs | 10.6 µs | 22 µs | 22.1 µs | 0.481× | Loro |
| `notebook` | Delivery p95 | 13.7 µs | 13.9 µs | 27.5 µs | 29.9 µs | 0.497× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 15.4 µs | 15.6 µs | 100 µs | 101 µs | 0.153× | Loro |
| `wire` | Operation p95 | 23.1 µs | 33 µs | 129 µs | 135 µs | 0.179× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 108 µs | 109 µs | 290 µs | 297 µs | 0.372× | Loro |
| `wire` | Delivery p95 | 138 µs | 168 µs | 357 µs | 363 µs | 0.387× | Loro |
| `wire` | Document growth | 2.63 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 28.7 ms | 28.7 ms | 83.7 ms | 84.1 ms | 0.343× | Loro |
| `crdt` | Operation p50 | 10.1 µs | 10.2 µs | 36.1 µs | 36.5 µs | 0.281× | Loro |
| `crdt` | Operation p95 | 17.5 µs | 17.7 µs | 54.9 µs | 55.4 µs | 0.319× | Loro |
| `crdt` | Delivery p50 | 15.9 µs | 16 µs | 47.4 µs | 48 µs | 0.336× | Loro |
| `crdt` | Delivery p95 | 30 µs | 30.3 µs | 84 µs | 84.5 µs | 0.357× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 31 ms | 31.1 ms | 90.5 ms | 90.9 ms | 0.343× | Loro |
| `notebook` | Operation p50 | 12.5 µs | 12.5 µs | 41 µs | 41.3 µs | 0.304× | Loro |
| `notebook` | Operation p95 | 20.2 µs | 20.5 µs | 60 µs | 60.1 µs | 0.337× | Loro |
| `notebook` | Delivery p50 | 15.8 µs | 15.9 µs | 49.1 µs | 49.7 µs | 0.322× | Loro |
| `notebook` | Delivery p95 | 29.6 µs | 29.8 µs | 86 µs | 86.4 µs | 0.345× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 141 ms | 142 ms | 283 ms | 286 ms | 0.498× | Loro |
| `wire` | Operation p50 | 19.2 µs | 19.3 µs | 47.8 µs | 48.1 µs | 0.402× | Loro |
| `wire` | Operation p95 | 30.3 µs | 30.6 µs | 66.8 µs | 69 µs | 0.453× | Loro |
| `wire` | Delivery p50 | 117 µs | 117 µs | 234 µs | 238 µs | 0.498× | Loro |
| `wire` | Delivery p95 | 147 µs | 148 µs | 280 µs | 287 µs | 0.525× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.41 ms | 2.45 ms | 12.5 ms | 12.7 ms | 0.192× | Loro |
| `crdt` | Delivery p50 | 147 µs | 161 µs | 71.5 µs | 72.5 µs | 2.06× | Yjs |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.34 ms | 4.38 ms | 14.6 ms | 15 ms | 0.296× | Loro |
| `notebook` | Delivery p50 | 160 µs | 176 µs | 78.9 µs | 83.5 µs | 2.03× | Yjs |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 4.85 ms | 4.92 ms | 15.6 ms | 16.1 ms | 0.312× | Loro |
| `wire` | Delivery p50 | 419 µs | 438 µs | 479 µs | 491 µs | 0.874× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 1.23 s | 1.23 s | 5.98 s | 5.98 s | 0.206× | Loro |
| `crdt` | Operation p50 | 37.7 µs | 37.9 µs | 209 µs | 213 µs | 0.18× | Loro |
| `crdt` | Operation p95 | 92.9 µs | 93 µs | 380 µs | 385 µs | 0.244× | Loro |
| `crdt` | Delivery p50 | 69.6 µs | 69.9 µs | 391 µs | 392 µs | 0.178× | Loro |
| `crdt` | Delivery p95 | 176 µs | 176 µs | 720 µs | 722 µs | 0.244× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 1.27 s | 1.27 s | 6.09 s | 6.1 s | 0.208× | Loro |
| `notebook` | Operation p50 | 40.6 µs | 40.9 µs | 216 µs | 218 µs | 0.188× | Loro |
| `notebook` | Operation p95 | 97.6 µs | 98 µs | 386 µs | 388 µs | 0.253× | Loro |
| `notebook` | Delivery p50 | 70.2 µs | 70.4 µs | 396 µs | 401 µs | 0.177× | Loro |
| `notebook` | Delivery p95 | 176 µs | 178 µs | 728 µs | 729 µs | 0.242× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 2.55 s | 2.55 s | 8.4 s | 8.45 s | 0.303× | Loro |
| `wire` | Operation p50 | 52.2 µs | 52.5 µs | 222 µs | 223 µs | 0.236× | Loro |
| `wire` | Operation p95 | 114 µs | 115 µs | 393 µs | 395 µs | 0.291× | Loro |
| `wire` | Delivery p50 | 184 µs | 185 µs | 620 µs | 628 µs | 0.296× | Loro |
| `wire` | Delivery p95 | 311 µs | 313 µs | 999 µs | 1.01 ms | 0.312× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 26.8 ms | 27.2 ms | 137 ms | 140 ms | 0.195× | Loro |
| `crdt` | Delivery p50 | 264 µs | 276 µs | 463 µs | 487 µs | 0.57× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 45.9 ms | 46.5 ms | 162 ms | 162 ms | 0.284× | Loro |
| `notebook` | Delivery p50 | 270 µs | 278 µs | 494 µs | 509 µs | 0.546× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 51.5 ms | 52 ms | 174 ms | 175 ms | 0.296× | Loro |
| `wire` | Delivery p50 | 495 µs | 506 µs | 980 µs | 986 µs | 0.505× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 6.91 ms | 6.94 ms | 1.07 ms | 1.09 ms | 6.45× | Yjs |
| `crdt` | Catch-up bytes | 9.49 KiB | 9.49 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.7 KiB | 13.7 KiB | 14 KiB | 14 KiB | 0.973× |  |
| `notebook` | Catch-up time | 6.85 ms | 6.99 ms | 1.09 ms | 1.1 ms | 6.29× | Yjs |
| `notebook` | Catch-up bytes | 9.49 KiB | 9.49 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.979× |  |
| `wire` | Catch-up time | 8.49 ms | 8.54 ms | 2.51 ms | 2.58 ms | 3.39× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.7 KiB | 14.7 KiB | 0.998× |  |
