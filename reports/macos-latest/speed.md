# Speed, single consumer: macos-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `6710fe9`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `6710fe9` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 7 min 54 s |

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
| `crdt` | Load time | 2.47 ms | 5.29 ms | 3.57 ms | 11.5 ms | 1.45× |  |
| `crdt` | Join time | 1.2 ms | 1.35 ms | 1.96 ms | 3.5 ms | 1.63× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 209 µs | 296 µs | 3.42 ms | 5.4 ms | 16.4× | Yjs |
| `crdt` | Decode time | 521 µs | 950 µs | 314 µs | 761 µs | 0.602× |  |
| `notebook` | Load time | 5.79 ms | 10.2 ms | 11 ms | 16.2 ms | 1.89× |  |
| `notebook` | Join time | 1.93 ms | 4.72 ms | 5.07 ms | 9.36 ms | 2.63× |  |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 210 µs | 484 µs | 2.94 ms | 12.4 ms | 14× | Yjs |
| `notebook` | Decode time | 760 µs | 5.39 ms | 342 µs | 906 µs | 0.45× |  |
| `wire` | Load time | 3.81 ms | 10.5 ms | 6.66 ms | 15.7 ms | 1.75× |  |
| `wire` | Join time | 4.15 ms | 7.51 ms | 5.2 ms | 10.2 ms | 1.25× |  |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 266 µs | 876 µs | 2.21 ms | 7.25 ms | 8.29× | Yjs |
| `wire` | Decode time | 1.11 ms | 1.71 ms | 202 µs | 884 µs | 0.182× |  |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 44.9 ms | 55.3 ms | 44 ms | 49.7 ms | 0.981× |  |
| `crdt` | Join time | 12.6 ms | 13.7 ms | 32.9 ms | 36.7 ms | 2.61× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 3.18 ms | 3.43 ms | 18.9 ms | 27.7 ms | 5.94× | Yjs |
| `crdt` | Decode time | 3.66 ms | 10.3 ms | 1.69 ms | 2.12 ms | 0.462× | Loro |
| `crdt` | Peak memory | 129 MiB | 129 MiB | 215 MiB | 215 MiB | 1.67× | Yjs |
| `notebook` | Load time | 47 ms | 53.6 ms | 40.3 ms | 46.4 ms | 0.857× |  |
| `notebook` | Join time | 9.81 ms | 11.8 ms | 20.3 ms | 30.5 ms | 2.07× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 2.82 ms | 3.82 ms | 17.4 ms | 26.7 ms | 6.17× | Yjs |
| `notebook` | Decode time | 6.7 ms | 17 ms | 1.39 ms | 1.65 ms | 0.207× | Loro |
| `notebook` | Peak memory | 196 MiB | 196 MiB | 276 MiB | 276 MiB | 1.41× | Yjs |
| `wire` | Load time | 38.8 ms | 60.8 ms | 36.7 ms | 42.2 ms | 0.946× |  |
| `wire` | Join time | 12.1 ms | 31.1 ms | 27.2 ms | 45.9 ms | 2.25× |  |
| `wire` | Join bytes | 1005 KiB | 1.96 MiB | 1.85 MiB | 1.85 MiB | 1.89× |  |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 1.85 ms | 2.69 ms | 21 ms | 26 ms | 11.3× | Yjs |
| `wire` | Decode time | 5.51 ms | 8.1 ms | 1.3 ms | 2.43 ms | 0.235× | Loro |
| `wire` | Peak memory | 213 MiB | 213 MiB | 246 MiB | 246 MiB | 1.15× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 9.29 µs | 9.42 µs | 2.92 µs | 3.33 µs | 0.314× | Loro |
| `crdt` | Operation p95 | 12.8 µs | 24.1 µs | 9.25 µs | 12.2 µs | 0.725× |  |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 9.21 µs | 9.33 µs | 10.8 µs | 12.6 µs | 1.17× | Yjs |
| `crdt` | Delivery p95 | 13.4 µs | 19.1 µs | 35.2 µs | 45.2 µs | 2.63× |  |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 9.83 µs | 10.6 µs | 3.71 µs | 4.54 µs | 0.377× | Loro |
| `notebook` | Operation p95 | 29.1 µs | 52.2 µs | 6.75 µs | 19.8 µs | 0.232× |  |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 10.3 µs | 11.2 µs | 11.3 µs | 13.3 µs | 1.1× |  |
| `notebook` | Delivery p95 | 30.3 µs | 45.8 µs | 17.5 µs | 48.2 µs | 0.577× |  |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 12.2 µs | 12.5 µs | 8.88 µs | 15.5 µs | 0.729× |  |
| `wire` | Operation p95 | 42.1 µs | 46.5 µs | 41.6 µs | 48.8 µs | 0.988× |  |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 432 µs | 445 µs | 370 µs | 603 µs | 0.855× |  |
| `wire` | Delivery p95 | 1.34 ms | 1.45 ms | 942 µs | 1.01 ms | 0.704× | Loro |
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
| `crdt` | Measured time | 4.6 ms | 5.56 ms | 2.2 ms | 3 ms | 0.478× | Loro |
| `crdt` | Operation p50 | 78.6 µs | 80.8 µs | 21.9 µs | 27 µs | 0.278× | Loro |
| `crdt` | Operation p95 | 99 µs | 153 µs | 83.8 µs | 163 µs | 0.846× |  |
| `crdt` | Delivery p50 | 9.12 µs | 9.54 µs | 10 µs | 12.2 µs | 1.1× |  |
| `crdt` | Delivery p95 | 12 µs | 57.8 µs | 32.1 µs | 84 µs | 2.67× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 5.91 ms | 8.41 ms | 2.16 ms | 3.26 ms | 0.366× | Loro |
| `notebook` | Operation p50 | 89.5 µs | 92 µs | 30 µs | 31.8 µs | 0.335× | Loro |
| `notebook` | Operation p95 | 227 µs | 359 µs | 50.9 µs | 121 µs | 0.224× | Loro |
| `notebook` | Delivery p50 | 12 µs | 14.5 µs | 9.92 µs | 11.2 µs | 0.829× | Loro |
| `notebook` | Delivery p95 | 25.2 µs | 72.7 µs | 19.8 µs | 60.9 µs | 0.785× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 31.2 ms | 40.4 ms | 16.8 ms | 36.2 ms | 0.54× |  |
| `wire` | Operation p50 | 99.4 µs | 106 µs | 32.5 µs | 59.4 µs | 0.327× | Loro |
| `wire` | Operation p95 | 213 µs | 291 µs | 60.2 µs | 138 µs | 0.283× |  |
| `wire` | Delivery p50 | 415 µs | 554 µs | 290 µs | 651 µs | 0.699× |  |
| `wire` | Delivery p95 | 1.13 ms | 1.58 ms | 389 µs | 1.06 ms | 0.344× |  |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 43.5 µs | 52.9 µs | 92.2 µs | 105 µs | 2.12× | Yjs |
| `crdt` | Operation p95 | 75.7 µs | 124 µs | 172 µs | 260 µs | 2.28× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 56.4 µs | 61.3 µs | 85.5 µs | 97.4 µs | 1.51× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 60 µs | 61.1 µs | 111 µs | 114 µs | 1.85× | Yjs |
| `notebook` | Operation p95 | 171 µs | 271 µs | 207 µs | 292 µs | 1.21× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 65.6 µs | 70.4 µs | 88 µs | 95.7 µs | 1.34× | Yjs |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 65.4 µs | 78.8 µs | 111 µs | 134 µs | 1.69× | Yjs |
| `wire` | Operation p95 | 179 µs | 196 µs | 257 µs | 279 µs | 1.44× |  |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 1.28 ms | 1.45 ms | 842 µs | 1.12 ms | 0.658× |  |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 14 µs | 14.6 µs | 20 µs | 20.9 µs | 1.43× | Yjs |
| `crdt` | Operation p95 | 50.5 µs | 67.7 µs | 58.6 µs | 103 µs | 1.16× |  |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 10.1 µs | 10.7 µs | 33.3 µs | 35.6 µs | 3.3× | Yjs |
| `crdt` | Delivery p95 | 40.7 µs | 48 µs | 116 µs | 132 µs | 2.86× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 22.1 µs | 29.5 µs | 33.9 µs | 37.4 µs | 1.53× | Yjs |
| `notebook` | Operation p95 | 36 µs | 95.5 µs | 151 µs | 193 µs | 4.19× |  |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 13.6 µs | 16.4 µs | 32.8 µs | 35.9 µs | 2.42× | Yjs |
| `notebook` | Delivery p95 | 24.5 µs | 62.2 µs | 146 µs | 179 µs | 5.97× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 48.6 µs | 68.9 µs | 86.2 µs | 168 µs | 1.77× | Yjs |
| `wire` | Operation p95 | 245 µs | 258 µs | 341 µs | 369 µs | 1.39× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 617 µs | 983 µs | 695 µs | 946 µs | 1.13× |  |
| `wire` | Delivery p95 | 3.3 ms | 3.52 ms | 1.56 ms | 1.92 ms | 0.472× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.71 µs | 16.1 µs | 4.25 µs | 4.83 µs | 0.634× | Loro |
| `crdt` | Operation p95 | 9.71 µs | 37.9 µs | 19.2 µs | 24.3 µs | 1.98× |  |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 10.4 µs | 28.1 µs | 25.9 µs | 30.1 µs | 2.49× |  |
| `crdt` | Delivery p95 | 14.6 µs | 73.6 µs | 128 µs | 136 µs | 8.74× |  |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 6.62 µs | 7.38 µs | 7.67 µs | 8.04 µs | 1.16× |  |
| `notebook` | Operation p95 | 16.4 µs | 25.8 µs | 30.2 µs | 44.8 µs | 1.84× |  |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 9.88 µs | 11.5 µs | 17.2 µs | 17.8 µs | 1.75× | Yjs |
| `notebook` | Delivery p95 | 22.4 µs | 41.1 µs | 57.2 µs | 129 µs | 2.55× |  |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 15.2 µs | 18.5 µs | 20.4 µs | 30.8 µs | 1.34× |  |
| `wire` | Operation p95 | 76.8 µs | 92.5 µs | 71.7 µs | 79.8 µs | 0.933× |  |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 1.07 ms | 1.15 ms | 577 µs | 641 µs | 0.539× | Loro |
| `wire` | Delivery p95 | 3.86 ms | 4.55 ms | 1.01 ms | 1.07 ms | 0.263× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 22.6 µs | 28.8 µs | 4.04 µs | 4.96 µs | 0.179× | Loro |
| `crdt` | Operation p95 | 31 µs | 87.2 µs | 12.3 µs | 20.7 µs | 0.397× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 11.8 µs | 15.6 µs | 34.4 µs | 41.8 µs | 2.93× | Yjs |
| `crdt` | Delivery p95 | 16.7 µs | 53 µs | 107 µs | 146 µs | 6.44× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 70.9 µs | 73.8 µs | 7.71 µs | 19.2 µs | 0.109× | Loro |
| `notebook` | Operation p95 | 227 µs | 276 µs | 24.2 µs | 30.6 µs | 0.106× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 21.8 µs | 23 µs | 16.2 µs | 46.2 µs | 0.745× |  |
| `notebook` | Delivery p95 | 75.8 µs | 124 µs | 53.8 µs | 71 µs | 0.709× |  |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 127 µs | 145 µs | 18.8 µs | 25.9 µs | 0.148× | Loro |
| `wire` | Operation p95 | 351 µs | 378 µs | 82.2 µs | 85.5 µs | 0.234× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 1.05 ms | 1.26 ms | 454 µs | 699 µs | 0.434× | Loro |
| `wire` | Delivery p95 | 2.27 ms | 2.36 ms | 1.13 ms | 1.39 ms | 0.499× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.64 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 187 ms | 235 ms | 17.9 ms | 23.2 ms | 0.0955× | Loro |
| `crdt` | Operation p50 | 65.4 µs | 73.8 µs | 3.75 µs | 3.79 µs | 0.0574× | Loro |
| `crdt` | Operation p95 | 195 µs | 215 µs | 14 µs | 24 µs | 0.0717× | Loro |
| `crdt` | Delivery p50 | 107 µs | 111 µs | 8.17 µs | 8.25 µs | 0.0767× | Loro |
| `crdt` | Delivery p95 | 297 µs | 346 µs | 29.4 µs | 44.8 µs | 0.0989× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 189 ms | 217 ms | 17.7 ms | 25.2 ms | 0.0935× | Loro |
| `notebook` | Operation p50 | 69.3 µs | 73.6 µs | 5.5 µs | 6.46 µs | 0.0793× | Loro |
| `notebook` | Operation p95 | 159 µs | 235 µs | 18.2 µs | 27.7 µs | 0.114× | Loro |
| `notebook` | Delivery p50 | 107 µs | 112 µs | 8.21 µs | 9.21 µs | 0.077× | Loro |
| `notebook` | Delivery p95 | 223 µs | 340 µs | 18.8 µs | 35 µs | 0.0843× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 843 ms | 1.5 s | 639 ms | 683 ms | 0.758× | Loro |
| `wire` | Operation p50 | 86.5 µs | 107 µs | 35.6 µs | 40.1 µs | 0.411× | Loro |
| `wire` | Operation p95 | 235 µs | 314 µs | 79.8 µs | 92.2 µs | 0.339× | Loro |
| `wire` | Delivery p50 | 612 µs | 1.03 ms | 589 µs | 620 µs | 0.963× |  |
| `wire` | Delivery p95 | 1.43 ms | 2.73 ms | 991 µs | 1.08 ms | 0.693× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 25.4 ms | 26.9 ms | 2.13 ms | 3.35 ms | 0.084× | Loro |
| `crdt` | Delivery p50 | 138 µs | 276 µs | 134 µs | 176 µs | 0.975× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 22 ms | 25.7 ms | 3.87 ms | 8.19 ms | 0.176× | Loro |
| `notebook` | Delivery p50 | 150 µs | 163 µs | 127 µs | 153 µs | 0.846× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 23.1 ms | 28.1 ms | 5.1 ms | 5.18 ms | 0.221× | Loro |
| `wire` | Delivery p50 | 1.18 ms | 2.15 ms | 853 µs | 910 µs | 0.722× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 16.1 s | 16.6 s | 137 ms | 159 ms | 0.00849× | Loro |
| `crdt` | Operation p50 | 508 µs | 529 µs | 3.58 µs | 3.67 µs | 0.00705× | Loro |
| `crdt` | Operation p95 | 1.3 ms | 1.43 ms | 10.1 µs | 12 µs | 0.00781× | Loro |
| `crdt` | Delivery p50 | 984 µs | 1.02 ms | 7.62 µs | 7.75 µs | 0.00775× | Loro |
| `crdt` | Delivery p95 | 2.38 ms | 2.63 ms | 18.1 µs | 27.4 µs | 0.0076× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 14 s | 17.9 s | 142 ms | 151 ms | 0.0101× | Loro |
| `notebook` | Operation p50 | 459 µs | 595 µs | 5.33 µs | 5.38 µs | 0.0116× | Loro |
| `notebook` | Operation p95 | 913 µs | 1.27 ms | 7 µs | 9.29 µs | 0.00766× | Loro |
| `notebook` | Delivery p50 | 884 µs | 1.14 ms | 7.71 µs | 7.79 µs | 0.00872× | Loro |
| `notebook` | Delivery p95 | 1.76 ms | 2.37 ms | 10.4 µs | 12.4 µs | 0.00592× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 20.7 s | 22.3 s | 3.08 s | 4.35 s | 0.148× | Loro |
| `wire` | Operation p50 | 495 µs | 505 µs | 9.25 µs | 12.3 µs | 0.0187× | Loro |
| `wire` | Operation p95 | 910 µs | 1.11 ms | 16.3 µs | 54.7 µs | 0.0179× | Loro |
| `wire` | Delivery p50 | 1.56 ms | 1.65 ms | 275 µs | 340 µs | 0.176× | Loro |
| `wire` | Delivery p95 | 2.87 ms | 3.49 ms | 385 µs | 837 µs | 0.134× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 175 ms | 177 ms | 15.1 ms | 16.6 ms | 0.086× | Loro |
| `crdt` | Delivery p50 | 917 µs | 952 µs | 87.2 µs | 108 µs | 0.0951× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 216 ms | 284 ms | 28.1 ms | 29.8 ms | 0.13× | Loro |
| `notebook` | Delivery p50 | 1.02 ms | 1.28 ms | 105 µs | 113 µs | 0.103× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 217 ms | 230 ms | 38.3 ms | 40 ms | 0.176× | Loro |
| `wire` | Delivery p50 | 1.8 ms | 2 ms | 559 µs | 616 µs | 0.311× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.13 ms | 1.38 ms | 5.76 ms | 7.75 ms | 5.11× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.06 ms | 1.12 ms | 3.87 ms | 6.12 ms | 3.65× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 4.17 ms | 5.29 ms | 5.98 ms | 7.8 ms | 1.43× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.391× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.994× |  |
