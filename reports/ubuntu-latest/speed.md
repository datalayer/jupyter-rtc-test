# Speed, single consumer: ubuntu-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `18c974e`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `18c974e` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | Intel(R) Xeon(R) 6973P-C, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 3 min 34 s |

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
| `crdt` | Load time | 2.19 ms | 2.27 ms | 1.52 ms | 1.54 ms | 1.44× | Yjs |
| `crdt` | Join time | 1.34 ms | 1.35 ms | 454 µs | 466 µs | 2.95× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 178 KiB | 178 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.19 ms | 1.25 ms | 92.9 µs | 107 µs | 12.8× | Yjs |
| `crdt` | Decode time | 162 µs | 183 µs | 273 µs | 277 µs | 0.591× | Loro |
| `notebook` | Load time | 3.67 ms | 3.79 ms | 3.21 ms | 3.4 ms | 1.14× | Yjs |
| `notebook` | Join time | 1.91 ms | 1.93 ms | 837 µs | 871 µs | 2.29× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.57 ms | 1.6 ms | 143 µs | 145 µs | 11× | Yjs |
| `notebook` | Decode time | 167 µs | 196 µs | 568 µs | 584 µs | 0.294× | Loro |
| `wire` | Load time | 3.8 ms | 3.99 ms | 3.31 ms | 3.39 ms | 1.15× | Yjs |
| `wire` | Join time | 2.9 ms | 3 ms | 1.88 ms | 1.97 ms | 1.54× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `wire` | Encode time | 1.47 ms | 1.57 ms | 137 µs | 144 µs | 10.8× | Yjs |
| `wire` | Decode time | 151 µs | 153 µs | 564 µs | 593 µs | 0.268× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 22 ms | 24.8 ms | 18.6 ms | 19 ms | 1.18× | Yjs |
| `crdt` | Join time | 14.7 ms | 16.3 ms | 4.47 ms | 4.53 ms | 3.3× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.08× | Yjs |
| `crdt` | Encode time | 14.2 ms | 14.6 ms | 1.03 ms | 1.04 ms | 13.8× | Yjs |
| `crdt` | Decode time | 1.48 ms | 1.63 ms | 2.66 ms | 2.81 ms | 0.557× | Loro |
| `crdt` | Peak memory | 198 MiB | 198 MiB | 125 MiB | 125 MiB | 1.59× | Yjs |
| `notebook` | Load time | 40.1 ms | 51.8 ms | 39.8 ms | 41.5 ms | 1.01× |  |
| `notebook` | Join time | 20.8 ms | 22.8 ms | 9.79 ms | 10.4 ms | 2.12× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 19.6 ms | 21.8 ms | 2.03 ms | 2.14 ms | 9.65× | Yjs |
| `notebook` | Decode time | 1.98 ms | 2.1 ms | 6.75 ms | 7.14 ms | 0.293× | Loro |
| `notebook` | Peak memory | 257 MiB | 257 MiB | 196 MiB | 196 MiB | 1.31× | Yjs |
| `wire` | Load time | 42.5 ms | 43.4 ms | 34.2 ms | 35.1 ms | 1.24× | Yjs |
| `wire` | Join time | 23.2 ms | 23.6 ms | 10.6 ms | 11 ms | 2.19× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 21.5 ms | 22.9 ms | 1.59 ms | 1.71 ms | 13.6× | Yjs |
| `wire` | Decode time | 1.69 ms | 2.07 ms | 5.72 ms | 6.27 ms | 0.295× | Loro |
| `wire` | Peak memory | 223 MiB | 223 MiB | 211 MiB | 211 MiB | 1.06× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.52 µs | 2.55 µs | 8.9 µs | 10.6 µs | 0.283× | Loro |
| `crdt` | Operation p95 | 2.71 µs | 3.1 µs | 10.8 µs | 18.1 µs | 0.251× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 7.36 µs | 7.44 µs | 7.94 µs | 10.1 µs | 0.928× |  |
| `crdt` | Delivery p95 | 8.14 µs | 10.2 µs | 9.46 µs | 17.6 µs | 0.861× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.06× | Yjs |
| `notebook` | Operation p50 | 3.19 µs | 3.41 µs | 9.29 µs | 9.48 µs | 0.344× | Loro |
| `notebook` | Operation p95 | 3.52 µs | 3.93 µs | 11.5 µs | 12.3 µs | 0.306× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 6.96 µs | 7.55 µs | 8.84 µs | 8.93 µs | 0.787× | Loro |
| `notebook` | Delivery p95 | 7.75 µs | 8.94 µs | 11 µs | 11.6 µs | 0.707× | Loro |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.07× | Yjs |
| `wire` | Operation p50 | 5.13 µs | 5.15 µs | 11.1 µs | 11.1 µs | 0.462× | Loro |
| `wire` | Operation p95 | 7.65 µs | 8.14 µs | 13.5 µs | 13.9 µs | 0.567× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 95.6 µs | 95.9 µs | 178 µs | 179 µs | 0.537× | Loro |
| `wire` | Delivery p95 | 128 µs | 133 µs | 208 µs | 211 µs | 0.613× | Loro |
| `wire` | Bytes on the wire | 164 KiB | 164 KiB | 43.3 KiB | 43.3 KiB | 3.78× | Yjs |
| `wire` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |

