# Speed, single consumer: macos-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `bf68664`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `bf68664` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.1.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 8 min 58 s |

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
| `crdt` | Load time | 3.74 ms | 7.05 ms | 1.93 ms | 2.62 ms | 1.94× | Yjs |
| `crdt` | Join time | 3.48 ms | 3.9 ms | 906 µs | 1.57 ms | 3.84× |  |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 3.5 ms | 3.95 ms | 250 µs | 840 µs | 14× | Yjs |
| `crdt` | Decode time | 334 µs | 342 µs | 428 µs | 764 µs | 0.779× |  |
| `notebook` | Load time | 4.32 ms | 5.18 ms | 3.96 ms | 7.26 ms | 1.09× |  |
| `notebook` | Join time | 2.4 ms | 2.7 ms | 1.32 ms | 1.75 ms | 1.82× |  |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.41 ms | 3.07 ms | 199 µs | 260 µs | 12.1× | Yjs |
| `notebook` | Decode time | 274 µs | 538 µs | 722 µs | 892 µs | 0.379× | Loro |
| `wire` | Load time | 4.11 ms | 10.1 ms | 3.86 ms | 7.37 ms | 1.07× |  |
| `wire` | Join time | 7.9 ms | 9.28 ms | 4.85 ms | 5.35 ms | 1.63× |  |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.53 ms | 4.71 ms | 237 µs | 921 µs | 10.6× | Yjs |
| `wire` | Decode time | 198 µs | 368 µs | 1.01 ms | 4.43 ms | 0.196× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 20.5 ms | 30.3 ms | 37.3 ms | 40.5 ms | 0.55× |  |
| `crdt` | Join time | 14.4 ms | 18.8 ms | 9.64 ms | 10.7 ms | 1.5× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 11.5 ms | 13.4 ms | 2.36 ms | 3.55 ms | 4.86× | Yjs |
| `crdt` | Decode time | 1.01 ms | 1.22 ms | 3.15 ms | 4.94 ms | 0.319× | Loro |
| `crdt` | Peak memory | 215 MiB | 215 MiB | 129 MiB | 129 MiB | 1.66× | Yjs |
| `notebook` | Load time | 33.9 ms | 44 ms | 33.5 ms | 36.9 ms | 1.01× |  |
| `notebook` | Join time | 18.9 ms | 28.8 ms | 7.18 ms | 8.89 ms | 2.63× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 17.5 ms | 22.2 ms | 1.64 ms | 2.31 ms | 10.7× | Yjs |
| `notebook` | Decode time | 1.24 ms | 2.4 ms | 4.69 ms | 5.22 ms | 0.265× | Loro |
| `notebook` | Peak memory | 274 MiB | 274 MiB | 196 MiB | 196 MiB | 1.4× | Yjs |
| `wire` | Load time | 33.2 ms | 38.3 ms | 35.4 ms | 39 ms | 0.94× |  |
| `wire` | Join time | 22.3 ms | 31.2 ms | 9.59 ms | 13.9 ms | 2.33× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1.96 MiB | 1.89× |  |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 18.1 ms | 22 ms | 1.59 ms | 1.69 ms | 11.4× | Yjs |
| `wire` | Decode time | 1.32 ms | 1.45 ms | 4.57 ms | 4.98 ms | 0.29× | Loro |
| `wire` | Peak memory | 244 MiB | 244 MiB | 214 MiB | 214 MiB | 1.14× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.58 µs | 3.71 µs | 9.17 µs | 9.25 µs | 0.391× | Loro |
| `crdt` | Operation p95 | 12 µs | 16.1 µs | 29.4 µs | 38.8 µs | 0.409× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 13.3 µs | 14 µs | 9.33 µs | 9.5 µs | 1.42× | Yjs |
| `crdt` | Delivery p95 | 51 µs | 51.5 µs | 35.4 µs | 40 µs | 1.44× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 3.71 µs | 4.33 µs | 10.3 µs | 10.8 µs | 0.359× | Loro |
| `notebook` | Operation p95 | 12.7 µs | 15.3 µs | 36.5 µs | 44.1 µs | 0.348× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11.9 µs | 12.8 µs | 11.2 µs | 11.5 µs | 1.06× |  |
| `notebook` | Delivery p95 | 39.6 µs | 44.5 µs | 48.9 µs | 52.1 µs | 0.809× | Loro |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 15.7 µs | 22.2 µs | 13.5 µs | 13.6 µs | 1.16× | Yjs |
| `wire` | Operation p95 | 46.5 µs | 55.8 µs | 46.4 µs | 50.2 µs | 1× |  |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 596 µs | 652 µs | 556 µs | 626 µs | 1.07× |  |
| `wire` | Delivery p95 | 942 µs | 1.12 ms | 1.34 ms | 1.59 ms | 0.703× | Loro |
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
| `crdt` | Measured time | 2.08 ms | 4.42 ms | 8.88 ms | 9.21 ms | 0.234× | Loro |
| `crdt` | Operation p50 | 22.3 µs | 58.7 µs | 98.4 µs | 107 µs | 0.227× | Loro |
| `crdt` | Operation p95 | 67.3 µs | 102 µs | 325 µs | 448 µs | 0.207× | Loro |
| `crdt` | Delivery p50 | 10.2 µs | 32 µs | 12.2 µs | 12.6 µs | 0.839× |  |
| `crdt` | Delivery p95 | 32.3 µs | 67.7 µs | 57.5 µs | 96.8 µs | 0.562× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 4.27 ms | 7.05 ms | 7.54 ms | 14.7 ms | 0.566× |  |
| `notebook` | Operation p50 | 32.9 µs | 82.5 µs | 89.4 µs | 268 µs | 0.368× | Loro |
| `notebook` | Operation p95 | 137 µs | 191 µs | 311 µs | 373 µs | 0.442× | Loro |
| `notebook` | Delivery p50 | 11.5 µs | 35.4 µs | 14.5 µs | 49.5 µs | 0.798× |  |
| `notebook` | Delivery p95 | 109 µs | 240 µs | 94.2 µs | 108 µs | 1.16× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 39 ms | 40.4 ms | 54.1 ms | 69.4 ms | 0.722× | Loro |
| `wire` | Operation p50 | 55 µs | 102 µs | 110 µs | 152 µs | 0.5× |  |
| `wire` | Operation p95 | 184 µs | 252 µs | 344 µs | 448 µs | 0.535× | Loro |
| `wire` | Delivery p50 | 680 µs | 749 µs | 863 µs | 1.12 ms | 0.788× |  |
| `wire` | Delivery p95 | 1.02 ms | 1.71 ms | 2 ms | 2.15 ms | 0.509× |  |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 102 µs | 117 µs | 52 µs | 63.2 µs | 1.97× | Yjs |
| `crdt` | Operation p95 | 206 µs | 233 µs | 115 µs | 143 µs | 1.79× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 101 µs | 117 µs | 67.4 µs | 77.9 µs | 1.5× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 113 µs | 167 µs | 63.2 µs | 75 µs | 1.78× | Yjs |
| `notebook` | Operation p95 | 204 µs | 229 µs | 142 µs | 184 µs | 1.44× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 83.5 µs | 132 µs | 71.4 µs | 131 µs | 1.17× |  |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 113 µs | 120 µs | 66.4 µs | 89.9 µs | 1.7× | Yjs |
| `wire` | Operation p95 | 286 µs | 549 µs | 130 µs | 180 µs | 2.2× |  |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 805 µs | 1.01 ms | 1 ms | 1.17 ms | 0.802× |  |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 22.3 µs | 28.9 µs | 16.5 µs | 17.8 µs | 1.36× | Yjs |
| `crdt` | Operation p95 | 117 µs | 140 µs | 78.2 µs | 87 µs | 1.49× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 37.6 µs | 43.5 µs | 12.4 µs | 13.8 µs | 3.03× | Yjs |
| `crdt` | Delivery p95 | 168 µs | 203 µs | 56 µs | 67 µs | 3× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 33.8 µs | 38 µs | 27.2 µs | 64 µs | 1.24× |  |
| `notebook` | Operation p95 | 116 µs | 192 µs | 112 µs | 159 µs | 1.04× |  |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 33.4 µs | 35.4 µs | 16.2 µs | 32.5 µs | 2.06× |  |
| `notebook` | Delivery p95 | 132 µs | 168 µs | 63.4 µs | 90.6 µs | 2.08× |  |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 106 µs | 109 µs | 65.8 µs | 71 µs | 1.62× | Yjs |
| `wire` | Operation p95 | 276 µs | 298 µs | 208 µs | 246 µs | 1.33× |  |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 741 µs | 844 µs | 792 µs | 839 µs | 0.935× |  |
| `wire` | Delivery p95 | 1.32 ms | 1.85 ms | 1.63 ms | 1.89 ms | 0.813× |  |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 4.83 µs | 10.9 µs | 6.04 µs | 7.17 µs | 0.8× |  |
| `crdt` | Operation p95 | 16.7 µs | 27.5 µs | 16.8 µs | 28.7 µs | 0.992× |  |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 29.1 µs | 73.2 µs | 11.3 µs | 13.3 µs | 2.57× | Yjs |
| `crdt` | Delivery p95 | 97.7 µs | 132 µs | 31.1 µs | 67.4 µs | 3.14× |  |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 6.5 µs | 17.3 µs | 8.25 µs | 16.3 µs | 0.788× |  |
| `notebook` | Operation p95 | 23 µs | 38 µs | 23.7 µs | 40.9 µs | 0.972× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 16.3 µs | 36.8 µs | 12.8 µs | 32 µs | 1.28× |  |
| `notebook` | Delivery p95 | 65.4 µs | 92.4 µs | 39.6 µs | 44.7 µs | 1.65× |  |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 34.4 µs | 44.7 µs | 14.7 µs | 16 µs | 2.34× | Yjs |
| `wire` | Operation p95 | 87.2 µs | 88.8 µs | 58.3 µs | 72.9 µs | 1.49× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 677 µs | 798 µs | 819 µs | 1.1 ms | 0.827× |  |
| `wire` | Delivery p95 | 1.17 ms | 1.35 ms | 2.02 ms | 2.35 ms | 0.58× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 4.25 µs | 9.08 µs | 28.6 µs | 73.1 µs | 0.149× | Loro |
| `crdt` | Operation p95 | 13.9 µs | 21.3 µs | 97 µs | 120 µs | 0.143× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 36.2 µs | 86.9 µs | 16 µs | 44 µs | 2.27× |  |
| `crdt` | Delivery p95 | 118 µs | 153 µs | 62.7 µs | 72.9 µs | 1.89× |  |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 7.46 µs | 8.33 µs | 63.8 µs | 138 µs | 0.117× | Loro |
| `notebook` | Operation p95 | 22.8 µs | 28.1 µs | 237 µs | 344 µs | 0.0963× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 16.8 µs | 18.6 µs | 21.8 µs | 50.6 µs | 0.767× | Loro |
| `notebook` | Delivery p95 | 53.3 µs | 68.4 µs | 89.5 µs | 128 µs | 0.595× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 24.2 µs | 40.9 µs | 102 µs | 105 µs | 0.238× | Loro |
| `wire` | Operation p95 | 76.7 µs | 116 µs | 333 µs | 380 µs | 0.23× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 562 µs | 689 µs | 559 µs | 614 µs | 1.01× |  |
| `wire` | Delivery p95 | 932 µs | 1.66 ms | 1.68 ms | 1.94 ms | 0.556× |  |
| `wire` | Document growth | 2.63 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 20.6 ms | 23.8 ms | 220 ms | 224 ms | 0.0936× | Loro |
| `crdt` | Operation p50 | 3.79 µs | 4.5 µs | 72.2 µs | 75.8 µs | 0.0525× | Loro |
| `crdt` | Operation p95 | 14.6 µs | 19.1 µs | 204 µs | 242 µs | 0.0713× | Loro |
| `crdt` | Delivery p50 | 8.29 µs | 9.96 µs | 109 µs | 121 µs | 0.0758× | Loro |
| `crdt` | Delivery p95 | 31.3 µs | 35.4 µs | 307 µs | 354 µs | 0.102× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 26.6 ms | 33.6 ms | 218 ms | 254 ms | 0.122× | Loro |
| `notebook` | Operation p50 | 6.46 µs | 7.17 µs | 73.7 µs | 88 µs | 0.0876× | Loro |
| `notebook` | Operation p95 | 32.9 µs | 41.1 µs | 204 µs | 235 µs | 0.161× | Loro |
| `notebook` | Delivery p50 | 9.62 µs | 10.6 µs | 112 µs | 129 µs | 0.0863× | Loro |
| `notebook` | Delivery p95 | 36 µs | 41.2 µs | 276 µs | 354 µs | 0.13× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 466 ms | 504 ms | 846 ms | 1.06 s | 0.55× | Loro |
| `wire` | Operation p50 | 16.1 µs | 18.2 µs | 83.2 µs | 109 µs | 0.194× | Loro |
| `wire` | Operation p95 | 61.5 µs | 65.9 µs | 227 µs | 272 µs | 0.27× | Loro |
| `wire` | Delivery p50 | 369 µs | 430 µs | 663 µs | 868 µs | 0.557× | Loro |
| `wire` | Delivery p95 | 799 µs | 818 µs | 1.44 ms | 1.62 ms | 0.554× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.47 ms | 2.99 ms | 21.5 ms | 22.2 ms | 0.115× | Loro |
| `crdt` | Delivery p50 | 127 µs | 169 µs | 135 µs | 237 µs | 0.938× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 3.82 ms | 10.7 ms | 22.1 ms | 24.1 ms | 0.173× | Loro |
| `notebook` | Delivery p50 | 128 µs | 165 µs | 146 µs | 278 µs | 0.877× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 5.56 ms | 7.34 ms | 24.9 ms | 29.1 ms | 0.224× | Loro |
| `wire` | Delivery p50 | 766 µs | 803 µs | 1.04 ms | 1.31 ms | 0.739× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 161 ms | 190 ms | 16.1 s | 17.2 s | 0.01× | Loro |
| `crdt` | Operation p50 | 3.79 µs | 3.83 µs | 503 µs | 559 µs | 0.00754× | Loro |
| `crdt` | Operation p95 | 10.9 µs | 15 µs | 1.19 ms | 1.29 ms | 0.00913× | Loro |
| `crdt` | Delivery p50 | 8 µs | 8.04 µs | 969 µs | 1.07 ms | 0.00825× | Loro |
| `crdt` | Delivery p95 | 21 µs | 28.3 µs | 2.24 ms | 2.43 ms | 0.00935× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 201 ms | 241 ms | 16.5 s | 19.1 s | 0.0122× | Loro |
| `notebook` | Operation p50 | 5.62 µs | 5.75 µs | 537 µs | 592 µs | 0.0105× | Loro |
| `notebook` | Operation p95 | 19.5 µs | 26.3 µs | 1.32 ms | 1.52 ms | 0.0147× | Loro |
| `notebook` | Delivery p50 | 8.08 µs | 8.33 µs | 1.02 ms | 1.14 ms | 0.00795× | Loro |
| `notebook` | Delivery p95 | 29.5 µs | 34.8 µs | 2.44 ms | 2.75 ms | 0.0121× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 4.55 s | 5.59 s | 27.3 s | 28.4 s | 0.167× | Loro |
| `wire` | Operation p50 | 13.8 µs | 18.3 µs | 573 µs | 604 µs | 0.024× | Loro |
| `wire` | Operation p95 | 56.2 µs | 63.2 µs | 1.34 ms | 1.44 ms | 0.042× | Loro |
| `wire` | Delivery p50 | 371 µs | 485 µs | 2.06 ms | 2.12 ms | 0.18× | Loro |
| `wire` | Delivery p95 | 792 µs | 868 µs | 3.92 ms | 4.26 ms | 0.202× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 18.9 ms | 20.8 ms | 210 ms | 231 ms | 0.0898× | Loro |
| `crdt` | Delivery p50 | 144 µs | 174 µs | 1.23 ms | 1.27 ms | 0.117× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 30.6 ms | 39.4 ms | 227 ms | 246 ms | 0.135× | Loro |
| `notebook` | Delivery p50 | 148 µs | 176 µs | 1.01 ms | 1.16 ms | 0.147× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 56.8 ms | 59.4 ms | 227 ms | 240 ms | 0.25× | Loro |
| `wire` | Delivery p50 | 978 µs | 1.13 ms | 1.91 ms | 1.97 ms | 0.511× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 4.3 ms | 5.6 ms | 1.09 ms | 1.31 ms | 3.96× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 4.84 ms | 5.91 ms | 1.3 ms | 1.32 ms | 3.72× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 8.13 ms | 10.7 ms | 4.44 ms | 5.03 ms | 1.83× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
