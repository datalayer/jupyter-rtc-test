# Speed, single consumer: windows-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `6d9b86d`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `6d9b86d` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 1.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 4 min 54 s |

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
| `crdt` | Load time | 2.27 ms | 3.25 ms | 2.91 ms | 3.11 ms | 1.29× |  |
| `crdt` | Join time | 755 µs | 1.05 ms | 2.6 ms | 3.04 ms | 3.45× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 179 µs | 232 µs | 1.68 ms | 1.9 ms | 9.35× | Yjs |
| `crdt` | Decode time | 470 µs | 572 µs | 150 µs | 188 µs | 0.32× | Loro |
| `notebook` | Load time | 4.59 ms | 4.62 ms | 4.66 ms | 4.79 ms | 1.01× |  |
| `notebook` | Join time | 1.36 ms | 1.47 ms | 3.35 ms | 3.66 ms | 2.46× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 274 µs | 317 µs | 2.26 ms | 2.37 ms | 8.24× | Yjs |
| `notebook` | Decode time | 1.01 ms | 1.06 ms | 152 µs | 171 µs | 0.151× | Loro |
| `wire` | Load time | 5.98 ms | 9.47 ms | 4.68 ms | 4.81 ms | 0.783× |  |
| `wire` | Join time | 3.58 ms | 4.96 ms | 4.5 ms | 5.89 ms | 1.26× |  |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 345 µs | 509 µs | 2.19 ms | 2.32 ms | 6.34× | Yjs |
| `wire` | Decode time | 1.24 ms | 1.6 ms | 141 µs | 154 µs | 0.113× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 24.6 ms | 26.4 ms | 27.2 ms | 34.5 ms | 1.1× |  |
| `crdt` | Join time | 7.13 ms | 8.47 ms | 29.8 ms | 30.5 ms | 4.18× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 2.14 ms | 2.18 ms | 17 ms | 17.8 ms | 7.96× | Yjs |
| `crdt` | Decode time | 4.44 ms | 5.22 ms | 1.09 ms | 1.12 ms | 0.246× | Loro |
| `crdt` | Peak memory | 125 MiB | 125 MiB | 193 MiB | 193 MiB | 1.55× | Yjs |
| `notebook` | Load time | 47.5 ms | 47.8 ms | 43.6 ms | 44.2 ms | 0.917× |  |
| `notebook` | Join time | 15 ms | 16.8 ms | 36.6 ms | 38 ms | 2.43× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 3.24 ms | 3.39 ms | 24.4 ms | 24.7 ms | 7.51× | Yjs |
| `notebook` | Decode time | 12.1 ms | 13.2 ms | 1.1 ms | 1.13 ms | 0.0909× | Loro |
| `notebook` | Peak memory | 198 MiB | 198 MiB | 247 MiB | 247 MiB | 1.25× | Yjs |
| `wire` | Load time | 46.8 ms | 47.6 ms | 44.1 ms | 49.4 ms | 0.942× |  |
| `wire` | Join time | 18.3 ms | 18.7 ms | 33.3 ms | 33.6 ms | 1.82× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 3.19 ms | 3.28 ms | 24.5 ms | 24.8 ms | 7.69× | Yjs |
| `wire` | Decode time | 10.5 ms | 12.4 ms | 1.09 ms | 1.12 ms | 0.105× | Loro |
| `wire` | Peak memory | 212 MiB | 212 MiB | 215 MiB | 215 MiB | 1.01× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 11.7 µs | 11.8 µs | 9.5 µs | 9.7 µs | 0.812× | Loro |
| `crdt` | Operation p95 | 12.5 µs | 12.6 µs | 12.6 µs | 21.5 µs | 1.01× |  |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 10 µs | 10.1 µs | 15.9 µs | 16.5 µs | 1.59× | Yjs |
| `crdt` | Delivery p95 | 11.2 µs | 11.4 µs | 22 µs | 35 µs | 1.96× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 12.3 µs | 12.4 µs | 10.4 µs | 10.6 µs | 0.846× | Loro |
| `notebook` | Operation p95 | 13.5 µs | 20.6 µs | 13.6 µs | 13.9 µs | 1.01× |  |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11.1 µs | 11.3 µs | 16.3 µs | 16.5 µs | 1.47× | Yjs |
| `notebook` | Delivery p95 | 13 µs | 19.4 µs | 21.4 µs | 22.3 µs | 1.65× | Yjs |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 15.7 µs | 16 µs | 21.3 µs | 21.4 µs | 1.36× | Yjs |
| `wire` | Operation p95 | 21.4 µs | 22.8 µs | 24.9 µs | 27.9 µs | 1.16× | Yjs |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 319 µs | 324 µs | 207 µs | 208 µs | 0.65× | Loro |
| `wire` | Delivery p95 | 392 µs | 413 µs | 265 µs | 268 µs | 0.676× | Loro |
| `wire` | Bytes on the wire | 43.3 KiB | 43.3 KiB | 164 KiB | 164 KiB | 3.78× | Yjs |
| `wire` | Document growth | 1006 B | 1006 B | 2.07 KiB | 2.08 KiB | 2.1× | Yjs |

