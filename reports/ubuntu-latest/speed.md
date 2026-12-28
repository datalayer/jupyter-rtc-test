# Speed, single consumer: ubuntu-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `bdffdad`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `bdffdad` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | Intel(R) Xeon(R) 6973P-C, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.10.3, loro-sync 2.2.1 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 3 min 55 s |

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
| `crdt` | Load time | 2.72 ms | 2.89 ms | 1.54 ms | 1.64 ms | 1.76× | Yjs |
| `crdt` | Join time | 2.1 ms | 2.14 ms | 476 µs | 492 µs | 4.41× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.34 ms | 1.47 ms | 109 µs | 115 µs | 12.4× | Yjs |
| `crdt` | Decode time | 145 µs | 168 µs | 281 µs | 313 µs | 0.517× | Loro |
| `notebook` | Load time | 3.95 ms | 4.01 ms | 3.34 ms | 3.44 ms | 1.18× | Yjs |
| `notebook` | Join time | 2.57 ms | 2.58 ms | 865 µs | 922 µs | 2.97× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2 ms | 2.05 ms | 155 µs | 172 µs | 12.9× | Yjs |
| `notebook` | Decode time | 107 µs | 111 µs | 575 µs | 613 µs | 0.187× | Loro |
| `wire` | Load time | 4.11 ms | 4.46 ms | 3.89 ms | 4.26 ms | 1.06× |  |
| `wire` | Join time | 3.6 ms | 3.99 ms | 2.19 ms | 2.3 ms | 1.64× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.12 ms | 2.27 ms | 155 µs | 171 µs | 13.7× | Yjs |
| `wire` | Decode time | 109 µs | 123 µs | 599 µs | 644 µs | 0.182× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 27.4 ms | 28 ms | 19 ms | 19.9 ms | 1.44× | Yjs |
| `crdt` | Join time | 23.7 ms | 26.8 ms | 4.64 ms | 5.02 ms | 5.11× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 19.3 ms | 19.7 ms | 1.13 ms | 1.18 ms | 17× | Yjs |
| `crdt` | Decode time | 1.08 ms | 1.17 ms | 2.74 ms | 2.96 ms | 0.395× | Loro |
| `crdt` | Peak memory | 333 MiB | 333 MiB | 125 MiB | 125 MiB | 2.67× | Yjs |
| `notebook` | Load time | 41 ms | 41.3 ms | 35 ms | 39.3 ms | 1.17× | Yjs |
| `notebook` | Join time | 29.3 ms | 31.2 ms | 9.11 ms | 9.81 ms | 3.22× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 29 ms | 30.8 ms | 1.97 ms | 2.21 ms | 14.7× | Yjs |
| `notebook` | Decode time | 1.02 ms | 1.14 ms | 6.54 ms | 7.64 ms | 0.157× | Loro |
| `notebook` | Peak memory | 379 MiB | 379 MiB | 196 MiB | 196 MiB | 1.93× | Yjs |
| `wire` | Load time | 45.9 ms | 49.1 ms | 36 ms | 42.9 ms | 1.28× |  |
| `wire` | Join time | 33.4 ms | 33.8 ms | 11.4 ms | 12.5 ms | 2.93× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 32.3 ms | 34.7 ms | 1.74 ms | 1.98 ms | 18.5× | Yjs |
| `wire` | Decode time | 1.06 ms | 1.07 ms | 6.12 ms | 6.87 ms | 0.173× | Loro |
| `wire` | Peak memory | 301 MiB | 301 MiB | 211 MiB | 211 MiB | 1.43× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.03 µs | 6.45 µs | 10.4 µs | 10.7 µs | 0.579× | Loro |
| `crdt` | Operation p95 | 7.08 µs | 8.88 µs | 11.3 µs | 13.9 µs | 0.626× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 9.43 µs | 10.1 µs | 9.18 µs | 9.57 µs | 1.03× |  |
| `crdt` | Delivery p95 | 10.8 µs | 12.2 µs | 10.5 µs | 12.1 µs | 1.04× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 6.81 µs | 6.94 µs | 9.66 µs | 9.83 µs | 0.705× | Loro |
| `notebook` | Operation p95 | 8.67 µs | 9.03 µs | 11.6 µs | 12.1 µs | 0.749× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 9.48 µs | 9.72 µs | 8.95 µs | 8.96 µs | 1.06× |  |
| `notebook` | Delivery p95 | 11 µs | 11.3 µs | 11 µs | 12 µs | 1× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 10.1 µs | 11.1 µs | 12.2 µs | 13 µs | 0.825× | Loro |
| `wire` | Operation p95 | 15.9 µs | 47.6 µs | 15.2 µs | 18 µs | 1.05× |  |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 99.5 µs | 104 µs | 200 µs | 206 µs | 0.497× | Loro |
| `wire` | Delivery p95 | 125 µs | 287 µs | 234 µs | 256 µs | 0.537× |  |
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
| `crdt` | Measured time | 2.22 ms | 2.42 ms | 5.8 ms | 6.38 ms | 0.383× | Loro |
| `crdt` | Operation p50 | 31.2 µs | 31.7 µs | 101 µs | 111 µs | 0.309× | Loro |
| `crdt` | Operation p95 | 45.4 µs | 50.5 µs | 125 µs | 140 µs | 0.363× | Loro |
| `crdt` | Delivery p50 | 10.3 µs | 10.6 µs | 9.87 µs | 11.4 µs | 1.04× |  |
| `crdt` | Delivery p95 | 15.1 µs | 21.6 µs | 15.7 µs | 18.4 µs | 0.962× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.9 ms | 3.25 ms | 5.59 ms | 6.24 ms | 0.519× | Loro |
| `notebook` | Operation p50 | 43.9 µs | 50 µs | 99.6 µs | 111 µs | 0.441× | Loro |
| `notebook` | Operation p95 | 58.6 µs | 63.7 µs | 111 µs | 125 µs | 0.529× | Loro |
| `notebook` | Delivery p50 | 10.3 µs | 11.6 µs | 10.4 µs | 11.7 µs | 0.99× |  |
| `notebook` | Delivery p95 | 14.7 µs | 17.6 µs | 13.2 µs | 17 µs | 1.12× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 8.48 ms | 8.94 ms | 15.3 ms | 15.5 ms | 0.552× | Loro |
| `wire` | Operation p50 | 51.8 µs | 53.7 µs | 104 µs | 109 µs | 0.5× | Loro |
| `wire` | Operation p95 | 73.4 µs | 77.1 µs | 124 µs | 129 µs | 0.593× | Loro |
| `wire` | Delivery p50 | 110 µs | 117 µs | 192 µs | 196 µs | 0.573× | Loro |
| `wire` | Delivery p95 | 153 µs | 167 µs | 235 µs | 245 µs | 0.652× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 42.2 µs | 42.8 µs | 21.7 µs | 22.4 µs | 1.94× | Yjs |
| `crdt` | Operation p95 | 58.6 µs | 71.1 µs | 27.3 µs | 30.7 µs | 2.15× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 54 µs | 58 µs | 26.7 µs | 29.7 µs | 2.02× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 39.3 µs | 41.6 µs | 20.4 µs | 21.1 µs | 1.92× | Yjs |
| `notebook` | Operation p95 | 64 µs | 74.9 µs | 25.8 µs | 27.2 µs | 2.48× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 48.1 µs | 49.6 µs | 25.7 µs | 26.9 µs | 1.88× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 48.1 µs | 49.8 µs | 22.8 µs | 24.1 µs | 2.11× | Yjs |
| `wire` | Operation p95 | 59.3 µs | 67.8 µs | 26.8 µs | 31 µs | 2.21× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 183 µs | 194 µs | 268 µs | 278 µs | 0.681× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 18.9 µs | 19.6 µs | 16 µs | 16.5 µs | 1.18× | Yjs |
| `crdt` | Operation p95 | 31.3 µs | 32.4 µs | 20.8 µs | 22 µs | 1.51× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 26.6 µs | 27.7 µs | 11.2 µs | 11.6 µs | 2.37× | Yjs |
| `crdt` | Delivery p95 | 43.1 µs | 43.6 µs | 14.8 µs | 17 µs | 2.92× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 30.4 µs | 32.6 µs | 29.7 µs | 31.5 µs | 1.03× |  |
| `notebook` | Operation p95 | 48.5 µs | 50.8 µs | 39.6 µs | 43.5 µs | 1.22× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 27.2 µs | 28.7 µs | 16.8 µs | 17.7 µs | 1.62× | Yjs |
| `notebook` | Delivery p95 | 44.1 µs | 46.4 µs | 22.2 µs | 26.2 µs | 1.98× | Yjs |
| `notebook` | Document growth | 54.5 KiB | 54.5 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 46.4 µs | 46.7 µs | 46.7 µs | 49.3 µs | 0.993× |  |
| `wire` | Operation p95 | 71.3 µs | 72.3 µs | 62 µs | 65.2 µs | 1.15× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 149 µs | 150 µs | 246 µs | 260 µs | 0.605× | Loro |
| `wire` | Delivery p95 | 191 µs | 192 µs | 298 µs | 329 µs | 0.642× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 7.42 µs | 7.45 µs | 6.01 µs | 6.46 µs | 1.24× | Yjs |
| `crdt` | Operation p95 | 9.96 µs | 11.9 µs | 7.66 µs | 8.34 µs | 1.3× | Yjs |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 15 µs | 15 µs | 10.5 µs | 10.8 µs | 1.43× | Yjs |
| `crdt` | Delivery p95 | 18.5 µs | 19.8 µs | 12.7 µs | 14.5 µs | 1.45× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 8.67 µs | 8.75 µs | 5.75 µs | 5.83 µs | 1.51× | Yjs |
| `notebook` | Operation p95 | 12.2 µs | 14.1 µs | 7.29 µs | 7.45 µs | 1.67× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 11 µs | 11 µs | 10.8 µs | 10.9 µs | 1.02× |  |
| `notebook` | Delivery p95 | 14.6 µs | 17.3 µs | 13.2 µs | 14.6 µs | 1.11× |  |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 12.9 µs | 13.2 µs | 11.1 µs | 11.2 µs | 1.16× | Yjs |
| `wire` | Operation p95 | 19.2 µs | 21.7 µs | 13.8 µs | 14.4 µs | 1.4× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 105 µs | 106 µs | 271 µs | 273 µs | 0.389× | Loro |
| `wire` | Delivery p95 | 129 µs | 133 µs | 307 µs | 309 µs | 0.422× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.95 µs | 7.74 µs | 28.6 µs | 30.2 µs | 0.243× | Loro |
| `crdt` | Operation p95 | 12.2 µs | 15 µs | 33.4 µs | 35 µs | 0.366× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 25.6 µs | 28.1 µs | 12.6 µs | 13.3 µs | 2.03× | Yjs |
| `crdt` | Delivery p95 | 37.8 µs | 42.4 µs | 14.9 µs | 16.4 µs | 2.54× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 9.48 µs | 10.2 µs | 80.9 µs | 81.5 µs | 0.117× | Loro |
| `notebook` | Operation p95 | 11.8 µs | 15.9 µs | 97.2 µs | 99.3 µs | 0.122× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 10.1 µs | 10.9 µs | 24 µs | 24.4 µs | 0.42× | Loro |
| `notebook` | Delivery p95 | 13.5 µs | 14.6 µs | 31.6 µs | 34.5 µs | 0.426× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 14.3 µs | 14.5 µs | 100 µs | 111 µs | 0.143× | Loro |
| `wire` | Operation p95 | 21.4 µs | 21.5 µs | 123 µs | 138 µs | 0.175× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 103 µs | 104 µs | 300 µs | 329 µs | 0.344× | Loro |
| `wire` | Delivery p95 | 128 µs | 129 µs | 343 µs | 414 µs | 0.372× | Loro |
| `wire` | Document growth | 2.63 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 27.3 ms | 27.5 ms | 79.6 ms | 80.8 ms | 0.343× | Loro |
| `crdt` | Operation p50 | 9.55 µs | 9.69 µs | 34.7 µs | 34.8 µs | 0.276× | Loro |
| `crdt` | Operation p95 | 16.5 µs | 16.6 µs | 52.3 µs | 52.7 µs | 0.315× | Loro |
| `crdt` | Delivery p50 | 15 µs | 15.2 µs | 44.7 µs | 45.2 µs | 0.335× | Loro |
| `crdt` | Delivery p95 | 27.9 µs | 28.2 µs | 79.6 µs | 80 µs | 0.351× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 36.5 ms | 39.8 ms | 86.3 ms | 90.8 ms | 0.423× | Loro |
| `notebook` | Operation p50 | 14.7 µs | 18.6 µs | 38.9 µs | 43 µs | 0.377× | Loro |
| `notebook` | Operation p95 | 25.6 µs | 27.1 µs | 57.2 µs | 57.8 µs | 0.447× | Loro |
| `notebook` | Delivery p50 | 18.3 µs | 20 µs | 47 µs | 51 µs | 0.389× | Loro |
| `notebook` | Delivery p95 | 32.8 µs | 33.9 µs | 81 µs | 82.4 µs | 0.405× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 133 ms | 134 ms | 274 ms | 308 ms | 0.484× | Loro |
| `wire` | Operation p50 | 17.9 µs | 18 µs | 45.5 µs | 51.3 µs | 0.394× | Loro |
| `wire` | Operation p95 | 27.5 µs | 28.2 µs | 64.2 µs | 71.7 µs | 0.428× | Loro |
| `wire` | Delivery p50 | 110 µs | 111 µs | 226 µs | 255 µs | 0.488× | Loro |
| `wire` | Delivery p95 | 134 µs | 136 µs | 275 µs | 308 µs | 0.489× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.38 ms | 2.69 ms | 12.6 ms | 12.8 ms | 0.189× | Loro |
| `crdt` | Delivery p50 | 160 µs | 173 µs | 74.3 µs | 78.9 µs | 2.15× | Yjs |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.78 ms | 4.89 ms | 16.5 ms | 17.8 ms | 0.29× | Loro |
| `notebook` | Delivery p50 | 186 µs | 198 µs | 85.8 µs | 104 µs | 2.17× | Yjs |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 4.71 ms | 4.78 ms | 15.6 ms | 15.9 ms | 0.302× | Loro |
| `wire` | Delivery p50 | 410 µs | 422 µs | 518 µs | 544 µs | 0.79× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 1.16 s | 1.18 s | 5.75 s | 5.81 s | 0.201× | Loro |
| `crdt` | Operation p50 | 34.9 µs | 35.8 µs | 202 µs | 212 µs | 0.172× | Loro |
| `crdt` | Operation p95 | 89.1 µs | 98.5 µs | 365 µs | 380 µs | 0.244× | Loro |
| `crdt` | Delivery p50 | 64.9 µs | 66.5 µs | 376 µs | 394 µs | 0.173× | Loro |
| `crdt` | Delivery p95 | 167 µs | 187 µs | 675 µs | 697 µs | 0.248× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 1.28 s | 1.33 s | 5.75 s | 6.13 s | 0.223× | Loro |
| `notebook` | Operation p50 | 41.5 µs | 41.7 µs | 201 µs | 229 µs | 0.207× | Loro |
| `notebook` | Operation p95 | 101 µs | 105 µs | 367 µs | 414 µs | 0.275× | Loro |
| `notebook` | Delivery p50 | 70.7 µs | 71.7 µs | 369 µs | 414 µs | 0.192× | Loro |
| `notebook` | Delivery p95 | 179 µs | 190 µs | 691 µs | 778 µs | 0.259× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 2.41 s | 2.48 s | 8.05 s | 8.29 s | 0.3× | Loro |
| `wire` | Operation p50 | 48.6 µs | 50.5 µs | 210 µs | 237 µs | 0.232× | Loro |
| `wire` | Operation p95 | 106 µs | 117 µs | 374 µs | 378 µs | 0.283× | Loro |
| `wire` | Delivery p50 | 172 µs | 176 µs | 581 µs | 668 µs | 0.295× | Loro |
| `wire` | Delivery p95 | 289 µs | 323 µs | 949 µs | 963 µs | 0.305× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 27.3 ms | 28 ms | 136 ms | 138 ms | 0.201× | Loro |
| `crdt` | Delivery p50 | 264 µs | 268 µs | 466 µs | 485 µs | 0.566× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 44.5 ms | 44.7 ms | 161 ms | 176 ms | 0.277× | Loro |
| `notebook` | Delivery p50 | 259 µs | 268 µs | 529 µs | 557 µs | 0.49× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 49.1 ms | 51.8 ms | 169 ms | 173 ms | 0.29× | Loro |
| `wire` | Delivery p50 | 488 µs | 502 µs | 958 µs | 1.03 ms | 0.509× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 6.46 ms | 6.5 ms | 1.02 ms | 1.04 ms | 6.34× | Yjs |
| `crdt` | Catch-up bytes | 9.49 KiB | 9.49 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.7 KiB | 13.7 KiB | 14 KiB | 14 KiB | 0.973× |  |
| `notebook` | Catch-up time | 6.4 ms | 6.67 ms | 1.03 ms | 1.04 ms | 6.23× | Yjs |
| `notebook` | Catch-up bytes | 9.49 KiB | 9.49 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.979× |  |
| `wire` | Catch-up time | 8.05 ms | 8.2 ms | 2.36 ms | 3.1 ms | 3.41× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.52 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.7 KiB | 14.7 KiB | 0.998× |  |
