# Speed, single consumer: ubuntu-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `c66762b`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `c66762b` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 3 min 4 s |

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
| `crdt` | Load time | 1.9 ms | 2.04 ms | 1.57 ms | 1.63 ms | 1.21× | Yjs |
| `crdt` | Join time | 1.22 ms | 1.29 ms | 446 µs | 470 µs | 2.74× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 984 µs | 1.1 ms | 74.5 µs | 80.3 µs | 13.2× | Yjs |
| `crdt` | Decode time | 104 µs | 113 µs | 244 µs | 281 µs | 0.429× | Loro |
| `notebook` | Load time | 3.39 ms | 3.53 ms | 3.1 ms | 3.19 ms | 1.09× |  |
| `notebook` | Join time | 1.72 ms | 1.78 ms | 781 µs | 843 µs | 2.21× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.44 ms | 1.76 ms | 105 µs | 118 µs | 13.7× | Yjs |
| `notebook` | Decode time | 127 µs | 138 µs | 531 µs | 564 µs | 0.239× | Loro |
| `wire` | Load time | 3.33 ms | 3.42 ms | 3.12 ms | 3.28 ms | 1.07× |  |
| `wire` | Join time | 2.79 ms | 2.85 ms | 2.03 ms | 2.15 ms | 1.37× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 200 KiB | 200 KiB | 0.955× |  |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 1.43 ms | 1.46 ms | 109 µs | 134 µs | 13.1× | Yjs |
| `wire` | Decode time | 85 µs | 105 µs | 539 µs | 555 µs | 0.158× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 18.3 ms | 18.7 ms | 17.1 ms | 17.8 ms | 1.07× |  |
| `crdt` | Join time | 12.5 ms | 13.8 ms | 3.71 ms | 4.04 ms | 3.37× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 11.9 ms | 12.2 ms | 953 µs | 1.02 ms | 12.5× | Yjs |
| `crdt` | Decode time | 520 µs | 550 µs | 2.25 ms | 2.41 ms | 0.232× | Loro |
| `crdt` | Peak memory | 194 MiB | 194 MiB | 124 MiB | 124 MiB | 1.56× | Yjs |
| `notebook` | Load time | 34.7 ms | 42.7 ms | 30.6 ms | 31.5 ms | 1.13× | Yjs |
| `notebook` | Join time | 18.4 ms | 30.1 ms | 7.81 ms | 9.56 ms | 2.35× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 20.7 ms | 22.1 ms | 1.74 ms | 1.98 ms | 11.9× | Yjs |
| `notebook` | Decode time | 575 µs | 586 µs | 5.31 ms | 5.68 ms | 0.108× | Loro |
| `notebook` | Peak memory | 253 MiB | 253 MiB | 196 MiB | 196 MiB | 1.29× | Yjs |
| `wire` | Load time | 34.3 ms | 38.6 ms | 30.6 ms | 31 ms | 1.12× | Yjs |
| `wire` | Join time | 21.5 ms | 25 ms | 9.91 ms | 10.3 ms | 2.17× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 22 ms | 22.5 ms | 1.09 ms | 1.23 ms | 20.2× | Yjs |
| `wire` | Decode time | 598 µs | 625 µs | 5.09 ms | 5.18 ms | 0.117× | Loro |
| `wire` | Peak memory | 223 MiB | 223 MiB | 211 MiB | 211 MiB | 1.06× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.08 µs | 2.1 µs | 8.22 µs | 8.36 µs | 0.253× | Loro |
| `crdt` | Operation p95 | 2.17 µs | 2.18 µs | 8.61 µs | 8.71 µs | 0.252× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 7.63 µs | 7.66 µs | 6.43 µs | 6.56 µs | 1.19× | Yjs |
| `crdt` | Delivery p95 | 9.43 µs | 9.48 µs | 7.09 µs | 7.13 µs | 1.33× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 2.64 µs | 2.68 µs | 8.51 µs | 8.64 µs | 0.311× | Loro |
| `notebook` | Operation p95 | 2.9 µs | 3 µs | 10.2 µs | 10.3 µs | 0.284× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 7.79 µs | 8.02 µs | 7.1 µs | 7.19 µs | 1.1× |  |
| `notebook` | Delivery p95 | 9.99 µs | 10.5 µs | 9.07 µs | 9.32 µs | 1.1× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 4.2 µs | 4.31 µs | 10.8 µs | 10.9 µs | 0.39× | Loro |
| `wire` | Operation p95 | 4.99 µs | 5.45 µs | 11.9 µs | 13.8 µs | 0.418× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 98.4 µs | 99 µs | 182 µs | 184 µs | 0.541× | Loro |
| `wire` | Delivery p95 | 113 µs | 116 µs | 206 µs | 210 µs | 0.547× | Loro |
| `wire` | Bytes on the wire | 164 KiB | 164 KiB | 43.3 KiB | 43.3 KiB | 3.78× | Yjs |
| `wire` | Document growth | 2.06 KiB | 2.07 KiB | 1006 B | 1006 B | 2.1× | Yjs |

