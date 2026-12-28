# Speed, single consumer: macos-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `18c974e`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-28, commit `18c974e` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 8 min 1 s |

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
| `crdt` | Load time | 4.25 ms | 7.9 ms | 4.21 ms | 5.37 ms | 1.01× |  |
| `crdt` | Join time | 1.76 ms | 4.33 ms | 1.26 ms | 1.73 ms | 1.4× |  |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 178 KiB | 178 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.6 ms | 5.65 ms | 188 µs | 461 µs | 8.52× | Yjs |
| `crdt` | Decode time | 228 µs | 294 µs | 459 µs | 886 µs | 0.496× | Loro |
| `notebook` | Load time | 6.27 ms | 8.87 ms | 7.45 ms | 8.19 ms | 0.841× |  |
| `notebook` | Join time | 4.32 ms | 6.11 ms | 1.08 ms | 3.12 ms | 4× |  |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 4.53 ms | 5.67 ms | 215 µs | 1.16 ms | 21.1× | Yjs |
| `notebook` | Decode time | 504 µs | 1.07 ms | 699 µs | 1.92 ms | 0.721× |  |
| `wire` | Load time | 4.85 ms | 15.2 ms | 4.89 ms | 7.21 ms | 0.993× |  |
| `wire` | Join time | 5.25 ms | 7.34 ms | 4.48 ms | 6.24 ms | 1.17× |  |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `wire` | Encode time | 2.75 ms | 5.48 ms | 349 µs | 701 µs | 7.9× | Yjs |
| `wire` | Decode time | 443 µs | 1.26 ms | 1.53 ms | 1.76 ms | 0.289× |  |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 30.5 ms | 43.8 ms | 40.1 ms | 50.4 ms | 0.76× |  |
| `crdt` | Join time | 27.4 ms | 38.9 ms | 8.88 ms | 16.5 ms | 3.09× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.08× | Yjs |
| `crdt` | Encode time | 16.6 ms | 22.8 ms | 1.68 ms | 2.56 ms | 9.92× | Yjs |
| `crdt` | Decode time | 1.86 ms | 2.87 ms | 4.93 ms | 7.93 ms | 0.377× | Loro |
| `crdt` | Peak memory | 222 MiB | 222 MiB | 129 MiB | 129 MiB | 1.73× | Yjs |
| `notebook` | Load time | 42.1 ms | 49.4 ms | 36.9 ms | 43.7 ms | 1.14× |  |
| `notebook` | Join time | 22.3 ms | 31.6 ms | 8.41 ms | 9.01 ms | 2.65× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 20.2 ms | 31.2 ms | 1.68 ms | 4.11 ms | 12.1× | Yjs |
| `notebook` | Decode time | 1.63 ms | 2.9 ms | 6.89 ms | 12.8 ms | 0.236× | Loro |
| `notebook` | Peak memory | 280 MiB | 280 MiB | 196 MiB | 196 MiB | 1.43× | Yjs |
| `wire` | Load time | 54 ms | 57.5 ms | 32.6 ms | 51.3 ms | 1.66× |  |
| `wire` | Join time | 27 ms | 33.5 ms | 15.2 ms | 16.8 ms | 1.78× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1.96 MiB | 1.89× |  |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 19.3 ms | 26.3 ms | 1.69 ms | 1.78 ms | 11.4× | Yjs |
| `wire` | Decode time | 1.73 ms | 1.8 ms | 6.38 ms | 11.8 ms | 0.272× | Loro |
| `wire` | Peak memory | 246 MiB | 246 MiB | 214 MiB | 214 MiB | 1.15× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.96 µs | 3.04 µs | 9.25 µs | 9.46 µs | 0.32× | Loro |
| `crdt` | Operation p95 | 5.71 µs | 7.08 µs | 27.3 µs | 28.8 µs | 0.209× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 8.71 µs | 9.04 µs | 9.58 µs | 9.67 µs | 0.909× |  |
| `crdt` | Delivery p95 | 17.3 µs | 18.1 µs | 26.9 µs | 31.3 µs | 0.643× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.06× | Yjs |
| `notebook` | Operation p50 | 4 µs | 4.58 µs | 9.58 µs | 11.2 µs | 0.417× | Loro |
| `notebook` | Operation p95 | 5.38 µs | 13 µs | 28.6 µs | 30.5 µs | 0.188× |  |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 8.71 µs | 10.1 µs | 10.4 µs | 12.1 µs | 0.839× |  |
| `notebook` | Delivery p95 | 11.5 µs | 31.5 µs | 32.8 µs | 40.3 µs | 0.349× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.07× | Yjs |
| `wire` | Operation p50 | 7.62 µs | 10.7 µs | 11.8 µs | 12.1 µs | 0.644× | Loro |
| `wire` | Operation p95 | 36 µs | 36.7 µs | 36 µs | 39.5 µs | 1× |  |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 277 µs | 387 µs | 360 µs | 378 µs | 0.771× |  |
| `wire` | Delivery p95 | 790 µs | 817 µs | 964 µs | 1.05 ms | 0.819× |  |
| `wire` | Bytes on the wire | 164 KiB | 164 KiB | 43.3 KiB | 43.3 KiB | 3.78× | Yjs |
| `wire` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.07× | Yjs |

