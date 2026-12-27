# Speed, single consumer: windows-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `9a0e4a3`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `9a0e4a3` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 3 min 18 s |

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
| `crdt` | Load time | 2.6 ms | 3.4 ms | 1.83 ms | 1.96 ms | 1.42× | Yjs |
| `crdt` | Join time | 2.27 ms | 2.39 ms | 680 µs | 816 µs | 3.34× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.57 ms | 1.79 ms | 176 µs | 248 µs | 8.89× | Yjs |
| `crdt` | Decode time | 152 µs | 173 µs | 446 µs | 763 µs | 0.342× | Loro |
| `notebook` | Load time | 4.03 ms | 4.15 ms | 3.53 ms | 3.57 ms | 1.14× | Yjs |
| `notebook` | Join time | 2.69 ms | 2.79 ms | 1.05 ms | 1.33 ms | 2.57× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.06 ms | 2.41 ms | 223 µs | 266 µs | 9.2× | Yjs |
| `notebook` | Decode time | 134 µs | 178 µs | 831 µs | 895 µs | 0.162× | Loro |
| `wire` | Load time | 4.35 ms | 4.41 ms | 3.91 ms | 5.72 ms | 1.11× |  |
| `wire` | Join time | 4.06 ms | 4.52 ms | 2.75 ms | 3.08 ms | 1.48× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.04 ms | 2.32 ms | 316 µs | 441 µs | 6.47× | Yjs |
| `wire` | Decode time | 138 µs | 161 µs | 941 µs | 1.18 ms | 0.147× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 26 ms | 33.9 ms | 21.7 ms | 23.8 ms | 1.19× |  |
| `crdt` | Join time | 29.5 ms | 38.1 ms | 6.11 ms | 6.89 ms | 4.83× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 17.7 ms | 23.1 ms | 1.84 ms | 2.03 ms | 9.6× | Yjs |
| `crdt` | Decode time | 1.05 ms | 1.69 ms | 4.67 ms | 5.12 ms | 0.224× | Loro |
| `crdt` | Peak memory | 191 MiB | 191 MiB | 126 MiB | 126 MiB | 1.51× | Yjs |
| `notebook` | Load time | 37.8 ms | 41.5 ms | 36 ms | 38.1 ms | 1.05× |  |
| `notebook` | Join time | 33.8 ms | 34.6 ms | 13.2 ms | 14.6 ms | 2.57× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 20.7 ms | 22 ms | 2.91 ms | 3.09 ms | 7.1× | Yjs |
| `notebook` | Decode time | 862 µs | 864 µs | 10.4 ms | 11.5 ms | 0.083× | Loro |
| `notebook` | Peak memory | 248 MiB | 248 MiB | 199 MiB | 199 MiB | 1.24× | Yjs |
| `wire` | Load time | 36.4 ms | 38.1 ms | 36 ms | 36.6 ms | 1.01× |  |
| `wire` | Join time | 27.2 ms | 28.7 ms | 14.4 ms | 17.1 ms | 1.89× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 20.5 ms | 22.1 ms | 2.7 ms | 2.95 ms | 7.58× | Yjs |
| `wire` | Decode time | 849 µs | 881 µs | 7.99 ms | 9.88 ms | 0.106× | Loro |
| `wire` | Peak memory | 215 MiB | 215 MiB | 213 MiB | 213 MiB | 1.01× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.6 µs | 7.1 µs | 8.5 µs | 8.7 µs | 0.776× | Loro |
| `crdt` | Operation p95 | 7.4 µs | 7.8 µs | 8.9 µs | 9.2 µs | 0.831× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 11.8 µs | 13.5 µs | 7.4 µs | 7.7 µs | 1.59× | Yjs |
| `crdt` | Delivery p95 | 13.2 µs | 14.6 µs | 8 µs | 8.4 µs | 1.65× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 7.2 µs | 7.4 µs | 8.9 µs | 9.1 µs | 0.809× | Loro |
| `notebook` | Operation p95 | 7.9 µs | 10.9 µs | 9.5 µs | 9.7 µs | 0.832× |  |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11.9 µs | 13.2 µs | 8.3 µs | 8.7 µs | 1.43× | Yjs |
| `notebook` | Delivery p95 | 13.2 µs | 40.2 µs | 9.5 µs | 9.7 µs | 1.39× | Yjs |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 10.4 µs | 10.4 µs | 11 µs | 11.1 µs | 0.945× |  |
| `wire` | Operation p95 | 14.8 µs | 15.9 µs | 12.2 µs | 16 µs | 1.21× |  |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 120 µs | 121 µs | 198 µs | 201 µs | 0.604× | Loro |
| `wire` | Delivery p95 | 156 µs | 185 µs | 233 µs | 256 µs | 0.672× | Loro |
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
| `crdt` | Measured time | 2.17 ms | 2.27 ms | 5.31 ms | 5.4 ms | 0.408× | Loro |
| `crdt` | Operation p50 | 27.5 µs | 28.3 µs | 91.5 µs | 93.5 µs | 0.301× | Loro |
| `crdt` | Operation p95 | 32.9 µs | 40 µs | 107 µs | 135 µs | 0.308× | Loro |
| `crdt` | Delivery p50 | 13.5 µs | 15.2 µs | 8.6 µs | 8.9 µs | 1.57× | Yjs |
| `crdt` | Delivery p95 | 18.5 µs | 22.2 µs | 10.5 µs | 13.2 µs | 1.76× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.53 ms | 2.58 ms | 5.22 ms | 5.27 ms | 0.485× | Loro |
| `notebook` | Operation p50 | 33.8 µs | 34.2 µs | 92.3 µs | 93.9 µs | 0.366× | Loro |
| `notebook` | Operation p95 | 49.4 µs | 63.8 µs | 106 µs | 108 µs | 0.467× | Loro |
| `notebook` | Delivery p50 | 13.5 µs | 14.6 µs | 9.2 µs | 9.4 µs | 1.47× | Yjs |
| `notebook` | Delivery p95 | 20.6 µs | 28.1 µs | 12.3 µs | 13.3 µs | 1.67× | Yjs |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 9.01 ms | 9.05 ms | 16.2 ms | 19.7 ms | 0.555× | Loro |
| `wire` | Operation p50 | 38.8 µs | 39.3 µs | 98.3 µs | 150 µs | 0.395× | Loro |
| `wire` | Operation p95 | 58.6 µs | 62.5 µs | 115 µs | 168 µs | 0.51× | Loro |
| `wire` | Delivery p50 | 130 µs | 131 µs | 206 µs | 263 µs | 0.628× | Loro |
| `wire` | Delivery p95 | 164 µs | 212 µs | 248 µs | 289 µs | 0.66× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 25.2 µs | 27.6 µs | 18.3 µs | 18.4 µs | 1.38× | Yjs |
| `crdt` | Operation p95 | 48.6 µs | 68.7 µs | 26.7 µs | 29.7 µs | 1.82× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 27.8 µs | 29.4 µs | 23.3 µs | 24.2 µs | 1.19× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 25.4 µs | 26.4 µs | 17.6 µs | 18.7 µs | 1.44× | Yjs |
| `notebook` | Operation p95 | 43.8 µs | 60.2 µs | 23.8 µs | 33 µs | 1.84× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 28.4 µs | 29.8 µs | 23.7 µs | 24.3 µs | 1.2× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 32.9 µs | 37.2 µs | 21.7 µs | 23.7 µs | 1.52× | Yjs |
| `wire` | Operation p95 | 69 µs | 82.4 µs | 30.9 µs | 35.1 µs | 2.23× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 176 µs | 187 µs | 275 µs | 299 µs | 0.641× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 20.8 µs | 35 µs | 13.1 µs | 13.3 µs | 1.59× | Yjs |
| `crdt` | Operation p95 | 37.9 µs | 54.1 µs | 16.1 µs | 21.9 µs | 2.35× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 30.4 µs | 48.2 µs | 10.4 µs | 10.6 µs | 2.92× | Yjs |
| `crdt` | Delivery p95 | 51.7 µs | 66.3 µs | 15.2 µs | 17.1 µs | 3.4× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 30.8 µs | 31.4 µs | 25.9 µs | 26.2 µs | 1.19× | Yjs |
| `notebook` | Operation p95 | 49.9 µs | 62.1 µs | 36.7 µs | 42.3 µs | 1.36× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 28.3 µs | 29.7 µs | 16.4 µs | 16.5 µs | 1.73× | Yjs |
| `notebook` | Delivery p95 | 48.2 µs | 60.7 µs | 33.5 µs | 38.4 µs | 1.44× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 44.9 µs | 45.8 µs | 35.9 µs | 36.1 µs | 1.25× | Yjs |
| `wire` | Operation p95 | 71.3 µs | 77.6 µs | 48.2 µs | 59.6 µs | 1.48× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 172 µs | 174 µs | 224 µs | 226 µs | 0.769× | Loro |
| `wire` | Delivery p95 | 218 µs | 223 µs | 272 µs | 280 µs | 0.801× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 8.2 µs | 9 µs | 5.4 µs | 5.7 µs | 1.52× | Yjs |
| `crdt` | Operation p95 | 9.7 µs | 13.1 µs | 6.3 µs | 6.7 µs | 1.54× | Yjs |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 21 µs | 21.9 µs | 9 µs | 10.3 µs | 2.33× | Yjs |
| `crdt` | Delivery p95 | 25 µs | 31.5 µs | 10.1 µs | 11.5 µs | 2.48× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 8.8 µs | 9.1 µs | 5.9 µs | 6.1 µs | 1.49× | Yjs |
| `notebook` | Operation p95 | 11.1 µs | 11.6 µs | 7.2 µs | 7.4 µs | 1.54× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 13.1 µs | 13.2 µs | 9.7 µs | 10.6 µs | 1.35× | Yjs |
| `notebook` | Delivery p95 | 17.3 µs | 19.3 µs | 11.6 µs | 12.8 µs | 1.49× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 12.4 µs | 12.5 µs | 8 µs | 9.2 µs | 1.55× | Yjs |
| `wire` | Operation p95 | 16.1 µs | 21.5 µs | 9.6 µs | 11.7 µs | 1.68× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 120 µs | 121 µs | 213 µs | 217 µs | 0.562× | Loro |
| `wire` | Delivery p95 | 145 µs | 158 µs | 243 µs | 278 µs | 0.595× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.9 µs | 7.7 µs | 24.9 µs | 25.9 µs | 0.277× | Loro |
| `crdt` | Operation p95 | 8.3 µs | 10.6 µs | 27.5 µs | 29.8 µs | 0.302× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 24.2 µs | 25.7 µs | 13.1 µs | 13.4 µs | 1.85× | Yjs |
| `crdt` | Delivery p95 | 28 µs | 34.1 µs | 16.6 µs | 17.2 µs | 1.69× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 9.4 µs | 9.6 µs | 61.7 µs | 63.3 µs | 0.152× | Loro |
| `notebook` | Operation p95 | 11.6 µs | 11.8 µs | 75.5 µs | 79.3 µs | 0.154× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 12.3 µs | 12.6 µs | 20.5 µs | 22.1 µs | 0.6× | Loro |
| `notebook` | Delivery p95 | 14.8 µs | 16 µs | 39.5 µs | 46.9 µs | 0.375× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 14.6 µs | 15.5 µs | 79.2 µs | 79.9 µs | 0.184× | Loro |
| `wire` | Operation p95 | 19.7 µs | 20.2 µs | 99.9 µs | 200 µs | 0.197× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 123 µs | 124 µs | 249 µs | 253 µs | 0.493× | Loro |
| `wire` | Delivery p95 | 150 µs | 154 µs | 299 µs | 604 µs | 0.504× | Loro |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 19.8 ms | 21.4 ms | 66.1 ms | 70.2 ms | 0.299× | Loro |
| `crdt` | Operation p50 | 7.1 µs | 7.5 µs | 28.8 µs | 29 µs | 0.247× | Loro |
| `crdt` | Operation p95 | 8.1 µs | 8.4 µs | 42.6 µs | 55.1 µs | 0.19× | Loro |
| `crdt` | Delivery p50 | 11.8 µs | 13.1 µs | 37 µs | 37.4 µs | 0.319× | Loro |
| `crdt` | Delivery p95 | 13.4 µs | 15 µs | 64.7 µs | 78.8 µs | 0.207× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 21.4 ms | 23.7 ms | 72.3 ms | 73.6 ms | 0.296× | Loro |
| `notebook` | Operation p50 | 8.6 µs | 8.9 µs | 32.8 µs | 33.5 µs | 0.262× | Loro |
| `notebook` | Operation p95 | 9.8 µs | 13.7 µs | 46.1 µs | 49.7 µs | 0.213× | Loro |
| `notebook` | Delivery p50 | 11.8 µs | 12.4 µs | 38.8 µs | 39.9 µs | 0.304× | Loro |
| `notebook` | Delivery p95 | 13.7 µs | 18.5 µs | 66.1 µs | 67.6 µs | 0.207× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 141 ms | 142 ms | 283 ms | 297 ms | 0.497× | Loro |
| `wire` | Operation p50 | 14.5 µs | 14.6 µs | 41.7 µs | 42.8 µs | 0.348× | Loro |
| `wire` | Operation p95 | 18.8 µs | 19.1 µs | 55.5 µs | 63.2 µs | 0.339× | Loro |
| `wire` | Delivery p50 | 121 µs | 122 µs | 234 µs | 238 µs | 0.517× | Loro |
| `wire` | Delivery p95 | 151 µs | 160 µs | 293 µs | 382 µs | 0.517× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 1.92 ms | 2.34 ms | 15.1 ms | 15.5 ms | 0.127× | Loro |
| `crdt` | Delivery p50 | 104 µs | 165 µs | 84.1 µs | 108 µs | 1.24× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 3.22 ms | 3.4 ms | 16.6 ms | 17 ms | 0.194× | Loro |
| `notebook` | Delivery p50 | 118 µs | 130 µs | 94.6 µs | 97.5 µs | 1.25× | Yjs |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 3.77 ms | 3.88 ms | 18.5 ms | 19.2 ms | 0.203× | Loro |
| `wire` | Delivery p50 | 374 µs | 464 µs | 728 µs | 900 µs | 0.514× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 212 ms | 231 ms | 4.85 s | 4.97 s | 0.0438× | Loro |
| `crdt` | Operation p50 | 7.7 µs | 8 µs | 167 µs | 173 µs | 0.0461× | Loro |
| `crdt` | Operation p95 | 8.7 µs | 10.3 µs | 306 µs | 311 µs | 0.0284× | Loro |
| `crdt` | Delivery p50 | 12.7 µs | 13.6 µs | 312 µs | 324 µs | 0.0408× | Loro |
| `crdt` | Delivery p95 | 14.7 µs | 17.8 µs | 592 µs | 601 µs | 0.0249× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 230 ms | 237 ms | 4.96 s | 5.03 s | 0.0464× | Loro |
| `notebook` | Operation p50 | 9.4 µs | 9.6 µs | 172 µs | 178 µs | 0.0547× | Loro |
| `notebook` | Operation p95 | 10.7 µs | 10.8 µs | 315 µs | 319 µs | 0.034× | Loro |
| `notebook` | Delivery p50 | 12.9 µs | 13.5 µs | 318 µs | 324 µs | 0.0406× | Loro |
| `notebook` | Delivery p95 | 15.1 µs | 15.3 µs | 602 µs | 610 µs | 0.0251× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 1.45 s | 1.48 s | 7.23 s | 7.27 s | 0.201× | Loro |
| `wire` | Operation p50 | 14.6 µs | 14.7 µs | 183 µs | 185 µs | 0.0796× | Loro |
| `wire` | Operation p95 | 19.1 µs | 19.6 µs | 328 µs | 330 µs | 0.0583× | Loro |
| `wire` | Delivery p50 | 125 µs | 126 µs | 532 µs | 536 µs | 0.235× | Loro |
| `wire` | Delivery p95 | 157 µs | 161 µs | 827 µs | 834 µs | 0.19× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 18 ms | 19.1 ms | 157 ms | 158 ms | 0.115× | Loro |
| `crdt` | Delivery p50 | 73.7 µs | 87.2 µs | 372 µs | 386 µs | 0.198× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 29.5 ms | 30.4 ms | 176 ms | 180 ms | 0.168× | Loro |
| `notebook` | Delivery p50 | 83.8 µs | 94.4 µs | 365 µs | 427 µs | 0.23× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 32.7 ms | 34.9 ms | 182 ms | 206 ms | 0.18× | Loro |
| `wire` | Delivery p50 | 259 µs | 297 µs | 747 µs | 804 µs | 0.346× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 4.6 ms | 4.86 ms | 1.18 ms | 1.38 ms | 3.89× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 4.4 ms | 4.63 ms | 1.16 ms | 1.21 ms | 3.8× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 7.09 ms | 11.2 ms | 3.25 ms | 3.37 ms | 2.18× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.391× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.994× |  |
