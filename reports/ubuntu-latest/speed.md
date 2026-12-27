# Speed, single consumer: ubuntu-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `26ecc71`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `26ecc71` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 7763 64-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 1.1.2 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 5 min 36 s |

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
| `crdt` | Load time | 2.48 ms | 2.5 ms | 2.91 ms | 3.06 ms | 1.17× | Yjs |
| `crdt` | Join time | 666 µs | 684 µs | 1.88 ms | 1.96 ms | 2.82× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 116 µs | 132 µs | 1.5 ms | 1.54 ms | 12.9× | Yjs |
| `crdt` | Decode time | 345 µs | 428 µs | 124 µs | 131 µs | 0.359× | Loro |
| `notebook` | Load time | 5.98 ms | 6.01 ms | 5.43 ms | 5.45 ms | 0.907× |  |
| `notebook` | Join time | 1.16 ms | 1.17 ms | 2.6 ms | 2.65 ms | 2.25× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 143 µs | 155 µs | 2.01 ms | 2.03 ms | 14.1× | Yjs |
| `notebook` | Decode time | 799 µs | 807 µs | 155 µs | 160 µs | 0.194× | Loro |
| `wire` | Load time | 5.95 ms | 6.08 ms | 5 ms | 5.06 ms | 0.841× | Loro |
| `wire` | Join time | 2.59 ms | 2.72 ms | 3.84 ms | 3.93 ms | 1.48× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 147 µs | 153 µs | 2.1 ms | 2.15 ms | 14.2× | Yjs |
| `wire` | Decode time | 789 µs | 798 µs | 133 µs | 142 µs | 0.168× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 27.1 ms | 28.8 ms | 28.7 ms | 31.5 ms | 1.06× |  |
| `crdt` | Join time | 5.75 ms | 5.8 ms | 18.6 ms | 23 ms | 3.23× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.21 ms | 1.3 ms | 15.3 ms | 16.5 ms | 12.6× | Yjs |
| `crdt` | Decode time | 3.18 ms | 3.23 ms | 791 µs | 821 µs | 0.249× | Loro |
| `crdt` | Peak memory | 124 MiB | 124 MiB | 193 MiB | 193 MiB | 1.56× | Yjs |
| `notebook` | Load time | 62.2 ms | 62.4 ms | 55.4 ms | 56.4 ms | 0.891× | Loro |
| `notebook` | Join time | 11 ms | 11.6 ms | 24.6 ms | 25.3 ms | 2.23× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 2.1 ms | 2.13 ms | 24.3 ms | 24.6 ms | 11.6× | Yjs |
| `notebook` | Decode time | 8.2 ms | 8.42 ms | 862 µs | 883 µs | 0.105× | Loro |
| `notebook` | Peak memory | 195 MiB | 195 MiB | 250 MiB | 250 MiB | 1.29× | Yjs |
| `wire` | Load time | 62.1 ms | 63.8 ms | 51.5 ms | 52.7 ms | 0.83× | Loro |
| `wire` | Join time | 13.1 ms | 16.4 ms | 28.3 ms | 28.7 ms | 2.16× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 1.63 ms | 2.44 ms | 25.4 ms | 25.8 ms | 15.6× | Yjs |
| `wire` | Decode time | 7.85 ms | 8.74 ms | 875 µs | 880 µs | 0.111× | Loro |
| `wire` | Peak memory | 210 MiB | 210 MiB | 221 MiB | 221 MiB | 1.05× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 17.1 µs | 17.4 µs | 6.08 µs | 6.16 µs | 0.355× | Loro |
| `crdt` | Operation p95 | 18.8 µs | 32.7 µs | 7.5 µs | 8.49 µs | 0.399× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 13.9 µs | 14.2 µs | 17.8 µs | 18.3 µs | 1.28× | Yjs |
| `crdt` | Delivery p95 | 15.5 µs | 27.9 µs | 23.1 µs | 24.4 µs | 1.49× |  |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 18.5 µs | 18.5 µs | 8.27 µs | 8.3 µs | 0.448× | Loro |
| `notebook` | Operation p95 | 22.7 µs | 23.4 µs | 10 µs | 10.2 µs | 0.441× | Loro |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 16.2 µs | 16.2 µs | 18.7 µs | 18.8 µs | 1.16× | Yjs |
| `notebook` | Delivery p95 | 21.2 µs | 21.9 µs | 23.9 µs | 24.4 µs | 1.13× | Yjs |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 24.4 µs | 24.9 µs | 15.5 µs | 15.7 µs | 0.637× | Loro |
| `wire` | Operation p95 | 29.7 µs | 30.1 µs | 17.3 µs | 17.9 µs | 0.581× | Loro |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 450 µs | 454 µs | 254 µs | 255 µs | 0.563× | Loro |
| `wire` | Delivery p95 | 480 µs | 483 µs | 280 µs | 287 µs | 0.582× | Loro |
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
| `crdt` | Measured time | 9.59 ms | 9.75 ms | 3.09 ms | 3.1 ms | 0.322× | Loro |
| `crdt` | Operation p50 | 172 µs | 175 µs | 40.8 µs | 41.2 µs | 0.238× | Loro |
| `crdt` | Operation p95 | 191 µs | 194 µs | 56.4 µs | 59.4 µs | 0.296× | Loro |
| `crdt` | Delivery p50 | 16 µs | 16.1 µs | 17.3 µs | 17.8 µs | 1.08× |  |
| `crdt` | Delivery p95 | 19.1 µs | 20.7 µs | 25.9 µs | 29.7 µs | 1.36× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 10.1 ms | 10.3 ms | 4.12 ms | 4.21 ms | 0.407× | Loro |
| `notebook` | Operation p50 | 177 µs | 178 µs | 60.6 µs | 61.5 µs | 0.343× | Loro |
| `notebook` | Operation p95 | 200 µs | 216 µs | 79.7 µs | 84.3 µs | 0.399× | Loro |
| `notebook` | Delivery p50 | 19.1 µs | 19.2 µs | 17.9 µs | 18.8 µs | 0.936× |  |
| `notebook` | Delivery p95 | 27.1 µs | 32.2 µs | 24.7 µs | 28.5 µs | 0.913× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 32.4 ms | 32.6 ms | 16.7 ms | 16.8 ms | 0.517× | Loro |
| `wire` | Operation p50 | 186 µs | 187 µs | 66.9 µs | 67.3 µs | 0.36× | Loro |
| `wire` | Operation p95 | 213 µs | 220 µs | 85 µs | 99.2 µs | 0.399× | Loro |
| `wire` | Delivery p50 | 453 µs | 454 µs | 255 µs | 258 µs | 0.562× | Loro |
| `wire` | Delivery p95 | 497 µs | 498 µs | 302 µs | 311 µs | 0.608× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 35.6 µs | 35.8 µs | 36.2 µs | 37 µs | 1.02× |  |
| `crdt` | Operation p95 | 46.1 µs | 49.7 µs | 50.5 µs | 58.2 µs | 1.1× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 35.8 µs | 36.4 µs | 39.7 µs | 40.6 µs | 1.11× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 40.1 µs | 41.7 µs | 40.1 µs | 41.4 µs | 1× |  |
| `notebook` | Operation p95 | 52.4 µs | 53.3 µs | 54.6 µs | 63 µs | 1.04× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 40.5 µs | 41 µs | 39.3 µs | 39.8 µs | 0.971× |  |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 45.1 µs | 46.5 µs | 46.6 µs | 47.4 µs | 1.03× |  |
| `wire` | Operation p95 | 56.6 µs | 63.1 µs | 59.6 µs | 70.9 µs | 1.05× |  |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 528 µs | 544 µs | 304 µs | 314 µs | 0.577× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 33.1 µs | 33.7 µs | 48.6 µs | 48.9 µs | 1.47× | Yjs |
| `crdt` | Operation p95 | 42.9 µs | 45.5 µs | 67.7 µs | 73.9 µs | 1.58× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 22.1 µs | 22.3 µs | 89.2 µs | 90.2 µs | 4.03× | Yjs |
| `crdt` | Delivery p95 | 26.9 µs | 27.5 µs | 115 µs | 128 µs | 4.29× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 60.6 µs | 60.8 µs | 78.4 µs | 78.7 µs | 1.29× | Yjs |
| `notebook` | Operation p95 | 76.5 µs | 78 µs | 98 µs | 99.9 µs | 1.28× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 32 µs | 32 µs | 80.2 µs | 80.3 µs | 2.51× | Yjs |
| `notebook` | Delivery p95 | 41.3 µs | 43.1 µs | 99.8 µs | 103 µs | 2.41× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 72.5 µs | 72.8 µs | 83.9 µs | 84.7 µs | 1.16× | Yjs |
| `wire` | Operation p95 | 92.4 µs | 93.1 µs | 104 µs | 113 µs | 1.13× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 546 µs | 551 µs | 381 µs | 382 µs | 0.697× | Loro |
| `wire` | Delivery p95 | 596 µs | 620 µs | 412 µs | 455 µs | 0.692× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 9.51 µs | 11 µs | 9.51 µs | 9.63 µs | 1× |  |
| `crdt` | Operation p95 | 12.3 µs | 21 µs | 11.6 µs | 11.9 µs | 0.946× |  |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 13.6 µs | 14.4 µs | 48.4 µs | 48.7 µs | 3.55× | Yjs |
| `crdt` | Delivery p95 | 15.4 µs | 31.9 µs | 63.3 µs | 69.1 µs | 4.12× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 8.94 µs | 9.04 µs | 26 µs | 26.4 µs | 2.91× | Yjs |
| `notebook` | Operation p95 | 10.9 µs | 11.1 µs | 36.5 µs | 37.2 µs | 3.35× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 14.6 µs | 14.8 µs | 28.5 µs | 28.7 µs | 1.95× | Yjs |
| `notebook` | Delivery p95 | 18 µs | 24.3 µs | 36.5 µs | 38.3 µs | 2.03× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 18 µs | 18.3 µs | 35.5 µs | 35.8 µs | 1.98× | Yjs |
| `wire` | Operation p95 | 20.9 µs | 22.2 µs | 45.8 µs | 48.7 µs | 2.19× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 999 µs | 1.01 ms | 296 µs | 299 µs | 0.297× | Loro |
| `wire` | Delivery p95 | 1.13 ms | 1.15 ms | 336 µs | 346 µs | 0.296× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 62 µs | 62.1 µs | 9.7 µs | 9.78 µs | 0.156× | Loro |
| `crdt` | Operation p95 | 78.9 µs | 128 µs | 12 µs | 12.6 µs | 0.152× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 24.3 µs | 24.5 µs | 63.2 µs | 63.4 µs | 2.6× | Yjs |
| `crdt` | Delivery p95 | 31.5 µs | 52.3 µs | 85.4 µs | 86.5 µs | 2.71× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 143 µs | 145 µs | 20 µs | 20.2 µs | 0.14× | Loro |
| `notebook` | Operation p95 | 166 µs | 169 µs | 26.3 µs | 26.8 µs | 0.159× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 41.1 µs | 41.3 µs | 29.4 µs | 29.5 µs | 0.716× | Loro |
| `notebook` | Delivery p95 | 53.8 µs | 59.1 µs | 40.8 µs | 45.3 µs | 0.758× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 162 µs | 163 µs | 29.3 µs | 29.4 µs | 0.181× | Loro |
| `wire` | Operation p95 | 188 µs | 191 µs | 33.7 µs | 35.9 µs | 0.179× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 784 µs | 787 µs | 293 µs | 294 µs | 0.374× | Loro |
| `wire` | Delivery p95 | 882 µs | 883 µs | 322 µs | 326 µs | 0.365× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.63 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 129 ms | 129 ms | 25 ms | 25.5 ms | 0.194× | Loro |
| `crdt` | Operation p50 | 58 µs | 58.2 µs | 8.3 µs | 8.52 µs | 0.143× | Loro |
| `crdt` | Operation p95 | 83.7 µs | 84.1 µs | 11.2 µs | 11.5 µs | 0.134× | Loro |
| `crdt` | Delivery p50 | 69.8 µs | 70.4 µs | 15.4 µs | 15.5 µs | 0.221× | Loro |
| `crdt` | Delivery p95 | 121 µs | 122 µs | 19.2 µs | 19.9 µs | 0.159× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 139 ms | 140 ms | 32.7 ms | 32.9 ms | 0.235× | Loro |
| `notebook` | Operation p50 | 65.5 µs | 65.8 µs | 14.4 µs | 14.6 µs | 0.22× | Loro |
| `notebook` | Operation p95 | 91 µs | 91.7 µs | 18.3 µs | 18.4 µs | 0.201× | Loro |
| `notebook` | Delivery p50 | 73.4 µs | 73.7 µs | 16.7 µs | 16.9 µs | 0.227× | Loro |
| `notebook` | Delivery p95 | 125 µs | 125 µs | 20.3 µs | 20.7 µs | 0.162× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 596 ms | 597 ms | 288 ms | 301 ms | 0.483× | Loro |
| `wire` | Operation p50 | 80.2 µs | 80.7 µs | 25.6 µs | 25.7 µs | 0.319× | Loro |
| `wire` | Operation p95 | 106 µs | 108 µs | 28.7 µs | 31.6 µs | 0.27× | Loro |
| `wire` | Delivery p50 | 516 µs | 517 µs | 255 µs | 257 µs | 0.494× | Loro |
| `wire` | Delivery p95 | 579 µs | 580 µs | 287 µs | 376 µs | 0.496× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 20 ms | 20.1 ms | 2.57 ms | 2.62 ms | 0.129× | Loro |
| `crdt` | Delivery p50 | 88.3 µs | 94.7 µs | 80.8 µs | 92.4 µs | 0.916× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 23.4 ms | 23.9 ms | 5.29 ms | 5.33 ms | 0.226× | Loro |
| `notebook` | Delivery p50 | 107 µs | 187 µs | 84.8 µs | 98.1 µs | 0.795× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 25 ms | 25.3 ms | 5.9 ms | 6.03 ms | 0.236× | Loro |
| `wire` | Delivery p50 | 793 µs | 828 µs | 392 µs | 452 µs | 0.495× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 8.97 s | 8.98 s | 258 ms | 258 ms | 0.0288× | Loro |
| `crdt` | Operation p50 | 315 µs | 316 µs | 8.59 µs | 8.68 µs | 0.0272× | Loro |
| `crdt` | Operation p95 | 570 µs | 571 µs | 11.2 µs | 11.3 µs | 0.0197× | Loro |
| `crdt` | Delivery p50 | 582 µs | 583 µs | 16.1 µs | 16.2 µs | 0.0277× | Loro |
| `crdt` | Delivery p95 | 1.09 ms | 1.09 ms | 19.5 µs | 19.6 µs | 0.0179× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 9.11 s | 9.12 s | 323 ms | 325 ms | 0.0355× | Loro |
| `notebook` | Operation p50 | 324 µs | 325 µs | 13.9 µs | 14 µs | 0.0429× | Loro |
| `notebook` | Operation p95 | 579 µs | 580 µs | 17.6 µs | 17.7 µs | 0.0304× | Loro |
| `notebook` | Delivery p50 | 587 µs | 589 µs | 17.1 µs | 17.2 µs | 0.0292× | Loro |
| `notebook` | Delivery p95 | 1.09 ms | 1.1 ms | 20.6 µs | 20.6 µs | 0.0188× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 14 s | 14 s | 2.87 s | 2.87 s | 0.205× | Loro |
| `wire` | Operation p50 | 340 µs | 341 µs | 25.5 µs | 25.6 µs | 0.0749× | Loro |
| `wire` | Operation p95 | 595 µs | 596 µs | 29.5 µs | 31.1 µs | 0.0496× | Loro |
| `wire` | Delivery p50 | 1.06 ms | 1.06 ms | 254 µs | 255 µs | 0.239× | Loro |
| `wire` | Delivery p95 | 1.58 ms | 1.58 ms | 282 µs | 282 µs | 0.179× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 210 ms | 211 ms | 24.5 ms | 24.9 ms | 0.117× | Loro |
| `crdt` | Delivery p50 | 615 µs | 630 µs | 73.3 µs | 75.1 µs | 0.119× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 244 ms | 246 ms | 49.3 ms | 50.1 ms | 0.202× | Loro |
| `notebook` | Delivery p50 | 621 µs | 628 µs | 75.4 µs | 76.2 µs | 0.121× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 267 ms | 268 ms | 55.5 ms | 56 ms | 0.208× | Loro |
| `wire` | Delivery p50 | 1.22 ms | 1.37 ms | 369 µs | 394 µs | 0.303× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.46 ms | 1.49 ms | 5.61 ms | 6.58 ms | 3.84× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.48 ms | 1.5 ms | 5.7 ms | 5.81 ms | 3.85× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 3.47 ms | 3.53 ms | 7.71 ms | 7.84 ms | 2.22× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.391× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.994× |  |
