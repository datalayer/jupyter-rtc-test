# Speed, single consumer: ubuntu-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `dda4c8d`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `dda4c8d` |
| OS | Linux-7.0.0-1021-aws-x86_64-with-glibc2.43 |
| CPU | Intel(R) Xeon(R) 6975P-C, 4 logical CPUs, x86_64 |
| Memory | 15.3 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 3 min 38 s |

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
| `crdt` | Load time | 2 ms | 2.04 ms | 1.55 ms | 1.59 ms | 1.29× | Yjs |
| `crdt` | Join time | 1.39 ms | 1.41 ms | 478 µs | 485 µs | 2.92× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.17 ms | 1.19 ms | 96.5 µs | 98.5 µs | 12.1× | Yjs |
| `crdt` | Decode time | 122 µs | 145 µs | 263 µs | 292 µs | 0.464× | Loro |
| `notebook` | Load time | 3.4 ms | 3.44 ms | 3.45 ms | 3.46 ms | 0.983× |  |
| `notebook` | Join time | 1.93 ms | 1.93 ms | 862 µs | 927 µs | 2.24× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.59 ms | 1.64 ms | 137 µs | 141 µs | 11.6× | Yjs |
| `notebook` | Decode time | 140 µs | 164 µs | 578 µs | 650 µs | 0.243× | Loro |
| `wire` | Load time | 3.32 ms | 3.41 ms | 3.44 ms | 3.46 ms | 0.966× |  |
| `wire` | Join time | 2.97 ms | 3.01 ms | 1.72 ms | 1.82 ms | 1.72× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 1.66 ms | 1.71 ms | 128 µs | 132 µs | 13× | Yjs |
| `wire` | Decode time | 112 µs | 136 µs | 571 µs | 588 µs | 0.196× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 20.1 ms | 20.1 ms | 19.2 ms | 19.6 ms | 1.05× |  |
| `crdt` | Join time | 13.9 ms | 14 ms | 4.47 ms | 4.72 ms | 3.1× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 11.7 ms | 11.8 ms | 1.06 ms | 1.09 ms | 11× | Yjs |
| `crdt` | Decode time | 1.04 ms | 1.11 ms | 2.63 ms | 2.87 ms | 0.395× | Loro |
| `crdt` | Peak memory | 194 MiB | 194 MiB | 125 MiB | 125 MiB | 1.56× | Yjs |
| `notebook` | Load time | 37.8 ms | 38.4 ms | 36.3 ms | 36.9 ms | 1.04× |  |
| `notebook` | Join time | 19.7 ms | 19.9 ms | 8.55 ms | 8.77 ms | 2.3× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 20.4 ms | 21.9 ms | 1.77 ms | 1.84 ms | 11.5× | Yjs |
| `notebook` | Decode time | 1.24 ms | 1.27 ms | 6.09 ms | 6.19 ms | 0.204× | Loro |
| `notebook` | Peak memory | 253 MiB | 253 MiB | 197 MiB | 197 MiB | 1.28× | Yjs |
| `wire` | Load time | 37.5 ms | 39.1 ms | 36.5 ms | 37 ms | 1.03× |  |
| `wire` | Join time | 23.2 ms | 23.4 ms | 10.5 ms | 11.2 ms | 2.2× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 22 ms | 24 ms | 1.52 ms | 1.55 ms | 14.5× | Yjs |
| `wire` | Decode time | 1.21 ms | 1.31 ms | 5.72 ms | 5.85 ms | 0.211× | Loro |
| `wire` | Peak memory | 223 MiB | 223 MiB | 211 MiB | 211 MiB | 1.06× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.59 µs | 2.6 µs | 9.25 µs | 9.38 µs | 0.28× | Loro |
| `crdt` | Operation p95 | 2.82 µs | 3.46 µs | 10.3 µs | 12.7 µs | 0.274× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 10 µs | 10.1 µs | 8.34 µs | 8.41 µs | 1.2× | Yjs |
| `crdt` | Delivery p95 | 13.3 µs | 15 µs | 9.7 µs | 10.8 µs | 1.38× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 3.21 µs | 3.21 µs | 9.92 µs | 9.98 µs | 0.323× | Loro |
| `notebook` | Operation p95 | 3.71 µs | 4.08 µs | 11.7 µs | 12.1 µs | 0.318× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 9.84 µs | 10 µs | 9.31 µs | 9.33 µs | 1.06× |  |
| `notebook` | Delivery p95 | 12.8 µs | 13.3 µs | 11.5 µs | 11.7 µs | 1.12× | Yjs |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 5.24 µs | 5.27 µs | 11.8 µs | 11.9 µs | 0.446× | Loro |
| `wire` | Operation p95 | 7.65 µs | 7.79 µs | 14.1 µs | 14.4 µs | 0.542× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 102 µs | 103 µs | 188 µs | 191 µs | 0.544× | Loro |
| `wire` | Delivery p95 | 127 µs | 128 µs | 220 µs | 221 µs | 0.579× | Loro |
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
| `crdt` | Measured time | 1.63 ms | 1.71 ms | 5.73 ms | 5.76 ms | 0.283× | Loro |
| `crdt` | Operation p50 | 22.3 µs | 22.5 µs | 102 µs | 103 µs | 0.219× | Loro |
| `crdt` | Operation p95 | 29.3 µs | 35.6 µs | 117 µs | 124 µs | 0.252× | Loro |
| `crdt` | Delivery p50 | 7.94 µs | 7.97 µs | 9.74 µs | 10 µs | 0.815× | Loro |
| `crdt` | Delivery p95 | 12.2 µs | 12.6 µs | 12.8 µs | 13.3 µs | 0.954× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.05 ms | 2.08 ms | 5.87 ms | 5.99 ms | 0.35× | Loro |
| `notebook` | Operation p50 | 31.1 µs | 31.2 µs | 104 µs | 105 µs | 0.3× | Loro |
| `notebook` | Operation p95 | 41.7 µs | 46.5 µs | 118 µs | 128 µs | 0.354× | Loro |
| `notebook` | Delivery p50 | 7.89 µs | 7.91 µs | 11 µs | 11.2 µs | 0.721× | Loro |
| `notebook` | Delivery p95 | 12.5 µs | 13.8 µs | 15.1 µs | 17.6 µs | 0.825× | Loro |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 7.5 ms | 7.58 ms | 15.6 ms | 15.9 ms | 0.48× | Loro |
| `wire` | Operation p50 | 34.7 µs | 35.3 µs | 109 µs | 110 µs | 0.319× | Loro |
| `wire` | Operation p95 | 50.6 µs | 54.9 µs | 128 µs | 133 µs | 0.397× | Loro |
| `wire` | Delivery p50 | 105 µs | 107 µs | 198 µs | 201 µs | 0.529× | Loro |
| `wire` | Delivery p95 | 140 µs | 145 µs | 232 µs | 240 µs | 0.603× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 20.1 µs | 20.6 µs | 19.8 µs | 20.2 µs | 1.02× |  |
| `crdt` | Operation p95 | 27.7 µs | 37.6 µs | 24.9 µs | 30.5 µs | 1.11× |  |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 23.3 µs | 24.1 µs | 24.6 µs | 26.2 µs | 0.949× |  |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 22.6 µs | 23.2 µs | 21 µs | 21.4 µs | 1.07× |  |
| `notebook` | Operation p95 | 30.5 µs | 45.9 µs | 24.5 µs | 30.1 µs | 1.24× |  |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 22.7 µs | 23.3 µs | 26 µs | 27.1 µs | 0.874× | Loro |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 31.9 µs | 32.9 µs | 23.2 µs | 24.4 µs | 1.38× | Yjs |
| `wire` | Operation p95 | 43.5 µs | 54.6 µs | 26.3 µs | 27.3 µs | 1.66× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 163 µs | 168 µs | 273 µs | 292 µs | 0.596× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 17.6 µs | 17.7 µs | 15.7 µs | 15.9 µs | 1.12× | Yjs |
| `crdt` | Operation p95 | 27.6 µs | 31 µs | 20.2 µs | 20.7 µs | 1.36× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 29.3 µs | 29.5 µs | 11.3 µs | 11.3 µs | 2.6× | Yjs |
| `crdt` | Delivery p95 | 49.7 µs | 52.5 µs | 14.2 µs | 14.7 µs | 3.51× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 33.2 µs | 33.5 µs | 30.1 µs | 30.4 µs | 1.1× |  |
| `notebook` | Operation p95 | 51 µs | 53.9 µs | 37.3 µs | 41.5 µs | 1.36× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 31.1 µs | 31.2 µs | 17 µs | 17.4 µs | 1.83× | Yjs |
| `notebook` | Delivery p95 | 50.4 µs | 51.3 µs | 21.9 µs | 22.2 µs | 2.3× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 55.5 µs | 55.8 µs | 46.5 µs | 46.7 µs | 1.19× | Yjs |
| `wire` | Operation p95 | 82.6 µs | 86.2 µs | 63.3 µs | 65.9 µs | 1.3× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 179 µs | 180 µs | 249 µs | 252 µs | 0.719× | Loro |
| `wire` | Delivery p95 | 230 µs | 238 µs | 309 µs | 311 µs | 0.742× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.19 µs | 3.19 µs | 6.19 µs | 6.51 µs | 0.515× | Loro |
| `crdt` | Operation p95 | 4.3 µs | 4.38 µs | 7.37 µs | 8.96 µs | 0.583× | Loro |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 17.9 µs | 18 µs | 10.1 µs | 10.2 µs | 1.77× | Yjs |
| `crdt` | Delivery p95 | 21.2 µs | 21.9 µs | 11.4 µs | 14.2 µs | 1.86× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 5.03 µs | 5.07 µs | 6.03 µs | 6.09 µs | 0.835× | Loro |
| `notebook` | Operation p95 | 6.97 µs | 7.12 µs | 7.62 µs | 7.86 µs | 0.914× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 12.3 µs | 12.4 µs | 10.9 µs | 11.1 µs | 1.12× | Yjs |
| `notebook` | Delivery p95 | 16 µs | 16.3 µs | 13.1 µs | 13.6 µs | 1.22× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 9.16 µs | 9.25 µs | 11.4 µs | 11.6 µs | 0.806× | Loro |
| `wire` | Operation p95 | 15.3 µs | 15.9 µs | 14.8 µs | 15.1 µs | 1.03× |  |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 115 µs | 116 µs | 291 µs | 294 µs | 0.395× | Loro |
| `wire` | Delivery p95 | 158 µs | 162 µs | 334 µs | 336 µs | 0.473× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.73 µs | 2.75 µs | 30.2 µs | 30.3 µs | 0.0904× | Loro |
| `crdt` | Operation p95 | 3.57 µs | 3.8 µs | 35.6 µs | 36.7 µs | 0.1× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 21.5 µs | 21.6 µs | 13.2 µs | 13.3 µs | 1.63× | Yjs |
| `crdt` | Delivery p95 | 25.3 µs | 26.5 µs | 15.4 µs | 15.9 µs | 1.64× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 5.96 µs | 5.99 µs | 74.3 µs | 75.7 µs | 0.0802× | Loro |
| `notebook` | Operation p95 | 8.27 µs | 8.59 µs | 92.7 µs | 94.6 µs | 0.0892× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 11.9 µs | 12 µs | 22.1 µs | 22.3 µs | 0.541× | Loro |
| `notebook` | Delivery p95 | 14.7 µs | 15 µs | 27.1 µs | 28.4 µs | 0.542× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 11.4 µs | 11.6 µs | 99.3 µs | 101 µs | 0.114× | Loro |
| `wire` | Operation p95 | 17.3 µs | 23.5 µs | 128 µs | 130 µs | 0.135× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 114 µs | 115 µs | 290 µs | 296 µs | 0.395× | Loro |
| `wire` | Delivery p95 | 148 µs | 171 µs | 352 µs | 359 µs | 0.421× | Loro |
| `wire` | Document growth | 2.63 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 11.7 ms | 11.8 ms | 83.3 ms | 83.4 ms | 0.141× | Loro |
| `crdt` | Operation p50 | 3.42 µs | 3.45 µs | 35.8 µs | 36.2 µs | 0.0958× | Loro |
| `crdt` | Operation p95 | 4.79 µs | 5.55 µs | 54.8 µs | 55.6 µs | 0.0874× | Loro |
| `crdt` | Delivery p50 | 7.71 µs | 7.79 µs | 47.2 µs | 47.5 µs | 0.163× | Loro |
| `crdt` | Delivery p95 | 10.3 µs | 10.7 µs | 83.2 µs | 83.8 µs | 0.124× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 13.5 ms | 13.6 ms | 90.3 ms | 90.6 ms | 0.15× | Loro |
| `notebook` | Operation p50 | 5.08 µs | 5.11 µs | 41 µs | 41.2 µs | 0.124× | Loro |
| `notebook` | Operation p95 | 8.76 µs | 8.93 µs | 59.8 µs | 60.1 µs | 0.146× | Loro |
| `notebook` | Delivery p50 | 7.63 µs | 7.72 µs | 48.9 µs | 48.9 µs | 0.156× | Loro |
| `notebook` | Delivery p95 | 10.7 µs | 10.7 µs | 86.1 µs | 86.5 µs | 0.124× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 116 ms | 116 ms | 283 ms | 285 ms | 0.41× | Loro |
| `wire` | Operation p50 | 9.34 µs | 9.39 µs | 47.9 µs | 48.2 µs | 0.195× | Loro |
| `wire` | Operation p95 | 13.7 µs | 13.7 µs | 67.6 µs | 67.8 µs | 0.203× | Loro |
| `wire` | Delivery p50 | 102 µs | 102 µs | 235 µs | 237 µs | 0.434× | Loro |
| `wire` | Delivery p95 | 127 µs | 127 µs | 282 µs | 284 µs | 0.452× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 1.61 ms | 1.62 ms | 12.6 ms | 12.6 ms | 0.128× | Loro |
| `crdt` | Delivery p50 | 50.5 µs | 53 µs | 71.4 µs | 78.8 µs | 0.708× | Loro |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 3.08 ms | 3.13 ms | 14.6 ms | 14.7 ms | 0.211× | Loro |
| `notebook` | Delivery p50 | 52.2 µs | 56.6 µs | 80.4 µs | 99.8 µs | 0.65× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 3.68 ms | 3.7 ms | 15.4 ms | 16 ms | 0.238× | Loro |
| `wire` | Delivery p50 | 279 µs | 315 µs | 458 µs | 487 µs | 0.609× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 116 ms | 116 ms | 5.97 s | 6 s | 0.0194× | Loro |
| `crdt` | Operation p50 | 3.37 µs | 3.39 µs | 210 µs | 211 µs | 0.016× | Loro |
| `crdt` | Operation p95 | 5.33 µs | 5.68 µs | 381 µs | 383 µs | 0.014× | Loro |
| `crdt` | Delivery p50 | 7.66 µs | 7.67 µs | 391 µs | 396 µs | 0.0196× | Loro |
| `crdt` | Delivery p95 | 10.4 µs | 10.6 µs | 718 µs | 723 µs | 0.0144× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 137 ms | 138 ms | 6.08 s | 6.13 s | 0.0225× | Loro |
| `notebook` | Operation p50 | 5.08 µs | 5.13 µs | 216 µs | 221 µs | 0.0235× | Loro |
| `notebook` | Operation p95 | 9.16 µs | 9.56 µs | 385 µs | 387 µs | 0.0238× | Loro |
| `notebook` | Delivery p50 | 7.73 µs | 7.79 µs | 400 µs | 408 µs | 0.0193× | Loro |
| `notebook` | Delivery p95 | 10.9 µs | 11.4 µs | 725 µs | 734 µs | 0.015× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 1.26 s | 1.28 s | 8.41 s | 8.42 s | 0.15× | Loro |
| `wire` | Operation p50 | 11.3 µs | 11.4 µs | 221 µs | 227 µs | 0.0509× | Loro |
| `wire` | Operation p95 | 18.1 µs | 18.2 µs | 392 µs | 392 µs | 0.0461× | Loro |
| `wire` | Delivery p50 | 109 µs | 111 µs | 619 µs | 620 µs | 0.176× | Loro |
| `wire` | Delivery p95 | 142 µs | 144 µs | 999 µs | 1000 µs | 0.142× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 15.4 ms | 15.5 ms | 137 ms | 141 ms | 0.112× | Loro |
| `crdt` | Delivery p50 | 55.8 µs | 56 µs | 467 µs | 488 µs | 0.119× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 30 ms | 30.1 ms | 160 ms | 161 ms | 0.187× | Loro |
| `notebook` | Delivery p50 | 53.1 µs | 55.8 µs | 459 µs | 485 µs | 0.116× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 33.8 ms | 34 ms | 168 ms | 169 ms | 0.202× | Loro |
| `wire` | Delivery p50 | 259 µs | 260 µs | 807 µs | 857 µs | 0.321× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 4.05 ms | 4.06 ms | 1.05 ms | 1.15 ms | 3.85× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 4.06 ms | 4.15 ms | 1.08 ms | 1.14 ms | 3.77× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 5.58 ms | 5.75 ms | 2.39 ms | 2.45 ms | 2.33× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