## Typing, coalesced

The same 1,000 keystrokes written 20 at a time in one transaction (Yjs) or one commit (Loro), as a binding or a server that coalesces a burst does. An operation is one batch of 20.

Scenario `sequential-typing` with batch=20, ops=1000, round=20.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `crdt` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.32× | Yjs |
| `crdt` | Bytes on the wire | 3 KiB | 3 KiB | 9.96 KiB | 9.96 KiB | 3.32× | Yjs |
| `crdt` | Measured time | 6.83 ms | 6.95 ms | 3 ms | 3.03 ms | 0.439× | Loro |
| `crdt` | Operation p50 | 122 µs | 123 µs | 37.3 µs | 37.5 µs | 0.306× | Loro |
| `crdt` | Operation p95 | 148 µs | 149 µs | 50.3 µs | 58.4 µs | 0.34× | Loro |
| `crdt` | Delivery p50 | 11.5 µs | 12.6 µs | 19 µs | 19.7 µs | 1.65× | Yjs |
| `crdt` | Delivery p95 | 14.2 µs | 16.4 µs | 29.7 µs | 31.8 µs | 2.09× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 7 ms | 7.22 ms | 3.73 ms | 3.77 ms | 0.533× | Loro |
| `notebook` | Operation p50 | 122 µs | 123 µs | 51 µs | 51.2 µs | 0.417× | Loro |
| `notebook` | Operation p95 | 154 µs | 181 µs | 74.2 µs | 90.5 µs | 0.481× | Loro |
| `notebook` | Delivery p50 | 12.7 µs | 12.8 µs | 19.2 µs | 19.7 µs | 1.51× | Yjs |
| `notebook` | Delivery p95 | 21.3 µs | 25.3 µs | 29.7 µs | 31.9 µs | 1.39× | Yjs |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 24.2 ms | 24.4 ms | 15.2 ms | 15.6 ms | 0.628× | Loro |
| `wire` | Operation p50 | 130 µs | 131 µs | 62.7 µs | 64.1 µs | 0.482× | Loro |
| `wire` | Operation p95 | 157 µs | 169 µs | 88.2 µs | 89.7 µs | 0.561× | Loro |
| `wire` | Delivery p50 | 338 µs | 340 µs | 226 µs | 228 µs | 0.667× | Loro |
| `wire` | Delivery p95 | 389 µs | 428 µs | 290 µs | 310 µs | 0.746× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 37.8 µs | 39.1 µs | 51.8 µs | 56.1 µs | 1.37× | Yjs |
| `crdt` | Operation p95 | 53.8 µs | 67.8 µs | 74.1 µs | 82.7 µs | 1.38× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 37.9 µs | 39.4 µs | 53.9 µs | 57 µs | 1.42× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 38 µs | 42.2 µs | 55.7 µs | 56.9 µs | 1.47× | Yjs |
| `notebook` | Operation p95 | 58.9 µs | 66.4 µs | 89.5 µs | 116 µs | 1.52× | Yjs |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 39 µs | 43.7 µs | 53.2 µs | 55.2 µs | 1.36× | Yjs |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 43.7 µs | 45 µs | 59.6 µs | 62.4 µs | 1.36× | Yjs |
| `wire` | Operation p95 | 50.7 µs | 66.7 µs | 85 µs | 90.1 µs | 1.68× | Yjs |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 473 µs | 491 µs | 327 µs | 358 µs | 0.691× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 18.1 µs | 18.7 µs | 39.2 µs | 44.2 µs | 2.17× | Yjs |
| `crdt` | Operation p95 | 25.1 µs | 31.8 µs | 64 µs | 71 µs | 2.55× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 13.3 µs | 13.7 µs | 52 µs | 60 µs | 3.91× | Yjs |
| `crdt` | Delivery p95 | 19.6 µs | 23.2 µs | 89.7 µs | 105 µs | 4.58× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 31.4 µs | 31.8 µs | 51.9 µs | 53.4 µs | 1.65× | Yjs |
| `notebook` | Operation p95 | 51.1 µs | 51.6 µs | 86.7 µs | 95.6 µs | 1.7× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 19.5 µs | 19.8 µs | 48 µs | 49.5 µs | 2.46× | Yjs |
| `notebook` | Delivery p95 | 39.9 µs | 45.5 µs | 80.7 µs | 91.1 µs | 2.02× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 52.4 µs | 53 µs | 70.9 µs | 71.8 µs | 1.35× | Yjs |
| `wire` | Operation p95 | 73.3 µs | 77.3 µs | 104 µs | 110 µs | 1.41× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 400 µs | 404 µs | 304 µs | 307 µs | 0.761× | Loro |
| `wire` | Delivery p95 | 468 µs | 528 µs | 371 µs | 396 µs | 0.793× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 7.2 µs | 7.5 µs | 12.4 µs | 13.3 µs | 1.72× | Yjs |
| `crdt` | Operation p95 | 8.5 µs | 8.8 µs | 18.1 µs | 19.6 µs | 2.13× | Yjs |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 12 µs | 12.4 µs | 30 µs | 31.5 µs | 2.5× | Yjs |
| `crdt` | Delivery p95 | 13.1 µs | 13.5 µs | 41.2 µs | 44 µs | 3.15× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 7.4 µs | 7.6 µs | 20.9 µs | 21.1 µs | 2.82× | Yjs |
| `notebook` | Operation p95 | 9.3 µs | 9.7 µs | 30.1 µs | 31.5 µs | 3.24× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 12 µs | 12.1 µs | 17.2 µs | 17.7 µs | 1.43× | Yjs |
| `notebook` | Delivery p95 | 13.8 µs | 14.1 µs | 24.2 µs | 26.6 µs | 1.75× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 15.3 µs | 15.7 µs | 35.7 µs | 36.2 µs | 2.33× | Yjs |
| `wire` | Operation p95 | 20.6 µs | 22.9 µs | 44.4 µs | 46.3 µs | 2.16× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 876 µs | 880 µs | 216 µs | 218 µs | 0.247× | Loro |
| `wire` | Delivery p95 | 1.02 ms | 1.03 ms | 274 µs | 277 µs | 0.269× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 33.7 µs | 34.7 µs | 11.7 µs | 13.5 µs | 0.347× | Loro |
| `crdt` | Operation p95 | 42 µs | 47.7 µs | 17.1 µs | 22.3 µs | 0.407× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 16.8 µs | 18 µs | 38.4 µs | 41.3 µs | 2.29× | Yjs |
| `crdt` | Delivery p95 | 20.7 µs | 22.3 µs | 52.8 µs | 66.9 µs | 2.55× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 81.4 µs | 85.3 µs | 15.6 µs | 16 µs | 0.192× | Loro |
| `notebook` | Operation p95 | 116 µs | 133 µs | 21.8 µs | 22.4 µs | 0.188× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 26.1 µs | 27.7 µs | 16.8 µs | 17.5 µs | 0.644× | Loro |
| `notebook` | Delivery p95 | 45.4 µs | 58.7 µs | 22.6 µs | 24.4 µs | 0.498× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 120 µs | 121 µs | 29.7 µs | 29.9 µs | 0.247× | Loro |
| `wire` | Operation p95 | 157 µs | 160 µs | 36.3 µs | 41.3 µs | 0.232× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 659 µs | 660 µs | 217 µs | 219 µs | 0.33× | Loro |
| `wire` | Delivery p95 | 756 µs | 764 µs | 277 µs | 284 µs | 0.366× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.63 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 115 ms | 129 ms | 30 ms | 32.7 ms | 0.261× | Loro |
| `crdt` | Operation p50 | 48.7 µs | 52.8 µs | 11.4 µs | 12 µs | 0.234× | Loro |
| `crdt` | Operation p95 | 73.6 µs | 90.9 µs | 15.6 µs | 19.8 µs | 0.212× | Loro |
| `crdt` | Delivery p50 | 65.9 µs | 75.3 µs | 16.7 µs | 17.7 µs | 0.253× | Loro |
| `crdt` | Delivery p95 | 116 µs | 131 µs | 21.9 µs | 26.6 µs | 0.189× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 121 ms | 125 ms | 34.6 ms | 35.3 ms | 0.287× | Loro |
| `notebook` | Operation p50 | 53.4 µs | 53.7 µs | 15 µs | 15.1 µs | 0.281× | Loro |
| `notebook` | Operation p95 | 78.4 µs | 84.2 µs | 22.6 µs | 23.2 µs | 0.288× | Loro |
| `notebook` | Delivery p50 | 68 µs | 68.3 µs | 17.3 µs | 17.8 µs | 0.254× | Loro |
| `notebook` | Delivery p95 | 118 µs | 122 µs | 25 µs | 25.2 µs | 0.211× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 464 ms | 467 ms | 256 ms | 260 ms | 0.551× | Loro |
| `wire` | Operation p50 | 63.8 µs | 63.8 µs | 30.4 µs | 30.6 µs | 0.476× | Loro |
| `wire` | Operation p95 | 89.1 µs | 94.2 µs | 37.4 µs | 42.1 µs | 0.42× | Loro |
| `wire` | Delivery p50 | 399 µs | 403 µs | 214 µs | 215 µs | 0.537× | Loro |
| `wire` | Delivery p95 | 479 µs | 483 µs | 273 µs | 276 µs | 0.57× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 19.7 ms | 20 ms | 2.37 ms | 2.58 ms | 0.121× | Loro |
| `crdt` | Delivery p50 | 119 µs | 158 µs | 110 µs | 139 µs | 0.925× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 22.3 ms | 22.4 ms | 4.48 ms | 4.49 ms | 0.201× | Loro |
| `notebook` | Delivery p50 | 137 µs | 176 µs | 119 µs | 130 µs | 0.867× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 24.2 ms | 24.6 ms | 5.56 ms | 5.79 ms | 0.23× | Loro |
| `wire` | Delivery p50 | 1.02 ms | 1.04 ms | 572 µs | 692 µs | 0.563× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 8.11 s | 8.27 s | 328 ms | 331 ms | 0.0404× | Loro |
| `crdt` | Operation p50 | 285 µs | 296 µs | 12.9 µs | 12.9 µs | 0.0452× | Loro |
| `crdt` | Operation p95 | 544 µs | 547 µs | 17.7 µs | 18.7 µs | 0.0326× | Loro |
| `crdt` | Delivery p50 | 513 µs | 525 µs | 18.1 µs | 18.8 µs | 0.0353× | Loro |
| `crdt` | Delivery p95 | 987 µs | 1 ms | 25.2 µs | 26.4 µs | 0.0255× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 8.01 s | 8.11 s | 368 ms | 376 ms | 0.046× | Loro |
| `notebook` | Operation p50 | 286 µs | 288 µs | 16.2 µs | 16.5 µs | 0.0566× | Loro |
| `notebook` | Operation p95 | 544 µs | 549 µs | 23.9 µs | 26.6 µs | 0.0439× | Loro |
| `notebook` | Delivery p50 | 498 µs | 511 µs | 18.5 µs | 18.7 µs | 0.0371× | Loro |
| `notebook` | Delivery p95 | 969 µs | 986 µs | 26.1 µs | 29.9 µs | 0.0269× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 11.4 s | 11.5 s | 2.6 s | 2.64 s | 0.227× | Loro |
| `wire` | Operation p50 | 279 µs | 283 µs | 30.6 µs | 31.1 µs | 0.11× | Loro |
| `wire` | Operation p95 | 515 µs | 517 µs | 37.7 µs | 38.8 µs | 0.0731× | Loro |
| `wire` | Delivery p50 | 856 µs | 861 µs | 217 µs | 221 µs | 0.254× | Loro |
| `wire` | Delivery p95 | 1.3 ms | 1.31 ms | 275 µs | 279 µs | 0.211× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 205 ms | 207 ms | 24.1 ms | 27.7 ms | 0.118× | Loro |
| `crdt` | Delivery p50 | 580 µs | 601 µs | 129 µs | 133 µs | 0.222× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 230 ms | 234 ms | 42.2 ms | 43.2 ms | 0.183× | Loro |
| `notebook` | Delivery p50 | 614 µs | 653 µs | 110 µs | 116 µs | 0.179× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 243 ms | 247 ms | 48.5 ms | 49.6 ms | 0.2× | Loro |
| `wire` | Delivery p50 | 1.33 ms | 1.37 ms | 470 µs | 520 µs | 0.352× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.45 ms | 1.49 ms | 5.75 ms | 6 ms | 3.96× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.47 ms | 1.53 ms | 5.66 ms | 6.06 ms | 3.84× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 4.1 ms | 6.64 ms | 8.06 ms | 8.43 ms | 1.97× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
