# Speed, single consumer: ubuntu-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `c66c33f`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `c66c33f` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 1.1.2 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 4 min 50 s |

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
| `crdt` | Load time | 2.1 ms | 2.14 ms | 2.42 ms | 2.46 ms | 1.15× | Yjs |
| `crdt` | Join time | 638 µs | 660 µs | 1.51 ms | 1.96 ms | 2.37× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 137 µs | 218 µs | 1.19 ms | 1.23 ms | 8.67× | Yjs |
| `crdt` | Decode time | 339 µs | 432 µs | 117 µs | 217 µs | 0.345× | Loro |
| `notebook` | Load time | 4.25 ms | 4.38 ms | 4.42 ms | 7.82 ms | 1.04× |  |
| `notebook` | Join time | 1.11 ms | 1.12 ms | 2.13 ms | 3.02 ms | 1.92× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 189 µs | 202 µs | 1.74 ms | 2.12 ms | 9.2× | Yjs |
| `notebook` | Decode time | 712 µs | 770 µs | 148 µs | 154 µs | 0.208× | Loro |
| `wire` | Load time | 4.23 ms | 4.37 ms | 4.11 ms | 4.3 ms | 0.97× |  |
| `wire` | Join time | 2.32 ms | 2.45 ms | 3.41 ms | 3.43 ms | 1.47× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 207 µs | 230 µs | 1.95 ms | 2.08 ms | 9.45× | Yjs |
| `wire` | Decode time | 727 µs | 746 µs | 133 µs | 135 µs | 0.183× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 22.1 ms | 33.4 ms | 22 ms | 22.4 ms | 0.995× |  |
| `crdt` | Join time | 5.42 ms | 7.26 ms | 16.4 ms | 16.6 ms | 3.02× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.25 ms | 1.31 ms | 12.9 ms | 13.2 ms | 10.3× | Yjs |
| `crdt` | Decode time | 2.77 ms | 3 ms | 690 µs | 956 µs | 0.249× | Loro |
| `crdt` | Peak memory | 123 MiB | 123 MiB | 193 MiB | 193 MiB | 1.57× | Yjs |
| `notebook` | Load time | 42.2 ms | 43 ms | 44 ms | 45.6 ms | 1.04× |  |
| `notebook` | Join time | 10.6 ms | 11.1 ms | 24.1 ms | 25.3 ms | 2.27× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 2.17 ms | 2.36 ms | 24.2 ms | 24.6 ms | 11.1× | Yjs |
| `notebook` | Decode time | 6.77 ms | 6.96 ms | 793 µs | 834 µs | 0.117× | Loro |
| `notebook` | Peak memory | 195 MiB | 195 MiB | 251 MiB | 251 MiB | 1.29× | Yjs |
| `wire` | Load time | 41.8 ms | 42.1 ms | 40 ms | 40.8 ms | 0.956× |  |
| `wire` | Join time | 12.8 ms | 13.5 ms | 22.9 ms | 23.7 ms | 1.79× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 1.64 ms | 1.75 ms | 22.3 ms | 25.4 ms | 13.6× | Yjs |
| `wire` | Decode time | 6.48 ms | 6.55 ms | 751 µs | 951 µs | 0.116× | Loro |
| `wire` | Peak memory | 210 MiB | 210 MiB | 221 MiB | 221 MiB | 1.05× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 11.9 µs | 12 µs | 2.95 µs | 3.02 µs | 0.249× | Loro |
| `crdt` | Operation p95 | 12.6 µs | 12.7 µs | 3.35 µs | 4.18 µs | 0.265× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 9.44 µs | 9.49 µs | 12.2 µs | 12.5 µs | 1.29× | Yjs |
| `crdt` | Delivery p95 | 10.8 µs | 10.8 µs | 16.4 µs | 17.8 µs | 1.52× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 12 µs | 12.2 µs | 3.97 µs | 3.98 µs | 0.329× | Loro |
| `notebook` | Operation p95 | 14.7 µs | 19 µs | 4.33 µs | 4.47 µs | 0.295× | Loro |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 10.2 µs | 10.2 µs | 10.8 µs | 11 µs | 1.06× |  |
| `notebook` | Delivery p95 | 13.3 µs | 17.7 µs | 13.5 µs | 13.9 µs | 1.02× |  |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 15.8 µs | 16.2 µs | 9.5 µs | 9.58 µs | 0.6× | Loro |
| `wire` | Operation p95 | 19.4 µs | 19.8 µs | 10.6 µs | 10.8 µs | 0.543× | Loro |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 291 µs | 293 µs | 145 µs | 146 µs | 0.499× | Loro |
| `wire` | Delivery p95 | 316 µs | 324 µs | 167 µs | 167 µs | 0.529× | Loro |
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
| `crdt` | Measured time | 7.03 ms | 7.09 ms | 1.97 ms | 1.98 ms | 0.28× | Loro |
| `crdt` | Operation p50 | 129 µs | 130 µs | 28.3 µs | 28.5 µs | 0.219× | Loro |
| `crdt` | Operation p95 | 139 µs | 142 µs | 40.9 µs | 45.8 µs | 0.294× | Loro |
| `crdt` | Delivery p50 | 9.76 µs | 10.2 µs | 8.45 µs | 8.53 µs | 0.866× | Loro |
| `crdt` | Delivery p95 | 11.6 µs | 12.5 µs | 11.7 µs | 13.1 µs | 1× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 7.13 ms | 7.28 ms | 2.65 ms | 2.67 ms | 0.372× | Loro |
| `notebook` | Operation p50 | 128 µs | 130 µs | 41.9 µs | 42 µs | 0.328× | Loro |
| `notebook` | Operation p95 | 140 µs | 153 µs | 52.7 µs | 63.3 µs | 0.376× | Loro |
| `notebook` | Delivery p50 | 11 µs | 11.2 µs | 8.46 µs | 8.66 µs | 0.772× | Loro |
| `notebook` | Delivery p95 | 15.1 µs | 21.2 µs | 12.5 µs | 16.8 µs | 0.834× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 22.5 ms | 22.9 ms | 10.9 ms | 10.9 ms | 0.483× | Loro |
| `wire` | Operation p50 | 138 µs | 138 µs | 51 µs | 51.4 µs | 0.371× | Loro |
| `wire` | Operation p95 | 156 µs | 176 µs | 64.7 µs | 67.6 µs | 0.415× | Loro |
| `wire` | Delivery p50 | 312 µs | 317 µs | 156 µs | 158 µs | 0.501× | Loro |
| `wire` | Delivery p95 | 336 µs | 356 µs | 198 µs | 207 µs | 0.588× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 31.2 µs | 35.2 µs | 25.1 µs | 28.1 µs | 0.804× | Loro |
| `crdt` | Operation p95 | 39.7 µs | 46.9 µs | 39.2 µs | 46.7 µs | 0.988× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 32.9 µs | 33.4 µs | 28.2 µs | 29.2 µs | 0.859× | Loro |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 31.6 µs | 32.4 µs | 28.4 µs | 31.4 µs | 0.898× |  |
| `notebook` | Operation p95 | 38.5 µs | 40.8 µs | 44.9 µs | 53.4 µs | 1.17× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 32.7 µs | 33.6 µs | 28.3 µs | 30.5 µs | 0.864× | Loro |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 37.1 µs | 37.9 µs | 36.2 µs | 37.6 µs | 0.976× |  |
| `wire` | Operation p95 | 48.4 µs | 50.2 µs | 46 µs | 56.5 µs | 0.95× |  |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 418 µs | 461 µs | 211 µs | 215 µs | 0.505× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 17.6 µs | 17.7 µs | 30.4 µs | 30.6 µs | 1.72× | Yjs |
| `crdt` | Operation p95 | 22 µs | 22.4 µs | 44.9 µs | 45.4 µs | 2.04× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 12.7 µs | 12.8 µs | 51.5 µs | 52.3 µs | 4.06× | Yjs |
| `crdt` | Delivery p95 | 16.1 µs | 16.8 µs | 68.5 µs | 71.8 µs | 4.25× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 32.6 µs | 33 µs | 51.2 µs | 52.6 µs | 1.57× | Yjs |
| `notebook` | Operation p95 | 39.2 µs | 41.9 µs | 66.6 µs | 83 µs | 1.7× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 18.7 µs | 18.9 µs | 51.9 µs | 53 µs | 2.78× | Yjs |
| `notebook` | Delivery p95 | 23.3 µs | 23.7 µs | 69.9 µs | 88.8 µs | 3× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 49.9 µs | 50.3 µs | 62.7 µs | 63.3 µs | 1.26× | Yjs |
| `wire` | Operation p95 | 63 µs | 65.1 µs | 77.9 µs | 80.4 µs | 1.24× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 347 µs | 351 µs | 267 µs | 269 µs | 0.768× | Loro |
| `wire` | Delivery p95 | 378 µs | 385 µs | 294 µs | 300 µs | 0.779× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.52 µs | 6.95 µs | 4.18 µs | 4.29 µs | 0.64× | Loro |
| `crdt` | Operation p95 | 7.84 µs | 8.08 µs | 5.4 µs | 5.61 µs | 0.688× | Loro |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 9.93 µs | 10.2 µs | 22.8 µs | 22.9 µs | 2.29× | Yjs |
| `crdt` | Delivery p95 | 10.8 µs | 11.1 µs | 26.1 µs | 26.7 µs | 2.41× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 6 µs | 6.25 µs | 15.7 µs | 15.8 µs | 2.61× | Yjs |
| `notebook` | Operation p95 | 7.45 µs | 7.51 µs | 22.8 µs | 22.9 µs | 3.06× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 9.97 µs | 10.7 µs | 14.5 µs | 15.1 µs | 1.45× | Yjs |
| `notebook` | Delivery p95 | 11.8 µs | 12.3 µs | 18.2 µs | 18.3 µs | 1.54× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 13.1 µs | 13.4 µs | 27.5 µs | 27.6 µs | 2.09× | Yjs |
| `wire` | Operation p95 | 16 µs | 16.2 µs | 34.6 µs | 35.5 µs | 2.16× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 718 µs | 740 µs | 187 µs | 190 µs | 0.261× | Loro |
| `wire` | Delivery p95 | 821 µs | 836 µs | 226 µs | 242 µs | 0.275× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 34.6 µs | 35.1 µs | 4.04 µs | 4.12 µs | 0.117× | Loro |
| `crdt` | Operation p95 | 41.4 µs | 43.7 µs | 5.3 µs | 6.18 µs | 0.128× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 13.9 µs | 13.9 µs | 29.3 µs | 29.8 µs | 2.11× | Yjs |
| `crdt` | Delivery p95 | 17.2 µs | 18 µs | 36.6 µs | 40.6 µs | 2.13× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 86.8 µs | 87.2 µs | 10.2 µs | 10.2 µs | 0.117× | Loro |
| `notebook` | Operation p95 | 102 µs | 103 µs | 11.8 µs | 12.2 µs | 0.115× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 24.6 µs | 25 µs | 13.9 µs | 14.1 µs | 0.564× | Loro |
| `notebook` | Delivery p95 | 31.2 µs | 31.9 µs | 16.7 µs | 17.1 µs | 0.537× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 115 µs | 116 µs | 21.2 µs | 21.3 µs | 0.185× | Loro |
| `wire` | Operation p95 | 134 µs | 135 µs | 28.4 µs | 31.3 µs | 0.212× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 552 µs | 556 µs | 182 µs | 184 µs | 0.33× | Loro |
| `wire` | Delivery p95 | 614 µs | 619 µs | 208 µs | 214 µs | 0.339× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.63 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 118 ms | 120 ms | 13.2 ms | 13.4 ms | 0.112× | Loro |
| `crdt` | Operation p50 | 49.5 µs | 49.8 µs | 4.26 µs | 4.4 µs | 0.0859× | Loro |
| `crdt` | Operation p95 | 77.8 µs | 78 µs | 4.91 µs | 5.04 µs | 0.0631× | Loro |
| `crdt` | Delivery p50 | 68.3 µs | 68.8 µs | 8.46 µs | 8.61 µs | 0.124× | Loro |
| `crdt` | Delivery p95 | 125 µs | 125 µs | 9.38 µs | 9.58 µs | 0.0753× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 126 ms | 129 ms | 15.7 ms | 16 ms | 0.125× | Loro |
| `notebook` | Operation p50 | 55.6 µs | 57 µs | 6.56 µs | 6.64 µs | 0.118× | Loro |
| `notebook` | Operation p95 | 82.2 µs | 83.8 µs | 7.39 µs | 8.81 µs | 0.09× | Loro |
| `notebook` | Delivery p50 | 71 µs | 71.7 µs | 8.54 µs | 8.6 µs | 0.12× | Loro |
| `notebook` | Delivery p95 | 125 µs | 127 µs | 9.69 µs | 12.5 µs | 0.0776× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 415 ms | 415 ms | 168 ms | 177 ms | 0.405× | Loro |
| `wire` | Operation p50 | 65.4 µs | 66.4 µs | 16.6 µs | 17.1 µs | 0.254× | Loro |
| `wire` | Operation p95 | 93.6 µs | 94.3 µs | 18.7 µs | 19.4 µs | 0.199× | Loro |
| `wire` | Delivery p50 | 349 µs | 351 µs | 147 µs | 155 µs | 0.42× | Loro |
| `wire` | Delivery p95 | 407 µs | 410 µs | 169 µs | 177 µs | 0.415× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 15.9 ms | 16.1 ms | 2.09 ms | 2.32 ms | 0.131× | Loro |
| `crdt` | Delivery p50 | 97.4 µs | 108 µs | 92.1 µs | 98.4 µs | 0.945× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 18.8 ms | 19.1 ms | 4.32 ms | 4.45 ms | 0.229× | Loro |
| `notebook` | Delivery p50 | 103 µs | 119 µs | 81.4 µs | 95.3 µs | 0.787× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 20.4 ms | 20.6 ms | 5.02 ms | 5.27 ms | 0.246× | Loro |
| `wire` | Delivery p50 | 757 µs | 791 µs | 403 µs | 498 µs | 0.532× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 9.02 s | 9.08 s | 144 ms | 145 ms | 0.0159× | Loro |
| `crdt` | Operation p50 | 308 µs | 310 µs | 4.8 µs | 4.83 µs | 0.0156× | Loro |
| `crdt` | Operation p95 | 582 µs | 585 µs | 5.59 µs | 5.67 µs | 0.0096× | Loro |
| `crdt` | Delivery p50 | 591 µs | 592 µs | 9.2 µs | 9.36 µs | 0.0156× | Loro |
| `crdt` | Delivery p95 | 1.12 ms | 1.12 ms | 10.9 µs | 11 µs | 0.00973× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 9.36 s | 9.47 s | 175 ms | 176 ms | 0.0187× | Loro |
| `notebook` | Operation p50 | 326 µs | 331 µs | 7.52 µs | 7.56 µs | 0.0231× | Loro |
| `notebook` | Operation p95 | 602 µs | 604 µs | 8.67 µs | 8.78 µs | 0.0144× | Loro |
| `notebook` | Delivery p50 | 609 µs | 617 µs | 9.6 µs | 9.62 µs | 0.0158× | Loro |
| `notebook` | Delivery p95 | 1.16 ms | 1.16 ms | 11.1 µs | 11.4 µs | 0.00963× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 11.6 s | 11.7 s | 1.71 s | 1.73 s | 0.147× | Loro |
| `wire` | Operation p50 | 323 µs | 328 µs | 16.9 µs | 17 µs | 0.0523× | Loro |
| `wire` | Operation p95 | 585 µs | 596 µs | 18.9 µs | 19.2 µs | 0.0324× | Loro |
| `wire` | Delivery p50 | 832 µs | 839 µs | 150 µs | 151 µs | 0.18× | Loro |
| `wire` | Delivery p95 | 1.33 ms | 1.34 ms | 172 µs | 174 µs | 0.13× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 178 ms | 180 ms | 21.7 ms | 22 ms | 0.122× | Loro |
| `crdt` | Delivery p50 | 623 µs | 680 µs | 90.9 µs | 97.9 µs | 0.146× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 206 ms | 208 ms | 40.4 ms | 44.2 ms | 0.196× | Loro |
| `notebook` | Delivery p50 | 669 µs | 699 µs | 96.3 µs | 118 µs | 0.144× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 226 ms | 226 ms | 51.7 ms | 52.3 ms | 0.229× | Loro |
| `wire` | Delivery p50 | 1.3 ms | 1.31 ms | 514 µs | 521 µs | 0.396× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.29 ms | 1.3 ms | 4.79 ms | 4.95 ms | 3.73× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.32 ms | 1.4 ms | 4.85 ms | 4.92 ms | 3.67× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 3.09 ms | 3.26 ms | 6.67 ms | 6.77 ms | 2.16× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.392× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.995× |  |