## Typing, coalesced

The same 1,000 keystrokes written 20 at a time in one transaction (Yjs) or one commit (Loro), as a binding or a server that coalesces a burst does. An operation is one batch of 20.

Scenario `sequential-typing` with batch=20, ops=1000, round=20.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `crdt` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.32× | Yjs |
| `crdt` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3 KiB | 3 KiB | 3.32× | Yjs |
| `crdt` | Measured time | 1.41 ms | 1.43 ms | 5 ms | 5 ms | 0.283× | Loro |
| `crdt` | Operation p50 | 21 µs | 21.1 µs | 90.6 µs | 91.9 µs | 0.232× | Loro |
| `crdt` | Operation p95 | 27.1 µs | 28.3 µs | 98.5 µs | 102 µs | 0.275× | Loro |
| `crdt` | Delivery p50 | 6.06 µs | 6.18 µs | 7.07 µs | 7.23 µs | 0.857× | Loro |
| `crdt` | Delivery p95 | 8 µs | 8.12 µs | 8.14 µs | 9.47 µs | 0.983× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 1.82 ms | 1.83 ms | 5.28 ms | 5.32 ms | 0.344× | Loro |
| `notebook` | Operation p50 | 28.7 µs | 28.9 µs | 95.1 µs | 95.5 µs | 0.302× | Loro |
| `notebook` | Operation p95 | 36.7 µs | 37 µs | 104 µs | 109 µs | 0.353× | Loro |
| `notebook` | Delivery p50 | 6.17 µs | 6.22 µs | 8.1 µs | 8.23 µs | 0.762× | Loro |
| `notebook` | Delivery p95 | 8.48 µs | 11.3 µs | 12.9 µs | 15.8 µs | 0.657× | Loro |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 7.08 ms | 7.14 ms | 14.7 ms | 14.9 ms | 0.481× | Loro |
| `wire` | Operation p50 | 30.4 µs | 31.1 µs | 97.3 µs | 99 µs | 0.312× | Loro |
| `wire` | Operation p95 | 41.8 µs | 58.4 µs | 110 µs | 121 µs | 0.38× | Loro |
| `wire` | Delivery p50 | 103 µs | 103 µs | 191 µs | 192 µs | 0.538× | Loro |
| `wire` | Delivery p95 | 137 µs | 146 µs | 220 µs | 227 µs | 0.623× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 13.8 µs | 14.6 µs | 15 µs | 16.5 µs | 0.922× |  |
| `crdt` | Operation p95 | 24 µs | 36.1 µs | 18.7 µs | 107 µs | 1.28× |  |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 16.9 µs | 17.4 µs | 18.5 µs | 19.6 µs | 0.913× |  |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 15 µs | 15.2 µs | 16.6 µs | 17.1 µs | 0.901× |  |
| `notebook` | Operation p95 | 29.4 µs | 81.6 µs | 23.1 µs | 35.4 µs | 1.27× |  |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 16.4 µs | 17 µs | 20.3 µs | 20.9 µs | 0.807× | Loro |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 22.3 µs | 26.6 µs | 18.5 µs | 20.7 µs | 1.21× |  |
| `wire` | Operation p95 | 29.9 µs | 55.8 µs | 22.1 µs | 23.1 µs | 1.35× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 140 µs | 160 µs | 249 µs | 274 µs | 0.561× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 13 µs | 13.6 µs | 12.9 µs | 13.2 µs | 1.01× |  |
| `crdt` | Operation p95 | 20 µs | 22.6 µs | 15.6 µs | 16.2 µs | 1.28× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 24 µs | 24.9 µs | 9.62 µs | 9.77 µs | 2.49× | Yjs |
| `crdt` | Delivery p95 | 35.1 µs | 35.8 µs | 12.9 µs | 13.5 µs | 2.71× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 24.8 µs | 25.1 µs | 25.6 µs | 25.7 µs | 0.97× |  |
| `notebook` | Operation p95 | 34.9 µs | 35.8 µs | 33.2 µs | 33.9 µs | 1.05× |  |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 25.5 µs | 25.7 µs | 14.5 µs | 15.1 µs | 1.76× | Yjs |
| `notebook` | Delivery p95 | 37.7 µs | 41.2 µs | 18.5 µs | 19.8 µs | 2.04× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 41.8 µs | 42.6 µs | 36 µs | 36.3 µs | 1.16× | Yjs |
| `wire` | Operation p95 | 54.3 µs | 54.4 µs | 44.2 µs | 46.5 µs | 1.23× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 164 µs | 166 µs | 212 µs | 213 µs | 0.773× | Loro |
| `wire` | Delivery p95 | 194 µs | 195 µs | 243 µs | 249 µs | 0.799× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.44 µs | 2.46 µs | 4.88 µs | 5.6 µs | 0.501× | Loro |
| `crdt` | Operation p95 | 3.25 µs | 3.57 µs | 5.84 µs | 6.21 µs | 0.556× | Loro |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 14.6 µs | 14.9 µs | 7.79 µs | 8.87 µs | 1.87× | Yjs |
| `crdt` | Delivery p95 | 16.3 µs | 17.4 µs | 9.02 µs | 10.3 µs | 1.8× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 3.97 µs | 4.19 µs | 4.94 µs | 5.24 µs | 0.803× | Loro |
| `notebook` | Operation p95 | 5.06 µs | 5.55 µs | 6.03 µs | 6.37 µs | 0.839× | Loro |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 10.5 µs | 11.3 µs | 8.56 µs | 9.48 µs | 1.22× | Yjs |
| `notebook` | Delivery p95 | 12.6 µs | 14 µs | 10.8 µs | 11.7 µs | 1.16× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 7.93 µs | 8.44 µs | 7.63 µs | 7.82 µs | 1.04× |  |
| `wire` | Operation p95 | 12.8 µs | 14.9 µs | 8.81 µs | 9.57 µs | 1.46× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 114 µs | 115 µs | 199 µs | 200 µs | 0.572× | Loro |
| `wire` | Delivery p95 | 142 µs | 161 µs | 221 µs | 233 µs | 0.642× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 1.95 µs | 2 µs | 23.9 µs | 24.1 µs | 0.0816× | Loro |
| `crdt` | Operation p95 | 2.57 µs | 2.98 µs | 27.3 µs | 28.2 µs | 0.0944× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 17.9 µs | 18.2 µs | 10.1 µs | 10.2 µs | 1.78× | Yjs |
| `crdt` | Delivery p95 | 20.2 µs | 29.5 µs | 12.2 µs | 12.5 µs | 1.66× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 4.6 µs | 4.96 µs | 63.6 µs | 65.2 µs | 0.0723× | Loro |
| `notebook` | Operation p95 | 5.55 µs | 20.4 µs | 72.9 µs | 94.4 µs | 0.0762× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 10.2 µs | 10.6 µs | 19.6 µs | 19.8 µs | 0.518× | Loro |
| `notebook` | Delivery p95 | 12.4 µs | 39.7 µs | 26.5 µs | 29 µs | 0.467× |  |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 9.21 µs | 9.33 µs | 77.5 µs | 78.7 µs | 0.119× | Loro |
| `wire` | Operation p95 | 12.4 µs | 12.6 µs | 89.9 µs | 92.3 µs | 0.138× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 112 µs | 114 µs | 226 µs | 228 µs | 0.499× | Loro |
| `wire` | Delivery p95 | 133 µs | 135 µs | 252 µs | 255 µs | 0.526× | Loro |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 8.9 ms | 8.95 ms | 64.5 ms | 64.7 ms | 0.138× | Loro |
| `crdt` | Operation p50 | 2.58 µs | 2.6 µs | 28.3 µs | 28.3 µs | 0.0913× | Loro |
| `crdt` | Operation p95 | 2.73 µs | 2.82 µs | 41.8 µs | 42 µs | 0.0653× | Loro |
| `crdt` | Delivery p50 | 6.02 µs | 6.06 µs | 35.7 µs | 36.3 µs | 0.169× | Loro |
| `crdt` | Delivery p95 | 6.46 µs | 6.53 µs | 63 µs | 63.5 µs | 0.103× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 10.4 ms | 11.4 ms | 69.2 ms | 69.6 ms | 0.151× | Loro |
| `notebook` | Operation p50 | 3.95 µs | 3.98 µs | 31.9 µs | 32.3 µs | 0.124× | Loro |
| `notebook` | Operation p95 | 4.22 µs | 5 µs | 45.2 µs | 45.6 µs | 0.0932× | Loro |
| `notebook` | Delivery p50 | 6.05 µs | 6.14 µs | 36.8 µs | 37.3 µs | 0.164× | Loro |
| `notebook` | Delivery p95 | 6.47 µs | 7.92 µs | 64.2 µs | 64.9 µs | 0.101× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 108 ms | 110 ms | 258 ms | 260 ms | 0.42× | Loro |
| `wire` | Operation p50 | 7.82 µs | 7.89 µs | 40.6 µs | 41 µs | 0.193× | Loro |
| `wire` | Operation p95 | 9.14 µs | 9.8 µs | 52.5 µs | 55 µs | 0.174× | Loro |
| `wire` | Delivery p50 | 97.6 µs | 98.9 µs | 216 µs | 220 µs | 0.451× | Loro |
| `wire` | Delivery p95 | 112 µs | 115 µs | 248 µs | 251 µs | 0.451× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 1.8 ms | 1.96 ms | 11.1 ms | 11.5 ms | 0.162× | Loro |
| `crdt` | Delivery p50 | 62.5 µs | 75.7 µs | 60.5 µs | 68.5 µs | 1.03× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 3.07 ms | 3.26 ms | 13.3 ms | 13.4 ms | 0.232× | Loro |
| `notebook` | Delivery p50 | 68.6 µs | 96.2 µs | 74.2 µs | 108 µs | 0.925× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 3.38 ms | 3.78 ms | 14.3 ms | 14.4 ms | 0.236× | Loro |
| `wire` | Delivery p50 | 240 µs | 322 µs | 524 µs | 673 µs | 0.458× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 92.1 ms | 92.7 ms | 4.89 s | 4.98 s | 0.0188× | Loro |
| `crdt` | Operation p50 | 2.7 µs | 2.73 µs | 167 µs | 169 µs | 0.0162× | Loro |
| `crdt` | Operation p95 | 2.96 µs | 3.04 µs | 308 µs | 311 µs | 0.00961× | Loro |
| `crdt` | Delivery p50 | 6.27 µs | 6.33 µs | 312 µs | 316 µs | 0.0201× | Loro |
| `crdt` | Delivery p95 | 6.89 µs | 6.96 µs | 594 µs | 601 µs | 0.0116× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 108 ms | 108 ms | 4.93 s | 4.95 s | 0.0218× | Loro |
| `notebook` | Operation p50 | 4.24 µs | 4.27 µs | 174 µs | 175 µs | 0.0243× | Loro |
| `notebook` | Operation p95 | 4.65 µs | 4.82 µs | 312 µs | 316 µs | 0.0149× | Loro |
| `notebook` | Delivery p50 | 6.28 µs | 6.34 µs | 319 µs | 322 µs | 0.0197× | Loro |
| `notebook` | Delivery p95 | 6.82 µs | 6.85 µs | 595 µs | 602 µs | 0.0115× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 1.16 s | 1.2 s | 6.77 s | 6.85 s | 0.171× | Loro |
| `wire` | Operation p50 | 8.24 µs | 8.31 µs | 176 µs | 178 µs | 0.0467× | Loro |
| `wire` | Operation p95 | 9.72 µs | 10.7 µs | 314 µs | 316 µs | 0.0309× | Loro |
| `wire` | Delivery p50 | 103 µs | 104 µs | 500 µs | 505 µs | 0.206× | Loro |
| `wire` | Delivery p95 | 120 µs | 136 µs | 779 µs | 786 µs | 0.154× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 14.7 ms | 14.8 ms | 122 ms | 128 ms | 0.12× | Loro |
| `crdt` | Delivery p50 | 34.9 µs | 37.4 µs | 327 µs | 336 µs | 0.107× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 26.8 ms | 30 ms | 139 ms | 141 ms | 0.193× | Loro |
| `notebook` | Delivery p50 | 34.2 µs | 35.7 µs | 329 µs | 337 µs | 0.104× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 30.8 ms | 35.7 ms | 153 ms | 157 ms | 0.201× | Loro |
| `wire` | Delivery p50 | 212 µs | 259 µs | 749 µs | 860 µs | 0.284× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 3.53 ms | 3.6 ms | 960 µs | 1.02 ms | 3.68× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 3.45 ms | 4.14 ms | 959 µs | 981 µs | 3.59× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 5.07 ms | 9.59 ms | 2.27 ms | 2.32 ms | 2.23× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
