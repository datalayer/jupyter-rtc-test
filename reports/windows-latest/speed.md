# Speed, single consumer: windows-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `bdffdad`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `bdffdad` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.10.3, loro-sync 2.2.1 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 7 min 2 s |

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
| `crdt` | Load time | 3.87 ms | 4.03 ms | 2.57 ms | 2.67 ms | 1.5× | Yjs |
| `crdt` | Join time | 3.42 ms | 3.67 ms | 892 µs | 1 ms | 3.83× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 2.26 ms | 2.62 ms | 185 µs | 191 µs | 12.2× | Yjs |
| `crdt` | Decode time | 139 µs | 163 µs | 519 µs | 635 µs | 0.268× | Loro |
| `notebook` | Load time | 5.63 ms | 5.72 ms | 5.85 ms | 6.19 ms | 0.963× |  |
| `notebook` | Join time | 3.95 ms | 4.12 ms | 1.65 ms | 2.12 ms | 2.4× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 3.21 ms | 3.55 ms | 262 µs | 326 µs | 12.3× | Yjs |
| `notebook` | Decode time | 127 µs | 128 µs | 1.15 ms | 1.16 ms | 0.11× | Loro |
| `wire` | Load time | 5.57 ms | 5.94 ms | 5.85 ms | 5.97 ms | 0.951× |  |
| `wire` | Join time | 5.57 ms | 5.91 ms | 3.54 ms | 3.61 ms | 1.57× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 3.43 ms | 3.51 ms | 275 µs | 458 µs | 12.4× | Yjs |
| `wire` | Decode time | 139 µs | 157 µs | 1.13 ms | 1.56 ms | 0.123× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 36.2 ms | 36.5 ms | 29.7 ms | 30.4 ms | 1.22× | Yjs |
| `crdt` | Join time | 33.3 ms | 36.9 ms | 8.24 ms | 12.4 ms | 4.04× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 24.9 ms | 26.1 ms | 2.45 ms | 2.48 ms | 10.2× | Yjs |
| `crdt` | Decode time | 899 µs | 914 µs | 4.91 ms | 5.51 ms | 0.183× | Loro |
| `crdt` | Peak memory | 341 MiB | 341 MiB | 127 MiB | 127 MiB | 2.69× | Yjs |
| `notebook` | Load time | 54 ms | 55.8 ms | 57.1 ms | 57.4 ms | 0.945× |  |
| `notebook` | Join time | 41.2 ms | 42.6 ms | 14.5 ms | 14.6 ms | 2.85× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 35.8 ms | 36.3 ms | 3.59 ms | 3.61 ms | 9.99× | Yjs |
| `notebook` | Decode time | 929 µs | 946 µs | 11.1 ms | 11.5 ms | 0.0834× | Loro |
| `notebook` | Peak memory | 385 MiB | 385 MiB | 199 MiB | 199 MiB | 1.93× | Yjs |
| `wire` | Load time | 55.3 ms | 55.5 ms | 59.4 ms | 60.2 ms | 0.932× |  |
| `wire` | Join time | 45.9 ms | 46.6 ms | 18.8 ms | 20.7 ms | 2.44× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 37.2 ms | 40.5 ms | 3.55 ms | 3.66 ms | 10.5× | Yjs |
| `wire` | Decode time | 967 µs | 1 ms | 11.1 ms | 11.7 ms | 0.0868× | Loro |
| `wire` | Peak memory | 306 MiB | 306 MiB | 213 MiB | 213 MiB | 1.44× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 12.1 µs | 12.4 µs | 14.9 µs | 15 µs | 0.812× | Loro |
| `crdt` | Operation p95 | 13.7 µs | 16.4 µs | 16 µs | 23.6 µs | 0.856× |  |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 17.8 µs | 18.9 µs | 13.2 µs | 13.5 µs | 1.35× | Yjs |
| `crdt` | Delivery p95 | 19.9 µs | 22.2 µs | 15 µs | 21.5 µs | 1.33× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 14.2 µs | 14.3 µs | 16.4 µs | 16.7 µs | 0.866× | Loro |
| `notebook` | Operation p95 | 15.8 µs | 19.5 µs | 18.4 µs | 26.2 µs | 0.859× |  |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 18.2 µs | 19.1 µs | 15.4 µs | 15.9 µs | 1.18× | Yjs |
| `notebook` | Delivery p95 | 20.3 µs | 24.8 µs | 18.3 µs | 25.6 µs | 1.11× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 28.2 µs | 28.3 µs | 19.3 µs | 19.7 µs | 1.46× | Yjs |
| `wire` | Operation p95 | 37.4 µs | 40.8 µs | 26.3 µs | 29.2 µs | 1.42× | Yjs |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 251 µs | 254 µs | 383 µs | 387 µs | 0.656× | Loro |
| `wire` | Delivery p95 | 324 µs | 335 µs | 469 µs | 483 µs | 0.69× | Loro |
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
| `crdt` | Measured time | 3.96 ms | 4.07 ms | 8.85 ms | 8.88 ms | 0.448× | Loro |
| `crdt` | Operation p50 | 52.2 µs | 53.4 µs | 157 µs | 158 µs | 0.332× | Loro |
| `crdt` | Operation p95 | 78.9 µs | 82 µs | 185 µs | 200 µs | 0.427× | Loro |
| `crdt` | Delivery p50 | 22 µs | 22.8 µs | 15.5 µs | 15.7 µs | 1.42× | Yjs |
| `crdt` | Delivery p95 | 34.5 µs | 37.9 µs | 19.1 µs | 21 µs | 1.81× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 5.03 ms | 5.11 ms | 8.95 ms | 9.14 ms | 0.562× | Loro |
| `notebook` | Operation p50 | 70.5 µs | 70.9 µs | 156 µs | 157 µs | 0.453× | Loro |
| `notebook` | Operation p95 | 99.9 µs | 101 µs | 180 µs | 193 µs | 0.555× | Loro |
| `notebook` | Delivery p50 | 22.8 µs | 23.3 µs | 16.7 µs | 17.4 µs | 1.37× | Yjs |
| `notebook` | Delivery p95 | 41 µs | 45.8 µs | 23.4 µs | 33 µs | 1.75× | Yjs |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 19.1 ms | 19.3 ms | 29.7 ms | 30 ms | 0.642× | Loro |
| `wire` | Operation p50 | 85.4 µs | 86.5 µs | 168 µs | 169 µs | 0.509× | Loro |
| `wire` | Operation p95 | 114 µs | 136 µs | 199 µs | 214 µs | 0.571× | Loro |
| `wire` | Delivery p50 | 274 µs | 286 µs | 409 µs | 413 µs | 0.671× | Loro |
| `wire` | Delivery p95 | 355 µs | 374 µs | 488 µs | 503 µs | 0.728× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 73.6 µs | 75.6 µs | 36.5 µs | 38.9 µs | 2.02× | Yjs |
| `crdt` | Operation p95 | 98.3 µs | 103 µs | 43.6 µs | 66.6 µs | 2.25× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 92.6 µs | 93.8 µs | 50.6 µs | 52.9 µs | 1.83× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 74.2 µs | 81.1 µs | 36.8 µs | 38.4 µs | 2.02× | Yjs |
| `notebook` | Operation p95 | 96.4 µs | 136 µs | 45.3 µs | 49.6 µs | 2.13× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 91.6 µs | 95.1 µs | 51.6 µs | 52.8 µs | 1.78× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 82.1 µs | 87 µs | 41.5 µs | 43.3 µs | 1.98× | Yjs |
| `wire` | Operation p95 | 101 µs | 113 µs | 48.3 µs | 53.1 µs | 2.09× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 424 µs | 431 µs | 548 µs | 554 µs | 0.773× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 43.8 µs | 57.9 µs | 22.5 µs | 22.9 µs | 1.95× | Yjs |
| `crdt` | Operation p95 | 75.3 µs | 120 µs | 31.2 µs | 36.9 µs | 2.41× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 55.8 µs | 72.5 µs | 17.1 µs | 17.4 µs | 3.26× | Yjs |
| `crdt` | Delivery p95 | 98.9 µs | 160 µs | 25.2 µs | 32.7 µs | 3.92× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 58.4 µs | 59.9 µs | 41.3 µs | 41.8 µs | 1.41× | Yjs |
| `notebook` | Operation p95 | 103 µs | 109 µs | 66 µs | 70.4 µs | 1.56× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 45.7 µs | 46 µs | 24.6 µs | 25.2 µs | 1.86× | Yjs |
| `notebook` | Delivery p95 | 92.5 µs | 108 µs | 45.6 µs | 65.2 µs | 2.03× | Yjs |
| `notebook` | Document growth | 54.5 KiB | 54.5 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 84.2 µs | 85.5 µs | 67.7 µs | 68 µs | 1.24× | Yjs |
| `wire` | Operation p95 | 128 µs | 130 µs | 97.4 µs | 103 µs | 1.31× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 336 µs | 337 µs | 448 µs | 457 µs | 0.749× | Loro |
| `wire` | Delivery p95 | 407 µs | 437 µs | 568 µs | 578 µs | 0.716× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 15.1 µs | 21.3 µs | 9.1 µs | 9.5 µs | 1.66× | Yjs |
| `crdt` | Operation p95 | 21.4 µs | 26.4 µs | 10.6 µs | 10.7 µs | 2.02× | Yjs |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 30.8 µs | 44 µs | 15 µs | 15.8 µs | 2.05× | Yjs |
| `crdt` | Delivery p95 | 41.7 µs | 52.9 µs | 17.5 µs | 18.5 µs | 2.38× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 15.7 µs | 15.9 µs | 9.1 µs | 9.4 µs | 1.73× | Yjs |
| `notebook` | Operation p95 | 21.1 µs | 23.6 µs | 11.1 µs | 11.3 µs | 1.9× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 18.3 µs | 19 µs | 15.2 µs | 15.6 µs | 1.2× | Yjs |
| `notebook` | Delivery p95 | 26.1 µs | 27.2 µs | 17.9 µs | 19.1 µs | 1.46× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 31.6 µs | 32.7 µs | 14.5 µs | 15 µs | 2.18× | Yjs |
| `wire` | Operation p95 | 40.3 µs | 42.1 µs | 18.6 µs | 20.6 µs | 2.17× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 257 µs | 259 µs | 433 µs | 436 µs | 0.594× | Loro |
| `wire` | Delivery p95 | 327 µs | 336 µs | 505 µs | 532 µs | 0.648× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 14.9 µs | 15.3 µs | 42.8 µs | 43.3 µs | 0.348× | Loro |
| `crdt` | Operation p95 | 20.7 µs | 21.9 µs | 51.6 µs | 69.9 µs | 0.401× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 51.3 µs | 52.3 µs | 22.1 µs | 22.4 µs | 2.32× | Yjs |
| `crdt` | Delivery p95 | 75.8 µs | 79.4 µs | 27.6 µs | 34.3 µs | 2.75× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 18.2 µs | 18.8 µs | 104 µs | 106 µs | 0.175× | Loro |
| `notebook` | Operation p95 | 23.7 µs | 27.1 µs | 156 µs | 160 µs | 0.152× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 18.2 µs | 19.1 µs | 31.7 µs | 32.4 µs | 0.574× | Loro |
| `notebook` | Delivery p95 | 24.8 µs | 26.8 µs | 63.3 µs | 71.6 µs | 0.392× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 36.6 µs | 37.6 µs | 141 µs | 142 µs | 0.26× | Loro |
| `wire` | Operation p95 | 46 µs | 49.5 µs | 190 µs | 194 µs | 0.243× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 259 µs | 265 µs | 492 µs | 493 µs | 0.525× | Loro |
| `wire` | Delivery p95 | 330 µs | 360 µs | 593 µs | 612 µs | 0.557× | Loro |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 50.8 ms | 52 ms | 150 ms | 157 ms | 0.339× | Loro |
| `crdt` | Operation p50 | 19 µs | 19.3 µs | 62.2 µs | 62.5 µs | 0.305× | Loro |
| `crdt` | Operation p95 | 30.7 µs | 31.5 µs | 95.3 µs | 142 µs | 0.322× | Loro |
| `crdt` | Delivery p50 | 27.3 µs | 27.5 µs | 85.6 µs | 86.6 µs | 0.319× | Loro |
| `crdt` | Delivery p95 | 50.5 µs | 51.2 µs | 150 µs | 207 µs | 0.336× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 57.1 ms | 58.9 ms | 157 ms | 159 ms | 0.363× | Loro |
| `notebook` | Operation p50 | 23.6 µs | 24.1 µs | 69 µs | 69.9 µs | 0.342× | Loro |
| `notebook` | Operation p95 | 35.9 µs | 39.7 µs | 102 µs | 103 µs | 0.351× | Loro |
| `notebook` | Delivery p50 | 28.9 µs | 29.3 µs | 88.2 µs | 88.6 µs | 0.328× | Loro |
| `notebook` | Delivery p95 | 51.7 µs | 52.6 µs | 153 µs | 155 µs | 0.338× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 332 ms | 343 ms | 566 ms | 567 ms | 0.586× | Loro |
| `wire` | Operation p50 | 44.1 µs | 47.1 µs | 84.4 µs | 86 µs | 0.523× | Loro |
| `wire` | Operation p95 | 58.3 µs | 65.7 µs | 121 µs | 131 µs | 0.483× | Loro |
| `wire` | Delivery p50 | 274 µs | 282 µs | 479 µs | 482 µs | 0.573× | Loro |
| `wire` | Delivery p95 | 340 µs | 361 µs | 579 µs | 582 µs | 0.588× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 3.59 ms | 3.62 ms | 23.8 ms | 24.4 ms | 0.151× | Loro |
| `crdt` | Delivery p50 | 238 µs | 262 µs | 133 µs | 136 µs | 1.79× | Yjs |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 6.05 ms | 6.42 ms | 27.6 ms | 27.7 ms | 0.219× | Loro |
| `notebook` | Delivery p50 | 255 µs | 300 µs | 157 µs | 189 µs | 1.63× | Yjs |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 7 ms | 7.03 ms | 28.9 ms | 33.5 ms | 0.243× | Loro |
| `wire` | Delivery p50 | 716 µs | 736 µs | 870 µs | 895 µs | 0.822× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 2.12 s | 2.13 s | 11 s | 11 s | 0.194× | Loro |
| `crdt` | Operation p50 | 67 µs | 67.7 µs | 378 µs | 381 µs | 0.177× | Loro |
| `crdt` | Operation p95 | 154 µs | 155 µs | 707 µs | 709 µs | 0.219× | Loro |
| `crdt` | Delivery p50 | 121 µs | 121 µs | 714 µs | 717 µs | 0.169× | Loro |
| `crdt` | Delivery p95 | 294 µs | 295 µs | 1.35 ms | 1.35 ms | 0.218× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 2.2 s | 2.22 s | 11.3 s | 11.8 s | 0.195× | Loro |
| `notebook` | Operation p50 | 72.3 µs | 73.6 µs | 382 µs | 393 µs | 0.189× | Loro |
| `notebook` | Operation p95 | 162 µs | 163 µs | 726 µs | 751 µs | 0.223× | Loro |
| `notebook` | Delivery p50 | 122 µs | 123 µs | 709 µs | 734 µs | 0.171× | Loro |
| `notebook` | Delivery p95 | 297 µs | 299 µs | 1.38 ms | 1.42 ms | 0.214× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 5 s | 5.05 s | 15 s | 15.1 s | 0.334× | Loro |
| `wire` | Operation p50 | 90.7 µs | 93.7 µs | 387 µs | 390 µs | 0.234× | Loro |
| `wire` | Operation p95 | 179 µs | 181 µs | 706 µs | 710 µs | 0.253× | Loro |
| `wire` | Delivery p50 | 383 µs | 385 µs | 1.11 ms | 1.11 ms | 0.346× | Loro |
| `wire` | Delivery p95 | 577 µs | 580 µs | 1.72 ms | 1.74 ms | 0.335× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 40.4 ms | 41.8 ms | 253 ms | 255 ms | 0.16× | Loro |
| `crdt` | Delivery p50 | 447 µs | 461 µs | 734 µs | 786 µs | 0.609× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 65.1 ms | 67.6 ms | 285 ms | 290 ms | 0.229× | Loro |
| `notebook` | Delivery p50 | 437 µs | 458 µs | 784 µs | 798 µs | 0.558× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 73.1 ms | 73.8 ms | 300 ms | 303 ms | 0.244× | Loro |
| `wire` | Delivery p50 | 862 µs | 883 µs | 1.44 ms | 1.48 ms | 0.598× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 10.8 ms | 11.4 ms | 1.83 ms | 1.83 ms | 5.92× | Yjs |
| `crdt` | Catch-up bytes | 9.49 KiB | 9.49 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.7 KiB | 13.7 KiB | 14 KiB | 14 KiB | 0.973× |  |
| `notebook` | Catch-up time | 10.8 ms | 11 ms | 1.84 ms | 1.92 ms | 5.84× | Yjs |
| `notebook` | Catch-up bytes | 9.49 KiB | 9.49 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.979× |  |
| `wire` | Catch-up time | 13.3 ms | 13.6 ms | 4.41 ms | 5.44 ms | 3.01× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.52 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.7 KiB | 14.7 KiB | 0.999× |  |
