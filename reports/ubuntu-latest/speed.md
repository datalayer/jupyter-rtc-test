# Speed, single consumer: ubuntu-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `2c59516`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `2c59516` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.0.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 2 min 50 s |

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
| `crdt` | Load time | 1.54 ms | 1.64 ms | 1.91 ms | 2.06 ms | 1.24× | Yjs |
| `crdt` | Join time | 439 µs | 655 µs | 1.2 ms | 1.21 ms | 2.73× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 71.6 µs | 78.4 µs | 980 µs | 1.04 ms | 13.7× | Yjs |
| `crdt` | Decode time | 231 µs | 253 µs | 97.8 µs | 103 µs | 0.424× | Loro |
| `notebook` | Load time | 3.02 ms | 3.15 ms | 2.79 ms | 2.89 ms | 0.923× |  |
| `notebook` | Join time | 744 µs | 772 µs | 1.65 ms | 1.79 ms | 2.22× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 98.7 µs | 265 µs | 1.23 ms | 1.25 ms | 12.4× | Yjs |
| `notebook` | Decode time | 533 µs | 918 µs | 110 µs | 118 µs | 0.206× | Loro |
| `wire` | Load time | 2.97 ms | 3.08 ms | 2.77 ms | 2.9 ms | 0.932× |  |
| `wire` | Join time | 1.84 ms | 1.93 ms | 2.41 ms | 2.7 ms | 1.31× | Yjs |
| `wire` | Join bytes | 200 KiB | 200 KiB | 191 KiB | 191 KiB | 0.955× |  |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 94 µs | 97.6 µs | 1.31 ms | 1.4 ms | 13.9× | Yjs |
| `wire` | Decode time | 535 µs | 562 µs | 88.8 µs | 107 µs | 0.166× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 15.2 ms | 15.8 ms | 16.5 ms | 17.1 ms | 1.08× |  |
| `crdt` | Join time | 3.57 ms | 3.66 ms | 10.8 ms | 12.5 ms | 3.03× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 653 µs | 748 µs | 9.84 ms | 10.5 ms | 15.1× | Yjs |
| `crdt` | Decode time | 2.03 ms | 2.08 ms | 487 µs | 511 µs | 0.239× | Loro |
| `crdt` | Peak memory | 123 MiB | 123 MiB | 192 MiB | 192 MiB | 1.56× | Yjs |
| `notebook` | Load time | 28.9 ms | 28.9 ms | 30.8 ms | 32.5 ms | 1.07× |  |
| `notebook` | Join time | 7.13 ms | 7.2 ms | 15.1 ms | 15.2 ms | 2.11× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 1.48 ms | 1.59 ms | 16.7 ms | 18.2 ms | 11.3× | Yjs |
| `notebook` | Decode time | 5.2 ms | 5.39 ms | 550 µs | 554 µs | 0.106× | Loro |
| `notebook` | Peak memory | 195 MiB | 195 MiB | 250 MiB | 250 MiB | 1.29× | Yjs |
| `wire` | Load time | 29.7 ms | 30.8 ms | 32 ms | 33.9 ms | 1.08× |  |
| `wire` | Join time | 9.32 ms | 13 ms | 17.9 ms | 19.9 ms | 1.92× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1.96 MiB | 1.85 MiB | 1.85 MiB | 1.89× |  |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 1.04 ms | 1.17 ms | 18.2 ms | 19.4 ms | 17.5× | Yjs |
| `wire` | Decode time | 4.71 ms | 4.86 ms | 510 µs | 530 µs | 0.108× | Loro |
| `wire` | Peak memory | 210 MiB | 210 MiB | 221 MiB | 221 MiB | 1.05× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 8.16 µs | 8.19 µs | 2.11 µs | 2.12 µs | 0.259× | Loro |
| `crdt` | Operation p95 | 8.51 µs | 8.6 µs | 2.22 µs | 2.77 µs | 0.261× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 6.25 µs | 6.31 µs | 7.45 µs | 7.6 µs | 1.19× | Yjs |
| `crdt` | Delivery p95 | 6.83 µs | 6.99 µs | 9.24 µs | 9.41 µs | 1.35× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 8.49 µs | 8.54 µs | 2.69 µs | 2.73 µs | 0.317× | Loro |
| `notebook` | Operation p95 | 10.3 µs | 10.3 µs | 2.83 µs | 3.6 µs | 0.276× | Loro |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 6.9 µs | 6.94 µs | 7.67 µs | 7.68 µs | 1.11× | Yjs |
| `notebook` | Delivery p95 | 8.79 µs | 9.24 µs | 9.57 µs | 13.9 µs | 1.09× |  |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 11.1 µs | 11.2 µs | 4.01 µs | 4.07 µs | 0.36× | Loro |
| `wire` | Operation p95 | 12.5 µs | 13.7 µs | 4.64 µs | 4.95 µs | 0.37× | Loro |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 195 µs | 195 µs | 91.1 µs | 91.5 µs | 0.467× | Loro |
| `wire` | Delivery p95 | 220 µs | 222 µs | 104 µs | 105 µs | 0.474× | Loro |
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
| `crdt` | Measured time | 4.93 ms | 4.95 ms | 1.4 ms | 1.5 ms | 0.284× | Loro |
| `crdt` | Operation p50 | 89.9 µs | 90.8 µs | 20.7 µs | 21 µs | 0.231× | Loro |
| `crdt` | Operation p95 | 99.2 µs | 108 µs | 28.6 µs | 33.8 µs | 0.288× | Loro |
| `crdt` | Delivery p50 | 6.71 µs | 6.82 µs | 5.7 µs | 5.78 µs | 0.849× | Loro |
| `crdt` | Delivery p95 | 8.17 µs | 8.34 µs | 7.33 µs | 10.3 µs | 0.897× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 4.95 ms | 5.01 ms | 1.86 ms | 1.95 ms | 0.375× | Loro |
| `notebook` | Operation p50 | 89.5 µs | 91.1 µs | 29.4 µs | 29.7 µs | 0.329× | Loro |
| `notebook` | Operation p95 | 100 µs | 103 µs | 38.3 µs | 53.3 µs | 0.382× | Loro |
| `notebook` | Delivery p50 | 7.5 µs | 7.59 µs | 5.85 µs | 5.98 µs | 0.78× | Loro |
| `notebook` | Delivery p95 | 10.4 µs | 10.9 µs | 7.89 µs | 8.19 µs | 0.761× | Loro |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 15.2 ms | 15.3 ms | 6.63 ms | 6.95 ms | 0.437× | Loro |
| `wire` | Operation p50 | 95.8 µs | 97.6 µs | 32.1 µs | 32.4 µs | 0.335× | Loro |
| `wire` | Operation p95 | 108 µs | 114 µs | 41.5 µs | 52.1 µs | 0.384× | Loro |
| `wire` | Delivery p50 | 202 µs | 204 µs | 93 µs | 96.1 µs | 0.461× | Loro |
| `wire` | Delivery p95 | 230 µs | 238 µs | 131 µs | 133 µs | 0.569× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 15 µs | 15.2 µs | 11.9 µs | 12.6 µs | 0.797× | Loro |
| `crdt` | Operation p95 | 17.5 µs | 20.7 µs | 17.7 µs | 20.7 µs | 1.01× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 17.4 µs | 17.6 µs | 15 µs | 15.1 µs | 0.862× | Loro |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 15.7 µs | 16.5 µs | 13.4 µs | 14.2 µs | 0.855× | Loro |
| `notebook` | Operation p95 | 19.4 µs | 23.8 µs | 18 µs | 32.6 µs | 0.925× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 18.4 µs | 18.4 µs | 15.2 µs | 16 µs | 0.826× | Loro |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 20.6 µs | 21 µs | 17.9 µs | 19.8 µs | 0.872× |  |
| `wire` | Operation p95 | 28.2 µs | 49.5 µs | 26.8 µs | 42.2 µs | 0.95× |  |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 260 µs | 271 µs | 128 µs | 136 µs | 0.49× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 12.2 µs | 12.5 µs | 12.6 µs | 12.6 µs | 1.03× |  |
| `crdt` | Operation p95 | 14.9 µs | 15.4 µs | 16.7 µs | 17.5 µs | 1.12× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 9.01 µs | 9.11 µs | 23.5 µs | 23.6 µs | 2.6× | Yjs |
| `crdt` | Delivery p95 | 11.8 µs | 12.3 µs | 33 µs | 35.6 µs | 2.78× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 23.7 µs | 23.9 µs | 22.4 µs | 22.6 µs | 0.945× |  |
| `notebook` | Operation p95 | 27.8 µs | 27.9 µs | 32.1 µs | 32.9 µs | 1.16× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 13.3 µs | 13.3 µs | 24.1 µs | 24.1 µs | 1.81× | Yjs |
| `notebook` | Delivery p95 | 16.7 µs | 16.8 µs | 34.6 µs | 34.9 µs | 2.07× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 34.6 µs | 35.5 µs | 39.5 µs | 41.3 µs | 1.14× | Yjs |
| `wire` | Operation p95 | 40.7 µs | 148 µs | 53.6 µs | 59.2 µs | 1.32× |  |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 244 µs | 258 µs | 161 µs | 165 µs | 0.659× | Loro |
| `wire` | Delivery p95 | 271 µs | 814 µs | 197 µs | 225 µs | 0.725× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 4.8 µs | 4.91 µs | 2.36 µs | 2.48 µs | 0.493× | Loro |
| `crdt` | Operation p95 | 5.76 µs | 5.96 µs | 3.21 µs | 4.01 µs | 0.557× | Loro |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 7.24 µs | 7.38 µs | 14.2 µs | 14.4 µs | 1.96× | Yjs |
| `crdt` | Delivery p95 | 7.84 µs | 8.25 µs | 15.9 µs | 20.7 µs | 2.02× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 4.51 µs | 4.6 µs | 10 µs | 10.2 µs | 2.22× | Yjs |
| `notebook` | Operation p95 | 5.46 µs | 5.54 µs | 14.3 µs | 14.3 µs | 2.61× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 7.36 µs | 7.76 µs | 10.3 µs | 11.5 µs | 1.4× | Yjs |
| `notebook` | Delivery p95 | 8.54 µs | 8.88 µs | 12.8 µs | 14.2 µs | 1.5× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 9.58 µs | 9.59 µs | 14 µs | 14.7 µs | 1.47× | Yjs |
| `wire` | Operation p95 | 11.6 µs | 12.2 µs | 20.8 µs | 37.6 µs | 1.8× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 488 µs | 509 µs | 105 µs | 106 µs | 0.216× | Loro |
| `wire` | Delivery p95 | 561 µs | 585 µs | 143 µs | 219 µs | 0.254× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 24.2 µs | 24.3 µs | 1.92 µs | 1.94 µs | 0.0796× | Loro |
| `crdt` | Operation p95 | 27.2 µs | 32.1 µs | 2.52 µs | 2.56 µs | 0.0928× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 9.53 µs | 9.62 µs | 17.6 µs | 17.8 µs | 1.84× | Yjs |
| `crdt` | Delivery p95 | 11.4 µs | 11.8 µs | 19 µs | 19.1 µs | 1.66× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 62.4 µs | 62.6 µs | 6.44 µs | 6.49 µs | 0.103× | Loro |
| `notebook` | Operation p95 | 72 µs | 89.4 µs | 7.33 µs | 7.8 µs | 0.102× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 17.2 µs | 17.5 µs | 9.93 µs | 10.3 µs | 0.578× | Loro |
| `notebook` | Delivery p95 | 22.5 µs | 24.4 µs | 12 µs | 12.6 µs | 0.531× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 80.9 µs | 82 µs | 9.71 µs | 9.88 µs | 0.12× | Loro |
| `wire` | Operation p95 | 93 µs | 112 µs | 13.3 µs | 13.9 µs | 0.143× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 373 µs | 382 µs | 102 µs | 104 µs | 0.274× | Loro |
| `wire` | Delivery p95 | 419 µs | 453 µs | 123 µs | 125 µs | 0.293× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.64 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 65.5 ms | 75.1 ms | 8.8 ms | 8.9 ms | 0.134× | Loro |
| `crdt` | Operation p50 | 28.4 µs | 30.1 µs | 2.59 µs | 2.59 µs | 0.0914× | Loro |
| `crdt` | Operation p95 | 42.1 µs | 78.5 µs | 2.71 µs | 2.74 µs | 0.0644× | Loro |
| `crdt` | Delivery p50 | 35.7 µs | 38.5 µs | 5.97 µs | 6 µs | 0.167× | Loro |
| `crdt` | Delivery p95 | 63.6 µs | 72.2 µs | 6.27 µs | 6.46 µs | 0.0986× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 69.2 ms | 70.2 ms | 10.4 ms | 10.4 ms | 0.149× | Loro |
| `notebook` | Operation p50 | 32.2 µs | 32.6 µs | 4.03 µs | 4.06 µs | 0.125× | Loro |
| `notebook` | Operation p95 | 45.8 µs | 47.4 µs | 4.22 µs | 4.37 µs | 0.0922× | Loro |
| `notebook` | Delivery p50 | 36.9 µs | 37.5 µs | 5.98 µs | 6.09 µs | 0.162× | Loro |
| `notebook` | Delivery p95 | 64 µs | 66.3 µs | 6.35 µs | 6.43 µs | 0.0992× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 270 ms | 272 ms | 97.1 ms | 103 ms | 0.359× | Loro |
| `wire` | Operation p50 | 39.4 µs | 39.8 µs | 7.16 µs | 8.05 µs | 0.182× | Loro |
| `wire` | Operation p95 | 51.6 µs | 52.6 µs | 8.48 µs | 10.8 µs | 0.164× | Loro |
| `wire` | Delivery p50 | 231 µs | 232 µs | 87.3 µs | 95.1 µs | 0.378× | Loro |
| `wire` | Delivery p95 | 263 µs | 266 µs | 100 µs | 116 µs | 0.382× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 10.3 ms | 10.5 ms | 1.56 ms | 1.94 ms | 0.151× | Loro |
| `crdt` | Delivery p50 | 52.1 µs | 56.6 µs | 44.1 µs | 92.1 µs | 0.848× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 12.4 ms | 12.8 ms | 2.81 ms | 3.07 ms | 0.226× | Loro |
| `notebook` | Delivery p50 | 59.9 µs | 74.4 µs | 40.9 µs | 60.2 µs | 0.684× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 13.1 ms | 13.9 ms | 3.26 ms | 3.3 ms | 0.248× | Loro |
| `wire` | Delivery p50 | 398 µs | 515 µs | 220 µs | 222 µs | 0.554× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 4.63 s | 4.67 s | 87.3 ms | 89.6 ms | 0.0188× | Loro |
| `crdt` | Operation p50 | 159 µs | 162 µs | 2.62 µs | 2.69 µs | 0.0165× | Loro |
| `crdt` | Operation p95 | 300 µs | 312 µs | 2.79 µs | 2.94 µs | 0.00931× | Loro |
| `crdt` | Delivery p50 | 297 µs | 303 µs | 5.97 µs | 6.07 µs | 0.0201× | Loro |
| `crdt` | Delivery p95 | 578 µs | 603 µs | 6.31 µs | 6.52 µs | 0.0109× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 4.87 s | 5.07 s | 100 ms | 125 ms | 0.0206× | Loro |
| `notebook` | Operation p50 | 170 µs | 183 µs | 3.9 µs | 4.01 µs | 0.0229× | Loro |
| `notebook` | Operation p95 | 311 µs | 319 µs | 4.28 µs | 5.34 µs | 0.0138× | Loro |
| `notebook` | Delivery p50 | 315 µs | 341 µs | 5.83 µs | 5.89 µs | 0.0185× | Loro |
| `notebook` | Delivery p95 | 595 µs | 611 µs | 6.28 µs | 8.19 µs | 0.0106× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 6.58 s | 6.65 s | 988 ms | 999 ms | 0.15× | Loro |
| `wire` | Operation p50 | 168 µs | 172 µs | 7.38 µs | 7.54 µs | 0.044× | Loro |
| `wire` | Operation p95 | 300 µs | 301 µs | 8.3 µs | 8.54 µs | 0.0277× | Loro |
| `wire` | Delivery p50 | 489 µs | 502 µs | 89.4 µs | 91.2 µs | 0.183× | Loro |
| `wire` | Delivery p95 | 754 µs | 764 µs | 101 µs | 103 µs | 0.134× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 110 ms | 110 ms | 13.9 ms | 14.1 ms | 0.127× | Loro |
| `crdt` | Delivery p50 | 315 µs | 347 µs | 30.4 µs | 31 µs | 0.0964× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 128 ms | 132 ms | 26.4 ms | 26.7 ms | 0.206× | Loro |
| `notebook` | Delivery p50 | 312 µs | 319 µs | 33.5 µs | 41.9 µs | 0.107× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 146 ms | 160 ms | 30.1 ms | 30.4 ms | 0.205× | Loro |
| `wire` | Delivery p50 | 746 µs | 876 µs | 181 µs | 186 µs | 0.243× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 933 µs | 951 µs | 3.23 ms | 3.38 ms | 3.46× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 927 µs | 942 µs | 3.21 ms | 3.29 ms | 3.46× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 2.18 ms | 2.21 ms | 4.82 ms | 5.2 ms | 2.21× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
