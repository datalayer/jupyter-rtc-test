# Speed, single consumer: windows-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `f0e6d40`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `f0e6d40` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.10.3, loro-sync 2.2.1 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 5 min 52 s |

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
| `crdt` | Load time | 3.67 ms | 3.9 ms | 2.1 ms | 3.44 ms | 1.75× | Yjs |
| `crdt` | Join time | 3.44 ms | 3.69 ms | 791 µs | 938 µs | 4.36× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 2.19 ms | 2.31 ms | 141 µs | 178 µs | 15.5× | Yjs |
| `crdt` | Decode time | 136 µs | 182 µs | 480 µs | 609 µs | 0.283× | Loro |
| `notebook` | Load time | 5.66 ms | 5.92 ms | 4.83 ms | 5.13 ms | 1.17× |  |
| `notebook` | Join time | 3.93 ms | 4.15 ms | 1.42 ms | 1.44 ms | 2.76× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 3.19 ms | 3.24 ms | 183 µs | 247 µs | 17.5× | Yjs |
| `notebook` | Decode time | 125 µs | 154 µs | 1.01 ms | 1.19 ms | 0.125× | Loro |
| `wire` | Load time | 5.41 ms | 5.94 ms | 4.8 ms | 5.44 ms | 1.13× |  |
| `wire` | Join time | 5.27 ms | 6.69 ms | 3.18 ms | 3.42 ms | 1.66× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 3.48 ms | 3.53 ms | 188 µs | 202 µs | 18.5× | Yjs |
| `wire` | Decode time | 129 µs | 208 µs | 933 µs | 1.1 ms | 0.138× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 39.2 ms | 41.4 ms | 26.3 ms | 26.6 ms | 1.49× | Yjs |
| `crdt` | Join time | 32.4 ms | 37 ms | 7.3 ms | 8.1 ms | 4.44× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 23.8 ms | 24.8 ms | 1.81 ms | 2.08 ms | 13.2× | Yjs |
| `crdt` | Decode time | 1.08 ms | 1.12 ms | 4.45 ms | 5.02 ms | 0.243× | Loro |
| `crdt` | Peak memory | 341 MiB | 341 MiB | 126 MiB | 126 MiB | 2.7× | Yjs |
| `notebook` | Load time | 57.3 ms | 58.3 ms | 51.5 ms | 52.6 ms | 1.11× | Yjs |
| `notebook` | Join time | 41.6 ms | 43.4 ms | 13.1 ms | 13.7 ms | 3.17× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 34.9 ms | 35.9 ms | 2.63 ms | 2.74 ms | 13.3× | Yjs |
| `notebook` | Decode time | 1.25 ms | 1.31 ms | 10.4 ms | 11.2 ms | 0.121× | Loro |
| `notebook` | Peak memory | 386 MiB | 386 MiB | 199 MiB | 199 MiB | 1.94× | Yjs |
| `wire` | Load time | 59.9 ms | 67 ms | 49.8 ms | 52.5 ms | 1.2× | Yjs |
| `wire` | Join time | 48.8 ms | 50.4 ms | 15.2 ms | 16.5 ms | 3.21× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 36.8 ms | 37.9 ms | 2.51 ms | 2.58 ms | 14.6× | Yjs |
| `wire` | Decode time | 1.24 ms | 1.28 ms | 10.3 ms | 10.9 ms | 0.12× | Loro |
| `wire` | Peak memory | 306 MiB | 306 MiB | 213 MiB | 213 MiB | 1.44× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 11.7 µs | 11.7 µs | 13.1 µs | 13.5 µs | 0.893× | Loro |
| `crdt` | Operation p95 | 12.7 µs | 16.6 µs | 14.5 µs | 21.2 µs | 0.876× |  |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 17.2 µs | 18.3 µs | 12.6 µs | 12.8 µs | 1.37× | Yjs |
| `crdt` | Delivery p95 | 19 µs | 24.9 µs | 14.6 µs | 19.4 µs | 1.3× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 12.5 µs | 12.7 µs | 13.7 µs | 14.2 µs | 0.912× |  |
| `notebook` | Operation p95 | 14.2 µs | 19.5 µs | 15.9 µs | 16.3 µs | 0.893× |  |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 17.1 µs | 17.7 µs | 13.2 µs | 13.8 µs | 1.3× | Yjs |
| `notebook` | Delivery p95 | 19.3 µs | 25.9 µs | 15.7 µs | 16 µs | 1.23× | Yjs |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 18.8 µs | 19.5 µs | 17.5 µs | 17.7 µs | 1.07× |  |
| `wire` | Operation p95 | 29.2 µs | 30.3 µs | 24.6 µs | 26 µs | 1.19× | Yjs |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 183 µs | 187 µs | 332 µs | 334 µs | 0.553× | Loro |
| `wire` | Delivery p95 | 247 µs | 268 µs | 425 µs | 436 µs | 0.581× | Loro |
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
| `crdt` | Measured time | 3.44 ms | 4 ms | 7.63 ms | 9.42 ms | 0.45× | Loro |
| `crdt` | Operation p50 | 45.9 µs | 48.2 µs | 132 µs | 136 µs | 0.347× | Loro |
| `crdt` | Operation p95 | 75.3 µs | 82.1 µs | 169 µs | 240 µs | 0.447× | Loro |
| `crdt` | Delivery p50 | 19.3 µs | 20.7 µs | 15 µs | 15.7 µs | 1.29× | Yjs |
| `crdt` | Delivery p95 | 29.7 µs | 40.3 µs | 19.9 µs | 24.4 µs | 1.49× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 4.32 ms | 4.58 ms | 7.74 ms | 8.7 ms | 0.559× | Loro |
| `notebook` | Operation p50 | 62.5 µs | 66 µs | 134 µs | 140 µs | 0.467× | Loro |
| `notebook` | Operation p95 | 82.8 µs | 99.5 µs | 165 µs | 246 µs | 0.502× | Loro |
| `notebook` | Delivery p50 | 19.5 µs | 20.4 µs | 15.5 µs | 17.1 µs | 1.26× |  |
| `notebook` | Delivery p95 | 34.7 µs | 38.2 µs | 27.8 µs | 35.9 µs | 1.25× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 14.4 ms | 15.2 ms | 25.1 ms | 28.6 ms | 0.574× | Loro |
| `wire` | Operation p50 | 73.3 µs | 76.4 µs | 142 µs | 147 µs | 0.518× | Loro |
| `wire` | Operation p95 | 98.5 µs | 110 µs | 194 µs | 220 µs | 0.506× | Loro |
| `wire` | Delivery p50 | 195 µs | 207 µs | 351 µs | 367 µs | 0.555× | Loro |
| `wire` | Delivery p95 | 291 µs | 310 µs | 428 µs | 543 µs | 0.68× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 59 µs | 60.7 µs | 28.3 µs | 28.6 µs | 2.08× | Yjs |
| `crdt` | Operation p95 | 95.1 µs | 102 µs | 34.8 µs | 38.8 µs | 2.73× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 77.9 µs | 82.8 µs | 37 µs | 38.2 µs | 2.11× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 62 µs | 70.9 µs | 29.5 µs | 31 µs | 2.1× | Yjs |
| `notebook` | Operation p95 | 104 µs | 156 µs | 35.3 µs | 43.8 µs | 2.96× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 76.7 µs | 78.2 µs | 38.3 µs | 40.4 µs | 2× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 80.3 µs | 83.9 µs | 35.4 µs | 35.9 µs | 2.27× | Yjs |
| `wire` | Operation p95 | 93.9 µs | 124 µs | 39.7 µs | 45.1 µs | 2.37× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 347 µs | 405 µs | 478 µs | 511 µs | 0.726× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 30.2 µs | 31.7 µs | 21.1 µs | 22.2 µs | 1.43× | Yjs |
| `crdt` | Operation p95 | 55.4 µs | 67.4 µs | 26 µs | 28.7 µs | 2.13× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 42 µs | 44.7 µs | 16.3 µs | 16.8 µs | 2.58× | Yjs |
| `crdt` | Delivery p95 | 80.2 µs | 83.2 µs | 23.4 µs | 25.7 µs | 3.43× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 46.2 µs | 48.2 µs | 40.8 µs | 42.7 µs | 1.13× | Yjs |
| `notebook` | Operation p95 | 80.3 µs | 93.8 µs | 63.8 µs | 68 µs | 1.26× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 39.8 µs | 41.8 µs | 24.3 µs | 25.6 µs | 1.64× | Yjs |
| `notebook` | Delivery p95 | 72.5 µs | 85.1 µs | 50.6 µs | 61.9 µs | 1.43× | Yjs |
| `notebook` | Document growth | 54.5 KiB | 54.5 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 78 µs | 79.1 µs | 67.8 µs | 69.7 µs | 1.15× | Yjs |
| `wire` | Operation p95 | 123 µs | 143 µs | 102 µs | 110 µs | 1.21× |  |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 274 µs | 280 µs | 430 µs | 443 µs | 0.638× | Loro |
| `wire` | Delivery p95 | 382 µs | 389 µs | 553 µs | 568 µs | 0.691× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 13.5 µs | 18.5 µs | 8.2 µs | 9.1 µs | 1.65× | Yjs |
| `crdt` | Operation p95 | 16.3 µs | 22.1 µs | 9.8 µs | 11.3 µs | 1.66× | Yjs |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 26.8 µs | 39.3 µs | 13.8 µs | 15.8 µs | 1.94× | Yjs |
| `crdt` | Delivery p95 | 32.8 µs | 46.5 µs | 16.8 µs | 18.9 µs | 1.95× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 14.5 µs | 14.8 µs | 8.8 µs | 9.7 µs | 1.65× | Yjs |
| `notebook` | Operation p95 | 17.6 µs | 19 µs | 10.9 µs | 13.4 µs | 1.61× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 18 µs | 18.5 µs | 15.7 µs | 16.6 µs | 1.15× |  |
| `notebook` | Delivery p95 | 23.7 µs | 24.6 µs | 18.4 µs | 23.1 µs | 1.29× |  |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 21.8 µs | 23.8 µs | 15.4 µs | 16.2 µs | 1.42× | Yjs |
| `wire` | Operation p95 | 32 µs | 37.8 µs | 19.9 µs | 34.5 µs | 1.61× |  |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 188 µs | 195 µs | 454 µs | 465 µs | 0.413× | Loro |
| `wire` | Delivery p95 | 255 µs | 294 µs | 548 µs | 620 µs | 0.466× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 11.9 µs | 12.2 µs | 41.4 µs | 42.4 µs | 0.287× | Loro |
| `crdt` | Operation p95 | 14.9 µs | 16.7 µs | 53.9 µs | 61.4 µs | 0.276× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 39.2 µs | 41.5 µs | 21.8 µs | 22.6 µs | 1.8× | Yjs |
| `crdt` | Delivery p95 | 53.9 µs | 59.6 µs | 25.1 µs | 25.4 µs | 2.15× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 17.1 µs | 17.4 µs | 93.6 µs | 95.9 µs | 0.183× | Loro |
| `notebook` | Operation p95 | 20.6 µs | 26.2 µs | 134 µs | 150 µs | 0.154× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 17.9 µs | 18.9 µs | 30.4 µs | 31.2 µs | 0.589× | Loro |
| `notebook` | Delivery p95 | 21.9 µs | 28.4 µs | 55.2 µs | 69.3 µs | 0.397× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 26.7 µs | 27.4 µs | 139 µs | 141 µs | 0.192× | Loro |
| `wire` | Operation p95 | 39.1 µs | 41.5 µs | 196 µs | 199 µs | 0.199× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 193 µs | 195 µs | 492 µs | 500 µs | 0.391× | Loro |
| `wire` | Delivery p95 | 270 µs | 288 µs | 621 µs | 634 µs | 0.435× | Loro |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 47.9 ms | 49.9 ms | 115 ms | 117 ms | 0.417× | Loro |
| `crdt` | Operation p50 | 17.2 µs | 17.7 µs | 49.4 µs | 50.8 µs | 0.348× | Loro |
| `crdt` | Operation p95 | 28.3 µs | 36.3 µs | 73.7 µs | 76.2 µs | 0.384× | Loro |
| `crdt` | Delivery p50 | 26.7 µs | 27.3 µs | 64.5 µs | 66.6 µs | 0.414× | Loro |
| `crdt` | Delivery p95 | 49 µs | 56.5 µs | 112 µs | 116 µs | 0.439× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 50 ms | 52.6 ms | 120 ms | 124 ms | 0.417× | Loro |
| `notebook` | Operation p50 | 19.9 µs | 22 µs | 55 µs | 55.7 µs | 0.362× | Loro |
| `notebook` | Operation p95 | 31.5 µs | 31.8 µs | 79.6 µs | 88.3 µs | 0.396× | Loro |
| `notebook` | Delivery p50 | 26 µs | 28.3 µs | 65.9 µs | 67.2 µs | 0.395× | Loro |
| `notebook` | Delivery p95 | 47.8 µs | 48.9 µs | 115 µs | 118 µs | 0.417× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 246 ms | 249 ms | 474 ms | 479 ms | 0.519× | Loro |
| `wire` | Operation p50 | 31.1 µs | 34.2 µs | 68 µs | 68.3 µs | 0.457× | Loro |
| `wire` | Operation p95 | 50.7 µs | 53.4 µs | 103 µs | 108 µs | 0.491× | Loro |
| `wire` | Delivery p50 | 201 µs | 202 µs | 399 µs | 401 µs | 0.504× | Loro |
| `wire` | Delivery p95 | 280 µs | 294 µs | 515 µs | 517 µs | 0.544× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 3.34 ms | 3.51 ms | 21.8 ms | 23.1 ms | 0.153× | Loro |
| `crdt` | Delivery p50 | 233 µs | 274 µs | 107 µs | 154 µs | 2.18× | Yjs |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 5.68 ms | 5.94 ms | 24.2 ms | 24.8 ms | 0.234× | Loro |
| `notebook` | Delivery p50 | 235 µs | 290 µs | 125 µs | 148 µs | 1.88× | Yjs |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 6.47 ms | 7.1 ms | 26.3 ms | 26.6 ms | 0.246× | Loro |
| `wire` | Delivery p50 | 709 µs | 730 µs | 786 µs | 871 µs | 0.902× |  |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 1.86 s | 1.89 s | 8.32 s | 8.39 s | 0.224× | Loro |
| `crdt` | Operation p50 | 56.7 µs | 57.7 µs | 288 µs | 294 µs | 0.197× | Loro |
| `crdt` | Operation p95 | 138 µs | 141 µs | 534 µs | 546 µs | 0.257× | Loro |
| `crdt` | Delivery p50 | 104 µs | 108 µs | 536 µs | 551 µs | 0.195× | Loro |
| `crdt` | Delivery p95 | 265 µs | 271 µs | 1.02 ms | 1.05 ms | 0.259× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 1.9 s | 1.92 s | 8.7 s | 9.4 s | 0.218× | Loro |
| `notebook` | Operation p50 | 60 µs | 61.5 µs | 297 µs | 312 µs | 0.202× | Loro |
| `notebook` | Operation p95 | 142 µs | 144 µs | 557 µs | 610 µs | 0.255× | Loro |
| `notebook` | Delivery p50 | 104 µs | 108 µs | 546 µs | 574 µs | 0.19× | Loro |
| `notebook` | Delivery p95 | 264 µs | 267 µs | 1.06 ms | 1.15 ms | 0.25× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 4.16 s | 4.17 s | 12.5 s | 13.5 s | 0.332× | Loro |
| `wire` | Operation p50 | 79 µs | 79.4 µs | 308 µs | 326 µs | 0.256× | Loro |
| `wire` | Operation p95 | 167 µs | 170 µs | 563 µs | 595 µs | 0.296× | Loro |
| `wire` | Delivery p50 | 308 µs | 310 µs | 932 µs | 1 ms | 0.331× | Loro |
| `wire` | Delivery p95 | 515 µs | 522 µs | 1.49 ms | 1.64 ms | 0.346× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 39 ms | 40.8 ms | 236 ms | 248 ms | 0.165× | Loro |
| `crdt` | Delivery p50 | 416 µs | 446 µs | 628 µs | 677 µs | 0.662× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 70.5 ms | 73.1 ms | 274 ms | 289 ms | 0.257× | Loro |
| `notebook` | Delivery p50 | 452 µs | 485 µs | 693 µs | 714 µs | 0.653× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 73.7 ms | 78.1 ms | 306 ms | 346 ms | 0.241× | Loro |
| `wire` | Delivery p50 | 799 µs | 893 µs | 1.43 ms | 1.53 ms | 0.558× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 10.4 ms | 13.6 ms | 1.66 ms | 2.18 ms | 6.28× | Yjs |
| `crdt` | Catch-up bytes | 9.49 KiB | 9.49 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.7 KiB | 13.7 KiB | 14 KiB | 14 KiB | 0.973× |  |
| `notebook` | Catch-up time | 10.2 ms | 15.4 ms | 1.65 ms | 2.31 ms | 6.22× | Yjs |
| `notebook` | Catch-up bytes | 9.49 KiB | 9.49 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.979× |  |
| `wire` | Catch-up time | 14.1 ms | 15.6 ms | 4.61 ms | 5.45 ms | 3.06× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.52 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.7 KiB | 14.7 KiB | 0.999× |  |
