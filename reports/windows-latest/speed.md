# Speed, single consumer: windows-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `dda4c8d`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `dda4c8d` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 3 min 15 s |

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
| `crdt` | Load time | 2.53 ms | 2.65 ms | 1.92 ms | 1.98 ms | 1.32× | Yjs |
| `crdt` | Join time | 2.09 ms | 2.38 ms | 555 µs | 662 µs | 3.76× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.41 ms | 1.53 ms | 134 µs | 168 µs | 10.5× | Yjs |
| `crdt` | Decode time | 133 µs | 140 µs | 473 µs | 544 µs | 0.281× | Loro |
| `notebook` | Load time | 3.97 ms | 4.04 ms | 3.55 ms | 5.7 ms | 1.12× |  |
| `notebook` | Join time | 2.43 ms | 2.87 ms | 991 µs | 1.48 ms | 2.45× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.07 ms | 2.14 ms | 173 µs | 284 µs | 11.9× | Yjs |
| `notebook` | Decode time | 127 µs | 139 µs | 818 µs | 904 µs | 0.155× | Loro |
| `wire` | Load time | 4.15 ms | 4.91 ms | 3.67 ms | 4.33 ms | 1.13× |  |
| `wire` | Join time | 3.87 ms | 4.61 ms | 2.63 ms | 2.89 ms | 1.48× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 1.99 ms | 2.37 ms | 294 µs | 338 µs | 6.76× | Yjs |
| `wire` | Decode time | 117 µs | 249 µs | 869 µs | 988 µs | 0.135× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 21.6 ms | 22 ms | 21.9 ms | 27 ms | 0.988× |  |
| `crdt` | Join time | 24.3 ms | 25.1 ms | 6.72 ms | 9.33 ms | 3.61× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 14.6 ms | 14.9 ms | 1.91 ms | 3.12 ms | 7.62× | Yjs |
| `crdt` | Decode time | 844 µs | 881 µs | 4.22 ms | 8.86 ms | 0.2× | Loro |
| `crdt` | Peak memory | 190 MiB | 190 MiB | 126 MiB | 126 MiB | 1.51× | Yjs |
| `notebook` | Load time | 35.9 ms | 39.9 ms | 35.2 ms | 36.1 ms | 1.02× |  |
| `notebook` | Join time | 35.1 ms | 53.6 ms | 10.9 ms | 11.1 ms | 3.22× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 20.9 ms | 21.6 ms | 2.64 ms | 2.7 ms | 7.95× | Yjs |
| `notebook` | Decode time | 849 µs | 920 µs | 8.33 ms | 10.4 ms | 0.102× | Loro |
| `notebook` | Peak memory | 249 MiB | 249 MiB | 200 MiB | 200 MiB | 1.25× | Yjs |
| `wire` | Load time | 36.3 ms | 38.1 ms | 35.5 ms | 42 ms | 1.02× |  |
| `wire` | Join time | 27.9 ms | 28.8 ms | 12.9 ms | 13.8 ms | 2.16× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 20.4 ms | 22.1 ms | 2.66 ms | 2.72 ms | 7.69× | Yjs |
| `wire` | Decode time | 830 µs | 867 µs | 8.58 ms | 9.18 ms | 0.0966× | Loro |
| `wire` | Peak memory | 216 MiB | 216 MiB | 213 MiB | 213 MiB | 1.01× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.6 µs | 7.2 µs | 8.4 µs | 8.8 µs | 0.786× | Loro |
| `crdt` | Operation p95 | 7.8 µs | 10.7 µs | 8.9 µs | 9.1 µs | 0.876× |  |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 11.9 µs | 13.2 µs | 7.2 µs | 7.7 µs | 1.65× | Yjs |
| `crdt` | Delivery p95 | 14.2 µs | 25.2 µs | 7.9 µs | 8.4 µs | 1.8× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 7.2 µs | 7.6 µs | 8.6 µs | 8.8 µs | 0.837× | Loro |
| `notebook` | Operation p95 | 8.4 µs | 9.7 µs | 9.4 µs | 9.6 µs | 0.894× |  |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11.8 µs | 13.2 µs | 7.9 µs | 8.1 µs | 1.49× | Yjs |
| `notebook` | Delivery p95 | 15.2 µs | 15.7 µs | 9.2 µs | 9.3 µs | 1.65× | Yjs |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 10.2 µs | 10.8 µs | 10.9 µs | 11.1 µs | 0.936× |  |
| `wire` | Operation p95 | 13.5 µs | 14.1 µs | 12.6 µs | 15.6 µs | 1.07× |  |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 120 µs | 124 µs | 200 µs | 203 µs | 0.601× | Loro |
| `wire` | Delivery p95 | 153 µs | 154 µs | 245 µs | 260 µs | 0.625× | Loro |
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
| `crdt` | Measured time | 2 ms | 2.08 ms | 5.03 ms | 6.32 ms | 0.397× | Loro |
| `crdt` | Operation p50 | 25.1 µs | 25.9 µs | 89.9 µs | 99.9 µs | 0.279× | Loro |
| `crdt` | Operation p95 | 30 µs | 31.9 µs | 110 µs | 153 µs | 0.272× | Loro |
| `crdt` | Delivery p50 | 12.9 µs | 14.2 µs | 8.1 µs | 10.1 µs | 1.59× | Yjs |
| `crdt` | Delivery p95 | 16.5 µs | 24.6 µs | 10.6 µs | 17.6 µs | 1.56× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.39 ms | 2.42 ms | 5.15 ms | 7.17 ms | 0.464× | Loro |
| `notebook` | Operation p50 | 31.8 µs | 32.6 µs | 90.4 µs | 141 µs | 0.352× | Loro |
| `notebook` | Operation p95 | 43.2 µs | 48.4 µs | 111 µs | 171 µs | 0.389× | Loro |
| `notebook` | Delivery p50 | 12.9 µs | 13.8 µs | 9.1 µs | 12.9 µs | 1.42× |  |
| `notebook` | Delivery p95 | 17.8 µs | 28.6 µs | 12.7 µs | 16.5 µs | 1.4× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 8.83 ms | 9.36 ms | 16.2 ms | 16.9 ms | 0.544× | Loro |
| `wire` | Operation p50 | 37.3 µs | 38.9 µs | 101 µs | 103 µs | 0.37× | Loro |
| `wire` | Operation p95 | 61.1 µs | 67.4 µs | 123 µs | 124 µs | 0.496× | Loro |
| `wire` | Delivery p50 | 130 µs | 135 µs | 212 µs | 216 µs | 0.612× | Loro |
| `wire` | Delivery p95 | 165 µs | 226 µs | 250 µs | 281 µs | 0.66× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 27.4 µs | 31.2 µs | 18.1 µs | 18.9 µs | 1.51× | Yjs |
| `crdt` | Operation p95 | 57 µs | 72.3 µs | 28.2 µs | 32.1 µs | 2.02× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 28.9 µs | 31 µs | 23.8 µs | 25.1 µs | 1.21× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 28.4 µs | 33.1 µs | 17.6 µs | 18.6 µs | 1.61× | Yjs |
| `notebook` | Operation p95 | 63.1 µs | 77 µs | 22.1 µs | 34.6 µs | 2.86× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 30 µs | 32.3 µs | 23.3 µs | 24.8 µs | 1.29× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 41.2 µs | 42.8 µs | 25.4 µs | 29.4 µs | 1.62× | Yjs |
| `wire` | Operation p95 | 67.3 µs | 86 µs | 33.8 µs | 59.1 µs | 1.99× |  |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 210 µs | 225 µs | 316 µs | 394 µs | 0.666× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 20.4 µs | 21.4 µs | 14.3 µs | 14.5 µs | 1.43× | Yjs |
| `crdt` | Operation p95 | 38.4 µs | 47.5 µs | 17.7 µs | 21.9 µs | 2.17× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 29.8 µs | 31.3 µs | 11 µs | 11.7 µs | 2.71× | Yjs |
| `crdt` | Delivery p95 | 55.4 µs | 58.9 µs | 14.9 µs | 17.7 µs | 3.72× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 29.8 µs | 29.9 µs | 26.8 µs | 30.9 µs | 1.11× |  |
| `notebook` | Operation p95 | 50.2 µs | 59 µs | 38.9 µs | 42.2 µs | 1.29× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 28.4 µs | 29 µs | 16.8 µs | 20.1 µs | 1.69× | Yjs |
| `notebook` | Delivery p95 | 44.6 µs | 48.8 µs | 30.9 µs | 41.6 µs | 1.44× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 43.8 µs | 53.2 µs | 35.4 µs | 36.7 µs | 1.24× | Yjs |
| `wire` | Operation p95 | 69 µs | 235 µs | 52.7 µs | 60.8 µs | 1.31× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 176 µs | 222 µs | 224 µs | 234 µs | 0.786× |  |
| `wire` | Delivery p95 | 225 µs | 516 µs | 292 µs | 356 µs | 0.77× |  |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 7.8 µs | 8 µs | 5.5 µs | 6.1 µs | 1.42× | Yjs |
| `crdt` | Operation p95 | 9.4 µs | 9.9 µs | 6.3 µs | 7.2 µs | 1.49× | Yjs |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 19.3 µs | 19.9 µs | 9.6 µs | 11.7 µs | 2.01× | Yjs |
| `crdt` | Delivery p95 | 24 µs | 25.2 µs | 11.6 µs | 13.7 µs | 2.07× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 8.2 µs | 8.5 µs | 5.8 µs | 5.9 µs | 1.41× | Yjs |
| `notebook` | Operation p95 | 10.1 µs | 12.6 µs | 7.4 µs | 7.6 µs | 1.36× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 12.2 µs | 12.7 µs | 9.9 µs | 10.2 µs | 1.23× | Yjs |
| `notebook` | Delivery p95 | 16.2 µs | 18.8 µs | 12.1 µs | 13.4 µs | 1.34× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 12.2 µs | 12.3 µs | 8.8 µs | 9.1 µs | 1.39× | Yjs |
| `wire` | Operation p95 | 16.5 µs | 17 µs | 10.7 µs | 18.5 µs | 1.54× |  |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 125 µs | 126 µs | 224 µs | 227 µs | 0.558× | Loro |
| `wire` | Delivery p95 | 154 µs | 163 µs | 263 µs | 424 µs | 0.584× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.9 µs | 7.8 µs | 24.1 µs | 24.4 µs | 0.286× | Loro |
| `crdt` | Operation p95 | 8.3 µs | 9.2 µs | 26.9 µs | 32.5 µs | 0.309× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 24.1 µs | 26.2 µs | 12 µs | 12.5 µs | 2.01× | Yjs |
| `crdt` | Delivery p95 | 27.8 µs | 30.8 µs | 14.4 µs | 17.4 µs | 1.93× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 9.3 µs | 9.5 µs | 60.3 µs | 61.7 µs | 0.154× | Loro |
| `notebook` | Operation p95 | 11 µs | 11.3 µs | 74.8 µs | 82 µs | 0.147× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 12.2 µs | 12.8 µs | 19.2 µs | 19.4 µs | 0.635× | Loro |
| `notebook` | Delivery p95 | 15 µs | 15.4 µs | 36.2 µs | 39.1 µs | 0.414× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 13.6 µs | 14.1 µs | 76.7 µs | 78 µs | 0.177× | Loro |
| `wire` | Operation p95 | 17.7 µs | 18.7 µs | 100 µs | 110 µs | 0.177× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 121 µs | 128 µs | 245 µs | 249 µs | 0.495× | Loro |
| `wire` | Delivery p95 | 151 µs | 164 µs | 294 µs | 306 µs | 0.513× | Loro |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 20.2 ms | 21.6 ms | 63.6 ms | 70 ms | 0.318× | Loro |
| `crdt` | Operation p50 | 7.2 µs | 7.5 µs | 27.7 µs | 28 µs | 0.26× | Loro |
| `crdt` | Operation p95 | 8 µs | 8.7 µs | 40.9 µs | 59.3 µs | 0.196× | Loro |
| `crdt` | Delivery p50 | 12.4 µs | 13.1 µs | 35.3 µs | 35.5 µs | 0.351× | Loro |
| `crdt` | Delivery p95 | 13.9 µs | 15.4 µs | 61.5 µs | 87.7 µs | 0.226× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 20.8 ms | 21.3 ms | 69.9 ms | 72 ms | 0.298× | Loro |
| `notebook` | Operation p50 | 8.3 µs | 8.6 µs | 31.9 µs | 32.4 µs | 0.26× | Loro |
| `notebook` | Operation p95 | 9.3 µs | 10.2 µs | 45.9 µs | 47.1 µs | 0.203× | Loro |
| `notebook` | Delivery p50 | 11.6 µs | 11.7 µs | 37.2 µs | 37.8 µs | 0.312× | Loro |
| `notebook` | Delivery p95 | 13.5 µs | 13.8 µs | 65.3 µs | 66.7 µs | 0.207× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 145 ms | 161 ms | 276 ms | 290 ms | 0.523× | Loro |
| `wire` | Operation p50 | 14.3 µs | 14.5 µs | 40 µs | 41 µs | 0.357× | Loro |
| `wire` | Operation p95 | 18.9 µs | 28.2 µs | 54.1 µs | 72.7 µs | 0.349× | Loro |
| `wire` | Delivery p50 | 124 µs | 125 µs | 237 µs | 240 µs | 0.526× | Loro |
| `wire` | Delivery p95 | 160 µs | 236 µs | 274 µs | 335 µs | 0.586× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 1.67 ms | 1.82 ms | 14.9 ms | 15 ms | 0.113× | Loro |
| `crdt` | Delivery p50 | 72.9 µs | 81.2 µs | 74 µs | 79.7 µs | 0.985× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 2.76 ms | 3.61 ms | 16.5 ms | 17.2 ms | 0.167× | Loro |
| `notebook` | Delivery p50 | 60.4 µs | 123 µs | 82 µs | 106 µs | 0.737× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 3.44 ms | 3.68 ms | 17.5 ms | 17.8 ms | 0.196× | Loro |
| `wire` | Delivery p50 | 263 µs | 402 µs | 536 µs | 591 µs | 0.491× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 206 ms | 239 ms | 4.75 s | 4.8 s | 0.0434× | Loro |
| `crdt` | Operation p50 | 7.7 µs | 8.3 µs | 167 µs | 168 µs | 0.0461× | Loro |
| `crdt` | Operation p95 | 8.7 µs | 11.1 µs | 300 µs | 306 µs | 0.029× | Loro |
| `crdt` | Delivery p50 | 12.3 µs | 13.4 µs | 312 µs | 315 µs | 0.0394× | Loro |
| `crdt` | Delivery p95 | 14.1 µs | 19.1 µs | 581 µs | 588 µs | 0.0243× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 228 ms | 247 ms | 4.92 s | 4.95 s | 0.0464× | Loro |
| `notebook` | Operation p50 | 9.5 µs | 9.9 µs | 172 µs | 172 µs | 0.0554× | Loro |
| `notebook` | Operation p95 | 10.8 µs | 13.8 µs | 313 µs | 316 µs | 0.0345× | Loro |
| `notebook` | Delivery p50 | 12.7 µs | 13.2 µs | 315 µs | 318 µs | 0.0403× | Loro |
| `notebook` | Delivery p95 | 14.8 µs | 18.3 µs | 599 µs | 603 µs | 0.0247× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 1.51 s | 1.55 s | 7.12 s | 7.21 s | 0.212× | Loro |
| `wire` | Operation p50 | 14.8 µs | 15 µs | 180 µs | 182 µs | 0.0824× | Loro |
| `wire` | Operation p95 | 19.6 µs | 20 µs | 320 µs | 321 µs | 0.0613× | Loro |
| `wire` | Delivery p50 | 130 µs | 131 µs | 533 µs | 540 µs | 0.244× | Loro |
| `wire` | Delivery p95 | 168 µs | 172 µs | 818 µs | 826 µs | 0.205× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 17.9 ms | 20.9 ms | 155 ms | 161 ms | 0.115× | Loro |
| `crdt` | Delivery p50 | 82.9 µs | 92.3 µs | 368 µs | 374 µs | 0.226× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 28.7 ms | 29.5 ms | 180 ms | 187 ms | 0.159× | Loro |
| `notebook` | Delivery p50 | 67.7 µs | 79.2 µs | 380 µs | 383 µs | 0.178× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 36 ms | 37 ms | 193 ms | 208 ms | 0.187× | Loro |
| `wire` | Delivery p50 | 407 µs | 459 µs | 971 µs | 1.14 ms | 0.419× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 4.61 ms | 4.87 ms | 1.26 ms | 1.27 ms | 3.67× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 4.64 ms | 4.88 ms | 1.23 ms | 1.35 ms | 3.76× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 6.83 ms | 9.31 ms | 3.26 ms | 3.47 ms | 2.09× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
