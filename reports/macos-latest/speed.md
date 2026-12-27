# Speed, single consumer: macos-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `6d9b86d`, CI (GitHub Actions macos26 ARM64).

## Environment

| | |
|---|---|
| Platform | `macos-latest` |
| Ran on | CI (GitHub Actions macos26 ARM64) |
| Date, commit | 2026-12-27, commit `6d9b86d` |
| OS | macOS-26.7.3-arm64-arm-64bit-Mach-O |
| CPU | Apple M1 (Virtual), 3 logical CPUs, arm64 |
| Memory | 7.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 1.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 8 min 2 s |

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
| `crdt` | Load time | 1.42 ms | 1.77 ms | 3.88 ms | 6.27 ms | 2.73× | Yjs |
| `crdt` | Join time | 561 µs | 617 µs | 1.36 ms | 1.74 ms | 2.42× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 162 µs | 181 µs | 1.48 ms | 3.3 ms | 9.11× | Yjs |
| `crdt` | Decode time | 288 µs | 350 µs | 161 µs | 493 µs | 0.557× |  |
| `notebook` | Load time | 3.78 ms | 8.93 ms | 3.65 ms | 4.57 ms | 0.967× |  |
| `notebook` | Join time | 952 µs | 1.85 ms | 2 ms | 2.12 ms | 2.1× |  |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 182 µs | 482 µs | 1.76 ms | 3.32 ms | 9.66× | Yjs |
| `notebook` | Decode time | 584 µs | 733 µs | 205 µs | 218 µs | 0.35× | Loro |
| `wire` | Load time | 3.22 ms | 4.12 ms | 3.61 ms | 3.78 ms | 1.12× |  |
| `wire` | Join time | 4.29 ms | 5.71 ms | 4.18 ms | 4.71 ms | 0.974× |  |
| `wire` | Join bytes | 100 KiB | 200 KiB | 191 KiB | 191 KiB | 1.91× |  |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 182 µs | 435 µs | 1.77 ms | 1.85 ms | 9.74× | Yjs |
| `wire` | Decode time | 587 µs | 1.09 ms | 175 µs | 187 µs | 0.298× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 25.4 ms | 30 ms | 36.4 ms | 53.2 ms | 1.43× |  |
| `crdt` | Join time | 6.39 ms | 8.09 ms | 24.8 ms | 41.7 ms | 3.87× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.58 ms | 2.42 ms | 19.8 ms | 24.9 ms | 12.6× | Yjs |
| `crdt` | Decode time | 3.56 ms | 6.18 ms | 1.09 ms | 1.25 ms | 0.307× | Loro |
| `crdt` | Peak memory | 128 MiB | 128 MiB | 214 MiB | 214 MiB | 1.67× | Yjs |
| `notebook` | Load time | 48.2 ms | 50.2 ms | 34.6 ms | 36.9 ms | 0.718× | Loro |
| `notebook` | Join time | 10.4 ms | 12.4 ms | 21.7 ms | 26.7 ms | 2.08× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 3.4 ms | 4.08 ms | 19.4 ms | 25.5 ms | 5.71× | Yjs |
| `notebook` | Decode time | 5.79 ms | 7.94 ms | 1.46 ms | 1.72 ms | 0.252× | Loro |
| `notebook` | Peak memory | 195 MiB | 195 MiB | 272 MiB | 272 MiB | 1.4× | Yjs |
| `wire` | Load time | 33.6 ms | 34.2 ms | 33.3 ms | 35.5 ms | 0.989× |  |
| `wire` | Join time | 11.1 ms | 19 ms | 27.7 ms | 32.9 ms | 2.5× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 1.73 ms | 2.02 ms | 21.7 ms | 27.8 ms | 12.6× | Yjs |
| `wire` | Decode time | 5.46 ms | 7.78 ms | 1.17 ms | 1.62 ms | 0.214× | Loro |
| `wire` | Peak memory | 212 MiB | 212 MiB | 241 MiB | 241 MiB | 1.14× | Yjs |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 8.71 µs | 9 µs | 2.71 µs | 3.17 µs | 0.311× | Loro |
| `crdt` | Operation p95 | 11.8 µs | 29.4 µs | 9.08 µs | 10.2 µs | 0.77× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 8.42 µs | 9.08 µs | 10.6 µs | 11.6 µs | 1.26× | Yjs |
| `crdt` | Delivery p95 | 12.3 µs | 29 µs | 30.8 µs | 38.5 µs | 2.5× |  |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 10.3 µs | 10.6 µs | 4.29 µs | 4.5 µs | 0.417× | Loro |
| `notebook` | Operation p95 | 31.4 µs | 41 µs | 13.8 µs | 18.9 µs | 0.44× |  |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 10.6 µs | 10.8 µs | 11.8 µs | 13.1 µs | 1.11× |  |
| `notebook` | Delivery p95 | 37.5 µs | 43.7 µs | 40.2 µs | 47.8 µs | 1.07× |  |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 14.8 µs | 15 µs | 11.7 µs | 15.2 µs | 0.791× |  |
| `wire` | Operation p95 | 39.8 µs | 40.7 µs | 32 µs | 33.9 µs | 0.802× | Loro |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 426 µs | 446 µs | 334 µs | 448 µs | 0.784× |  |
| `wire` | Delivery p95 | 1.02 ms | 1.09 ms | 651 µs | 658 µs | 0.636× | Loro |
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
| `crdt` | Measured time | 6.97 ms | 8.79 ms | 2.48 ms | 4.97 ms | 0.356× |  |
| `crdt` | Operation p50 | 85.4 µs | 89.3 µs | 22.6 µs | 56.9 µs | 0.265× | Loro |
| `crdt` | Operation p95 | 286 µs | 298 µs | 58.3 µs | 84.6 µs | 0.204× | Loro |
| `crdt` | Delivery p50 | 9.96 µs | 11 µs | 9.75 µs | 28.5 µs | 0.979× |  |
| `crdt` | Delivery p95 | 29.7 µs | 40.6 µs | 29.5 µs | 66.7 µs | 0.992× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 5.34 ms | 12.1 ms | 2.12 ms | 2.6 ms | 0.398× | Loro |
| `notebook` | Operation p50 | 93.9 µs | 248 µs | 31 µs | 31.9 µs | 0.331× | Loro |
| `notebook` | Operation p95 | 112 µs | 312 µs | 44.2 µs | 150 µs | 0.394× |  |
| `notebook` | Delivery p50 | 11.7 µs | 31.2 µs | 8.29 µs | 9.25 µs | 0.711× | Loro |
| `notebook` | Delivery p95 | 17.9 µs | 51.6 µs | 13.3 µs | 33.4 µs | 0.744× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 40.2 ms | 82 ms | 20.6 ms | 24 ms | 0.512× | Loro |
| `wire` | Operation p50 | 101 µs | 108 µs | 39.9 µs | 74.8 µs | 0.394× | Loro |
| `wire` | Operation p95 | 271 µs | 421 µs | 108 µs | 134 µs | 0.4× | Loro |
| `wire` | Delivery p50 | 540 µs | 815 µs | 344 µs | 404 µs | 0.637× | Loro |
| `wire` | Delivery p95 | 1.18 ms | 3.24 ms | 589 µs | 621 µs | 0.498× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 102 µs | 104 µs | 64.5 µs | 106 µs | 0.633× |  |
| `crdt` | Operation p95 | 196 µs | 217 µs | 156 µs | 196 µs | 0.795× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 59.7 µs | 64.5 µs | 57.7 µs | 70.1 µs | 0.966× |  |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 84.6 µs | 115 µs | 123 µs | 125 µs | 1.46× |  |
| `notebook` | Operation p95 | 219 µs | 229 µs | 211 µs | 236 µs | 0.964× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 54 µs | 56.5 µs | 71.6 µs | 75.9 µs | 1.33× | Yjs |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 82.3 µs | 105 µs | 117 µs | 124 µs | 1.42× |  |
| `wire` | Operation p95 | 209 µs | 236 µs | 211 µs | 262 µs | 1.01× |  |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 709 µs | 748 µs | 565 µs | 595 µs | 0.797× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 12.9 µs | 15.4 µs | 20.7 µs | 21.8 µs | 1.61× | Yjs |
| `crdt` | Operation p95 | 24 µs | 55.1 µs | 44.2 µs | 71.5 µs | 1.84× |  |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 9.58 µs | 11.1 µs | 33.8 µs | 36 µs | 3.53× | Yjs |
| `crdt` | Delivery p95 | 20.4 µs | 38 µs | 68.5 µs | 122 µs | 3.36× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 24 µs | 25.6 µs | 30.6 µs | 33.6 µs | 1.27× | Yjs |
| `notebook` | Operation p95 | 48.3 µs | 93.1 µs | 99.9 µs | 116 µs | 2.07× |  |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 14.3 µs | 14.9 µs | 30 µs | 32.2 µs | 2.1× | Yjs |
| `notebook` | Delivery p95 | 28.9 µs | 57.2 µs | 106 µs | 122 µs | 3.68× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 41.8 µs | 45.5 µs | 58.6 µs | 67.7 µs | 1.4× | Yjs |
| `wire` | Operation p95 | 143 µs | 168 µs | 172 µs | 179 µs | 1.21× |  |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 512 µs | 548 µs | 357 µs | 446 µs | 0.698× | Loro |
| `wire` | Delivery p95 | 1.27 ms | 1.41 ms | 836 µs | 893 µs | 0.655× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.75 µs | 6.88 µs | 4.04 µs | 10.1 µs | 0.599× |  |
| `crdt` | Operation p95 | 8.83 µs | 9.25 µs | 11.8 µs | 15.8 µs | 1.33× |  |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 10.3 µs | 10.8 µs | 23.5 µs | 69 µs | 2.28× | Yjs |
| `crdt` | Delivery p95 | 12.8 µs | 13.1 µs | 74.7 µs | 89.1 µs | 5.82× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 6.5 µs | 15.8 µs | 13.5 µs | 15.5 µs | 2.07× |  |
| `notebook` | Operation p95 | 17.8 µs | 21.2 µs | 32.6 µs | 50.6 µs | 1.83× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 10.1 µs | 29.3 µs | 15.5 µs | 16.5 µs | 1.53× |  |
| `notebook` | Delivery p95 | 31.1 µs | 37.2 µs | 50.4 µs | 52.1 µs | 1.62× |  |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 12.8 µs | 13.5 µs | 29.2 µs | 37.4 µs | 2.28× | Yjs |
| `wire` | Operation p95 | 44.5 µs | 49.5 µs | 87.9 µs | 106 µs | 1.97× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 912 µs | 963 µs | 373 µs | 480 µs | 0.408× | Loro |
| `wire` | Delivery p95 | 2.25 ms | 2.44 ms | 768 µs | 882 µs | 0.342× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 24.4 µs | 27.4 µs | 3.33 µs | 3.62 µs | 0.137× | Loro |
| `crdt` | Operation p95 | 39 µs | 82.7 µs | 6.67 µs | 9.71 µs | 0.171× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 12.5 µs | 15.2 µs | 29.2 µs | 30.7 µs | 2.33× | Yjs |
| `crdt` | Delivery p95 | 18.9 µs | 44.5 µs | 52.1 µs | 84.3 µs | 2.75× |  |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 56.2 µs | 60.9 µs | 8.46 µs | 8.83 µs | 0.15× | Loro |
| `notebook` | Operation p95 | 110 µs | 176 µs | 10.9 µs | 11.7 µs | 0.0992× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 18.2 µs | 19.5 µs | 13.5 µs | 13.8 µs | 0.741× | Loro |
| `notebook` | Delivery p95 | 29.7 µs | 69.3 µs | 18.3 µs | 19.4 µs | 0.617× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 92.1 µs | 106 µs | 16.8 µs | 18.2 µs | 0.183× | Loro |
| `wire` | Operation p95 | 262 µs | 299 µs | 36.4 µs | 57.4 µs | 0.139× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 703 µs | 819 µs | 339 µs | 343 µs | 0.483× | Loro |
| `wire` | Delivery p95 | 1.6 ms | 1.89 ms | 537 µs | 627 µs | 0.335× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.63 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 164 ms | 188 ms | 20.2 ms | 21.3 ms | 0.123× | Loro |
| `crdt` | Operation p50 | 61 µs | 71.6 µs | 3.75 µs | 3.92 µs | 0.0614× | Loro |
| `crdt` | Operation p95 | 122 µs | 190 µs | 15.8 µs | 19.5 µs | 0.129× | Loro |
| `crdt` | Delivery p50 | 101 µs | 114 µs | 8 µs | 8.46 µs | 0.0793× | Loro |
| `crdt` | Delivery p95 | 182 µs | 313 µs | 30.8 µs | 33.4 µs | 0.17× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 163 ms | 236 ms | 21.3 ms | 23.4 ms | 0.13× | Loro |
| `notebook` | Operation p50 | 62.2 µs | 82.5 µs | 5.62 µs | 6.88 µs | 0.0904× | Loro |
| `notebook` | Operation p95 | 107 µs | 215 µs | 19.2 µs | 20.2 µs | 0.178× | Loro |
| `notebook` | Delivery p50 | 96.1 µs | 130 µs | 8.08 µs | 9.46 µs | 0.0841× | Loro |
| `notebook` | Delivery p95 | 181 µs | 322 µs | 28.5 µs | 28.9 µs | 0.157× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 819 ms | 915 ms | 402 ms | 432 ms | 0.49× | Loro |
| `wire` | Operation p50 | 82.2 µs | 88.4 µs | 15.1 µs | 19.2 µs | 0.184× | Loro |
| `wire` | Operation p95 | 210 µs | 226 µs | 55.7 µs | 60 µs | 0.264× | Loro |
| `wire` | Delivery p50 | 586 µs | 643 µs | 329 µs | 339 µs | 0.562× | Loro |
| `wire` | Delivery p95 | 1.3 ms | 1.39 ms | 631 µs | 652 µs | 0.484× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 25.3 ms | 29.2 ms | 2.02 ms | 3.34 ms | 0.0801× | Loro |
| `crdt` | Delivery p50 | 145 µs | 253 µs | 133 µs | 147 µs | 0.92× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 23.1 ms | 24.9 ms | 3.64 ms | 5.27 ms | 0.157× | Loro |
| `notebook` | Delivery p50 | 162 µs | 297 µs | 124 µs | 127 µs | 0.767× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 21.2 ms | 29.1 ms | 4.48 ms | 5.29 ms | 0.212× | Loro |
| `wire` | Delivery p50 | 917 µs | 1.02 ms | 585 µs | 765 µs | 0.638× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 16.1 s | 17.8 s | 135 ms | 148 ms | 0.00842× | Loro |
| `crdt` | Operation p50 | 520 µs | 537 µs | 3.58 µs | 3.67 µs | 0.00689× | Loro |
| `crdt` | Operation p95 | 1.15 ms | 1.38 ms | 8.04 µs | 10 µs | 0.00699× | Loro |
| `crdt` | Delivery p50 | 1.01 ms | 1.04 ms | 7.71 µs | 7.83 µs | 0.00767× | Loro |
| `crdt` | Delivery p95 | 2.18 ms | 2.62 ms | 13.9 µs | 17.3 µs | 0.00637× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 16.2 s | 20.9 s | 186 ms | 207 ms | 0.0115× | Loro |
| `notebook` | Operation p50 | 535 µs | 604 µs | 5.75 µs | 5.88 µs | 0.0108× | Loro |
| `notebook` | Operation p95 | 1.06 ms | 1.77 ms | 15.5 µs | 19.7 µs | 0.0147× | Loro |
| `notebook` | Delivery p50 | 1.03 ms | 1.14 ms | 8.12 µs | 8.21 µs | 0.00791× | Loro |
| `notebook` | Delivery p95 | 2.01 ms | 3.35 ms | 19.7 µs | 27.4 µs | 0.00981× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 23.6 s | 27.6 s | 3.49 s | 5.35 s | 0.148× | Loro |
| `wire` | Operation p50 | 494 µs | 600 µs | 14.5 µs | 21 µs | 0.0294× | Loro |
| `wire` | Operation p95 | 1.19 ms | 1.4 ms | 43 µs | 73.2 µs | 0.0362× | Loro |
| `wire` | Delivery p50 | 1.65 ms | 2.03 ms | 302 µs | 477 µs | 0.183× | Loro |
| `wire` | Delivery p95 | 3.53 ms | 4.11 ms | 609 µs | 899 µs | 0.173× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 188 ms | 212 ms | 18.9 ms | 19.5 ms | 0.101× | Loro |
| `crdt` | Delivery p50 | 974 µs | 1.26 ms | 164 µs | 169 µs | 0.169× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 234 ms | 254 ms | 45.5 ms | 51.6 ms | 0.195× | Loro |
| `notebook` | Delivery p50 | 992 µs | 1.03 ms | 190 µs | 200 µs | 0.191× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 249 ms | 271 ms | 64.7 ms | 67.4 ms | 0.26× | Loro |
| `wire` | Delivery p50 | 2.18 ms | 2.62 ms | 1.05 ms | 1.17 ms | 0.48× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.29 ms | 2.54 ms | 4.09 ms | 5.88 ms | 3.18× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.24 ms | 1.48 ms | 4.96 ms | 5.31 ms | 4× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 4.68 ms | 5.55 ms | 10.5 ms | 16.4 ms | 2.25× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
