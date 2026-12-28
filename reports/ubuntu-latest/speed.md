# Speed, single consumer: ubuntu-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `7b5f0f2`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `7b5f0f2` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 5 min 45 s |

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
| `crdt` | Load time | 2.89 ms | 2.93 ms | 2.55 ms | 4.26 ms | 1.13× |  |
| `crdt` | Join time | 1.89 ms | 1.94 ms | 657 µs | 1.17 ms | 2.88× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.52 ms | 2.04 ms | 124 µs | 312 µs | 12.3× | Yjs |
| `crdt` | Decode time | 126 µs | 151 µs | 388 µs | 622 µs | 0.324× | Loro |
| `notebook` | Load time | 5.31 ms | 7.79 ms | 6.04 ms | 6.08 ms | 0.88× |  |
| `notebook` | Join time | 2.69 ms | 2.71 ms | 1.18 ms | 1.2 ms | 2.28× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.06 ms | 2.18 ms | 154 µs | 172 µs | 13.4× | Yjs |
| `notebook` | Decode time | 153 µs | 186 µs | 803 µs | 856 µs | 0.191× | Loro |
| `wire` | Load time | 5.03 ms | 5.39 ms | 6.07 ms | 6.17 ms | 0.829× | Loro |
| `wire` | Join time | 3.79 ms | 4.01 ms | 2.47 ms | 2.51 ms | 1.54× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.1 ms | 2.15 ms | 152 µs | 158 µs | 13.9× | Yjs |
| `wire` | Decode time | 145 µs | 147 µs | 790 µs | 803 µs | 0.184× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 29.4 ms | 29.6 ms | 28.3 ms | 28.6 ms | 1.04× |  |
| `crdt` | Join time | 19 ms | 19 ms | 5.79 ms | 5.91 ms | 3.28× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 15.6 ms | 15.9 ms | 1.3 ms | 1.34 ms | 11.9× | Yjs |
| `crdt` | Decode time | 792 µs | 804 µs | 3.24 ms | 3.4 ms | 0.244× | Loro |
| `crdt` | Peak memory | 194 MiB | 194 MiB | 124 MiB | 124 MiB | 1.56× | Yjs |
| `notebook` | Load time | 54.5 ms | 54.9 ms | 63.2 ms | 63.9 ms | 0.862× | Loro |
| `notebook` | Join time | 24.7 ms | 27.4 ms | 11.2 ms | 11.4 ms | 2.21× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 24.6 ms | 26 ms | 2.08 ms | 2.2 ms | 11.9× | Yjs |
| `notebook` | Decode time | 873 µs | 899 µs | 8.37 ms | 8.7 ms | 0.104× | Loro |
| `notebook` | Peak memory | 253 MiB | 253 MiB | 196 MiB | 196 MiB | 1.29× | Yjs |
| `wire` | Load time | 53.2 ms | 54.9 ms | 63 ms | 63.5 ms | 0.845× | Loro |
| `wire` | Join time | 27.5 ms | 29.4 ms | 14.2 ms | 14.4 ms | 1.94× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 25.2 ms | 27.6 ms | 1.61 ms | 1.64 ms | 15.7× | Yjs |
| `wire` | Decode time | 859 µs | 907 µs | 7.62 ms | 8.02 ms | 0.113× | Loro |
| `wire` | Peak memory | 223 MiB | 223 MiB | 211 MiB | 211 MiB | 1.06× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.69 µs | 6.78 µs | 17.3 µs | 17.4 µs | 0.388× | Loro |
| `crdt` | Operation p95 | 8.04 µs | 8.15 µs | 18.9 µs | 19.1 µs | 0.424× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 20 µs | 20.2 µs | 15.1 µs | 15.3 µs | 1.32× | Yjs |
| `crdt` | Delivery p95 | 26.1 µs | 26.9 µs | 17.2 µs | 17.4 µs | 1.52× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 8.7 µs | 8.8 µs | 18.6 µs | 18.9 µs | 0.468× | Loro |
| `notebook` | Operation p95 | 10.7 µs | 10.8 µs | 23.6 µs | 24 µs | 0.456× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 20 µs | 20.1 µs | 18 µs | 18.4 µs | 1.11× |  |
| `notebook` | Delivery p95 | 25.8 µs | 27.9 µs | 24.6 µs | 25.1 µs | 1.05× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 15.1 µs | 15.1 µs | 22.6 µs | 22.8 µs | 0.667× | Loro |
| `wire` | Operation p95 | 16.1 µs | 16.2 µs | 28.4 µs | 31.4 µs | 0.567× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 257 µs | 259 µs | 404 µs | 408 µs | 0.636× | Loro |
| `wire` | Delivery p95 | 288 µs | 289 µs | 439 µs | 457 µs | 0.656× | Loro |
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
| `crdt` | Measured time | 3.36 ms | 3.4 ms | 9.91 ms | 10.3 ms | 0.339× | Loro |
| `crdt` | Operation p50 | 43.2 µs | 43.9 µs | 177 µs | 180 µs | 0.244× | Loro |
| `crdt` | Operation p95 | 59.5 µs | 63.1 µs | 195 µs | 216 µs | 0.305× | Loro |
| `crdt` | Delivery p50 | 19.3 µs | 20.1 µs | 17.7 µs | 18.3 µs | 1.09× |  |
| `crdt` | Delivery p95 | 29.9 µs | 30.2 µs | 22 µs | 24.1 µs | 1.36× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 3.92 ms | 4.73 ms | 10 ms | 10.3 ms | 0.39× | Loro |
| `notebook` | Operation p50 | 55.4 µs | 56.1 µs | 176 µs | 178 µs | 0.316× | Loro |
| `notebook` | Operation p95 | 72.1 µs | 119 µs | 200 µs | 223 µs | 0.36× | Loro |
| `notebook` | Delivery p50 | 19.2 µs | 20.1 µs | 20 µs | 21.1 µs | 0.96× |  |
| `notebook` | Delivery p95 | 29.8 µs | 39.9 µs | 29.2 µs | 30.3 µs | 1.02× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 16.6 ms | 16.8 ms | 30.9 ms | 32.1 ms | 0.537× | Loro |
| `wire` | Operation p50 | 61.4 µs | 62 µs | 188 µs | 189 µs | 0.327× | Loro |
| `wire` | Operation p95 | 79.7 µs | 80.2 µs | 214 µs | 299 µs | 0.373× | Loro |
| `wire` | Delivery p50 | 262 µs | 265 µs | 428 µs | 432 µs | 0.614× | Loro |
| `wire` | Delivery p95 | 304 µs | 312 µs | 460 µs | 492 µs | 0.662× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 42.5 µs | 43.3 µs | 34.7 µs | 36.7 µs | 1.23× | Yjs |
| `crdt` | Operation p95 | 57.1 µs | 58.5 µs | 50.8 µs | 54.4 µs | 1.12× |  |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 47 µs | 48.7 µs | 42.4 µs | 43 µs | 1.11× |  |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 39.8 µs | 40.3 µs | 33.9 µs | 34.5 µs | 1.17× | Yjs |
| `notebook` | Operation p95 | 52.6 µs | 70.4 µs | 41.8 µs | 45 µs | 1.26× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 42 µs | 42.8 µs | 41.8 µs | 42.4 µs | 1.01× |  |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 45.8 µs | 46.1 µs | 37.3 µs | 38.4 µs | 1.23× | Yjs |
| `wire` | Operation p95 | 55.6 µs | 65.2 µs | 43.4 µs | 47.3 µs | 1.28× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 315 µs | 315 µs | 499 µs | 503 µs | 0.631× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 50.6 µs | 50.6 µs | 35.1 µs | 35.2 µs | 1.44× | Yjs |
| `crdt` | Operation p95 | 68.3 µs | 69 µs | 47.3 µs | 47.9 µs | 1.44× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 93.6 µs | 93.7 µs | 24.2 µs | 24.4 µs | 3.87× | Yjs |
| `crdt` | Delivery p95 | 119 µs | 122 µs | 29.3 µs | 30.8 µs | 4.05× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 84.2 µs | 84.6 µs | 61.7 µs | 62.1 µs | 1.36× | Yjs |
| `notebook` | Operation p95 | 104 µs | 104 µs | 78.7 µs | 79.5 µs | 1.32× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 82.9 µs | 83.6 µs | 33.1 µs | 33.4 µs | 2.51× | Yjs |
| `notebook` | Delivery p95 | 105 µs | 109 µs | 42.2 µs | 42.8 µs | 2.48× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 88.1 µs | 88.2 µs | 73 µs | 73.2 µs | 1.21× | Yjs |
| `wire` | Operation p95 | 108 µs | 109 µs | 89.4 µs | 91.6 µs | 1.21× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 379 µs | 380 µs | 457 µs | 463 µs | 0.83× | Loro |
| `wire` | Delivery p95 | 412 µs | 415 µs | 488 µs | 494 µs | 0.843× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 9.94 µs | 10 µs | 9.63 µs | 9.8 µs | 1.03× |  |
| `crdt` | Operation p95 | 12.1 µs | 12.6 µs | 11.8 µs | 12.4 µs | 1.02× |  |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 52.5 µs | 52.7 µs | 15.1 µs | 15.4 µs | 3.46× | Yjs |
| `crdt` | Delivery p95 | 70.3 µs | 72.5 µs | 17.2 µs | 17.5 µs | 4.1× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 14.4 µs | 14.4 µs | 9.88 µs | 10.1 µs | 1.46× | Yjs |
| `notebook` | Operation p95 | 17.6 µs | 19.6 µs | 13.2 µs | 16.7 µs | 1.34× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 30.9 µs | 31.3 µs | 16.4 µs | 16.4 µs | 1.89× | Yjs |
| `notebook` | Delivery p95 | 38.5 µs | 39.9 µs | 22.8 µs | 31.3 µs | 1.69× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 21.7 µs | 21.9 µs | 15.4 µs | 16.1 µs | 1.41× | Yjs |
| `wire` | Operation p95 | 29.8 µs | 31.6 µs | 18.2 µs | 19.1 µs | 1.64× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 306 µs | 310 µs | 433 µs | 436 µs | 0.707× | Loro |
| `wire` | Delivery p95 | 349 µs | 460 µs | 458 µs | 464 µs | 0.762× |  |
| `wire` | Document growth | 1.62 KiB | 1.63 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 10.1 µs | 10.2 µs | 58.5 µs | 58.8 µs | 0.173× | Loro |
| `crdt` | Operation p95 | 12.1 µs | 19.1 µs | 74.9 µs | 77.1 µs | 0.161× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 67.9 µs | 68.2 µs | 24.8 µs | 24.9 µs | 2.74× | Yjs |
| `crdt` | Delivery p95 | 89.6 µs | 133 µs | 32 µs | 36.6 µs | 2.8× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 18.6 µs | 18.7 µs | 141 µs | 142 µs | 0.132× | Loro |
| `notebook` | Operation p95 | 24.2 µs | 27.2 µs | 166 µs | 170 µs | 0.146× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 32 µs | 32.3 µs | 41.9 µs | 42.3 µs | 0.764× | Loro |
| `notebook` | Delivery p95 | 41.8 µs | 50.4 µs | 56.4 µs | 59.4 µs | 0.74× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 26.9 µs | 27.1 µs | 157 µs | 157 µs | 0.172× | Loro |
| `wire` | Operation p95 | 32.9 µs | 35.3 µs | 181 µs | 183 µs | 0.182× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 299 µs | 300 µs | 491 µs | 494 µs | 0.61× | Loro |
| `wire` | Delivery p95 | 327 µs | 329 µs | 521 µs | 526 µs | 0.626× | Loro |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 26 ms | 26.2 ms | 131 ms | 131 ms | 0.199× | Loro |
| `crdt` | Operation p50 | 8.51 µs | 8.61 µs | 59.1 µs | 59.3 µs | 0.144× | Loro |
| `crdt` | Operation p95 | 11.6 µs | 11.7 µs | 84.5 µs | 85.2 µs | 0.137× | Loro |
| `crdt` | Delivery p50 | 16.2 µs | 16.3 µs | 70.7 µs | 71.2 µs | 0.229× | Loro |
| `crdt` | Delivery p95 | 20.4 µs | 20.8 µs | 122 µs | 123 µs | 0.167× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 33.3 ms | 35.9 ms | 141 ms | 142 ms | 0.235× | Loro |
| `notebook` | Operation p50 | 14 µs | 14 µs | 66.6 µs | 67.2 µs | 0.209× | Loro |
| `notebook` | Operation p95 | 18.2 µs | 34 µs | 92.6 µs | 93.6 µs | 0.196× | Loro |
| `notebook` | Delivery p50 | 17.3 µs | 17.5 µs | 74.5 µs | 74.8 µs | 0.232× | Loro |
| `notebook` | Delivery p95 | 22.7 µs | 42.1 µs | 125 µs | 126 µs | 0.181× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 291 ms | 292 ms | 559 ms | 561 ms | 0.52× | Loro |
| `wire` | Operation p50 | 24.8 µs | 24.9 µs | 81.2 µs | 81.7 µs | 0.306× | Loro |
| `wire` | Operation p95 | 32.1 µs | 34.1 µs | 108 µs | 109 µs | 0.299× | Loro |
| `wire` | Delivery p50 | 259 µs | 259 µs | 477 µs | 480 µs | 0.543× | Loro |
| `wire` | Delivery p95 | 287 µs | 290 µs | 541 µs | 541 µs | 0.531× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.66 ms | 2.69 ms | 20.2 ms | 20.5 ms | 0.132× | Loro |
| `crdt` | Delivery p50 | 84.7 µs | 118 µs | 96.7 µs | 112 µs | 0.876× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.76 ms | 4.79 ms | 24.1 ms | 24.3 ms | 0.198× | Loro |
| `notebook` | Delivery p50 | 81 µs | 86.6 µs | 110 µs | 120 µs | 0.738× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 5.52 ms | 5.6 ms | 25 ms | 25.1 ms | 0.221× | Loro |
| `wire` | Delivery p50 | 400 µs | 401 µs | 665 µs | 734 µs | 0.602× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 265 ms | 268 ms | 8.99 s | 9.07 s | 0.0294× | Loro |
| `crdt` | Operation p50 | 8.65 µs | 8.84 µs | 317 µs | 317 µs | 0.0273× | Loro |
| `crdt` | Operation p95 | 11.3 µs | 11.4 µs | 571 µs | 575 µs | 0.0198× | Loro |
| `crdt` | Delivery p50 | 16.8 µs | 16.9 µs | 583 µs | 586 µs | 0.0289× | Loro |
| `crdt` | Delivery p95 | 20.1 µs | 20.4 µs | 1.09 ms | 1.09 ms | 0.0185× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 330 ms | 334 ms | 9.13 s | 9.18 s | 0.0362× | Loro |
| `notebook` | Operation p50 | 14.1 µs | 14.2 µs | 324 µs | 326 µs | 0.0434× | Loro |
| `notebook` | Operation p95 | 17.5 µs | 17.8 µs | 581 µs | 581 µs | 0.0302× | Loro |
| `notebook` | Delivery p50 | 17.6 µs | 17.8 µs | 586 µs | 587 µs | 0.03× | Loro |
| `notebook` | Delivery p95 | 20.9 µs | 21.7 µs | 1.1 ms | 1.1 ms | 0.0191× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 2.92 s | 2.93 s | 13.6 s | 13.9 s | 0.215× | Loro |
| `wire` | Operation p50 | 25.4 µs | 25.4 µs | 341 µs | 345 µs | 0.0746× | Loro |
| `wire` | Operation p95 | 28.9 µs | 29.6 µs | 598 µs | 607 µs | 0.0484× | Loro |
| `wire` | Delivery p50 | 260 µs | 261 µs | 1.02 ms | 1.02 ms | 0.256× | Loro |
| `wire` | Delivery p95 | 289 µs | 290 µs | 1.54 ms | 1.56 ms | 0.188× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 25 ms | 25.2 ms | 216 ms | 221 ms | 0.116× | Loro |
| `crdt` | Delivery p50 | 74.6 µs | 74.9 µs | 615 µs | 672 µs | 0.121× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 46.2 ms | 46.5 ms | 248 ms | 250 ms | 0.187× | Loro |
| `notebook` | Delivery p50 | 74.1 µs | 75.2 µs | 620 µs | 624 µs | 0.119× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 53.2 ms | 53.8 ms | 273 ms | 274 ms | 0.195× | Loro |
| `wire` | Delivery p50 | 403 µs | 420 µs | 1.24 ms | 1.33 ms | 0.326× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 5.71 ms | 5.81 ms | 1.46 ms | 1.54 ms | 3.9× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 5.71 ms | 5.75 ms | 1.54 ms | 1.55 ms | 3.71× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 7.88 ms | 7.96 ms | 3.41 ms | 3.44 ms | 2.31× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.391× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.994× |  |
