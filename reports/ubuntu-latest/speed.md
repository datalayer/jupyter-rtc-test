# Speed, single consumer: ubuntu-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `6d9b86d`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `6d9b86d` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 1.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 3 min 46 s |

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
| `crdt` | Load time | 1.99 ms | 2.04 ms | 2.45 ms | 2.52 ms | 1.23× | Yjs |
| `crdt` | Join time | 554 µs | 597 µs | 1.5 ms | 1.51 ms | 2.7× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 90.9 µs | 95.9 µs | 1.23 ms | 1.26 ms | 13.5× | Yjs |
| `crdt` | Decode time | 306 µs | 331 µs | 124 µs | 146 µs | 0.405× | Loro |
| `notebook` | Load time | 4.18 ms | 4.26 ms | 4.19 ms | 4.26 ms | 1× |  |
| `notebook` | Join time | 1.02 ms | 1.03 ms | 2.17 ms | 2.21 ms | 2.13× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 155 µs | 178 µs | 1.72 ms | 1.86 ms | 11.1× | Yjs |
| `notebook` | Decode time | 719 µs | 743 µs | 162 µs | 196 µs | 0.225× | Loro |
| `wire` | Load time | 4.08 ms | 4.23 ms | 4 ms | 4.27 ms | 0.979× |  |
| `wire` | Join time | 2.39 ms | 2.86 ms | 3.52 ms | 3.69 ms | 1.47× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 157 µs | 163 µs | 1.84 ms | 1.89 ms | 11.8× | Yjs |
| `wire` | Decode time | 717 µs | 739 µs | 110 µs | 119 µs | 0.153× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 21.2 ms | 21.8 ms | 21.6 ms | 23 ms | 1.02× |  |
| `crdt` | Join time | 4.78 ms | 4.88 ms | 16.3 ms | 18 ms | 3.4× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.08 ms | 1.13 ms | 13.8 ms | 15.3 ms | 12.8× | Yjs |
| `crdt` | Decode time | 2.74 ms | 2.83 ms | 644 µs | 710 µs | 0.235× | Loro |
| `crdt` | Peak memory | 123 MiB | 123 MiB | 193 MiB | 193 MiB | 1.56× | Yjs |
| `notebook` | Load time | 38.7 ms | 39.3 ms | 43.4 ms | 44 ms | 1.12× | Yjs |
| `notebook` | Join time | 10 ms | 10.2 ms | 23.5 ms | 25.6 ms | 2.35× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 2.15 ms | 2.36 ms | 24.3 ms | 25.4 ms | 11.3× | Yjs |
| `notebook` | Decode time | 6.82 ms | 7.03 ms | 720 µs | 812 µs | 0.106× | Loro |
| `notebook` | Peak memory | 195 MiB | 195 MiB | 251 MiB | 251 MiB | 1.29× | Yjs |
| `wire` | Load time | 38.9 ms | 39.6 ms | 44.2 ms | 47.3 ms | 1.13× | Yjs |
| `wire` | Join time | 13.3 ms | 13.6 ms | 28.1 ms | 30.8 ms | 2.12× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 1.38 ms | 1.57 ms | 26.4 ms | 28.1 ms | 19.2× | Yjs |
| `wire` | Decode time | 6.36 ms | 6.59 ms | 755 µs | 784 µs | 0.119× | Loro |
| `wire` | Peak memory | 210 MiB | 210 MiB | 221 MiB | 221 MiB | 1.05× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 10.6 µs | 10.8 µs | 2.81 µs | 2.84 µs | 0.265× | Loro |
| `crdt` | Operation p95 | 11.3 µs | 11.4 µs | 2.95 µs | 2.97 µs | 0.261× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 8.27 µs | 8.41 µs | 9.85 µs | 10 µs | 1.19× | Yjs |
| `crdt` | Delivery p95 | 9.09 µs | 9.35 µs | 12 µs | 12.3 µs | 1.32× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 10.8 µs | 10.9 µs | 3.38 µs | 3.47 µs | 0.314× | Loro |
| `notebook` | Operation p95 | 13 µs | 13.1 µs | 3.62 µs | 3.69 µs | 0.278× | Loro |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 8.74 µs | 8.96 µs | 9.82 µs | 10.2 µs | 1.12× | Yjs |
| `notebook` | Delivery p95 | 11.3 µs | 11.4 µs | 12.5 µs | 12.7 µs | 1.11× |  |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 14 µs | 14.3 µs | 5.23 µs | 5.32 µs | 0.374× | Loro |
| `wire` | Operation p95 | 17.5 µs | 19 µs | 5.96 µs | 6.39 µs | 0.341× | Loro |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 250 µs | 255 µs | 117 µs | 120 µs | 0.467× | Loro |
| `wire` | Delivery p95 | 287 µs | 295 µs | 132 µs | 135 µs | 0.461× | Loro |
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
| `crdt` | Measured time | 6.06 ms | 6.12 ms | 1.81 ms | 1.83 ms | 0.298× | Loro |
| `crdt` | Operation p50 | 112 µs | 113 µs | 26.3 µs | 26.9 µs | 0.236× | Loro |
| `crdt` | Operation p95 | 121 µs | 123 µs | 34.7 µs | 38.4 µs | 0.287× | Loro |
| `crdt` | Delivery p50 | 8.39 µs | 8.54 µs | 7.53 µs | 7.7 µs | 0.898× | Loro |
| `crdt` | Delivery p95 | 9.17 µs | 9.69 µs | 10.1 µs | 16.5 µs | 1.1× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 6.18 ms | 6.27 ms | 2.35 ms | 2.41 ms | 0.38× | Loro |
| `notebook` | Operation p50 | 112 µs | 112 µs | 37 µs | 38.1 µs | 0.331× | Loro |
| `notebook` | Operation p95 | 126 µs | 135 µs | 47.6 µs | 58.7 µs | 0.377× | Loro |
| `notebook` | Delivery p50 | 9.38 µs | 9.54 µs | 7.46 µs | 7.59 µs | 0.795× | Loro |
| `notebook` | Delivery p95 | 13.7 µs | 16.5 µs | 9.83 µs | 10.7 µs | 0.719× | Loro |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 20.3 ms | 20.5 ms | 8.5 ms | 8.54 ms | 0.419× | Loro |
| `wire` | Operation p50 | 129 µs | 129 µs | 39.7 µs | 39.9 µs | 0.309× | Loro |
| `wire` | Operation p95 | 144 µs | 145 µs | 64.7 µs | 65.7 µs | 0.449× | Loro |
| `wire` | Delivery p50 | 274 µs | 276 µs | 118 µs | 120 µs | 0.43× | Loro |
| `wire` | Delivery p95 | 301 µs | 312 µs | 167 µs | 168 µs | 0.554× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 19.8 µs | 20.4 µs | 16 µs | 17.2 µs | 0.808× | Loro |
| `crdt` | Operation p95 | 26.2 µs | 32 µs | 23.2 µs | 26.1 µs | 0.886× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 23.1 µs | 23.6 µs | 19.1 µs | 19.9 µs | 0.825× | Loro |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 19.9 µs | 20.9 µs | 17.7 µs | 19.2 µs | 0.887× | Loro |
| `notebook` | Operation p95 | 25.4 µs | 28.5 µs | 27.2 µs | 72.1 µs | 1.07× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 23.9 µs | 24.3 µs | 19.6 µs | 21.8 µs | 0.824× | Loro |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 24.9 µs | 26.4 µs | 23 µs | 24.5 µs | 0.923× |  |
| `wire` | Operation p95 | 33 µs | 36.7 µs | 32.4 µs | 48.2 µs | 0.984× |  |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 334 µs | 350 µs | 159 µs | 161 µs | 0.475× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 16.2 µs | 16.2 µs | 15.9 µs | 16.1 µs | 0.983× |  |
| `crdt` | Operation p95 | 20.4 µs | 21.7 µs | 21.3 µs | 24.4 µs | 1.05× |  |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 11.8 µs | 12 µs | 29.7 µs | 30.2 µs | 2.52× | Yjs |
| `crdt` | Delivery p95 | 15.6 µs | 16.5 µs | 43.7 µs | 44.8 µs | 2.8× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 30.8 µs | 31.5 µs | 28.4 µs | 32.6 µs | 0.923× |  |
| `notebook` | Operation p95 | 37.6 µs | 39 µs | 40.9 µs | 48.4 µs | 1.09× |  |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 17.1 µs | 18.4 µs | 30.4 µs | 34.5 µs | 1.78× | Yjs |
| `notebook` | Delivery p95 | 23.2 µs | 23.7 µs | 44.5 µs | 50.5 µs | 1.92× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 46.1 µs | 46.3 µs | 50.2 µs | 50.8 µs | 1.09× |  |
| `wire` | Operation p95 | 57.6 µs | 59.8 µs | 64.2 µs | 67.1 µs | 1.12× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 323 µs | 323 µs | 202 µs | 204 µs | 0.627× | Loro |
| `wire` | Delivery p95 | 356 µs | 363 µs | 233 µs | 235 µs | 0.653× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.21 µs | 6.51 µs | 3.18 µs | 3.25 µs | 0.513× | Loro |
| `crdt` | Operation p95 | 7.39 µs | 7.55 µs | 4.18 µs | 4.33 µs | 0.565× | Loro |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 9.61 µs | 9.71 µs | 18.2 µs | 18.2 µs | 1.89× | Yjs |
| `crdt` | Delivery p95 | 10.8 µs | 11.3 µs | 20.2 µs | 21.1 µs | 1.87× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 5.94 µs | 6.03 µs | 13.2 µs | 13.5 µs | 2.23× | Yjs |
| `notebook` | Operation p95 | 7.25 µs | 7.71 µs | 18.5 µs | 19.9 µs | 2.55× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 9.59 µs | 9.71 µs | 14.2 µs | 16.9 µs | 1.48× | Yjs |
| `notebook` | Delivery p95 | 11.2 µs | 11.4 µs | 17.6 µs | 20.9 µs | 1.58× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 12.6 µs | 12.8 µs | 18.5 µs | 18.7 µs | 1.47× | Yjs |
| `wire` | Operation p95 | 15.2 µs | 15.8 µs | 25.1 µs | 27.6 µs | 1.65× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 631 µs | 645 µs | 135 µs | 136 µs | 0.213× | Loro |
| `wire` | Delivery p95 | 726 µs | 752 µs | 163 µs | 183 µs | 0.225× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 31.6 µs | 32.5 µs | 2.52 µs | 2.53 µs | 0.08× | Loro |
| `crdt` | Operation p95 | 37.1 µs | 42.2 µs | 3.31 µs | 3.66 µs | 0.0892× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 12.7 µs | 12.8 µs | 22.7 µs | 22.8 µs | 1.79× | Yjs |
| `crdt` | Delivery p95 | 15.4 µs | 15.5 µs | 25.5 µs | 29.8 µs | 1.65× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 80.7 µs | 81.9 µs | 8.16 µs | 8.2 µs | 0.101× | Loro |
| `notebook` | Operation p95 | 92.1 µs | 97.7 µs | 9.22 µs | 9.55 µs | 0.1× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 23.1 µs | 23.3 µs | 12.4 µs | 12.8 µs | 0.539× | Loro |
| `notebook` | Delivery p95 | 29.5 µs | 31.8 µs | 15 µs | 15.9 µs | 0.51× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 107 µs | 108 µs | 13 µs | 13.1 µs | 0.122× | Loro |
| `wire` | Operation p95 | 123 µs | 127 µs | 16.2 µs | 18.6 µs | 0.132× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 493 µs | 497 µs | 132 µs | 135 µs | 0.268× | Loro |
| `wire` | Delivery p95 | 548 µs | 601 µs | 154 µs | 163 µs | 0.28× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.64 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 84.2 ms | 86.6 ms | 11.5 ms | 11.6 ms | 0.137× | Loro |
| `crdt` | Operation p50 | 37.5 µs | 38 µs | 3.4 µs | 3.46 µs | 0.0907× | Loro |
| `crdt` | Operation p95 | 55.1 µs | 56.3 µs | 3.68 µs | 3.7 µs | 0.0668× | Loro |
| `crdt` | Delivery p50 | 48 µs | 48.3 µs | 7.72 µs | 7.75 µs | 0.161× | Loro |
| `crdt` | Delivery p95 | 82.6 µs | 84.8 µs | 8.29 µs | 8.46 µs | 0.1× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 89.5 ms | 91.3 ms | 13.6 ms | 13.8 ms | 0.152× | Loro |
| `notebook` | Operation p50 | 41.6 µs | 42.8 µs | 5.25 µs | 5.31 µs | 0.126× | Loro |
| `notebook` | Operation p95 | 59.4 µs | 60.4 µs | 5.59 µs | 5.69 µs | 0.094× | Loro |
| `notebook` | Delivery p50 | 47 µs | 49.2 µs | 7.98 µs | 8.12 µs | 0.17× | Loro |
| `notebook` | Delivery p95 | 83.2 µs | 85.2 µs | 8.59 µs | 8.76 µs | 0.103× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 354 ms | 357 ms | 130 ms | 133 ms | 0.368× | Loro |
| `wire` | Operation p50 | 51.4 µs | 52.3 µs | 9.86 µs | 10.2 µs | 0.192× | Loro |
| `wire` | Operation p95 | 68.2 µs | 70.4 µs | 11.5 µs | 11.7 µs | 0.169× | Loro |
| `wire` | Delivery p50 | 301 µs | 305 µs | 117 µs | 121 µs | 0.39× | Loro |
| `wire` | Delivery p95 | 342 µs | 354 µs | 135 µs | 138 µs | 0.393× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 13.9 ms | 14.4 ms | 2.14 ms | 2.27 ms | 0.154× | Loro |
| `crdt` | Delivery p50 | 86.5 µs | 89 µs | 70.5 µs | 105 µs | 0.815× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 17.2 ms | 17.5 ms | 3.92 ms | 4.09 ms | 0.228× | Loro |
| `notebook` | Delivery p50 | 101 µs | 108 µs | 80.8 µs | 101 µs | 0.8× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 18.7 ms | 19 ms | 4.96 ms | 5.45 ms | 0.265× | Loro |
| `wire` | Delivery p50 | 859 µs | 913 µs | 459 µs | 576 µs | 0.535× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 6.12 s | 6.24 s | 123 ms | 128 ms | 0.0201× | Loro |
| `crdt` | Operation p50 | 213 µs | 231 µs | 3.6 µs | 3.79 µs | 0.0169× | Loro |
| `crdt` | Operation p95 | 387 µs | 394 µs | 4.13 µs | 4.55 µs | 0.0107× | Loro |
| `crdt` | Delivery p50 | 397 µs | 434 µs | 8.31 µs | 8.56 µs | 0.0209× | Loro |
| `crdt` | Delivery p95 | 746 µs | 758 µs | 9.13 µs | 9.79 µs | 0.0122× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 6.21 s | 6.56 s | 143 ms | 144 ms | 0.023× | Loro |
| `notebook` | Operation p50 | 216 µs | 233 µs | 5.6 µs | 5.65 µs | 0.0259× | Loro |
| `notebook` | Operation p95 | 389 µs | 442 µs | 6.27 µs | 6.76 µs | 0.0161× | Loro |
| `notebook` | Delivery p50 | 394 µs | 428 µs | 8.23 µs | 8.37 µs | 0.0209× | Loro |
| `notebook` | Delivery p95 | 743 µs | 851 µs | 9.07 µs | 9.5 µs | 0.0122× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 8.85 s | 8.99 s | 1.31 s | 1.35 s | 0.149× | Loro |
| `wire` | Operation p50 | 221 µs | 224 µs | 9.87 µs | 10.2 µs | 0.0447× | Loro |
| `wire` | Operation p95 | 401 µs | 414 µs | 11.1 µs | 11.4 µs | 0.0276× | Loro |
| `wire` | Delivery p50 | 653 µs | 661 µs | 120 µs | 123 µs | 0.183× | Loro |
| `wire` | Delivery p95 | 1.02 ms | 1.05 ms | 137 µs | 139 µs | 0.134× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 150 ms | 159 ms | 19 ms | 19.3 ms | 0.126× | Loro |
| `crdt` | Delivery p50 | 425 µs | 461 µs | 48.7 µs | 55.3 µs | 0.115× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 177 ms | 180 ms | 36.2 ms | 37.9 ms | 0.205× | Loro |
| `notebook` | Delivery p50 | 430 µs | 448 µs | 61 µs | 69.7 µs | 0.142× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 199 ms | 200 ms | 40.5 ms | 42.1 ms | 0.204× | Loro |
| `wire` | Delivery p50 | 1.21 ms | 1.28 ms | 268 µs | 335 µs | 0.222× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.19 ms | 1.23 ms | 4.4 ms | 4.45 ms | 3.69× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.21 ms | 1.24 ms | 4.37 ms | 4.5 ms | 3.62× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 2.91 ms | 3.02 ms | 6.44 ms | 6.55 ms | 2.22× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
