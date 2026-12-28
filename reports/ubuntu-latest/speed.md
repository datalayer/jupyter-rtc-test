# Speed, single consumer: ubuntu-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `262a0ea`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `262a0ea` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 5 min 7 s |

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
| `crdt` | Load time | 2.7 ms | 2.77 ms | 2.04 ms | 2.07 ms | 1.33× | Yjs |
| `crdt` | Join time | 1.78 ms | 1.79 ms | 613 µs | 647 µs | 2.9× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.5 ms | 1.56 ms | 136 µs | 151 µs | 11.1× | Yjs |
| `crdt` | Decode time | 144 µs | 150 µs | 335 µs | 344 µs | 0.431× | Loro |
| `notebook` | Load time | 4.57 ms | 4.77 ms | 4.51 ms | 4.58 ms | 1.01× |  |
| `notebook` | Join time | 2.51 ms | 2.54 ms | 1.09 ms | 1.1 ms | 2.3× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.03 ms | 2.08 ms | 182 µs | 190 µs | 11.2× | Yjs |
| `notebook` | Decode time | 174 µs | 176 µs | 732 µs | 795 µs | 0.238× | Loro |
| `wire` | Load time | 4.52 ms | 4.85 ms | 4.57 ms | 4.66 ms | 0.99× |  |
| `wire` | Join time | 3.81 ms | 3.94 ms | 2.33 ms | 2.39 ms | 1.64× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.13 ms | 2.2 ms | 172 µs | 178 µs | 12.4× | Yjs |
| `wire` | Decode time | 164 µs | 173 µs | 707 µs | 715 µs | 0.232× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 27 ms | 27.2 ms | 24.3 ms | 24.6 ms | 1.11× | Yjs |
| `crdt` | Join time | 18.2 ms | 18.3 ms | 5.83 ms | 7.8 ms | 3.12× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 15.9 ms | 16.3 ms | 1.4 ms | 1.46 ms | 11.3× | Yjs |
| `crdt` | Decode time | 955 µs | 980 µs | 3.15 ms | 3.3 ms | 0.303× | Loro |
| `crdt` | Peak memory | 194 MiB | 194 MiB | 125 MiB | 125 MiB | 1.56× | Yjs |
| `notebook` | Load time | 49.7 ms | 51.6 ms | 47.3 ms | 47.8 ms | 1.05× |  |
| `notebook` | Join time | 25.2 ms | 25.9 ms | 10.5 ms | 10.6 ms | 2.39× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 26.2 ms | 27.2 ms | 2.18 ms | 2.24 ms | 12× | Yjs |
| `notebook` | Decode time | 1.06 ms | 1.13 ms | 7.34 ms | 7.41 ms | 0.145× | Loro |
| `notebook` | Peak memory | 253 MiB | 253 MiB | 196 MiB | 196 MiB | 1.29× | Yjs |
| `wire` | Load time | 49.6 ms | 52.3 ms | 47.4 ms | 47.9 ms | 1.05× |  |
| `wire` | Join time | 28.3 ms | 29.3 ms | 13.2 ms | 13.3 ms | 2.15× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 26.7 ms | 27.5 ms | 1.85 ms | 1.88 ms | 14.4× | Yjs |
| `wire` | Decode time | 1.06 ms | 1.08 ms | 6.77 ms | 6.9 ms | 0.156× | Loro |
| `wire` | Peak memory | 222 MiB | 222 MiB | 211 MiB | 211 MiB | 1.05× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.3 µs | 3.31 µs | 12.4 µs | 12.5 µs | 0.266× | Loro |
| `crdt` | Operation p95 | 3.61 µs | 3.66 µs | 13.7 µs | 14 µs | 0.263× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 13.2 µs | 13.3 µs | 11 µs | 11.1 µs | 1.21× | Yjs |
| `crdt` | Delivery p95 | 17.1 µs | 17.1 µs | 12.8 µs | 13.1 µs | 1.33× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 4.12 µs | 4.14 µs | 13 µs | 13.4 µs | 0.316× | Loro |
| `notebook` | Operation p95 | 4.68 µs | 4.88 µs | 15.4 µs | 15.8 µs | 0.304× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 13.3 µs | 13.5 µs | 12.3 µs | 12.8 µs | 1.08× |  |
| `notebook` | Delivery p95 | 17.2 µs | 17.3 µs | 15.1 µs | 15.6 µs | 1.14× | Yjs |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 6.63 µs | 6.7 µs | 15.6 µs | 15.9 µs | 0.424× | Loro |
| `wire` | Operation p95 | 9.28 µs | 10.2 µs | 19.1 µs | 20 µs | 0.486× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 136 µs | 137 µs | 254 µs | 257 µs | 0.536× | Loro |
| `wire` | Delivery p95 | 160 µs | 180 µs | 289 µs | 291 µs | 0.555× | Loro |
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
| `crdt` | Measured time | 2.18 ms | 2.19 ms | 7.68 ms | 7.72 ms | 0.283× | Loro |
| `crdt` | Operation p50 | 30.1 µs | 30.3 µs | 138 µs | 139 µs | 0.218× | Loro |
| `crdt` | Operation p95 | 41.5 µs | 51.1 µs | 151 µs | 156 µs | 0.276× | Loro |
| `crdt` | Delivery p50 | 10.4 µs | 10.5 µs | 13.4 µs | 13.5 µs | 0.781× | Loro |
| `crdt` | Delivery p95 | 14.6 µs | 15.4 µs | 17.5 µs | 21.9 µs | 0.837× | Loro |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.73 ms | 2.85 ms | 7.74 ms | 8.02 ms | 0.352× | Loro |
| `notebook` | Operation p50 | 41.3 µs | 41.4 µs | 136 µs | 137 µs | 0.304× | Loro |
| `notebook` | Operation p95 | 50.5 µs | 64.7 µs | 151 µs | 226 µs | 0.334× | Loro |
| `notebook` | Delivery p50 | 10.5 µs | 10.8 µs | 14.6 µs | 14.7 µs | 0.721× | Loro |
| `notebook` | Delivery p95 | 15.8 µs | 19 µs | 18.3 µs | 22.1 µs | 0.864× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 10 ms | 10.2 ms | 20.8 ms | 21.2 ms | 0.482× | Loro |
| `wire` | Operation p50 | 45.8 µs | 46 µs | 140 µs | 143 µs | 0.327× | Loro |
| `wire` | Operation p95 | 65.6 µs | 70.7 µs | 161 µs | 164 µs | 0.408× | Loro |
| `wire` | Delivery p50 | 143 µs | 144 µs | 271 µs | 274 µs | 0.528× | Loro |
| `wire` | Delivery p95 | 191 µs | 213 µs | 312 µs | 318 µs | 0.612× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 25.2 µs | 27.8 µs | 26.7 µs | 27.6 µs | 0.941× |  |
| `crdt` | Operation p95 | 36.1 µs | 39.7 µs | 32.2 µs | 34.8 µs | 1.12× |  |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 29.2 µs | 33.2 µs | 34.6 µs | 35.1 µs | 0.845× |  |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 27.8 µs | 28.7 µs | 28 µs | 28.7 µs | 0.994× |  |
| `notebook` | Operation p95 | 35 µs | 46.1 µs | 32.8 µs | 34.4 µs | 1.07× |  |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 29.1 µs | 29.3 µs | 36.1 µs | 37.5 µs | 0.807× | Loro |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 35.5 µs | 36.3 µs | 31.2 µs | 32.2 µs | 1.14× | Yjs |
| `wire` | Operation p95 | 47.4 µs | 51.8 µs | 35.2 µs | 43.7 µs | 1.35× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 199 µs | 200 µs | 344 µs | 348 µs | 0.578× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 22.9 µs | 24.6 µs | 21.2 µs | 21.4 µs | 1.08× |  |
| `crdt` | Operation p95 | 36.5 µs | 40.2 µs | 27.4 µs | 29 µs | 1.33× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 39 µs | 41.3 µs | 14.8 µs | 14.9 µs | 2.63× | Yjs |
| `crdt` | Delivery p95 | 58.6 µs | 70.1 µs | 18.5 µs | 18.6 µs | 3.17× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 43 µs | 43.8 µs | 39.8 µs | 39.8 µs | 1.08× |  |
| `notebook` | Operation p95 | 64.2 µs | 71.1 µs | 49.1 µs | 51.3 µs | 1.31× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 41 µs | 41.3 µs | 21.5 µs | 21.7 µs | 1.9× | Yjs |
| `notebook` | Delivery p95 | 62.1 µs | 66 µs | 25.7 µs | 32.4 µs | 2.41× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 72.7 µs | 73.6 µs | 59.5 µs | 60.9 µs | 1.22× | Yjs |
| `wire` | Operation p95 | 94.9 µs | 97.9 µs | 76.4 µs | 80.8 µs | 1.24× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 243 µs | 244 µs | 315 µs | 319 µs | 0.769× | Loro |
| `wire` | Delivery p95 | 290 µs | 292 µs | 374 µs | 375 µs | 0.775× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 4.15 µs | 4.21 µs | 7.78 µs | 7.95 µs | 0.534× | Loro |
| `crdt` | Operation p95 | 6.05 µs | 6.21 µs | 9.44 µs | 9.82 µs | 0.64× | Loro |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 23.3 µs | 23.5 µs | 12.8 µs | 13 µs | 1.83× | Yjs |
| `crdt` | Delivery p95 | 28.5 µs | 30 µs | 14.4 µs | 15.8 µs | 1.98× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 6.47 µs | 6.83 µs | 7.46 µs | 7.54 µs | 0.868× | Loro |
| `notebook` | Operation p95 | 10 µs | 12.2 µs | 9.5 µs | 9.66 µs | 1.06× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 16.1 µs | 16.5 µs | 13.4 µs | 13.7 µs | 1.2× | Yjs |
| `notebook` | Delivery p95 | 22 µs | 26.5 µs | 16.6 µs | 20.4 µs | 1.33× |  |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 12 µs | 12 µs | 13.7 µs | 13.8 µs | 0.875× | Loro |
| `wire` | Operation p95 | 19.9 µs | 22.2 µs | 16.7 µs | 17.3 µs | 1.19× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 155 µs | 155 µs | 354 µs | 354 µs | 0.437× | Loro |
| `wire` | Delivery p95 | 198 µs | 203 µs | 390 µs | 408 µs | 0.509× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.49 µs | 3.51 µs | 40.2 µs | 40.5 µs | 0.0868× | Loro |
| `crdt` | Operation p95 | 5.37 µs | 5.91 µs | 47.8 µs | 51.6 µs | 0.112× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 28.1 µs | 28.3 µs | 17.4 µs | 17.6 µs | 1.61× | Yjs |
| `crdt` | Delivery p95 | 37.3 µs | 38 µs | 20.3 µs | 20.9 µs | 1.84× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 7.75 µs | 7.79 µs | 98.7 µs | 100 µs | 0.0785× | Loro |
| `notebook` | Operation p95 | 10.7 µs | 11.8 µs | 115 µs | 122 µs | 0.0935× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 15.5 µs | 15.5 µs | 28.6 µs | 28.9 µs | 0.543× | Loro |
| `notebook` | Delivery p95 | 18.9 µs | 19.1 µs | 35.8 µs | 40.3 µs | 0.527× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 14.8 µs | 15.5 µs | 131 µs | 132 µs | 0.113× | Loro |
| `wire` | Operation p95 | 21.3 µs | 32.4 µs | 155 µs | 158 µs | 0.137× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 154 µs | 155 µs | 376 µs | 381 µs | 0.41× | Loro |
| `wire` | Delivery p95 | 184 µs | 259 µs | 437 µs | 444 µs | 0.42× | Loro |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 14.8 ms | 14.9 ms | 121 ms | 121 ms | 0.122× | Loro |
| `crdt` | Operation p50 | 4.25 µs | 4.29 µs | 51.3 µs | 52 µs | 0.0828× | Loro |
| `crdt` | Operation p95 | 7.33 µs | 7.42 µs | 78.9 µs | 78.9 µs | 0.0929× | Loro |
| `crdt` | Delivery p50 | 9.9 µs | 9.91 µs | 69.4 µs | 69.6 µs | 0.143× | Loro |
| `crdt` | Delivery p95 | 13.1 µs | 13.1 µs | 123 µs | 123 µs | 0.106× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 17.6 ms | 17.7 ms | 128 ms | 129 ms | 0.137× | Loro |
| `notebook` | Operation p50 | 6.5 µs | 6.53 µs | 57.1 µs | 57.5 µs | 0.114× | Loro |
| `notebook` | Operation p95 | 11.8 µs | 12.1 µs | 84.2 µs | 84.7 µs | 0.14× | Loro |
| `notebook` | Delivery p50 | 10.1 µs | 10.1 µs | 71.2 µs | 71.3 µs | 0.142× | Loro |
| `notebook` | Delivery p95 | 13.5 µs | 13.6 µs | 125 µs | 125 µs | 0.108× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 152 ms | 152 ms | 390 ms | 391 ms | 0.389× | Loro |
| `wire` | Operation p50 | 11.8 µs | 11.9 µs | 66.8 µs | 67.1 µs | 0.177× | Loro |
| `wire` | Operation p95 | 16.6 µs | 16.7 µs | 93.8 µs | 94.6 µs | 0.177× | Loro |
| `wire` | Delivery p50 | 134 µs | 135 µs | 323 µs | 324 µs | 0.416× | Loro |
| `wire` | Delivery p95 | 157 µs | 158 µs | 385 µs | 387 µs | 0.409× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.19 ms | 2.22 ms | 17.1 ms | 17.4 ms | 0.127× | Loro |
| `crdt` | Delivery p50 | 68.3 µs | 70.9 µs | 93.7 µs | 107 µs | 0.729× | Loro |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.05 ms | 4.06 ms | 19.6 ms | 20.2 ms | 0.206× | Loro |
| `notebook` | Delivery p50 | 73 µs | 81 µs | 102 µs | 112 µs | 0.714× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 4.69 ms | 4.79 ms | 21.2 ms | 21.9 ms | 0.221× | Loro |
| `wire` | Delivery p50 | 348 µs | 370 µs | 615 µs | 660 µs | 0.566× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 148 ms | 149 ms | 9.22 s | 9.26 s | 0.0161× | Loro |
| `crdt` | Operation p50 | 4.27 µs | 4.29 µs | 320 µs | 322 µs | 0.0134× | Loro |
| `crdt` | Operation p95 | 7.44 µs | 7.53 µs | 589 µs | 590 µs | 0.0126× | Loro |
| `crdt` | Delivery p50 | 9.9 µs | 9.95 µs | 602 µs | 605 µs | 0.0164× | Loro |
| `crdt` | Delivery p95 | 13.2 µs | 13.4 µs | 1.14 ms | 1.14 ms | 0.0116× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 175 ms | 179 ms | 9.32 s | 9.41 s | 0.0188× | Loro |
| `notebook` | Operation p50 | 6.48 µs | 6.52 µs | 326 µs | 329 µs | 0.0199× | Loro |
| `notebook` | Operation p95 | 12 µs | 12.3 µs | 598 µs | 601 µs | 0.02× | Loro |
| `notebook` | Delivery p50 | 10 µs | 10.1 µs | 605 µs | 612 µs | 0.0166× | Loro |
| `notebook` | Delivery p95 | 13.7 µs | 14.1 µs | 1.14 ms | 1.15 ms | 0.012× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 1.61 s | 1.69 s | 12.3 s | 12.3 s | 0.131× | Loro |
| `wire` | Operation p50 | 13.4 µs | 13.9 µs | 338 µs | 339 µs | 0.0397× | Loro |
| `wire` | Operation p95 | 19.2 µs | 22.1 µs | 606 µs | 608 µs | 0.0316× | Loro |
| `wire` | Delivery p50 | 143 µs | 145 µs | 895 µs | 897 µs | 0.16× | Loro |
| `wire` | Delivery p95 | 170 µs | 189 µs | 1.47 ms | 1.47 ms | 0.116× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 20.2 ms | 20.3 ms | 184 ms | 186 ms | 0.11× | Loro |
| `crdt` | Delivery p50 | 65 µs | 66.9 µs | 642 µs | 648 µs | 0.101× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 37.8 ms | 38.1 ms | 218 ms | 221 ms | 0.174× | Loro |
| `notebook` | Delivery p50 | 64.8 µs | 66.3 µs | 654 µs | 666 µs | 0.0992× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 44.4 ms | 44.6 ms | 227 ms | 229 ms | 0.195× | Loro |
| `wire` | Delivery p50 | 304 µs | 322 µs | 1.14 ms | 1.2 ms | 0.267× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 5.06 ms | 5.07 ms | 1.34 ms | 1.38 ms | 3.79× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 5.08 ms | 5.08 ms | 1.36 ms | 1.37 ms | 3.73× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 6.99 ms | 7.06 ms | 3.05 ms | 3.14 ms | 2.29× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
