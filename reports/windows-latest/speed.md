# Speed, single consumer: windows-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `2c59516`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `2c59516` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 2.0.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 6 min 6 s |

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
| `crdt` | Load time | 2.61 ms | 2.7 ms | 3.65 ms | 3.9 ms | 1.39× | Yjs |
| `crdt` | Join time | 720 µs | 962 µs | 3.13 ms | 3.47 ms | 4.35× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 129 µs | 170 µs | 2.17 ms | 2.3 ms | 16.8× | Yjs |
| `crdt` | Decode time | 430 µs | 513 µs | 179 µs | 186 µs | 0.416× | Loro |
| `notebook` | Load time | 6.74 ms | 6.79 ms | 6.18 ms | 6.21 ms | 0.917× |  |
| `notebook` | Join time | 1.36 ms | 1.45 ms | 4.09 ms | 4.23 ms | 3× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 217 µs | 402 µs | 2.72 ms | 2.84 ms | 12.5× | Yjs |
| `notebook` | Decode time | 1.02 ms | 1.62 ms | 161 µs | 188 µs | 0.157× | Loro |
| `wire` | Load time | 6.83 ms | 7.12 ms | 6.32 ms | 6.82 ms | 0.925× |  |
| `wire` | Join time | 3.51 ms | 3.62 ms | 5.41 ms | 5.69 ms | 1.54× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 231 µs | 308 µs | 2.8 ms | 2.94 ms | 12.1× | Yjs |
| `wire` | Decode time | 1.01 ms | 1.24 ms | 168 µs | 211 µs | 0.167× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 29.5 ms | 38 ms | 33.3 ms | 34.9 ms | 1.13× |  |
| `crdt` | Join time | 7.03 ms | 7.32 ms | 32.8 ms | 33.3 ms | 4.67× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.97 ms | 2.23 ms | 20.6 ms | 25.5 ms | 10.5× | Yjs |
| `crdt` | Decode time | 5.32 ms | 5.9 ms | 1.24 ms | 1.25 ms | 0.233× | Loro |
| `crdt` | Peak memory | 125 MiB | 125 MiB | 188 MiB | 188 MiB | 1.5× | Yjs |
| `notebook` | Load time | 72.9 ms | 73 ms | 60.5 ms | 61.1 ms | 0.83× | Loro |
| `notebook` | Join time | 13.5 ms | 21 ms | 39.2 ms | 44.3 ms | 2.9× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 2.94 ms | 3.02 ms | 29.5 ms | 29.5 ms | 10.1× | Yjs |
| `notebook` | Decode time | 12 ms | 14.1 ms | 1.29 ms | 1.79 ms | 0.107× | Loro |
| `notebook` | Peak memory | 198 MiB | 198 MiB | 247 MiB | 247 MiB | 1.25× | Yjs |
| `wire` | Load time | 72.2 ms | 78 ms | 60.6 ms | 61.7 ms | 0.839× | Loro |
| `wire` | Join time | 19 ms | 24.6 ms | 38.7 ms | 42.1 ms | 2.04× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 3.05 ms | 3.14 ms | 28.8 ms | 29.2 ms | 9.41× | Yjs |
| `wire` | Decode time | 12.1 ms | 12.7 ms | 1.28 ms | 1.3 ms | 0.106× | Loro |
| `wire` | Peak memory | 212 MiB | 212 MiB | 214 MiB | 214 MiB | 1.01× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 18.1 µs | 18.2 µs | 19.8 µs | 20.3 µs | 1.09× |  |
| `crdt` | Operation p95 | 20.5 µs | 23.4 µs | 26.1 µs | 28.9 µs | 1.27× | Yjs |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 15.5 µs | 15.7 µs | 32.1 µs | 32.2 µs | 2.07× | Yjs |
| `crdt` | Delivery p95 | 18.1 µs | 20.6 µs | 42 µs | 45.2 µs | 2.32× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 18.9 µs | 19.3 µs | 22 µs | 22.5 µs | 1.16× | Yjs |
| `notebook` | Operation p95 | 21.4 µs | 31.5 µs | 28.4 µs | 28.7 µs | 1.33× |  |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 17.2 µs | 17.7 µs | 32.6 µs | 33.5 µs | 1.9× | Yjs |
| `notebook` | Delivery p95 | 20.7 µs | 30 µs | 44.4 µs | 49.4 µs | 2.14× | Yjs |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 24.8 µs | 25.2 µs | 31 µs | 31.4 µs | 1.25× | Yjs |
| `wire` | Operation p95 | 33.1 µs | 34.3 µs | 40.8 µs | 41.1 µs | 1.23× | Yjs |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 543 µs | 547 µs | 352 µs | 358 µs | 0.65× | Loro |
| `wire` | Delivery p95 | 632 µs | 646 µs | 421 µs | 430 µs | 0.666× | Loro |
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
| `crdt` | Measured time | 9.68 ms | 9.85 ms | 5.1 ms | 5.33 ms | 0.527× | Loro |
| `crdt` | Operation p50 | 167 µs | 169 µs | 57.6 µs | 58.4 µs | 0.345× | Loro |
| `crdt` | Operation p95 | 204 µs | 208 µs | 69.1 µs | 75.9 µs | 0.339× | Loro |
| `crdt` | Delivery p50 | 18.8 µs | 20.2 µs | 37.9 µs | 40.7 µs | 2.02× | Yjs |
| `crdt` | Delivery p95 | 24.4 µs | 33.8 µs | 54.2 µs | 88.4 µs | 2.22× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 9.9 ms | 9.99 ms | 5.99 ms | 7.47 ms | 0.604× | Loro |
| `notebook` | Operation p50 | 168 µs | 169 µs | 74.4 µs | 77 µs | 0.444× | Loro |
| `notebook` | Operation p95 | 206 µs | 229 µs | 106 µs | 170 µs | 0.517× | Loro |
| `notebook` | Delivery p50 | 20.4 µs | 20.6 µs | 39.2 µs | 42.8 µs | 1.92× | Yjs |
| `notebook` | Delivery p95 | 36.9 µs | 46.6 µs | 71 µs | 75.5 µs | 1.92× | Yjs |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 37.7 ms | 43.1 ms | 23.4 ms | 23.6 ms | 0.622× | Loro |
| `wire` | Operation p50 | 177 µs | 181 µs | 82.6 µs | 82.9 µs | 0.466× | Loro |
| `wire` | Operation p95 | 238 µs | 323 µs | 108 µs | 123 µs | 0.452× | Loro |
| `wire` | Delivery p50 | 562 µs | 613 µs | 371 µs | 372 µs | 0.66× | Loro |
| `wire` | Delivery p95 | 619 µs | 890 µs | 430 µs | 439 µs | 0.694× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 48.2 µs | 48.7 µs | 62.3 µs | 63.3 µs | 1.29× | Yjs |
| `crdt` | Operation p95 | 56.5 µs | 67.7 µs | 93.8 µs | 100 µs | 1.66× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 44.4 µs | 47 µs | 67.8 µs | 69.6 µs | 1.53× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 48 µs | 50.6 µs | 64.2 µs | 69.3 µs | 1.34× | Yjs |
| `notebook` | Operation p95 | 67.1 µs | 77.4 µs | 87 µs | 97.3 µs | 1.3× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 44.5 µs | 46.7 µs | 68.5 µs | 72.9 µs | 1.54× | Yjs |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 53.5 µs | 53.8 µs | 68.4 µs | 75 µs | 1.28× | Yjs |
| `wire` | Operation p95 | 69.8 µs | 73 µs | 96.9 µs | 133 µs | 1.39× | Yjs |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 672 µs | 678 µs | 441 µs | 490 µs | 0.657× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 31.7 µs | 32.3 µs | 60.9 µs | 62.9 µs | 1.92× | Yjs |
| `crdt` | Operation p95 | 44.6 µs | 55.6 µs | 96.9 µs | 102 µs | 2.17× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 21.4 µs | 21.6 µs | 86.9 µs | 91.8 µs | 4.06× | Yjs |
| `crdt` | Delivery p95 | 34.5 µs | 49.5 µs | 136 µs | 144 µs | 3.95× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 57.3 µs | 58.2 µs | 81.9 µs | 86.2 µs | 1.43× | Yjs |
| `notebook` | Operation p95 | 92.7 µs | 100 µs | 125 µs | 140 µs | 1.34× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 30.3 µs | 30.4 µs | 76.6 µs | 86.5 µs | 2.53× | Yjs |
| `notebook` | Delivery p95 | 60.8 µs | 75.1 µs | 124 µs | 145 µs | 2.03× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 74.3 µs | 76.1 µs | 92.8 µs | 94 µs | 1.25× | Yjs |
| `wire` | Operation p95 | 108 µs | 121 µs | 134 µs | 144 µs | 1.25× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 637 µs | 656 µs | 444 µs | 452 µs | 0.697× | Loro |
| `wire` | Delivery p95 | 761 µs | 823 µs | 513 µs | 542 µs | 0.675× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 10.6 µs | 10.9 µs | 24 µs | 25 µs | 2.26× | Yjs |
| `crdt` | Operation p95 | 13.5 µs | 14.2 µs | 32.7 µs | 36 µs | 2.42× | Yjs |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 16.1 µs | 16.6 µs | 59.2 µs | 61.2 µs | 3.68× | Yjs |
| `crdt` | Delivery p95 | 19.2 µs | 21.3 µs | 93.7 µs | 96.4 µs | 4.88× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 10.5 µs | 10.7 µs | 36.2 µs | 40.5 µs | 3.45× | Yjs |
| `notebook` | Operation p95 | 14.2 µs | 15.6 µs | 48.4 µs | 63.5 µs | 3.41× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 16.2 µs | 16.4 µs | 33.7 µs | 36.2 µs | 2.08× | Yjs |
| `notebook` | Delivery p95 | 19.8 µs | 21 µs | 44.3 µs | 52 µs | 2.24× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 19.6 µs | 20 µs | 47.5 µs | 47.9 µs | 2.42× | Yjs |
| `wire` | Operation p95 | 27.3 µs | 33.9 µs | 60.2 µs | 61.5 µs | 2.21× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 1.2 ms | 1.24 ms | 368 µs | 374 µs | 0.306× | Loro |
| `wire` | Delivery p95 | 1.44 ms | 1.8 ms | 437 µs | 464 µs | 0.303× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 62.1 µs | 63.3 µs | 22.8 µs | 25 µs | 0.367× | Loro |
| `crdt` | Operation p95 | 85.3 µs | 93.3 µs | 30.1 µs | 33.5 µs | 0.353× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 28.8 µs | 29.2 µs | 72.2 µs | 76.4 µs | 2.51× | Yjs |
| `crdt` | Delivery p95 | 37.3 µs | 51.5 µs | 105 µs | 114 µs | 2.82× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 135 µs | 139 µs | 30.3 µs | 31 µs | 0.224× | Loro |
| `notebook` | Operation p95 | 195 µs | 196 µs | 39.3 µs | 48.5 µs | 0.202× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 38.8 µs | 40.6 µs | 34.1 µs | 36.1 µs | 0.879× | Loro |
| `notebook` | Delivery p95 | 74 µs | 89.2 µs | 46 µs | 48.7 µs | 0.622× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 163 µs | 165 µs | 41.2 µs | 42.1 µs | 0.253× | Loro |
| `wire` | Operation p95 | 221 µs | 224 µs | 54 µs | 58.9 µs | 0.244× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 926 µs | 943 µs | 363 µs | 370 µs | 0.392× | Loro |
| `wire` | Delivery p95 | 1.08 ms | 1.24 ms | 435 µs | 456 µs | 0.401× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.64 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 125 ms | 130 ms | 61.3 ms | 64.6 ms | 0.489× | Loro |
| `crdt` | Operation p50 | 57 µs | 57.7 µs | 23.7 µs | 24.7 µs | 0.416× | Loro |
| `crdt` | Operation p95 | 82.2 µs | 103 µs | 34.4 µs | 35.4 µs | 0.418× | Loro |
| `crdt` | Delivery p50 | 66.1 µs | 68.1 µs | 33.6 µs | 35.6 µs | 0.508× | Loro |
| `crdt` | Delivery p95 | 113 µs | 136 µs | 47.4 µs | 51.7 µs | 0.419× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 136 ms | 138 ms | 70.4 ms | 71.9 ms | 0.517× | Loro |
| `notebook` | Operation p50 | 64.9 µs | 65.6 µs | 30.9 µs | 31.2 µs | 0.476× | Loro |
| `notebook` | Operation p95 | 93.3 µs | 96.7 µs | 41.4 µs | 43.4 µs | 0.444× | Loro |
| `notebook` | Delivery p50 | 69 µs | 69.7 µs | 34.9 µs | 35.7 µs | 0.506× | Loro |
| `notebook` | Delivery p95 | 116 µs | 117 µs | 51.1 µs | 59.6 µs | 0.44× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 700 ms | 710 ms | 418 ms | 421 ms | 0.597× | Loro |
| `wire` | Operation p50 | 79.7 µs | 79.8 µs | 42.6 µs | 43.1 µs | 0.535× | Loro |
| `wire` | Operation p95 | 115 µs | 123 µs | 54.3 µs | 56.1 µs | 0.473× | Loro |
| `wire` | Delivery p50 | 613 µs | 614 µs | 357 µs | 362 µs | 0.582× | Loro |
| `wire` | Delivery p95 | 712 µs | 750 µs | 430 µs | 434 µs | 0.603× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 23 ms | 23.4 ms | 2.73 ms | 2.79 ms | 0.119× | Loro |
| `crdt` | Delivery p50 | 121 µs | 160 µs | 111 µs | 113 µs | 0.917× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 26.3 ms | 26.5 ms | 5.41 ms | 5.93 ms | 0.206× | Loro |
| `notebook` | Delivery p50 | 134 µs | 182 µs | 124 µs | 136 µs | 0.925× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 27.9 ms | 29.8 ms | 6.36 ms | 6.41 ms | 0.228× | Loro |
| `wire` | Delivery p50 | 906 µs | 939 µs | 555 µs | 626 µs | 0.612× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 8.28 s | 8.31 s | 617 ms | 638 ms | 0.0745× | Loro |
| `crdt` | Operation p50 | 292 µs | 293 µs | 23.9 µs | 24.6 µs | 0.0817× | Loro |
| `crdt` | Operation p95 | 524 µs | 526 µs | 33.5 µs | 34.9 µs | 0.0639× | Loro |
| `crdt` | Delivery p50 | 531 µs | 534 µs | 33.7 µs | 35.6 µs | 0.0634× | Loro |
| `crdt` | Delivery p95 | 993 µs | 997 µs | 46.9 µs | 48.8 µs | 0.0472× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 8.4 s | 8.41 s | 709 ms | 722 ms | 0.0844× | Loro |
| `notebook` | Operation p50 | 300 µs | 302 µs | 30.9 µs | 31.4 µs | 0.103× | Loro |
| `notebook` | Operation p95 | 533 µs | 534 µs | 42 µs | 49.9 µs | 0.0788× | Loro |
| `notebook` | Delivery p50 | 533 µs | 536 µs | 34.8 µs | 35.8 µs | 0.0653× | Loro |
| `notebook` | Delivery p95 | 999 µs | 999 µs | 48.3 µs | 55.7 µs | 0.0484× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 14.6 s | 16 s | 4.23 s | 4.26 s | 0.29× | Loro |
| `wire` | Operation p50 | 318 µs | 332 µs | 42.7 µs | 42.9 µs | 0.134× | Loro |
| `wire` | Operation p95 | 551 µs | 615 µs | 56 µs | 56.2 µs | 0.102× | Loro |
| `wire` | Delivery p50 | 1.14 ms | 1.2 ms | 363 µs | 366 µs | 0.319× | Loro |
| `wire` | Delivery p95 | 1.61 ms | 1.94 ms | 434 µs | 439 µs | 0.269× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 240 ms | 241 ms | 26.2 ms | 27.7 ms | 0.109× | Loro |
| `crdt` | Delivery p50 | 580 µs | 608 µs | 106 µs | 109 µs | 0.183× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 272 ms | 281 ms | 51.4 ms | 53.3 ms | 0.189× | Loro |
| `notebook` | Delivery p50 | 580 µs | 611 µs | 110 µs | 111 µs | 0.189× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 290 ms | 294 ms | 59.8 ms | 60.1 ms | 0.206× | Loro |
| `wire` | Delivery p50 | 1.38 ms | 1.53 ms | 517 µs | 530 µs | 0.374× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.68 ms | 1.91 ms | 6.68 ms | 6.83 ms | 3.96× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.66 ms | 2.16 ms | 6.85 ms | 7.22 ms | 4.13× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 4.59 ms | 4.87 ms | 9.61 ms | 9.77 ms | 2.09× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.391× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
