# Speed, single consumer: windows-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `7b5f0f2`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `7b5f0f2` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 5 min 41 s |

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
| `crdt` | Load time | 3.68 ms | 3.77 ms | 2.44 ms | 3.79 ms | 1.51× |  |
| `crdt` | Join time | 3.32 ms | 3.35 ms | 845 µs | 1.46 ms | 3.93× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 2.16 ms | 2.45 ms | 167 µs | 190 µs | 12.9× | Yjs |
| `crdt` | Decode time | 210 µs | 218 µs | 626 µs | 665 µs | 0.336× | Loro |
| `notebook` | Load time | 5.94 ms | 6.25 ms | 5.12 ms | 5.74 ms | 1.16× | Yjs |
| `notebook` | Join time | 3.79 ms | 4.39 ms | 1.6 ms | 1.82 ms | 2.37× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.93 ms | 2.98 ms | 252 µs | 315 µs | 11.6× | Yjs |
| `notebook` | Decode time | 186 µs | 214 µs | 1.17 ms | 1.28 ms | 0.159× | Loro |
| `wire` | Load time | 6.22 ms | 6.37 ms | 5.6 ms | 5.76 ms | 1.11× |  |
| `wire` | Join time | 5.77 ms | 6.45 ms | 3.77 ms | 4.01 ms | 1.53× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.97 ms | 4.47 ms | 256 µs | 264 µs | 11.6× | Yjs |
| `wire` | Decode time | 186 µs | 246 µs | 1.17 ms | 1.26 ms | 0.16× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 35.8 ms | 37.4 ms | 29.4 ms | 29.9 ms | 1.22× | Yjs |
| `crdt` | Join time | 37.7 ms | 39.1 ms | 8.09 ms | 8.73 ms | 4.66× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 22.4 ms | 23.7 ms | 2.02 ms | 2.58 ms | 11.1× | Yjs |
| `crdt` | Decode time | 1.81 ms | 2.21 ms | 4.91 ms | 7.32 ms | 0.369× | Loro |
| `crdt` | Peak memory | 190 MiB | 190 MiB | 126 MiB | 126 MiB | 1.51× | Yjs |
| `notebook` | Load time | 59 ms | 65.2 ms | 54.7 ms | 61.5 ms | 1.08× |  |
| `notebook` | Join time | 46.2 ms | 47.9 ms | 14.5 ms | 14.7 ms | 3.19× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 29.5 ms | 30.2 ms | 2.81 ms | 3.74 ms | 10.5× | Yjs |
| `notebook` | Decode time | 1.85 ms | 1.87 ms | 11.3 ms | 12 ms | 0.165× | Loro |
| `notebook` | Peak memory | 249 MiB | 249 MiB | 199 MiB | 199 MiB | 1.25× | Yjs |
| `wire` | Load time | 59.8 ms | 61.2 ms | 55.8 ms | 61.5 ms | 1.07× |  |
| `wire` | Join time | 45.4 ms | 46.8 ms | 18.9 ms | 19.9 ms | 2.4× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 29.7 ms | 30.1 ms | 2.8 ms | 2.92 ms | 10.6× | Yjs |
| `wire` | Decode time | 1.84 ms | 1.86 ms | 11.3 ms | 11.7 ms | 0.163× | Loro |
| `wire` | Peak memory | 216 MiB | 216 MiB | 212 MiB | 212 MiB | 1.02× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 10.6 µs | 11.7 µs | 14.1 µs | 14.4 µs | 0.752× | Loro |
| `crdt` | Operation p95 | 12.8 µs | 13.7 µs | 15.4 µs | 22.5 µs | 0.831× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 18.2 µs | 21.6 µs | 13.8 µs | 14.1 µs | 1.32× | Yjs |
| `crdt` | Delivery p95 | 22.6 µs | 24.5 µs | 15.3 µs | 20.9 µs | 1.48× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 11.8 µs | 12.2 µs | 14.7 µs | 15.1 µs | 0.803× | Loro |
| `notebook` | Operation p95 | 16.6 µs | 21 µs | 17.2 µs | 23.5 µs | 0.965× |  |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 19.1 µs | 20.9 µs | 14.5 µs | 15.1 µs | 1.32× | Yjs |
| `notebook` | Delivery p95 | 27.1 µs | 32.2 µs | 16.9 µs | 21.4 µs | 1.6× | Yjs |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 19.4 µs | 19.8 µs | 18.4 µs | 18.5 µs | 1.05× |  |
| `wire` | Operation p95 | 32.3 µs | 33.1 µs | 27.1 µs | 27.5 µs | 1.19× | Yjs |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 202 µs | 207 µs | 344 µs | 348 µs | 0.588× | Loro |
| `wire` | Delivery p95 | 301 µs | 318 µs | 451 µs | 454 µs | 0.667× | Loro |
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
| `crdt` | Measured time | 3.22 ms | 3.42 ms | 7.97 ms | 8.06 ms | 0.405× | Loro |
| `crdt` | Operation p50 | 38.7 µs | 40.4 µs | 138 µs | 139 µs | 0.279× | Loro |
| `crdt` | Operation p95 | 67.5 µs | 72.5 µs | 172 µs | 182 µs | 0.392× | Loro |
| `crdt` | Delivery p50 | 20.5 µs | 23.3 µs | 16.4 µs | 17 µs | 1.25× | Yjs |
| `crdt` | Delivery p95 | 29.7 µs | 40.1 µs | 22.4 µs | 25 µs | 1.33× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 3.94 ms | 3.95 ms | 8.06 ms | 8.49 ms | 0.489× | Loro |
| `notebook` | Operation p50 | 50.4 µs | 51.2 µs | 138 µs | 141 µs | 0.364× | Loro |
| `notebook` | Operation p95 | 79 µs | 86.4 µs | 177 µs | 200 µs | 0.447× | Loro |
| `notebook` | Delivery p50 | 22.1 µs | 23.9 µs | 17.1 µs | 17.2 µs | 1.29× | Yjs |
| `notebook` | Delivery p95 | 38.9 µs | 41.3 µs | 20.9 µs | 31.2 µs | 1.86× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 15.4 ms | 15.8 ms | 26.8 ms | 26.8 ms | 0.573× | Loro |
| `wire` | Operation p50 | 64 µs | 64.6 µs | 148 µs | 151 µs | 0.433× | Loro |
| `wire` | Operation p95 | 96.7 µs | 102 µs | 197 µs | 213 µs | 0.492× | Loro |
| `wire` | Delivery p50 | 225 µs | 232 µs | 361 µs | 374 µs | 0.622× | Loro |
| `wire` | Delivery p95 | 312 µs | 314 µs | 456 µs | 467 µs | 0.684× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 59.7 µs | 66.2 µs | 30.7 µs | 32.4 µs | 1.94× | Yjs |
| `crdt` | Operation p95 | 118 µs | 125 µs | 45 µs | 52.7 µs | 2.62× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 58.7 µs | 64 µs | 41.7 µs | 44.5 µs | 1.41× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 51.9 µs | 62.1 µs | 33.7 µs | 37.9 µs | 1.54× | Yjs |
| `notebook` | Operation p95 | 102 µs | 121 µs | 48.5 µs | 62.8 µs | 2.11× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 50.9 µs | 59.8 µs | 45.1 µs | 50.7 µs | 1.13× |  |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 70.1 µs | 77.5 µs | 39.8 µs | 41.1 µs | 1.76× | Yjs |
| `wire` | Operation p95 | 103 µs | 130 µs | 51.2 µs | 53.8 µs | 2× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 383 µs | 400 µs | 534 µs | 558 µs | 0.717× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 33.9 µs | 35.3 µs | 23.8 µs | 24.5 µs | 1.42× | Yjs |
| `crdt` | Operation p95 | 59.5 µs | 78.7 µs | 30.3 µs | 45.3 µs | 1.96× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 47.5 µs | 49.9 µs | 18.1 µs | 18.9 µs | 2.62× | Yjs |
| `crdt` | Delivery p95 | 89.6 µs | 102 µs | 25.3 µs | 30.9 µs | 3.54× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 54.9 µs | 61.2 µs | 43.9 µs | 44.7 µs | 1.25× | Yjs |
| `notebook` | Operation p95 | 98.2 µs | 112 µs | 70.4 µs | 76.1 µs | 1.39× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 48.6 µs | 53.8 µs | 27.3 µs | 27.9 µs | 1.78× | Yjs |
| `notebook` | Delivery p95 | 87.3 µs | 99.9 µs | 67.4 µs | 69 µs | 1.3× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 96.2 µs | 102 µs | 70.8 µs | 72 µs | 1.36× | Yjs |
| `wire` | Operation p95 | 154 µs | 167 µs | 115 µs | 120 µs | 1.34× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 336 µs | 345 µs | 443 µs | 450 µs | 0.758× | Loro |
| `wire` | Delivery p95 | 445 µs | 576 µs | 559 µs | 614 µs | 0.796× |  |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 13.1 µs | 13.5 µs | 9 µs | 9.2 µs | 1.46× | Yjs |
| `crdt` | Operation p95 | 16.8 µs | 18 µs | 10.8 µs | 11.1 µs | 1.56× | Yjs |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 32.4 µs | 42.8 µs | 17 µs | 17.7 µs | 1.91× | Yjs |
| `crdt` | Delivery p95 | 40.8 µs | 64.5 µs | 20 µs | 21.7 µs | 2.04× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 14.3 µs | 15.1 µs | 9.8 µs | 10.1 µs | 1.46× | Yjs |
| `notebook` | Operation p95 | 19.2 µs | 23.7 µs | 11.9 µs | 12 µs | 1.61× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 20.5 µs | 22.4 µs | 17.8 µs | 18.3 µs | 1.15× | Yjs |
| `notebook` | Delivery p95 | 29.1 µs | 36.1 µs | 21.9 µs | 24.5 µs | 1.33× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 22.8 µs | 23.3 µs | 16.6 µs | 17 µs | 1.37× | Yjs |
| `wire` | Operation p95 | 34.5 µs | 35.9 µs | 22.6 µs | 25.4 µs | 1.53× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 208 µs | 210 µs | 466 µs | 483 µs | 0.446× | Loro |
| `wire` | Delivery p95 | 304 µs | 317 µs | 571 µs | 583 µs | 0.533× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 11.2 µs | 11.6 µs | 44.3 µs | 45.9 µs | 0.253× | Loro |
| `crdt` | Operation p95 | 13.8 µs | 14.5 µs | 57.3 µs | 62.8 µs | 0.241× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 37.8 µs | 38.8 µs | 24.3 µs | 24.9 µs | 1.56× | Yjs |
| `crdt` | Delivery p95 | 44.4 µs | 45.1 µs | 28.8 µs | 35.7 µs | 1.54× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 15.9 µs | 16.3 µs | 103 µs | 104 µs | 0.155× | Loro |
| `notebook` | Operation p95 | 19.1 µs | 20.8 µs | 143 µs | 155 µs | 0.134× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 20.3 µs | 21.2 µs | 34.4 µs | 34.9 µs | 0.59× | Loro |
| `notebook` | Delivery p95 | 24.4 µs | 27.1 µs | 65.2 µs | 75.6 µs | 0.374× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 27.1 µs | 27.6 µs | 146 µs | 147 µs | 0.185× | Loro |
| `wire` | Operation p95 | 42.7 µs | 43.1 µs | 206 µs | 215 µs | 0.207× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 209 µs | 214 µs | 516 µs | 523 µs | 0.406× | Loro |
| `wire` | Delivery p95 | 305 µs | 324 µs | 635 µs | 692 µs | 0.48× | Loro |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 35.3 ms | 36.7 ms | 122 ms | 129 ms | 0.29× | Loro |
| `crdt` | Operation p50 | 12.1 µs | 12.5 µs | 52.7 µs | 55.7 µs | 0.23× | Loro |
| `crdt` | Operation p95 | 17.4 µs | 20 µs | 77.4 µs | 88 µs | 0.225× | Loro |
| `crdt` | Delivery p50 | 19.7 µs | 21.4 µs | 67.3 µs | 68.2 µs | 0.293× | Loro |
| `crdt` | Delivery p95 | 27.1 µs | 32.5 µs | 118 µs | 118 µs | 0.23× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 36.3 ms | 43.6 ms | 130 ms | 133 ms | 0.279× | Loro |
| `notebook` | Operation p50 | 14.6 µs | 15.7 µs | 57.6 µs | 57.8 µs | 0.253× | Loro |
| `notebook` | Operation p95 | 20.2 µs | 26.1 µs | 83.8 µs | 99.2 µs | 0.241× | Loro |
| `notebook` | Delivery p50 | 19.4 µs | 21.1 µs | 69.4 µs | 70 µs | 0.28× | Loro |
| `notebook` | Delivery p95 | 23.7 µs | 32.7 µs | 121 µs | 128 µs | 0.196× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 259 ms | 261 ms | 504 ms | 520 ms | 0.513× | Loro |
| `wire` | Operation p50 | 27.2 µs | 27.8 µs | 72.6 µs | 74.2 µs | 0.375× | Loro |
| `wire` | Operation p95 | 45.1 µs | 46 µs | 105 µs | 117 µs | 0.431× | Loro |
| `wire` | Delivery p50 | 209 µs | 210 µs | 422 µs | 430 µs | 0.495× | Loro |
| `wire` | Delivery p95 | 304 µs | 315 µs | 543 µs | 569 µs | 0.56× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.6 ms | 3.26 ms | 23.6 ms | 23.7 ms | 0.11× | Loro |
| `crdt` | Delivery p50 | 128 µs | 140 µs | 136 µs | 152 µs | 0.934× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.62 ms | 6 ms | 26.4 ms | 33.4 ms | 0.175× | Loro |
| `notebook` | Delivery p50 | 133 µs | 195 µs | 158 µs | 216 µs | 0.843× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 5.94 ms | 6.03 ms | 27.9 ms | 28.8 ms | 0.213× | Loro |
| `wire` | Delivery p50 | 662 µs | 701 µs | 908 µs | 1.02 ms | 0.73× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 341 ms | 352 ms | 8.78 s | 8.95 s | 0.0389× | Loro |
| `crdt` | Operation p50 | 12 µs | 12.5 µs | 303 µs | 308 µs | 0.0396× | Loro |
| `crdt` | Operation p95 | 17.6 µs | 18.3 µs | 557 µs | 567 µs | 0.0316× | Loro |
| `crdt` | Delivery p50 | 19.3 µs | 20.4 µs | 566 µs | 577 µs | 0.0341× | Loro |
| `crdt` | Delivery p95 | 26.4 µs | 29.2 µs | 1.07 ms | 1.09 ms | 0.0246× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 362 ms | 381 ms | 8.85 s | 8.92 s | 0.0409× | Loro |
| `notebook` | Operation p50 | 14.4 µs | 14.9 µs | 310 µs | 312 µs | 0.0465× | Loro |
| `notebook` | Operation p95 | 21.5 µs | 23 µs | 564 µs | 566 µs | 0.0381× | Loro |
| `notebook` | Delivery p50 | 19.1 µs | 19.4 µs | 570 µs | 574 µs | 0.0335× | Loro |
| `notebook` | Delivery p95 | 26.1 µs | 28.5 µs | 1.07 ms | 1.08 ms | 0.0243× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 2.78 s | 2.92 s | 13.2 s | 14 s | 0.21× | Loro |
| `wire` | Operation p50 | 32.1 µs | 32.9 µs | 330 µs | 339 µs | 0.0972× | Loro |
| `wire` | Operation p95 | 50.4 µs | 61.9 µs | 580 µs | 617 µs | 0.0868× | Loro |
| `wire` | Delivery p50 | 223 µs | 228 µs | 996 µs | 1.03 ms | 0.224× | Loro |
| `wire` | Delivery p95 | 328 µs | 371 µs | 1.54 ms | 1.69 ms | 0.213× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 24.7 ms | 25.9 ms | 252 ms | 253 ms | 0.0981× | Loro |
| `crdt` | Delivery p50 | 115 µs | 126 µs | 676 µs | 696 µs | 0.17× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 45.1 ms | 45.7 ms | 276 ms | 280 ms | 0.163× | Loro |
| `notebook` | Delivery p50 | 125 µs | 156 µs | 660 µs | 748 µs | 0.189× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 56.1 ms | 57.3 ms | 296 ms | 299 ms | 0.189× | Loro |
| `wire` | Delivery p50 | 651 µs | 686 µs | 1.61 ms | 1.65 ms | 0.403× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 6.96 ms | 8.55 ms | 1.73 ms | 1.79 ms | 4.03× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 7.02 ms | 7.28 ms | 1.75 ms | 1.95 ms | 4.01× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 9.88 ms | 12.9 ms | 4.38 ms | 5.1 ms | 2.26× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
