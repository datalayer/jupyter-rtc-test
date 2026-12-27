# Speed, single consumer: local

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `03fdb18+dirty`, local run (a laptop under a 5 GiB memory cap, with other work running).

## Environment

| | |
|---|---|
| Platform | `local` |
| Ran on | local run (a laptop under a 5 GiB memory cap, with other work running) |
| Date, commit | 2026-12-27, commit `03fdb18+dirty` |
| OS | Linux-6.8.0-149-generic-x86_64-with-glibc2.35 |
| CPU | AMD Ryzen 7 PRO 7840U w/ Radeon 780M Graphics, 16 logical CPUs, x86_64 |
| Memory | 30.1 GiB (this run was capped at 5.0 GiB) |
| Python | 3.13.11 (CPython) |
| Node.js | 22.23.2 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.10.3, loro-sync 1.1.0 |
| Transport | websockets 17.3 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 3 min 38 s |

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
| `crdt` | Load time | 1.79 ms | 1.82 ms | 2.96 ms | 3.07 ms | 1.65× | Yjs |
| `crdt` | Join time | 567 µs | 632 µs | 2.17 ms | 2.22 ms | 3.82× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 95.8 µs | 106 µs | 1.22 ms | 1.42 ms | 12.7× | Yjs |
| `crdt` | Decode time | 333 µs | 368 µs | 127 µs | 177 µs | 0.381× | Loro |
| `notebook` | Load time | 3.5 ms | 3.67 ms | 5.26 ms | 7.16 ms | 1.5× | Yjs |
| `notebook` | Join time | 1.02 ms | 1.2 ms | 3.37 ms | 4.83 ms | 3.31× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 125 µs | 149 µs | 2.74 ms | 3.22 ms | 21.9× | Yjs |
| `notebook` | Decode time | 715 µs | 999 µs | 134 µs | 154 µs | 0.187× | Loro |
| `wire` | Load time | 3.89 ms | 4 ms | 4.23 ms | 4.8 ms | 1.09× |  |
| `wire` | Join time | 2.33 ms | 2.61 ms | 4.12 ms | 4.69 ms | 1.77× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 181 µs | 244 µs | 2.84 ms | 3.48 ms | 15.7× | Yjs |
| `wire` | Decode time | 760 µs | 873 µs | 161 µs | 180 µs | 0.212× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 19.5 ms | 20.6 ms | 26.8 ms | 28.9 ms | 1.37× | Yjs |
| `crdt` | Join time | 4.72 ms | 4.76 ms | 28.2 ms | 32.9 ms | 5.99× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 809 µs | 1.03 ms | 19.2 ms | 21.1 ms | 23.7× | Yjs |
| `crdt` | Decode time | 2.6 ms | 2.8 ms | 454 µs | 500 µs | 0.175× | Loro |
| `crdt` | Peak memory | 123 MiB | 123 MiB | 333 MiB | 333 MiB | 2.71× | Yjs |
| `notebook` | Load time | 33.3 ms | 36.7 ms | 41.1 ms | 42.4 ms | 1.24× | Yjs |
| `notebook` | Join time | 9.4 ms | 9.53 ms | 35.3 ms | 42.3 ms | 3.76× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 1.88 ms | 1.95 ms | 28.7 ms | 30.2 ms | 15.2× | Yjs |
| `notebook` | Decode time | 6.32 ms | 6.47 ms | 759 µs | 829 µs | 0.12× | Loro |
| `notebook` | Peak memory | 197 MiB | 197 MiB | 376 MiB | 376 MiB | 1.91× | Yjs |
| `wire` | Load time | 32.9 ms | 37.7 ms | 48 ms | 51.8 ms | 1.46× | Yjs |
| `wire` | Join time | 12.1 ms | 19.2 ms | 36.5 ms | 44.6 ms | 3.02× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 2.2 ms | 2.84 ms | 31.9 ms | 41.1 ms | 14.5× | Yjs |
| `wire` | Decode time | 6.25 ms | 7.73 ms | 658 µs | 675 µs | 0.105× | Loro |
| `wire` | Peak memory | 213 MiB | 213 MiB | 300 MiB | 300 MiB | 1.41× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 8.97 µs | 9.07 µs | 6.82 µs | 7.34 µs | 0.761× | Loro |
| `crdt` | Operation p95 | 9.63 µs | 13.8 µs | 11.2 µs | 12.9 µs | 1.16× |  |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 7.4 µs | 7.54 µs | 10.1 µs | 11 µs | 1.36× | Yjs |
| `crdt` | Delivery p95 | 8.4 µs | 11.7 µs | 15.2 µs | 17.7 µs | 1.81× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 8.73 µs | 9.06 µs | 7.49 µs | 7.59 µs | 0.859× | Loro |
| `notebook` | Operation p95 | 12.6 µs | 13.8 µs | 8.26 µs | 12 µs | 0.656× |  |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 7.68 µs | 7.91 µs | 9.81 µs | 10 µs | 1.28× | Yjs |
| `notebook` | Delivery p95 | 11.8 µs | 14.4 µs | 10.6 µs | 13.6 µs | 0.898× |  |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 11 µs | 11.2 µs | 15 µs | 15.1 µs | 1.37× | Yjs |
| `wire` | Operation p95 | 15.6 µs | 20.8 µs | 21.7 µs | 27.5 µs | 1.39× |  |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 193 µs | 200 µs | 109 µs | 111 µs | 0.567× | Loro |
| `wire` | Delivery p95 | 247 µs | 284 µs | 149 µs | 178 µs | 0.605× | Loro |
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
| `crdt` | Measured time | 5 ms | 5.62 ms | 2.31 ms | 2.43 ms | 0.463× | Loro |
| `crdt` | Operation p50 | 91.7 µs | 93.6 µs | 32.8 µs | 34.6 µs | 0.358× | Loro |
| `crdt` | Operation p95 | 99.2 µs | 138 µs | 41.6 µs | 51.2 µs | 0.419× | Loro |
| `crdt` | Delivery p50 | 7.4 µs | 8.45 µs | 10.9 µs | 11 µs | 1.47× | Yjs |
| `crdt` | Delivery p95 | 9.53 µs | 15.7 µs | 15.6 µs | 17.7 µs | 1.64× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 5.26 ms | 5.74 ms | 2.99 ms | 3.25 ms | 0.568× | Loro |
| `notebook` | Operation p50 | 93.7 µs | 97.9 µs | 42.9 µs | 48.6 µs | 0.458× | Loro |
| `notebook` | Operation p95 | 111 µs | 146 µs | 61.4 µs | 69.7 µs | 0.553× | Loro |
| `notebook` | Delivery p50 | 8.65 µs | 8.79 µs | 11.4 µs | 12.3 µs | 1.31× | Yjs |
| `notebook` | Delivery p95 | 14.8 µs | 19.4 µs | 21 µs | 22.8 µs | 1.42× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 19 ms | 19.5 ms | 9.76 ms | 10.2 ms | 0.513× | Loro |
| `wire` | Operation p50 | 102 µs | 108 µs | 53.4 µs | 55 µs | 0.524× | Loro |
| `wire` | Operation p95 | 135 µs | 166 µs | 67.6 µs | 76.6 µs | 0.499× | Loro |
| `wire` | Delivery p50 | 246 µs | 264 µs | 130 µs | 138 µs | 0.529× | Loro |
| `wire` | Delivery p95 | 341 µs | 403 µs | 165 µs | 186 µs | 0.483× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 30 µs | 56.7 µs | 39.8 µs | 46.3 µs | 1.32× |  |
| `crdt` | Operation p95 | 47.6 µs | 215 µs | 74.6 µs | 79.6 µs | 1.57× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 24.4 µs | 40.2 µs | 51.9 µs | 53.5 µs | 2.12× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 24 µs | 24.2 µs | 37.4 µs | 42.6 µs | 1.56× | Yjs |
| `notebook` | Operation p95 | 31.5 µs | 41.9 µs | 64.5 µs | 108 µs | 2.05× | Yjs |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 23.5 µs | 24.2 µs | 48.6 µs | 51.8 µs | 2.07× | Yjs |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 31.2 µs | 46.1 µs | 54.7 µs | 65 µs | 1.75× | Yjs |
| `wire` | Operation p95 | 50.9 µs | 75.2 µs | 65.7 µs | 98.8 µs | 1.29× |  |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 357 µs | 488 µs | 220 µs | 261 µs | 0.615× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 13.4 µs | 13.7 µs | 26.7 µs | 27.1 µs | 1.99× | Yjs |
| `crdt` | Operation p95 | 22.6 µs | 26.1 µs | 45.6 µs | 49.4 µs | 2.02× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 10.7 µs | 10.8 µs | 36.2 µs | 37.2 µs | 3.38× | Yjs |
| `crdt` | Delivery p95 | 18.5 µs | 21.9 µs | 57.1 µs | 60.1 µs | 3.09× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 24.7 µs | 25.3 µs | 33.9 µs | 35.1 µs | 1.37× | Yjs |
| `notebook` | Operation p95 | 35.4 µs | 38.2 µs | 50.5 µs | 63.7 µs | 1.43× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 16.2 µs | 17 µs | 32.5 µs | 34 µs | 2.01× | Yjs |
| `notebook` | Delivery p95 | 24.9 µs | 27 µs | 49.1 µs | 59.7 µs | 1.97× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.5 KiB | 54.5 KiB | 1.1× |  |
| `wire` | Operation p50 | 41.3 µs | 59.3 µs | 64.4 µs | 109 µs | 1.56× |  |
| `wire` | Operation p95 | 64.4 µs | 97.2 µs | 96.7 µs | 174 µs | 1.5× |  |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 288 µs | 405 µs | 229 µs | 382 µs | 0.794× |  |
| `wire` | Delivery p95 | 464 µs | 652 µs | 338 µs | 587 µs | 0.729× |  |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.72 µs | 7.62 µs | 9.34 µs | 11.8 µs | 1.39× | Yjs |
| `crdt` | Operation p95 | 11.7 µs | 16.3 µs | 22.5 µs | 23.6 µs | 1.93× |  |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 10.6 µs | 11.4 µs | 19.3 µs | 23.5 µs | 1.82× | Yjs |
| `crdt` | Delivery p95 | 18.3 µs | 22.9 µs | 39 µs | 45.5 µs | 2.13× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 5.56 µs | 5.75 µs | 19.1 µs | 20.2 µs | 3.43× | Yjs |
| `notebook` | Operation p95 | 9.23 µs | 9.75 µs | 32.6 µs | 34.1 µs | 3.53× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 10.2 µs | 10.5 µs | 12 µs | 13.2 µs | 1.18× | Yjs |
| `notebook` | Delivery p95 | 17 µs | 18.2 µs | 23.2 µs | 24.8 µs | 1.37× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 11.1 µs | 11.7 µs | 26.6 µs | 26.9 µs | 2.4× | Yjs |
| `wire` | Operation p95 | 20.5 µs | 22.7 µs | 37.4 µs | 43.1 µs | 1.83× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 598 µs | 627 µs | 116 µs | 117 µs | 0.193× | Loro |
| `wire` | Delivery p95 | 876 µs | 925 µs | 156 µs | 163 µs | 0.178× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 24.9 µs | 25.6 µs | 7.47 µs | 7.71 µs | 0.3× | Loro |
| `crdt` | Operation p95 | 34 µs | 36.5 µs | 11.6 µs | 15 µs | 0.342× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 11.2 µs | 11.3 µs | 28.1 µs | 28.8 µs | 2.51× | Yjs |
| `crdt` | Delivery p95 | 16 µs | 17.3 µs | 38.4 µs | 41.4 µs | 2.4× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 63.2 µs | 65.3 µs | 11.7 µs | 12.5 µs | 0.186× | Loro |
| `notebook` | Operation p95 | 80.7 µs | 85.2 µs | 17.1 µs | 20.6 µs | 0.212× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 22.1 µs | 23.3 µs | 10 µs | 10.7 µs | 0.452× | Loro |
| `notebook` | Delivery p95 | 34.6 µs | 35.6 µs | 14.3 µs | 16.5 µs | 0.414× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 104 µs | 113 µs | 23.7 µs | 24.4 µs | 0.228× | Loro |
| `wire` | Operation p95 | 152 µs | 188 µs | 36.4 µs | 38.8 µs | 0.239× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 525 µs | 576 µs | 129 µs | 133 µs | 0.246× | Loro |
| `wire` | Delivery p95 | 907 µs | 1.1 ms | 170 µs | 178 µs | 0.187× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.63 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 68.6 ms | 82.2 ms | 28.2 ms | 28.7 ms | 0.411× | Loro |
| `crdt` | Operation p50 | 31.2 µs | 34.4 µs | 10.6 µs | 10.7 µs | 0.341× | Loro |
| `crdt` | Operation p95 | 45.2 µs | 60.7 µs | 18 µs | 19.3 µs | 0.399× | Loro |
| `crdt` | Delivery p50 | 38.5 µs | 41.5 µs | 15.2 µs | 15.5 µs | 0.394× | Loro |
| `crdt` | Delivery p95 | 65.3 µs | 78.1 µs | 27.5 µs | 28.4 µs | 0.422× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 72.1 ms | 72.8 ms | 31 ms | 33.1 ms | 0.43× | Loro |
| `notebook` | Operation p50 | 33.7 µs | 34.4 µs | 13 µs | 13.1 µs | 0.385× | Loro |
| `notebook` | Operation p95 | 47 µs | 47.4 µs | 21.8 µs | 29.1 µs | 0.465× | Loro |
| `notebook` | Delivery p50 | 38.7 µs | 39.6 µs | 15.5 µs | 15.6 µs | 0.4× | Loro |
| `notebook` | Delivery p95 | 65 µs | 66 µs | 27.7 µs | 30.4 µs | 0.426× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 289 ms | 289 ms | 154 ms | 171 ms | 0.532× | Loro |
| `wire` | Operation p50 | 42.3 µs | 42.9 µs | 24.3 µs | 27.3 µs | 0.575× | Loro |
| `wire` | Operation p95 | 57.5 µs | 57.9 µs | 39.6 µs | 43.3 µs | 0.688× | Loro |
| `wire` | Delivery p50 | 246 µs | 248 µs | 122 µs | 137 µs | 0.497× | Loro |
| `wire` | Delivery p95 | 296 µs | 301 µs | 164 µs | 187 µs | 0.555× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 12.7 ms | 14.6 ms | 2.85 ms | 3.64 ms | 0.225× | Loro |
| `crdt` | Delivery p50 | 95.1 µs | 122 µs | 190 µs | 208 µs | 1.99× | Yjs |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 14.8 ms | 15.4 ms | 4.51 ms | 4.56 ms | 0.305× | Loro |
| `notebook` | Delivery p50 | 84.3 µs | 128 µs | 206 µs | 211 µs | 2.44× | Yjs |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 15.5 ms | 16.3 ms | 4.78 ms | 5.2 ms | 0.309× | Loro |
| `wire` | Delivery p50 | 453 µs | 760 µs | 376 µs | 523 µs | 0.83× |  |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 4.77 s | 5.22 s | 1.1 s | 1.15 s | 0.23× | Loro |
| `crdt` | Operation p50 | 169 µs | 195 µs | 35.4 µs | 37.6 µs | 0.209× | Loro |
| `crdt` | Operation p95 | 299 µs | 317 µs | 80 µs | 84.3 µs | 0.268× | Loro |
| `crdt` | Delivery p50 | 312 µs | 349 µs | 62 µs | 65 µs | 0.199× | Loro |
| `crdt` | Delivery p95 | 569 µs | 604 µs | 150 µs | 157 µs | 0.263× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 4.79 s | 5.67 s | 1.13 s | 1.2 s | 0.236× | Loro |
| `notebook` | Operation p50 | 171 µs | 197 µs | 37.8 µs | 40.6 µs | 0.221× | Loro |
| `notebook` | Operation p95 | 307 µs | 394 µs | 84.8 µs | 89.1 µs | 0.277× | Loro |
| `notebook` | Delivery p50 | 309 µs | 359 µs | 62.2 µs | 65.8 µs | 0.201× | Loro |
| `notebook` | Delivery p95 | 581 µs | 718 µs | 154 µs | 159 µs | 0.264× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 7.25 s | 7.5 s | 2.6 s | 3.25 s | 0.358× | Loro |
| `wire` | Operation p50 | 184 µs | 195 µs | 50.7 µs | 66.1 µs | 0.276× | Loro |
| `wire` | Operation p95 | 318 µs | 322 µs | 94.8 µs | 128 µs | 0.298× | Loro |
| `wire` | Delivery p50 | 545 µs | 599 µs | 182 µs | 242 µs | 0.335× | Loro |
| `wire` | Delivery p95 | 836 µs | 863 µs | 288 µs | 411 µs | 0.345× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 131 ms | 147 ms | 33.9 ms | 36.3 ms | 0.258× | Loro |
| `crdt` | Delivery p50 | 379 µs | 445 µs | 328 µs | 369 µs | 0.866× |  |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 151 ms | 173 ms | 41.9 ms | 42 ms | 0.278× | Loro |
| `notebook` | Delivery p50 | 338 µs | 384 µs | 232 µs | 242 µs | 0.688× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 174 ms | 175 ms | 55 ms | 59.7 ms | 0.317× | Loro |
| `wire` | Delivery p50 | 1.04 ms | 1.17 ms | 653 µs | 703 µs | 0.627× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.26 ms | 1.29 ms | 7.19 ms | 7.54 ms | 5.71× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.49 KiB | 9.49 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.7 KiB | 13.7 KiB | 0.973× |  |
| `notebook` | Catch-up time | 1.22 ms | 1.37 ms | 7.17 ms | 8.54 ms | 5.89× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.49 KiB | 9.49 KiB | 0.47× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.979× |  |
| `wire` | Catch-up time | 2.61 ms | 2.76 ms | 10.8 ms | 14.4 ms | 4.14× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.52 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.7 KiB | 14.7 KiB | 0.999× |  |
