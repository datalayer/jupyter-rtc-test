# Speed, single consumer: windows-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `6710fe9`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `6710fe9` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 5 min 33 s |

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
| `crdt` | Load time | 2.15 ms | 2.36 ms | 3.39 ms | 3.47 ms | 1.58× | Yjs |
| `crdt` | Join time | 784 µs | 925 µs | 3.35 ms | 3.63 ms | 4.28× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 145 µs | 150 µs | 2.2 ms | 2.21 ms | 15.1× | Yjs |
| `crdt` | Decode time | 518 µs | 677 µs | 177 µs | 215 µs | 0.341× | Loro |
| `notebook` | Load time | 5.17 ms | 5.3 ms | 5.41 ms | 5.95 ms | 1.05× |  |
| `notebook` | Join time | 1.54 ms | 1.7 ms | 3.6 ms | 4.33 ms | 2.35× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 191 µs | 280 µs | 2.8 ms | 2.98 ms | 14.7× | Yjs |
| `notebook` | Decode time | 1.02 ms | 1.54 ms | 171 µs | 176 µs | 0.168× | Loro |
| `wire` | Load time | 5.14 ms | 5.5 ms | 5.63 ms | 5.7 ms | 1.1× |  |
| `wire` | Join time | 3.48 ms | 3.64 ms | 5.23 ms | 5.45 ms | 1.5× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 200 µs | 284 µs | 2.83 ms | 2.89 ms | 14.2× | Yjs |
| `wire` | Decode time | 1.01 ms | 1.21 ms | 162 µs | 167 µs | 0.16× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 28.8 ms | 37.5 ms | 33.6 ms | 34.6 ms | 1.17× |  |
| `crdt` | Join time | 8 ms | 8.41 ms | 33.4 ms | 34.9 ms | 4.17× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.95 ms | 2.02 ms | 20.3 ms | 26.1 ms | 10.4× | Yjs |
| `crdt` | Decode time | 5.36 ms | 6.09 ms | 1.63 ms | 1.82 ms | 0.304× | Loro |
| `crdt` | Peak memory | 126 MiB | 126 MiB | 189 MiB | 189 MiB | 1.5× | Yjs |
| `notebook` | Load time | 53.9 ms | 56.2 ms | 55.5 ms | 56.8 ms | 1.03× |  |
| `notebook` | Join time | 13.5 ms | 13.7 ms | 41.3 ms | 43 ms | 3.07× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 2.67 ms | 2.73 ms | 28.3 ms | 31.3 ms | 10.6× | Yjs |
| `notebook` | Decode time | 11 ms | 11.5 ms | 1.84 ms | 2.18 ms | 0.168× | Loro |
| `notebook` | Peak memory | 199 MiB | 199 MiB | 248 MiB | 248 MiB | 1.25× | Yjs |
| `wire` | Load time | 53.3 ms | 58.7 ms | 56.1 ms | 57.8 ms | 1.05× |  |
| `wire` | Join time | 17.7 ms | 19 ms | 41.9 ms | 42.9 ms | 2.37× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 2.64 ms | 2.74 ms | 27.3 ms | 28.4 ms | 10.4× | Yjs |
| `wire` | Decode time | 10.6 ms | 11.2 ms | 1.83 ms | 1.89 ms | 0.173× | Loro |
| `wire` | Peak memory | 213 MiB | 213 MiB | 218 MiB | 218 MiB | 1.02× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 13.3 µs | 13.7 µs | 10.5 µs | 10.9 µs | 0.789× | Loro |
| `crdt` | Operation p95 | 14.6 µs | 15.1 µs | 12.4 µs | 17 µs | 0.849× |  |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 12.3 µs | 12.8 µs | 18.4 µs | 19.2 µs | 1.5× | Yjs |
| `crdt` | Delivery p95 | 14 µs | 14.5 µs | 21.5 µs | 30.5 µs | 1.54× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 14.2 µs | 14.4 µs | 11.2 µs | 11.5 µs | 0.789× | Loro |
| `notebook` | Operation p95 | 16.2 µs | 21.3 µs | 14.2 µs | 18.1 µs | 0.877× |  |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 13.5 µs | 14 µs | 18.1 µs | 19 µs | 1.34× | Yjs |
| `notebook` | Delivery p95 | 16 µs | 19.5 µs | 22.3 µs | 29.2 µs | 1.39× | Yjs |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 17.7 µs | 18.1 µs | 18.9 µs | 19.5 µs | 1.07× |  |
| `wire` | Operation p95 | 25.2 µs | 27.3 µs | 32 µs | 37.4 µs | 1.27× | Yjs |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 372 µs | 374 µs | 206 µs | 208 µs | 0.554× | Loro |
| `wire` | Delivery p95 | 475 µs | 492 µs | 298 µs | 322 µs | 0.627× | Loro |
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
| `crdt` | Measured time | 7.57 ms | 7.74 ms | 3.31 ms | 3.37 ms | 0.438× | Loro |
| `crdt` | Operation p50 | 134 µs | 136 µs | 38.5 µs | 39.1 µs | 0.288× | Loro |
| `crdt` | Operation p95 | 171 µs | 180 µs | 68.9 µs | 83 µs | 0.403× | Loro |
| `crdt` | Delivery p50 | 14.1 µs | 15.2 µs | 21.2 µs | 21.9 µs | 1.5× | Yjs |
| `crdt` | Delivery p95 | 16.7 µs | 18.9 µs | 31.6 µs | 78 µs | 1.89× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 7.85 ms | 10.5 ms | 3.92 ms | 4.03 ms | 0.5× | Loro |
| `notebook` | Operation p50 | 136 µs | 170 µs | 50.1 µs | 50.8 µs | 0.367× | Loro |
| `notebook` | Operation p95 | 171 µs | 262 µs | 78.9 µs | 91.3 µs | 0.461× | Loro |
| `notebook` | Delivery p50 | 15.8 µs | 23.2 µs | 21.1 µs | 22.2 µs | 1.34× |  |
| `notebook` | Delivery p95 | 28.9 µs | 38.3 µs | 32.9 µs | 42.3 µs | 1.14× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 28.2 ms | 29 ms | 15.7 ms | 17.9 ms | 0.556× | Loro |
| `wire` | Operation p50 | 143 µs | 147 µs | 62.3 µs | 67.9 µs | 0.435× | Loro |
| `wire` | Operation p95 | 185 µs | 212 µs | 96.3 µs | 157 µs | 0.521× | Loro |
| `wire` | Delivery p50 | 405 µs | 409 µs | 228 µs | 257 µs | 0.564× | Loro |
| `wire` | Delivery p95 | 496 µs | 522 µs | 334 µs | 454 µs | 0.674× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 30.3 µs | 32.3 µs | 48.3 µs | 51.1 µs | 1.59× | Yjs |
| `crdt` | Operation p95 | 44.6 µs | 62.7 µs | 83 µs | 113 µs | 1.86× | Yjs |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 40 µs | 41.1 µs | 50 µs | 54.1 µs | 1.25× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 31.5 µs | 33.5 µs | 51.1 µs | 62.8 µs | 1.62× | Yjs |
| `notebook` | Operation p95 | 40.9 µs | 49.9 µs | 94.1 µs | 127 µs | 2.3× | Yjs |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 41.1 µs | 42.4 µs | 51.3 µs | 59.3 µs | 1.25× | Yjs |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 36.8 µs | 40.8 µs | 67 µs | 71.3 µs | 1.82× | Yjs |
| `wire` | Operation p95 | 43.2 µs | 64.6 µs | 87.4 µs | 102 µs | 2.02× | Yjs |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 555 µs | 594 µs | 389 µs | 421 µs | 0.701× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 22.5 µs | 22.7 µs | 33.1 µs | 34.1 µs | 1.47× | Yjs |
| `crdt` | Operation p95 | 28.7 µs | 30.6 µs | 55 µs | 72.2 µs | 1.92× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 16.7 µs | 17.4 µs | 45.6 µs | 47.8 µs | 2.73× | Yjs |
| `crdt` | Delivery p95 | 25.6 µs | 29.7 µs | 86.9 µs | 98 µs | 3.39× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 42.8 µs | 43.8 µs | 50.8 µs | 51.8 µs | 1.19× | Yjs |
| `notebook` | Operation p95 | 71.2 µs | 78.7 µs | 94 µs | 96.9 µs | 1.32× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 25.6 µs | 26.4 µs | 46.4 µs | 47.7 µs | 1.81× | Yjs |
| `notebook` | Delivery p95 | 54.9 µs | 75.3 µs | 86.9 µs | 92.3 µs | 1.58× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 68 µs | 71.6 µs | 88.7 µs | 93.6 µs | 1.3× | Yjs |
| `wire` | Operation p95 | 106 µs | 128 µs | 139 µs | 148 µs | 1.31× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 497 µs | 519 µs | 326 µs | 349 µs | 0.657× | Loro |
| `wire` | Delivery p95 | 648 µs | 669 µs | 439 µs | 449 µs | 0.679× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 8.6 µs | 8.8 µs | 12.6 µs | 13.4 µs | 1.47× | Yjs |
| `crdt` | Operation p95 | 10.1 µs | 10.3 µs | 16.3 µs | 21.2 µs | 1.61× | Yjs |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 14.3 µs | 14.6 µs | 30.7 µs | 33.6 µs | 2.15× | Yjs |
| `crdt` | Delivery p95 | 16.1 µs | 16.4 µs | 40.4 µs | 51.5 µs | 2.51× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 8.8 µs | 9 µs | 13.3 µs | 13.7 µs | 1.51× | Yjs |
| `notebook` | Operation p95 | 10.9 µs | 14.5 µs | 17.2 µs | 18.4 µs | 1.58× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 15.2 µs | 15.9 µs | 18.9 µs | 19.2 µs | 1.24× | Yjs |
| `notebook` | Delivery p95 | 18.4 µs | 23.9 µs | 27.9 µs | 30.4 µs | 1.52× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 20.5 µs | 21.2 µs | 22.5 µs | 22.8 µs | 1.1× |  |
| `wire` | Operation p95 | 28.4 µs | 29.6 µs | 36.1 µs | 41.6 µs | 1.27× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 1.06 ms | 1.07 ms | 208 µs | 211 µs | 0.197× | Loro |
| `wire` | Delivery p95 | 1.24 ms | 1.29 ms | 298 µs | 322 µs | 0.241× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 43.4 µs | 44 µs | 10.8 µs | 12.9 µs | 0.249× | Loro |
| `crdt` | Operation p95 | 58.9 µs | 72.6 µs | 14.1 µs | 16.4 µs | 0.239× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 22.5 µs | 23.2 µs | 36.8 µs | 42 µs | 1.64× | Yjs |
| `crdt` | Delivery p95 | 29.8 µs | 34.8 µs | 47.3 µs | 53.4 µs | 1.59× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 102 µs | 105 µs | 14.2 µs | 14.4 µs | 0.139× | Loro |
| `notebook` | Operation p95 | 139 µs | 143 µs | 17.3 µs | 17.6 µs | 0.125× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 31.6 µs | 31.8 µs | 19.5 µs | 19.8 µs | 0.617× | Loro |
| `notebook` | Delivery p95 | 61.6 µs | 68.9 µs | 23 µs | 23.6 µs | 0.373× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 149 µs | 150 µs | 24 µs | 24.9 µs | 0.161× | Loro |
| `wire` | Operation p95 | 216 µs | 222 µs | 37.6 µs | 41.4 µs | 0.174× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 792 µs | 808 µs | 210 µs | 214 µs | 0.265× | Loro |
| `wire` | Delivery p95 | 957 µs | 1.09 ms | 307 µs | 315 µs | 0.321× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.63 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 118 ms | 124 ms | 32 ms | 32.6 ms | 0.272× | Loro |
| `crdt` | Operation p50 | 50.9 µs | 54.9 µs | 11.3 µs | 11.5 µs | 0.222× | Loro |
| `crdt` | Operation p95 | 75.5 µs | 83 µs | 15.6 µs | 17.5 µs | 0.207× | Loro |
| `crdt` | Delivery p50 | 66 µs | 71.5 µs | 18.8 µs | 18.9 µs | 0.285× | Loro |
| `crdt` | Delivery p95 | 115 µs | 115 µs | 23.7 µs | 28.6 µs | 0.206× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 127 ms | 130 ms | 36.2 ms | 37.8 ms | 0.285× | Loro |
| `notebook` | Operation p50 | 56.8 µs | 57 µs | 14.3 µs | 14.7 µs | 0.252× | Loro |
| `notebook` | Operation p95 | 85.3 µs | 109 µs | 20.2 µs | 22.4 µs | 0.237× | Loro |
| `notebook` | Delivery p50 | 68.7 µs | 68.8 µs | 19.3 µs | 19.3 µs | 0.281× | Loro |
| `notebook` | Delivery p95 | 119 µs | 152 µs | 23.5 µs | 29.7 µs | 0.198× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 526 ms | 532 ms | 261 ms | 268 ms | 0.496× | Loro |
| `wire` | Operation p50 | 69.7 µs | 70.1 µs | 26.7 µs | 27.8 µs | 0.383× | Loro |
| `wire` | Operation p95 | 112 µs | 121 µs | 44.2 µs | 47 µs | 0.396× | Loro |
| `wire` | Delivery p50 | 444 µs | 446 µs | 213 µs | 217 µs | 0.479× | Loro |
| `wire` | Delivery p95 | 569 µs | 602 µs | 308 µs | 316 µs | 0.54× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 22.5 ms | 22.9 ms | 2.43 ms | 2.59 ms | 0.108× | Loro |
| `crdt` | Delivery p50 | 110 µs | 125 µs | 96.4 µs | 123 µs | 0.876× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 25.5 ms | 26.2 ms | 4.47 ms | 4.59 ms | 0.175× | Loro |
| `notebook` | Delivery p50 | 128 µs | 137 µs | 107 µs | 119 µs | 0.836× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 27.4 ms | 30.3 ms | 5.48 ms | 6.91 ms | 0.2× | Loro |
| `wire` | Delivery p50 | 910 µs | 931 µs | 583 µs | 704 µs | 0.64× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 8.64 s | 8.76 s | 331 ms | 337 ms | 0.0383× | Loro |
| `crdt` | Operation p50 | 297 µs | 298 µs | 11.8 µs | 11.9 µs | 0.0398× | Loro |
| `crdt` | Operation p95 | 548 µs | 556 µs | 16.3 µs | 17.6 µs | 0.0297× | Loro |
| `crdt` | Delivery p50 | 556 µs | 563 µs | 19.3 µs | 19.7 µs | 0.0347× | Loro |
| `crdt` | Delivery p95 | 1.05 ms | 1.06 ms | 24 µs | 28.6 µs | 0.0228× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 8.81 s | 8.88 s | 355 ms | 364 ms | 0.0403× | Loro |
| `notebook` | Operation p50 | 307 µs | 311 µs | 14.3 µs | 14.6 µs | 0.0466× | Loro |
| `notebook` | Operation p95 | 562 µs | 564 µs | 21.8 µs | 21.8 µs | 0.0388× | Loro |
| `notebook` | Delivery p50 | 562 µs | 575 µs | 18.8 µs | 19.5 µs | 0.0335× | Loro |
| `notebook` | Delivery p95 | 1.07 ms | 1.07 ms | 26 µs | 28.4 µs | 0.0244× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 13.6 s | 13.6 s | 2.77 s | 3.3 s | 0.204× | Loro |
| `wire` | Operation p50 | 327 µs | 328 µs | 31.9 µs | 33.9 µs | 0.0976× | Loro |
| `wire` | Operation p95 | 581 µs | 583 µs | 49.3 µs | 75.1 µs | 0.0849× | Loro |
| `wire` | Delivery p50 | 1.03 ms | 1.04 ms | 224 µs | 236 µs | 0.217× | Loro |
| `wire` | Delivery p95 | 1.58 ms | 1.59 ms | 327 µs | 499 µs | 0.207× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 243 ms | 245 ms | 23.4 ms | 24.1 ms | 0.0961× | Loro |
| `crdt` | Delivery p50 | 644 µs | 694 µs | 108 µs | 112 µs | 0.167× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 277 ms | 287 ms | 44.2 ms | 44.8 ms | 0.159× | Loro |
| `notebook` | Delivery p50 | 674 µs | 783 µs | 117 µs | 125 µs | 0.173× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 305 ms | 314 ms | 66.8 ms | 75.6 ms | 0.219× | Loro |
| `wire` | Delivery p50 | 1.55 ms | 1.61 ms | 636 µs | 666 µs | 0.409× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.75 ms | 1.9 ms | 7.08 ms | 7.32 ms | 4.05× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.73 ms | 1.88 ms | 6.83 ms | 7.03 ms | 3.95× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 4.36 ms | 5.44 ms | 9.65 ms | 9.78 ms | 2.21× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.391× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
