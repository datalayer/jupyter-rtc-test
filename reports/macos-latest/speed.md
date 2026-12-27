# Speed, single consumer: macos-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `26ecc71`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `26ecc71` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 1.1.2 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 6 min 41 s |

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
| `crdt` | Load time | 1.64 ms | 3.52 ms | 2.39 ms | 5.05 ms | 1.46× |  |
| `crdt` | Join time | 665 µs | 1.5 ms | 1.69 ms | 2.1 ms | 2.54× |  |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 162 µs | 341 µs | 1.72 ms | 2.14 ms | 10.6× | Yjs |
| `crdt` | Decode time | 313 µs | 718 µs | 198 µs | 213 µs | 0.633× | Loro |
| `notebook` | Load time | 3.39 ms | 5.8 ms | 3.92 ms | 6.77 ms | 1.16× |  |
| `notebook` | Join time | 916 µs | 1.18 ms | 2 ms | 3.36 ms | 2.18× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 233 µs | 778 µs | 2.31 ms | 2.53 ms | 9.91× | Yjs |
| `notebook` | Decode time | 1.3 ms | 1.91 ms | 190 µs | 206 µs | 0.146× | Loro |
| `wire` | Load time | 5.25 ms | 11.8 ms | 4.42 ms | 11.7 ms | 0.842× |  |
| `wire` | Join time | 4.42 ms | 5.33 ms | 5.36 ms | 8.33 ms | 1.21× |  |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 191 µs | 446 µs | 2.1 ms | 4.76 ms | 11× | Yjs |
| `wire` | Decode time | 637 µs | 1.63 ms | 201 µs | 214 µs | 0.316× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 24.3 ms | 35 ms | 31.3 ms | 34.4 ms | 1.29× |  |
| `crdt` | Join time | 6 ms | 9.4 ms | 22.9 ms | 27 ms | 3.81× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.78 ms | 2.95 ms | 18.3 ms | 24.8 ms | 10.3× | Yjs |
| `crdt` | Decode time | 3.18 ms | 5.07 ms | 1.62 ms | 2.09 ms | 0.509× | Loro |
| `crdt` | Peak memory | 128 MiB | 128 MiB | 214 MiB | 214 MiB | 1.67× | Yjs |
| `notebook` | Load time | 37.1 ms | 54.2 ms | 51.7 ms | 73 ms | 1.39× |  |
| `notebook` | Join time | 8.79 ms | 14 ms | 32.5 ms | 58.4 ms | 3.7× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 1.73 ms | 1.84 ms | 26.7 ms | 35.6 ms | 15.4× | Yjs |
| `notebook` | Decode time | 6.64 ms | 10.3 ms | 1.42 ms | 2.44 ms | 0.213× | Loro |
| `notebook` | Peak memory | 195 MiB | 195 MiB | 272 MiB | 272 MiB | 1.4× | Yjs |
| `wire` | Load time | 42.3 ms | 55.7 ms | 44.6 ms | 59.6 ms | 1.05× |  |
| `wire` | Join time | 15.4 ms | 17.3 ms | 30.5 ms | 32.2 ms | 1.98× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1.96 MiB | 1.85 MiB | 1.85 MiB | 1.89× |  |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 1.68 ms | 3.3 ms | 20.4 ms | 26.8 ms | 12.1× | Yjs |
| `wire` | Decode time | 5.6 ms | 11 ms | 1.51 ms | 1.56 ms | 0.269× | Loro |
| `wire` | Peak memory | 211 MiB | 211 MiB | 244 MiB | 244 MiB | 1.16× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 8.62 µs | 8.88 µs | 2.71 µs | 2.71 µs | 0.314× | Loro |
| `crdt` | Operation p95 | 14.6 µs | 24.6 µs | 8.96 µs | 9.29 µs | 0.614× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 8.67 µs | 9.12 µs | 9.96 µs | 11.6 µs | 1.15× | Yjs |
| `crdt` | Delivery p95 | 14.8 µs | 21.4 µs | 30.2 µs | 38.6 µs | 2.04× |  |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 9.25 µs | 9.33 µs | 3.42 µs | 3.58 µs | 0.369× | Loro |
| `notebook` | Operation p95 | 27.8 µs | 30.9 µs | 12 µs | 21.1 µs | 0.433× |  |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 9.38 µs | 9.71 µs | 10.5 µs | 11.8 µs | 1.12× | Yjs |
| `notebook` | Delivery p95 | 26.9 µs | 33.2 µs | 36.6 µs | 53.1 µs | 1.36× |  |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 15.8 µs | 22 µs | 14.6 µs | 17.1 µs | 0.924× |  |
| `wire` | Operation p95 | 58.7 µs | 63.4 µs | 38 µs | 43.9 µs | 0.648× | Loro |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 731 µs | 894 µs | 484 µs | 513 µs | 0.662× |  |
| `wire` | Delivery p95 | 1.53 ms | 1.98 ms | 769 µs | 914 µs | 0.502× | Loro |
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
| `crdt` | Measured time | 7.12 ms | 11 ms | 1.65 ms | 4.86 ms | 0.232× |  |
| `crdt` | Operation p50 | 91.3 µs | 127 µs | 20.2 µs | 57.9 µs | 0.221× | Loro |
| `crdt` | Operation p95 | 302 µs | 323 µs | 40.8 µs | 87.8 µs | 0.135× | Loro |
| `crdt` | Delivery p50 | 10.6 µs | 26.4 µs | 8.21 µs | 29.4 µs | 0.776× |  |
| `crdt` | Delivery p95 | 40 µs | 46.1 µs | 18 µs | 68.8 µs | 0.45× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 7.29 ms | 8.31 ms | 2.17 ms | 2.34 ms | 0.298× | Loro |
| `notebook` | Operation p50 | 86.5 µs | 92.5 µs | 30.2 µs | 34.6 µs | 0.349× | Loro |
| `notebook` | Operation p95 | 280 µs | 326 µs | 42.5 µs | 52.6 µs | 0.152× | Loro |
| `notebook` | Delivery p50 | 10.5 µs | 13 µs | 8.25 µs | 9.54 µs | 0.783× | Loro |
| `notebook` | Delivery p95 | 49.4 µs | 138 µs | 14.1 µs | 21.4 µs | 0.285× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 40.1 ms | 46.2 ms | 23.7 ms | 31.9 ms | 0.59× | Loro |
| `wire` | Operation p50 | 92.3 µs | 110 µs | 39.9 µs | 55 µs | 0.432× | Loro |
| `wire` | Operation p95 | 296 µs | 350 µs | 124 µs | 174 µs | 0.417× | Loro |
| `wire` | Delivery p50 | 495 µs | 591 µs | 291 µs | 404 µs | 0.589× | Loro |
| `wire` | Delivery p95 | 1.33 ms | 1.57 ms | 826 µs | 1.49 ms | 0.619× |  |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 107 µs | 114 µs | 113 µs | 123 µs | 1.06× |  |
| `crdt` | Operation p95 | 231 µs | 264 µs | 214 µs | 237 µs | 0.924× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 60.4 µs | 65.4 µs | 79.2 µs | 81.4 µs | 1.31× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 108 µs | 133 µs | 133 µs | 137 µs | 1.24× |  |
| `notebook` | Operation p95 | 241 µs | 273 µs | 235 µs | 272 µs | 0.972× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 61 µs | 66.2 µs | 76.2 µs | 81.9 µs | 1.25× |  |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 119 µs | 129 µs | 134 µs | 164 µs | 1.13× |  |
| `wire` | Operation p95 | 241 µs | 313 µs | 270 µs | 293 µs | 1.12× |  |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 1.04 ms | 1.17 ms | 836 µs | 900 µs | 0.801× |  |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 12.9 µs | 16.2 µs | 19.2 µs | 21 µs | 1.49× | Yjs |
| `crdt` | Operation p95 | 49.6 µs | 68.3 µs | 72.2 µs | 87.3 µs | 1.46× |  |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 9.25 µs | 12.2 µs | 31.9 µs | 35.1 µs | 3.45× | Yjs |
| `crdt` | Delivery p95 | 34.8 µs | 63.2 µs | 113 µs | 131 µs | 3.25× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 22.8 µs | 23.8 µs | 31 µs | 34.4 µs | 1.36× | Yjs |
| `notebook` | Operation p95 | 77.3 µs | 100 µs | 101 µs | 163 µs | 1.31× |  |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 14.2 µs | 15 µs | 30.4 µs | 34.6 µs | 2.13× | Yjs |
| `notebook` | Delivery p95 | 47.6 µs | 59.7 µs | 105 µs | 140 µs | 2.21× |  |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 39 µs | 42 µs | 71.8 µs | 98.8 µs | 1.84× | Yjs |
| `wire` | Operation p95 | 142 µs | 153 µs | 245 µs | 259 µs | 1.72× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 475 µs | 520 µs | 512 µs | 654 µs | 1.08× |  |
| `wire` | Delivery p95 | 1.32 ms | 1.36 ms | 1.09 ms | 1.18 ms | 0.825× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.83 µs | 7.46 µs | 3.79 µs | 4.62 µs | 0.555× | Loro |
| `crdt` | Operation p95 | 19.6 µs | 21.2 µs | 11.5 µs | 14 µs | 0.584× |  |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 10.2 µs | 11.3 µs | 23.6 µs | 27.9 µs | 2.31× | Yjs |
| `crdt` | Delivery p95 | 32.7 µs | 35.1 µs | 73.3 µs | 78.9 µs | 2.24× |  |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 6.33 µs | 6.67 µs | 13 µs | 13.3 µs | 2.05× | Yjs |
| `notebook` | Operation p95 | 10.9 µs | 21.8 µs | 20.2 µs | 25.2 µs | 1.85× |  |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 9.67 µs | 10.1 µs | 14.5 µs | 15.1 µs | 1.5× | Yjs |
| `notebook` | Delivery p95 | 19.2 µs | 39.5 µs | 22.8 µs | 47.9 µs | 1.19× |  |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 15.6 µs | 20.1 µs | 23.8 µs | 43.9 µs | 1.53× | Yjs |
| `wire` | Operation p95 | 63.3 µs | 71.5 µs | 70 µs | 90.8 µs | 1.11× |  |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 1.13 ms | 1.36 ms | 350 µs | 516 µs | 0.309× | Loro |
| `wire` | Delivery p95 | 3.09 ms | 3.2 ms | 771 µs | 819 µs | 0.25× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 23.7 µs | 24.1 µs | 3.12 µs | 3.29 µs | 0.132× | Loro |
| `crdt` | Operation p95 | 34.9 µs | 87 µs | 4.38 µs | 10.7 µs | 0.125× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 12.5 µs | 12.9 µs | 27.7 µs | 29 µs | 2.21× | Yjs |
| `crdt` | Delivery p95 | 20 µs | 46 µs | 35.2 µs | 91.2 µs | 1.76× |  |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 60.4 µs | 62.8 µs | 8.75 µs | 9.04 µs | 0.145× | Loro |
| `notebook` | Operation p95 | 199 µs | 220 µs | 11.6 µs | 15.5 µs | 0.0581× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 20.5 µs | 20.7 µs | 14 µs | 14.3 µs | 0.681× | Loro |
| `notebook` | Delivery p95 | 66.1 µs | 76.5 µs | 20.1 µs | 23.1 µs | 0.304× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 88.5 µs | 95.2 µs | 24.6 µs | 36.3 µs | 0.278× | Loro |
| `wire` | Operation p95 | 296 µs | 334 µs | 62.8 µs | 113 µs | 0.212× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 657 µs | 702 µs | 377 µs | 520 µs | 0.574× | Loro |
| `wire` | Delivery p95 | 1.78 ms | 2.3 ms | 665 µs | 1.29 ms | 0.373× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.64 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 186 ms | 193 ms | 17.6 ms | 22 ms | 0.0947× | Loro |
| `crdt` | Operation p50 | 67.2 µs | 67.5 µs | 3.58 µs | 3.83 µs | 0.0533× | Loro |
| `crdt` | Operation p95 | 174 µs | 178 µs | 13 µs | 16 µs | 0.075× | Loro |
| `crdt` | Delivery p50 | 107 µs | 111 µs | 7.92 µs | 8.38 µs | 0.0743× | Loro |
| `crdt` | Delivery p95 | 273 µs | 282 µs | 29 µs | 30.8 µs | 0.106× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 179 ms | 202 ms | 19.8 ms | 24.1 ms | 0.111× | Loro |
| `notebook` | Operation p50 | 64.2 µs | 69.5 µs | 5.75 µs | 5.83 µs | 0.0896× | Loro |
| `notebook` | Operation p95 | 181 µs | 212 µs | 18.5 µs | 20.2 µs | 0.102× | Loro |
| `notebook` | Delivery p50 | 102 µs | 108 µs | 8.29 µs | 8.38 µs | 0.0812× | Loro |
| `notebook` | Delivery p95 | 279 µs | 334 µs | 28.2 µs | 28.9 µs | 0.101× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 872 ms | 1.04 s | 466 ms | 546 ms | 0.535× | Loro |
| `wire` | Operation p50 | 90.5 µs | 99.8 µs | 20.4 µs | 27.3 µs | 0.225× | Loro |
| `wire` | Operation p95 | 239 µs | 247 µs | 60 µs | 67 µs | 0.251× | Loro |
| `wire` | Delivery p50 | 634 µs | 723 µs | 408 µs | 462 µs | 0.643× | Loro |
| `wire` | Delivery p95 | 1.41 ms | 1.67 ms | 699 µs | 780 µs | 0.496× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 18.9 ms | 20.1 ms | 1.96 ms | 2.71 ms | 0.104× | Loro |
| `crdt` | Delivery p50 | 129 µs | 132 µs | 125 µs | 169 µs | 0.97× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 18.4 ms | 23.7 ms | 3.36 ms | 5.38 ms | 0.182× | Loro |
| `notebook` | Delivery p50 | 151 µs | 175 µs | 116 µs | 120 µs | 0.769× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 22.9 ms | 27.8 ms | 4.33 ms | 5.13 ms | 0.189× | Loro |
| `wire` | Delivery p50 | 915 µs | 1.26 ms | 582 µs | 635 µs | 0.636× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 14.3 s | 17.9 s | 129 ms | 208 ms | 0.00901× | Loro |
| `crdt` | Operation p50 | 480 µs | 560 µs | 3.42 µs | 3.83 µs | 0.00712× | Loro |
| `crdt` | Operation p95 | 976 µs | 1.38 ms | 8.08 µs | 17 µs | 0.00828× | Loro |
| `crdt` | Delivery p50 | 928 µs | 1.08 ms | 7.42 µs | 8.25 µs | 0.00799× | Loro |
| `crdt` | Delivery p95 | 1.89 ms | 2.61 ms | 13.2 µs | 33.3 µs | 0.00702× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 13.5 s | 14.9 s | 125 ms | 126 ms | 0.00924× | Loro |
| `notebook` | Operation p50 | 441 µs | 485 µs | 5.12 µs | 5.21 µs | 0.0116× | Loro |
| `notebook` | Operation p95 | 825 µs | 1.04 ms | 5.38 µs | 5.54 µs | 0.00652× | Loro |
| `notebook` | Delivery p50 | 847 µs | 944 µs | 7.08 µs | 7.17 µs | 0.00837× | Loro |
| `notebook` | Delivery p95 | 1.62 ms | 2.04 ms | 7.62 µs | 7.75 µs | 0.00471× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 15.6 s | 15.9 s | 2.41 s | 2.54 s | 0.155× | Loro |
| `wire` | Operation p50 | 408 µs | 418 µs | 8.21 µs | 8.29 µs | 0.0201× | Loro |
| `wire` | Operation p95 | 760 µs | 778 µs | 13.5 µs | 17.3 µs | 0.0177× | Loro |
| `wire` | Delivery p50 | 1.12 ms | 1.17 ms | 220 µs | 221 µs | 0.197× | Loro |
| `wire` | Delivery p95 | 1.85 ms | 1.94 ms | 289 µs | 337 µs | 0.156× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 186 ms | 194 ms | 20.6 ms | 22.2 ms | 0.111× | Loro |
| `crdt` | Delivery p50 | 1.01 ms | 1.09 ms | 156 µs | 165 µs | 0.154× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 211 ms | 240 ms | 29.4 ms | 35.1 ms | 0.14× | Loro |
| `notebook` | Delivery p50 | 1.03 ms | 1.08 ms | 112 µs | 151 µs | 0.109× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 192 ms | 212 ms | 39.3 ms | 43 ms | 0.205× | Loro |
| `wire` | Delivery p50 | 1.52 ms | 1.73 ms | 539 µs | 616 µs | 0.354× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.01 ms | 1.08 ms | 3.7 ms | 4.05 ms | 3.66× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 921 µs | 993 µs | 3.75 ms | 4.1 ms | 4.07× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 3.25 ms | 3.98 ms | 6.58 ms | 6.97 ms | 2.02× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.391× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.994× |  |
