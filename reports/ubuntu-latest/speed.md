# Speed, single consumer: ubuntu-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `74da74a`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `74da74a` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.19.0, loro-sync 2.0.0 |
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
| `crdt` | Load time | 2.1 ms | 2.2 ms | 2.86 ms | 2.93 ms | 1.36× | Yjs |
| `crdt` | Join time | 634 µs | 674 µs | 1.8 ms | 1.86 ms | 2.85× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 128 µs | 140 µs | 1.54 ms | 1.6 ms | 12.1× | Yjs |
| `crdt` | Decode time | 339 µs | 348 µs | 152 µs | 163 µs | 0.449× | Loro |
| `notebook` | Load time | 4.59 ms | 6.45 ms | 4.81 ms | 4.93 ms | 1.05× |  |
| `notebook` | Join time | 1.17 ms | 1.25 ms | 2.54 ms | 2.57 ms | 2.16× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 198 µs | 208 µs | 2.07 ms | 2.12 ms | 10.5× | Yjs |
| `notebook` | Decode time | 725 µs | 781 µs | 192 µs | 200 µs | 0.265× | Loro |
| `wire` | Load time | 4.62 ms | 4.69 ms | 4.91 ms | 5.08 ms | 1.06× |  |
| `wire` | Join time | 2.57 ms | 2.67 ms | 4.03 ms | 4.13 ms | 1.57× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 187 µs | 193 µs | 2.17 ms | 2.24 ms | 11.6× | Yjs |
| `wire` | Decode time | 728 µs | 735 µs | 161 µs | 170 µs | 0.221× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 25.5 ms | 25.9 ms | 29.5 ms | 30.3 ms | 1.16× | Yjs |
| `crdt` | Join time | 6.21 ms | 6.64 ms | 19.2 ms | 19.7 ms | 3.1× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.49 ms | 1.53 ms | 17.4 ms | 17.9 ms | 11.7× | Yjs |
| `crdt` | Decode time | 3.39 ms | 3.45 ms | 1.04 ms | 1.11 ms | 0.308× | Loro |
| `crdt` | Peak memory | 123 MiB | 123 MiB | 192 MiB | 192 MiB | 1.56× | Yjs |
| `notebook` | Load time | 47.5 ms | 50.2 ms | 55.4 ms | 56.2 ms | 1.17× | Yjs |
| `notebook` | Join time | 11.3 ms | 11.8 ms | 25.8 ms | 28.3 ms | 2.27× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 2.55 ms | 2.6 ms | 26.9 ms | 30.8 ms | 10.5× | Yjs |
| `notebook` | Decode time | 8.08 ms | 8.32 ms | 1.19 ms | 1.25 ms | 0.147× | Loro |
| `notebook` | Peak memory | 195 MiB | 195 MiB | 251 MiB | 251 MiB | 1.29× | Yjs |
| `wire` | Load time | 46.6 ms | 47.5 ms | 56.8 ms | 58.6 ms | 1.22× | Yjs |
| `wire` | Join time | 13.8 ms | 14.5 ms | 28.9 ms | 31.9 ms | 2.09× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 2.21 ms | 2.35 ms | 26.7 ms | 31.1 ms | 12.1× | Yjs |
| `wire` | Decode time | 7.23 ms | 7.54 ms | 1.12 ms | 1.2 ms | 0.154× | Loro |
| `wire` | Peak memory | 210 MiB | 210 MiB | 221 MiB | 221 MiB | 1.05× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 11.9 µs | 12 µs | 3.29 µs | 3.31 µs | 0.277× | Loro |
| `crdt` | Operation p95 | 13.4 µs | 13.6 µs | 3.54 µs | 3.55 µs | 0.264× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 9.91 µs | 10 µs | 12.1 µs | 12.5 µs | 1.22× | Yjs |
| `crdt` | Delivery p95 | 11.7 µs | 11.9 µs | 16.2 µs | 16.4 µs | 1.38× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 12.5 µs | 12.7 µs | 4.28 µs | 4.28 µs | 0.343× | Loro |
| `notebook` | Operation p95 | 15.1 µs | 15.5 µs | 4.72 µs | 4.8 µs | 0.313× | Loro |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11 µs | 11.1 µs | 12.9 µs | 13 µs | 1.18× | Yjs |
| `notebook` | Delivery p95 | 13.7 µs | 14 µs | 16.7 µs | 16.8 µs | 1.22× | Yjs |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 16.1 µs | 16.7 µs | 6.43 µs | 6.45 µs | 0.4× | Loro |
| `wire` | Operation p95 | 19.7 µs | 20.7 µs | 9.26 µs | 9.59 µs | 0.471× | Loro |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 277 µs | 282 µs | 127 µs | 127 µs | 0.458× | Loro |
| `wire` | Delivery p95 | 325 µs | 329 µs | 151 µs | 155 µs | 0.465× | Loro |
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
| `crdt` | Measured time | 7.24 ms | 7.4 ms | 2.02 ms | 2.04 ms | 0.279× | Loro |
| `crdt` | Operation p50 | 131 µs | 133 µs | 28.8 µs | 29 µs | 0.22× | Loro |
| `crdt` | Operation p95 | 145 µs | 148 µs | 38.9 µs | 40.8 µs | 0.269× | Loro |
| `crdt` | Delivery p50 | 11.9 µs | 12.1 µs | 9.26 µs | 9.42 µs | 0.781× | Loro |
| `crdt` | Delivery p95 | 14.4 µs | 15 µs | 13.2 µs | 14 µs | 0.917× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 7.35 ms | 7.48 ms | 2.76 ms | 2.79 ms | 0.376× | Loro |
| `notebook` | Operation p50 | 131 µs | 132 µs | 43.5 µs | 43.7 µs | 0.331× | Loro |
| `notebook` | Operation p95 | 144 µs | 164 µs | 54.5 µs | 56.6 µs | 0.38× | Loro |
| `notebook` | Delivery p50 | 13.2 µs | 13.5 µs | 9.5 µs | 9.65 µs | 0.72× | Loro |
| `notebook` | Delivery p95 | 16.7 µs | 20.1 µs | 13.1 µs | 19.6 µs | 0.782× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 21.7 ms | 22 ms | 9.42 ms | 9.58 ms | 0.434× | Loro |
| `wire` | Operation p50 | 138 µs | 140 µs | 46.9 µs | 48.1 µs | 0.339× | Loro |
| `wire` | Operation p95 | 168 µs | 177 µs | 62.7 µs | 65.1 µs | 0.373× | Loro |
| `wire` | Delivery p50 | 289 µs | 290 µs | 132 µs | 133 µs | 0.457× | Loro |
| `wire` | Delivery p95 | 334 µs | 358 µs | 173 µs | 181 µs | 0.519× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 32.1 µs | 34 µs | 26.1 µs | 26.9 µs | 0.815× | Loro |
| `crdt` | Operation p95 | 37.4 µs | 40.7 µs | 33.2 µs | 46.8 µs | 0.888× |  |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 32.1 µs | 33.1 µs | 26.9 µs | 27.3 µs | 0.84× | Loro |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 34.1 µs | 34.6 µs | 29.7 µs | 30.2 µs | 0.87× | Loro |
| `notebook` | Operation p95 | 40.9 µs | 43.1 µs | 37.7 µs | 61.1 µs | 0.923× |  |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 33.2 µs | 33.6 µs | 27.7 µs | 28.2 µs | 0.836× | Loro |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 36.8 µs | 37.9 µs | 39.4 µs | 41.8 µs | 1.07× |  |
| `wire` | Operation p95 | 42.5 µs | 47.5 µs | 49.2 µs | 73.3 µs | 1.16× |  |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 369 µs | 377 µs | 198 µs | 213 µs | 0.537× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 20.1 µs | 20.2 µs | 21.2 µs | 21.4 µs | 1.06× |  |
| `crdt` | Operation p95 | 26.5 µs | 26.7 µs | 34.6 µs | 34.7 µs | 1.3× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 13.8 µs | 14 µs | 35.9 µs | 36.1 µs | 2.6× | Yjs |
| `crdt` | Delivery p95 | 17.4 µs | 18.5 µs | 55.2 µs | 57.1 µs | 3.17× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 38.2 µs | 38.5 µs | 39 µs | 39.4 µs | 1.02× |  |
| `notebook` | Operation p95 | 48 µs | 50.7 µs | 57.9 µs | 61.6 µs | 1.2× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 21.1 µs | 21.3 µs | 38.4 µs | 38.7 µs | 1.82× | Yjs |
| `notebook` | Delivery p95 | 27.5 µs | 29.1 µs | 58.4 µs | 64.2 µs | 2.13× | Yjs |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 59.3 µs | 59.7 µs | 64.3 µs | 65.4 µs | 1.08× |  |
| `wire` | Operation p95 | 78.4 µs | 92.2 µs | 87.7 µs | 93.6 µs | 1.12× |  |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 371 µs | 376 µs | 223 µs | 226 µs | 0.601× | Loro |
| `wire` | Delivery p95 | 460 µs | 487 µs | 292 µs | 299 µs | 0.635× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 7.43 µs | 8 µs | 4.05 µs | 4.05 µs | 0.545× | Loro |
| `crdt` | Operation p95 | 9.11 µs | 12.1 µs | 5.85 µs | 6.12 µs | 0.642× | Loro |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 11.9 µs | 12.2 µs | 21.9 µs | 22.1 µs | 1.84× | Yjs |
| `crdt` | Delivery p95 | 13.6 µs | 18.8 µs | 28.5 µs | 32.4 µs | 2.09× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 7.3 µs | 7.37 µs | 17.4 µs | 23.1 µs | 2.38× | Yjs |
| `notebook` | Operation p95 | 9.06 µs | 9.42 µs | 25 µs | 71.3 µs | 2.76× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 13.3 µs | 13.8 µs | 15.7 µs | 21.4 µs | 1.18× | Yjs |
| `notebook` | Delivery p95 | 15.9 µs | 16.1 µs | 21.3 µs | 75.3 µs | 1.34× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 17.9 µs | 18.7 µs | 23 µs | 23.1 µs | 1.29× | Yjs |
| `wire` | Operation p95 | 23.4 µs | 31.8 µs | 35 µs | 36.6 µs | 1.5× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 759 µs | 792 µs | 146 µs | 147 µs | 0.192× | Loro |
| `wire` | Delivery p95 | 886 µs | 922 µs | 204 µs | 219 µs | 0.23× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.63 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 39.5 µs | 41 µs | 3.37 µs | 3.42 µs | 0.0855× | Loro |
| `crdt` | Operation p95 | 50.9 µs | 53.9 µs | 5.3 µs | 5.48 µs | 0.104× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 16.4 µs | 17 µs | 26.8 µs | 27.3 µs | 1.63× | Yjs |
| `crdt` | Delivery p95 | 20.1 µs | 28.6 µs | 34.8 µs | 35.4 µs | 1.73× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 95.1 µs | 96.1 µs | 10.5 µs | 10.6 µs | 0.111× | Loro |
| `notebook` | Operation p95 | 112 µs | 122 µs | 13.3 µs | 14.8 µs | 0.119× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 27.8 µs | 28.1 µs | 14.8 µs | 14.9 µs | 0.532× | Loro |
| `notebook` | Delivery p95 | 35.2 µs | 40.7 µs | 18.6 µs | 20.3 µs | 0.529× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 137 µs | 143 µs | 15.8 µs | 16.3 µs | 0.115× | Loro |
| `wire` | Operation p95 | 167 µs | 200 µs | 23.7 µs | 26.6 µs | 0.142× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 582 µs | 631 µs | 141 µs | 142 µs | 0.243× | Loro |
| `wire` | Delivery p95 | 731 µs | 804 µs | 183 µs | 195 µs | 0.25× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.63 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 117 ms | 121 ms | 14.2 ms | 14.4 ms | 0.121× | Loro |
| `crdt` | Operation p50 | 50 µs | 52.6 µs | 4.11 µs | 4.13 µs | 0.0821× | Loro |
| `crdt` | Operation p95 | 76.3 µs | 76.9 µs | 7.22 µs | 7.36 µs | 0.0946× | Loro |
| `crdt` | Delivery p50 | 67.2 µs | 69.9 µs | 9.46 µs | 9.53 µs | 0.141× | Loro |
| `crdt` | Delivery p95 | 118 µs | 119 µs | 12.3 µs | 12.5 µs | 0.104× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 124 ms | 124 ms | 16.9 ms | 17.2 ms | 0.137× | Loro |
| `notebook` | Operation p50 | 54.9 µs | 55.2 µs | 6.56 µs | 6.6 µs | 0.119× | Loro |
| `notebook` | Operation p95 | 81.2 µs | 81.6 µs | 11.6 µs | 12 µs | 0.143× | Loro |
| `notebook` | Delivery p50 | 68.5 µs | 68.8 µs | 9.4 µs | 9.5 µs | 0.137× | Loro |
| `notebook` | Delivery p95 | 119 µs | 121 µs | 12.7 µs | 12.9 µs | 0.107× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 411 ms | 420 ms | 147 ms | 160 ms | 0.356× | Loro |
| `wire` | Operation p50 | 65.7 µs | 66.3 µs | 11.7 µs | 11.9 µs | 0.178× | Loro |
| `wire` | Operation p95 | 92.9 µs | 96.2 µs | 16.4 µs | 25.4 µs | 0.176× | Loro |
| `wire` | Delivery p50 | 344 µs | 349 µs | 129 µs | 131 µs | 0.375× | Loro |
| `wire` | Delivery p95 | 413 µs | 423 µs | 154 µs | 195 µs | 0.373× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 16.8 ms | 17.5 ms | 2.12 ms | 2.18 ms | 0.127× | Loro |
| `crdt` | Delivery p50 | 91.9 µs | 92.6 µs | 66 µs | 73 µs | 0.718× | Loro |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 19.9 ms | 20 ms | 4.24 ms | 4.31 ms | 0.213× | Loro |
| `notebook` | Delivery p50 | 102 µs | 124 µs | 69.6 µs | 72.6 µs | 0.683× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 21.1 ms | 22 ms | 4.91 ms | 5.01 ms | 0.233× | Loro |
| `wire` | Delivery p50 | 622 µs | 702 µs | 334 µs | 366 µs | 0.538× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 8.95 s | 8.98 s | 143 ms | 143 ms | 0.016× | Loro |
| `crdt` | Operation p50 | 310 µs | 310 µs | 4.18 µs | 4.21 µs | 0.0135× | Loro |
| `crdt` | Operation p95 | 571 µs | 573 µs | 7.19 µs | 7.37 µs | 0.0126× | Loro |
| `crdt` | Delivery p50 | 583 µs | 584 µs | 9.43 µs | 9.45 µs | 0.0162× | Loro |
| `crdt` | Delivery p95 | 1.1 ms | 1.1 ms | 12.5 µs | 12.6 µs | 0.0114× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 9 s | 9.05 s | 170 ms | 172 ms | 0.0189× | Loro |
| `notebook` | Operation p50 | 315 µs | 317 µs | 6.56 µs | 6.62 µs | 0.0208× | Loro |
| `notebook` | Operation p95 | 578 µs | 581 µs | 11.6 µs | 12 µs | 0.0201× | Loro |
| `notebook` | Delivery p50 | 584 µs | 587 µs | 9.55 µs | 9.62 µs | 0.0163× | Loro |
| `notebook` | Delivery p95 | 1.1 ms | 1.11 ms | 12.9 µs | 13.1 µs | 0.0117× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 12.3 s | 12.3 s | 1.49 s | 1.51 s | 0.121× | Loro |
| `wire` | Operation p50 | 325 µs | 327 µs | 12.8 µs | 13 µs | 0.0393× | Loro |
| `wire` | Operation p95 | 588 µs | 593 µs | 19.3 µs | 19.8 µs | 0.0329× | Loro |
| `wire` | Delivery p50 | 905 µs | 908 µs | 131 µs | 132 µs | 0.145× | Loro |
| `wire` | Delivery p95 | 1.47 ms | 1.48 ms | 160 µs | 163 µs | 0.109× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 186 ms | 188 ms | 19.4 ms | 20.8 ms | 0.104× | Loro |
| `crdt` | Delivery p50 | 628 µs | 669 µs | 61.7 µs | 66.8 µs | 0.0982× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 211 ms | 219 ms | 41.3 ms | 43.8 ms | 0.195× | Loro |
| `notebook` | Delivery p50 | 632 µs | 662 µs | 70.1 µs | 76.2 µs | 0.111× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 225 ms | 229 ms | 46.7 ms | 47.6 ms | 0.208× | Loro |
| `wire` | Delivery p50 | 1.15 ms | 1.19 ms | 338 µs | 365 µs | 0.295× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.34 ms | 1.57 ms | 5.05 ms | 7.04 ms | 3.77× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.36 ms | 1.36 ms | 5.17 ms | 5.21 ms | 3.8× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 3.25 ms | 3.26 ms | 7.02 ms | 7.24 ms | 2.16× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.391× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.994× |  |