## Typing, coalesced

The same 1,000 keystrokes written 20 at a time in one transaction (Yjs) or one commit (Loro), as a binding or a server that coalesces a burst does. An operation is one batch of 20.

Scenario `sequential-typing` with batch=20, ops=1000, round=20.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `crdt` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.32× | Yjs |
| `crdt` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3 KiB | 3 KiB | 3.32× | Yjs |
| `crdt` | Measured time | 1.94 ms | 2.05 ms | 4.96 ms | 5.18 ms | 0.392× | Loro |
| `crdt` | Operation p50 | 25.2 µs | 26 µs | 80.8 µs | 86.8 µs | 0.311× | Loro |
| `crdt` | Operation p95 | 39.1 µs | 45.8 µs | 109 µs | 117 µs | 0.359× | Loro |
| `crdt` | Delivery p50 | 9.21 µs | 9.62 µs | 9.79 µs | 10.7 µs | 0.941× |  |
| `crdt` | Delivery p95 | 16.7 µs | 23.1 µs | 17.8 µs | 20.3 µs | 0.939× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.32 ms | 2.71 ms | 4.97 ms | 5.13 ms | 0.468× | Loro |
| `notebook` | Operation p50 | 32.9 µs | 37.5 µs | 83.2 µs | 85.5 µs | 0.395× | Loro |
| `notebook` | Operation p95 | 50.2 µs | 71.1 µs | 106 µs | 126 µs | 0.475× | Loro |
| `notebook` | Delivery p50 | 9.29 µs | 11.4 µs | 10.5 µs | 11.2 µs | 0.881× |  |
| `notebook` | Delivery p95 | 20.2 µs | 25.7 µs | 15.3 µs | 17.1 µs | 1.32× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 15.9 ms | 35.1 ms | 22.9 ms | 35.8 ms | 0.695× |  |
| `wire` | Operation p50 | 36.9 µs | 59.1 µs | 86.8 µs | 94.3 µs | 0.425× | Loro |
| `wire` | Operation p95 | 53.8 µs | 219 µs | 104 µs | 317 µs | 0.517× |  |
| `wire` | Delivery p50 | 258 µs | 507 µs | 352 µs | 459 µs | 0.734× |  |
| `wire` | Delivery p95 | 401 µs | 1.11 ms | 451 µs | 1.17 ms | 0.89× |  |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 85.8 µs | 95.4 µs | 45.9 µs | 67 µs | 1.87× |  |
| `crdt` | Operation p95 | 177 µs | 198 µs | 107 µs | 162 µs | 1.67× |  |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 78.8 µs | 94.5 µs | 55.9 µs | 86.1 µs | 1.41× |  |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 101 µs | 172 µs | 46.3 µs | 59.5 µs | 2.19× | Yjs |
| `notebook` | Operation p95 | 200 µs | 249 µs | 71.1 µs | 122 µs | 2.82× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 91.1 µs | 102 µs | 56.1 µs | 69.5 µs | 1.62× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 115 µs | 154 µs | 58.8 µs | 66.9 µs | 1.96× | Yjs |
| `wire` | Operation p95 | 201 µs | 244 µs | 128 µs | 138 µs | 1.57× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 1.06 ms | 1.2 ms | 666 µs | 867 µs | 1.58× |  |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 23 µs | 24.7 µs | 14 µs | 14.5 µs | 1.64× | Yjs |
| `crdt` | Operation p95 | 91.5 µs | 124 µs | 40 µs | 55.3 µs | 2.29× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 36 µs | 37.9 µs | 10.6 µs | 11.5 µs | 3.4× | Yjs |
| `crdt` | Delivery p95 | 129 µs | 173 µs | 31.2 µs | 39.4 µs | 4.14× | Yjs |
| `crdt` | Document growth | 40.9 KiB | 40.9 KiB | 23.6 KiB | 23.6 KiB | 1.73× | Yjs |
| `notebook` | Operation p50 | 37.7 µs | 47.6 µs | 26.2 µs | 32.8 µs | 1.44× | Yjs |
| `notebook` | Operation p95 | 196 µs | 236 µs | 102 µs | 150 µs | 1.93× |  |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 36.7 µs | 47.4 µs | 16.4 µs | 19.8 µs | 2.24× | Yjs |
| `notebook` | Delivery p95 | 174 µs | 205 µs | 66.8 µs | 84.2 µs | 2.61× | Yjs |
| `notebook` | Document growth | 55 KiB | 55 KiB | 49.4 KiB | 49.4 KiB | 1.11× | Yjs |
| `wire` | Operation p50 | 158 µs | 234 µs | 67.2 µs | 85.4 µs | 2.35× | Yjs |
| `wire` | Operation p95 | 401 µs | 476 µs | 230 µs | 288 µs | 1.74× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 995 µs | 1.15 ms | 734 µs | 891 µs | 1.36× |  |
| `wire` | Delivery p95 | 2.08 ms | 2.51 ms | 1.74 ms | 2.22 ms | 1.19× |  |
| `wire` | Document growth | 54.7 KiB | 54.7 KiB | 49.4 KiB | 49.4 KiB | 1.11× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 4.33 µs | 4.5 µs | 6.33 µs | 6.71 µs | 0.684× | Loro |
| `crdt` | Operation p95 | 7.25 µs | 12 µs | 18.5 µs | 28.6 µs | 0.391× |  |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 26.7 µs | 27.7 µs | 11.6 µs | 12.2 µs | 2.3× | Yjs |
| `crdt` | Delivery p95 | 40.7 µs | 79 µs | 35.5 µs | 46.6 µs | 1.15× |  |
| `crdt` | Document growth | -62 B | -62 B | -4.54e+04 B | -4.54e+04 B | 0.00137× | Yjs |
| `notebook` | Operation p50 | 7.88 µs | 7.92 µs | 7.08 µs | 16.5 µs | 1.11× |  |
| `notebook` | Operation p95 | 25.4 µs | 33.8 µs | 25.8 µs | 37.9 µs | 0.982× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 19.9 µs | 20.1 µs | 11.7 µs | 32.3 µs | 1.7× |  |
| `notebook` | Delivery p95 | 60 µs | 78.9 µs | 40.2 µs | 57.1 µs | 1.49× |  |
| `notebook` | Document growth | 1.59 KiB | 1.59 KiB | 191 B | 191 B | 8.54× | Yjs |
| `wire` | Operation p50 | 11.4 µs | 12 µs | 10.3 µs | 12.4 µs | 1.11× |  |
| `wire` | Operation p95 | 23.7 µs | 59.5 µs | 47.4 µs | 54.5 µs | 0.5× |  |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 305 µs | 313 µs | 498 µs | 624 µs | 0.612× | Loro |
| `wire` | Delivery p95 | 504 µs | 851 µs | 1.56 ms | 1.65 ms | 0.322× |  |
| `wire` | Document growth | 1.64 KiB | 1.64 KiB | 191 B | 191 B | 8.8× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.12 µs | 3.38 µs | 24.8 µs | 29.6 µs | 0.126× | Loro |
| `crdt` | Operation p95 | 5.58 µs | 9.5 µs | 74.6 µs | 147 µs | 0.0749× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 27.2 µs | 29.3 µs | 14.1 µs | 17.5 µs | 1.92× | Yjs |
| `crdt` | Delivery p95 | 47.9 µs | 85.5 µs | 45.1 µs | 80.8 µs | 1.06× |  |
| `crdt` | Document growth | 1.56 KiB | 1.56 KiB | 3.49 KiB | 3.49 KiB | 0.447× | Loro |
| `notebook` | Operation p50 | 7.62 µs | 8.83 µs | 54.9 µs | 61.4 µs | 0.139× | Loro |
| `notebook` | Operation p95 | 11.2 µs | 43.4 µs | 76.6 µs | 84.3 µs | 0.146× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 16 µs | 18 µs | 18.2 µs | 19.3 µs | 0.881× |  |
| `notebook` | Delivery p95 | 22.5 µs | 86.7 µs | 30.7 µs | 33.2 µs | 0.733× |  |
| `notebook` | Document growth | 2.74 KiB | 2.74 KiB | 74.2 KiB | 74.2 KiB | 0.0369× | Loro |
| `wire` | Operation p50 | 14.4 µs | 16.5 µs | 79.4 µs | 87.3 µs | 0.181× | Loro |
| `wire` | Operation p95 | 56.8 µs | 68.8 µs | 298 µs | 419 µs | 0.191× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 308 µs | 391 µs | 442 µs | 459 µs | 0.696× | Loro |
| `wire` | Delivery p95 | 662 µs | 797 µs | 1.42 ms | 2.24 ms | 0.467× | Loro |
| `wire` | Document growth | 2.75 KiB | 2.75 KiB | 74.2 KiB | 74.2 KiB | 0.037× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 18.2 ms | 18.9 ms | 183 ms | 240 ms | 0.0992× | Loro |
| `crdt` | Operation p50 | 4.29 µs | 4.38 µs | 59.9 µs | 73.6 µs | 0.0716× | Loro |
| `crdt` | Operation p95 | 12.8 µs | 13.8 µs | 152 µs | 256 µs | 0.084× | Loro |
| `crdt` | Delivery p50 | 9.54 µs | 9.75 µs | 99.2 µs | 116 µs | 0.0961× | Loro |
| `crdt` | Delivery p95 | 22.6 µs | 32.1 µs | 239 µs | 361 µs | 0.0945× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 17.4 ms | 20.3 ms | 180 ms | 216 ms | 0.0969× | Loro |
| `notebook` | Operation p50 | 6.33 µs | 6.67 µs | 63.8 µs | 66.8 µs | 0.0993× | Loro |
| `notebook` | Operation p95 | 12.9 µs | 14.2 µs | 136 µs | 184 µs | 0.0947× | Loro |
| `notebook` | Delivery p50 | 8.96 µs | 9.33 µs | 100 µs | 104 µs | 0.0896× | Loro |
| `notebook` | Delivery p95 | 14.7 µs | 19.4 µs | 219 µs | 308 µs | 0.0671× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 530 ms | 647 ms | 723 ms | 856 ms | 0.733× | Loro |
| `wire` | Operation p50 | 16.8 µs | 20.7 µs | 78.4 µs | 92.9 µs | 0.214× | Loro |
| `wire` | Operation p95 | 78.8 µs | 89.9 µs | 211 µs | 248 µs | 0.374× | Loro |
| `wire` | Delivery p50 | 376 µs | 419 µs | 488 µs | 562 µs | 0.771× | Loro |
| `wire` | Delivery p95 | 819 µs | 1.01 ms | 1.33 ms | 1.58 ms | 0.616× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 4.61 ms | 6.04 ms | 29.3 ms | 39.1 ms | 0.157× | Loro |
| `crdt` | Delivery p50 | 167 µs | 364 µs | 193 µs | 319 µs | 0.865× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 7.81 ms | 8.63 ms | 30.7 ms | 41.3 ms | 0.254× | Loro |
| `notebook` | Delivery p50 | 178 µs | 324 µs | 154 µs | 282 µs | 1.16× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 5.45 ms | 7.43 ms | 23.5 ms | 39.8 ms | 0.232× | Loro |
| `wire` | Delivery p50 | 770 µs | 962 µs | 994 µs | 1.35 ms | 0.774× |  |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 265 ms | 282 ms | 15.3 s | 18.5 s | 0.0174× | Loro |
| `crdt` | Operation p50 | 4.58 µs | 4.79 µs | 507 µs | 538 µs | 0.00904× | Loro |
| `crdt` | Operation p95 | 21.4 µs | 25.9 µs | 992 µs | 1.49 ms | 0.0216× | Loro |
| `crdt` | Delivery p50 | 10 µs | 10.5 µs | 980 µs | 1.03 ms | 0.0103× | Loro |
| `crdt` | Delivery p95 | 42.8 µs | 50.2 µs | 1.94 ms | 2.82 ms | 0.0221× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 270 ms | 301 ms | 14.1 s | 17.2 s | 0.0192× | Loro |
| `notebook` | Operation p50 | 7 µs | 7.67 µs | 489 µs | 552 µs | 0.0143× | Loro |
| `notebook` | Operation p95 | 25 µs | 28.9 µs | 925 µs | 1.33 ms | 0.0271× | Loro |
| `notebook` | Delivery p50 | 10.1 µs | 10.8 µs | 944 µs | 1.09 ms | 0.0107× | Loro |
| `notebook` | Delivery p95 | 35.8 µs | 40.7 µs | 1.79 ms | 2.47 ms | 0.02× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 3.36 s | 6.29 s | 21.2 s | 26.3 s | 0.159× | Loro |
| `wire` | Operation p50 | 12.1 µs | 21.8 µs | 490 µs | 588 µs | 0.0247× | Loro |
| `wire` | Operation p95 | 19.1 µs | 82.8 µs | 1.09 ms | 1.33 ms | 0.0176× | Loro |
| `wire` | Delivery p50 | 307 µs | 556 µs | 1.43 ms | 1.94 ms | 0.215× | Loro |
| `wire` | Delivery p95 | 440 µs | 1.03 ms | 3.24 ms | 3.93 ms | 0.136× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 787 KiB | 787 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 21.4 ms | 22.5 ms | 179 ms | 181 ms | 0.12× | Loro |
| `crdt` | Delivery p50 | 143 µs | 149 µs | 969 µs | 999 µs | 0.147× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 788 KiB | 788 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 41.7 ms | 43.4 ms | 213 ms | 216 ms | 0.196× | Loro |
| `notebook` | Delivery p50 | 208 µs | 219 µs | 978 µs | 1.16 ms | 0.213× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 788 KiB | 788 KiB | 1.15 MiB | 1.15 MiB | 0.671× | Loro |
| `wire` | Measured time | 48.6 ms | 50.9 ms | 226 ms | 248 ms | 0.216× | Loro |
| `wire` | Delivery p50 | 748 µs | 777 µs | 1.91 ms | 2.11 ms | 0.391× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 3.33 ms | 3.65 ms | 1.01 ms | 1.11 ms | 3.31× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.4 KiB | 13.4 KiB | 14 KiB | 14 KiB | 0.956× |  |
| `notebook` | Catch-up time | 3.28 ms | 3.51 ms | 1.01 ms | 1.12 ms | 3.25× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 13.9 KiB | 13.9 KiB | 14.7 KiB | 14.7 KiB | 0.947× |  |
| `wire` | Catch-up time | 6.23 ms | 8.27 ms | 3.64 ms | 4.27 ms | 1.71× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.977× |  |