## Typing, coalesced

The same 1,000 keystrokes written 20 at a time in one transaction (Yjs) or one commit (Loro), as a binding or a server that coalesces a burst does. An operation is one batch of 20.

Scenario `sequential-typing` with batch=20, ops=1000, round=20.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `crdt` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.32× | Yjs |
| `crdt` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3 KiB | 3 KiB | 3.32× | Yjs |
| `crdt` | Measured time | 1.83 ms | 2.13 ms | 5.46 ms | 6.31 ms | 0.335× | Loro |
| `crdt` | Operation p50 | 25.8 µs | 29.9 µs | 97.5 µs | 115 µs | 0.265× | Loro |
| `crdt` | Operation p95 | 35.1 µs | 39.7 µs | 116 µs | 128 µs | 0.303× | Loro |
| `crdt` | Delivery p50 | 8.24 µs | 9.41 µs | 9.16 µs | 10.8 µs | 0.9× |  |
| `crdt` | Delivery p95 | 15.6 µs | 21.7 µs | 12.5 µs | 15.9 µs | 1.25× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.29 ms | 2.51 ms | 5.47 ms | 6.14 ms | 0.419× | Loro |
| `notebook` | Operation p50 | 35 µs | 38.2 µs | 96 µs | 110 µs | 0.364× | Loro |
| `notebook` | Operation p95 | 49 µs | 52.5 µs | 114 µs | 124 µs | 0.431× | Loro |
| `notebook` | Delivery p50 | 8.24 µs | 8.83 µs | 10.5 µs | 11.3 µs | 0.789× | Loro |
| `notebook` | Delivery p95 | 13.6 µs | 17.9 µs | 14.4 µs | 16.5 µs | 0.943× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 7.54 ms | 7.6 ms | 15.1 ms | 15.7 ms | 0.498× | Loro |
| `wire` | Operation p50 | 37.2 µs | 37.4 µs | 103 µs | 110 µs | 0.362× | Loro |
| `wire` | Operation p95 | 48.6 µs | 54.5 µs | 122 µs | 139 µs | 0.397× | Loro |
| `wire` | Delivery p50 | 104 µs | 105 µs | 191 µs | 198 µs | 0.544× | Loro |
| `wire` | Delivery p95 | 136 µs | 154 µs | 230 µs | 247 µs | 0.592× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 22.1 µs | 23.2 µs | 19.5 µs | 21.9 µs | 1.14× |  |
| `crdt` | Operation p95 | 36.2 µs | 41.5 µs | 24.5 µs | 26.9 µs | 1.47× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 26.5 µs | 26.8 µs | 24.5 µs | 28.6 µs | 1.08× |  |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 24.9 µs | 25.3 µs | 20.1 µs | 20.4 µs | 1.24× | Yjs |
| `notebook` | Operation p95 | 43.1 µs | 47.4 µs | 23.3 µs | 26.1 µs | 1.85× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 27.3 µs | 27.9 µs | 24.6 µs | 25.3 µs | 1.11× |  |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 33.8 µs | 35.6 µs | 22.4 µs | 23.3 µs | 1.51× | Yjs |
| `wire` | Operation p95 | 42.8 µs | 53.2 µs | 29.9 µs | 33 µs | 1.43× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 186 µs | 192 µs | 267 µs | 271 µs | 0.696× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 18.2 µs | 19.2 µs | 15.8 µs | 16.4 µs | 1.15× | Yjs |
| `crdt` | Operation p95 | 31.5 µs | 35.9 µs | 21 µs | 24.3 µs | 1.5× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 27.4 µs | 29.1 µs | 11.2 µs | 11.7 µs | 2.44× | Yjs |
| `crdt` | Delivery p95 | 45.5 µs | 46.1 µs | 14.3 µs | 16.5 µs | 3.18× | Yjs |
| `crdt` | Document growth | 40.9 KiB | 40.9 KiB | 23.6 KiB | 23.6 KiB | 1.73× | Yjs |
| `notebook` | Operation p50 | 39.1 µs | 46.4 µs | 28.8 µs | 29.9 µs | 1.36× | Yjs |
| `notebook` | Operation p95 | 59.7 µs | 66.4 µs | 38.8 µs | 40.7 µs | 1.54× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 35 µs | 40.7 µs | 16.5 µs | 16.7 µs | 2.12× | Yjs |
| `notebook` | Delivery p95 | 53.8 µs | 60.7 µs | 22.2 µs | 23.4 µs | 2.42× | Yjs |
| `notebook` | Document growth | 55 KiB | 55 KiB | 49.4 KiB | 49.4 KiB | 1.11× | Yjs |
| `wire` | Operation p50 | 57.9 µs | 58.5 µs | 45.9 µs | 46.8 µs | 1.26× | Yjs |
| `wire` | Operation p95 | 84.4 µs | 85.8 µs | 64.1 µs | 65.7 µs | 1.32× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 177 µs | 177 µs | 251 µs | 256 µs | 0.704× | Loro |
| `wire` | Delivery p95 | 229 µs | 244 µs | 304 µs | 329 µs | 0.754× | Loro |
| `wire` | Document growth | 54.7 KiB | 54.7 KiB | 49.4 KiB | 49.4 KiB | 1.11× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.06 µs | 3.11 µs | 6.09 µs | 6.42 µs | 0.502× | Loro |
| `crdt` | Operation p95 | 4.2 µs | 4.33 µs | 7.42 µs | 7.94 µs | 0.566× | Loro |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 16.5 µs | 16.5 µs | 9.89 µs | 10.3 µs | 1.66× | Yjs |
| `crdt` | Delivery p95 | 21.2 µs | 21.4 µs | 11.2 µs | 12.7 µs | 1.9× | Yjs |
| `crdt` | Document growth | -62 B | -62 B | -4.54e+04 B | -4.54e+04 B | 0.00137× | Yjs |
| `notebook` | Operation p50 | 5.32 µs | 5.33 µs | 5.62 µs | 5.67 µs | 0.947× |  |
| `notebook` | Operation p95 | 7.97 µs | 9.73 µs | 7.1 µs | 7.3 µs | 1.12× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 13.1 µs | 13.2 µs | 10.6 µs | 10.9 µs | 1.23× | Yjs |
| `notebook` | Delivery p95 | 17.4 µs | 17.8 µs | 13 µs | 13.1 µs | 1.34× | Yjs |
| `notebook` | Document growth | 1.59 KiB | 1.59 KiB | 191 B | 191 B | 8.54× | Yjs |
| `wire` | Operation p50 | 9.22 µs | 9.49 µs | 11 µs | 11.9 µs | 0.834× | Loro |
| `wire` | Operation p95 | 16.2 µs | 17.5 µs | 14.5 µs | 16.4 µs | 1.12× |  |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 113 µs | 113 µs | 278 µs | 310 µs | 0.404× | Loro |
| `wire` | Delivery p95 | 171 µs | 183 µs | 340 µs | 361 µs | 0.505× | Loro |
| `wire` | Document growth | 1.64 KiB | 1.64 KiB | 191 B | 191 B | 8.8× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.46 µs | 2.76 µs | 28.4 µs | 28.5 µs | 0.0868× | Loro |
| `crdt` | Operation p95 | 3.89 µs | 4.13 µs | 34.7 µs | 35.5 µs | 0.112× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 18.5 µs | 20.8 µs | 12.6 µs | 12.8 µs | 1.47× | Yjs |
| `crdt` | Delivery p95 | 25.5 µs | 27.4 µs | 15.1 µs | 16.9 µs | 1.68× | Yjs |
| `crdt` | Document growth | 1.56 KiB | 1.56 KiB | 3.49 KiB | 3.49 KiB | 0.447× | Loro |
| `notebook` | Operation p50 | 6.21 µs | 6.26 µs | 71.5 µs | 72.4 µs | 0.0869× | Loro |
| `notebook` | Operation p95 | 8.09 µs | 9.07 µs | 87.4 µs | 90.4 µs | 0.0926× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 12 µs | 12.2 µs | 21.7 µs | 21.7 µs | 0.553× | Loro |
| `notebook` | Delivery p95 | 15.6 µs | 16.4 µs | 28.5 µs | 31.6 µs | 0.548× | Loro |
| `notebook` | Document growth | 2.74 KiB | 2.74 KiB | 74.2 KiB | 74.2 KiB | 0.0369× | Loro |
| `wire` | Operation p50 | 11.3 µs | 11.5 µs | 96.9 µs | 110 µs | 0.116× | Loro |
| `wire` | Operation p95 | 18.8 µs | 19.5 µs | 125 µs | 136 µs | 0.15× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 109 µs | 110 µs | 288 µs | 326 µs | 0.38× | Loro |
| `wire` | Delivery p95 | 141 µs | 150 µs | 352 µs | 387 µs | 0.4× | Loro |
| `wire` | Document growth | 2.75 KiB | 2.75 KiB | 74.2 KiB | 74.2 KiB | 0.037× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 12.9 ms | 13.9 ms | 78.8 ms | 90.3 ms | 0.164× | Loro |
| `crdt` | Operation p50 | 3.58 µs | 3.97 µs | 33.6 µs | 39 µs | 0.107× | Loro |
| `crdt` | Operation p95 | 6.24 µs | 6.68 µs | 51.7 µs | 61.7 µs | 0.121× | Loro |
| `crdt` | Delivery p50 | 8.2 µs | 9.09 µs | 44.5 µs | 51.6 µs | 0.184× | Loro |
| `crdt` | Delivery p95 | 12.1 µs | 12.4 µs | 78.9 µs | 91.7 µs | 0.153× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 15.8 ms | 16 ms | 96.5 ms | 99.6 ms | 0.164× | Loro |
| `notebook` | Operation p50 | 6.03 µs | 6.03 µs | 40.7 µs | 44.1 µs | 0.148× | Loro |
| `notebook` | Operation p95 | 10.8 µs | 11.3 µs | 64.7 µs | 69.2 µs | 0.166× | Loro |
| `notebook` | Delivery p50 | 8.74 µs | 8.8 µs | 49.3 µs | 54.3 µs | 0.177× | Loro |
| `notebook` | Delivery p95 | 12.2 µs | 12.3 µs | 93.5 µs | 95.7 µs | 0.13× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 117 ms | 128 ms | 266 ms | 290 ms | 0.441× | Loro |
| `wire` | Operation p50 | 9.59 µs | 11 µs | 44.2 µs | 48.6 µs | 0.217× | Loro |
| `wire` | Operation p95 | 16.4 µs | 17 µs | 61.8 µs | 64.3 µs | 0.265× | Loro |
| `wire` | Delivery p50 | 99.4 µs | 113 µs | 220 µs | 240 µs | 0.452× | Loro |
| `wire` | Delivery p95 | 132 µs | 144 µs | 266 µs | 280 µs | 0.497× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.04 ms | 2.05 ms | 12.1 ms | 12.3 ms | 0.169× | Loro |
| `crdt` | Delivery p50 | 57.7 µs | 66.3 µs | 73.6 µs | 76.7 µs | 0.784× | Loro |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 3.49 ms | 3.64 ms | 14.6 ms | 14.8 ms | 0.24× | Loro |
| `notebook` | Delivery p50 | 54.9 µs | 58.3 µs | 82.9 µs | 96.6 µs | 0.662× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 4.07 ms | 4.23 ms | 15.3 ms | 15.8 ms | 0.265× | Loro |
| `wire` | Delivery p50 | 300 µs | 314 µs | 465 µs | 502 µs | 0.646× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 122 ms | 123 ms | 5.81 s | 6.05 s | 0.021× | Loro |
| `crdt` | Operation p50 | 3.45 µs | 3.48 µs | 204 µs | 224 µs | 0.0169× | Loro |
| `crdt` | Operation p95 | 5.38 µs | 6.37 µs | 373 µs | 394 µs | 0.0144× | Loro |
| `crdt` | Delivery p50 | 7.95 µs | 7.97 µs | 378 µs | 419 µs | 0.021× | Loro |
| `crdt` | Delivery p95 | 11.3 µs | 11.7 µs | 688 µs | 732 µs | 0.0164× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 143 ms | 148 ms | 5.86 s | 6.44 s | 0.0245× | Loro |
| `notebook` | Operation p50 | 5.41 µs | 5.43 µs | 207 µs | 234 µs | 0.0261× | Loro |
| `notebook` | Operation p95 | 9.78 µs | 10.7 µs | 366 µs | 399 µs | 0.0268× | Loro |
| `notebook` | Delivery p50 | 7.89 µs | 8.02 µs | 375 µs | 429 µs | 0.021× | Loro |
| `notebook` | Delivery p95 | 11.7 µs | 12.3 µs | 688 µs | 750 µs | 0.0171× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 1.27 s | 1.34 s | 8.2 s | 8.41 s | 0.155× | Loro |
| `wire` | Operation p50 | 12.3 µs | 13 µs | 211 µs | 220 µs | 0.0585× | Loro |
| `wire` | Operation p95 | 19 µs | 20 µs | 376 µs | 401 µs | 0.0505× | Loro |
| `wire` | Delivery p50 | 109 µs | 118 µs | 596 µs | 621 µs | 0.184× | Loro |
| `wire` | Delivery p95 | 144 µs | 157 µs | 955 µs | 1.03 ms | 0.151× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 787 KiB | 787 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 20.1 ms | 22.1 ms | 129 ms | 148 ms | 0.155× | Loro |
| `crdt` | Delivery p50 | 85.5 µs | 95.3 µs | 431 µs | 492 µs | 0.198× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 788 KiB | 788 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 33.4 ms | 36.6 ms | 150 ms | 153 ms | 0.222× | Loro |
| `notebook` | Delivery p50 | 89.5 µs | 94.9 µs | 432 µs | 494 µs | 0.207× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 788 KiB | 788 KiB | 1.15 MiB | 1.15 MiB | 0.671× | Loro |
| `wire` | Measured time | 38.8 ms | 39.1 ms | 160 ms | 163 ms | 0.242× | Loro |
| `wire` | Delivery p50 | 305 µs | 313 µs | 829 µs | 862 µs | 0.368× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 3.42 ms | 3.47 ms | 1.04 ms | 1.07 ms | 3.29× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.4 KiB | 13.4 KiB | 14 KiB | 14 KiB | 0.956× |  |
| `notebook` | Catch-up time | 3.43 ms | 3.99 ms | 1.06 ms | 1.12 ms | 3.24× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 13.9 KiB | 13.9 KiB | 14.7 KiB | 14.7 KiB | 0.947× |  |
| `wire` | Catch-up time | 4.58 ms | 4.91 ms | 2.39 ms | 2.42 ms | 1.92× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.391× | Loro |
| `wire` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.977× |  |
