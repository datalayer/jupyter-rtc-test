# Speed, single consumer: ubuntu-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `bf68664`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `bf68664` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 5 min 20 s |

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
| `crdt` | Load time | 2.92 ms | 2.97 ms | 2.17 ms | 2.32 ms | 1.35× | Yjs |
| `crdt` | Join time | 1.89 ms | 1.94 ms | 655 µs | 696 µs | 2.88× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.74 ms | 1.75 ms | 149 µs | 180 µs | 11.6× | Yjs |
| `crdt` | Decode time | 164 µs | 168 µs | 388 µs | 414 µs | 0.422× | Loro |
| `notebook` | Load time | 5.14 ms | 5.24 ms | 4.83 ms | 4.85 ms | 1.06× |  |
| `notebook` | Join time | 2.68 ms | 2.77 ms | 1.17 ms | 1.23 ms | 2.29× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 2.46 ms | 2.52 ms | 208 µs | 226 µs | 11.8× | Yjs |
| `notebook` | Decode time | 197 µs | 219 µs | 803 µs | 856 µs | 0.245× | Loro |
| `wire` | Load time | 5.24 ms | 5.29 ms | 4.78 ms | 4.9 ms | 1.1× |  |
| `wire` | Join time | 4.35 ms | 4.38 ms | 2.59 ms | 2.82 ms | 1.68× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 2.55 ms | 2.56 ms | 234 µs | 351 µs | 10.9× | Yjs |
| `wire` | Decode time | 171 µs | 198 µs | 794 µs | 844 µs | 0.216× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 30.4 ms | 32.2 ms | 26.1 ms | 26.3 ms | 1.16× | Yjs |
| `crdt` | Join time | 23.5 ms | 23.9 ms | 6.26 ms | 6.34 ms | 3.76× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 19.2 ms | 19.2 ms | 1.52 ms | 1.6 ms | 12.6× | Yjs |
| `crdt` | Decode time | 1.11 ms | 1.24 ms | 3.36 ms | 3.71 ms | 0.329× | Loro |
| `crdt` | Peak memory | 194 MiB | 194 MiB | 124 MiB | 124 MiB | 1.56× | Yjs |
| `notebook` | Load time | 56.8 ms | 58.2 ms | 49.7 ms | 49.9 ms | 1.14× | Yjs |
| `notebook` | Join time | 33.4 ms | 34.5 ms | 11.7 ms | 11.9 ms | 2.86× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 31.6 ms | 31.9 ms | 2.36 ms | 2.47 ms | 13.4× | Yjs |
| `notebook` | Decode time | 1.19 ms | 1.21 ms | 7.75 ms | 7.98 ms | 0.154× | Loro |
| `notebook` | Peak memory | 253 MiB | 253 MiB | 197 MiB | 197 MiB | 1.28× | Yjs |
| `wire` | Load time | 55.7 ms | 57.7 ms | 50.8 ms | 50.9 ms | 1.1× |  |
| `wire` | Join time | 34.8 ms | 35.3 ms | 14.7 ms | 15.4 ms | 2.36× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 32.7 ms | 33 ms | 2.04 ms | 2.05 ms | 16× | Yjs |
| `wire` | Decode time | 1.18 ms | 1.22 ms | 7.32 ms | 7.63 ms | 0.161× | Loro |
| `wire` | Peak memory | 223 MiB | 223 MiB | 211 MiB | 211 MiB | 1.06× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.39 µs | 3.46 µs | 12.9 µs | 12.9 µs | 0.263× | Loro |
| `crdt` | Operation p95 | 3.71 µs | 3.74 µs | 14.4 µs | 14.6 µs | 0.258× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 13.8 µs | 13.9 µs | 11.5 µs | 11.6 µs | 1.2× | Yjs |
| `crdt` | Delivery p95 | 17.8 µs | 17.8 µs | 13.5 µs | 14 µs | 1.31× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 4.23 µs | 4.25 µs | 13.4 µs | 13.4 µs | 0.316× | Loro |
| `notebook` | Operation p95 | 4.81 µs | 5.16 µs | 15.9 µs | 16 µs | 0.303× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 13.8 µs | 13.8 µs | 12.7 µs | 12.8 µs | 1.08× |  |
| `notebook` | Delivery p95 | 17.9 µs | 18 µs | 15.7 µs | 16.1 µs | 1.14× | Yjs |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 6.86 µs | 6.94 µs | 16.3 µs | 16.4 µs | 0.421× | Loro |
| `wire` | Operation p95 | 9.88 µs | 10.1 µs | 19.9 µs | 20.2 µs | 0.497× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 142 µs | 143 µs | 268 µs | 269 µs | 0.531× | Loro |
| `wire` | Delivery p95 | 168 µs | 173 µs | 300 µs | 302 µs | 0.56× | Loro |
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
| `crdt` | Measured time | 2.25 ms | 2.49 ms | 7.86 ms | 7.92 ms | 0.286× | Loro |
| `crdt` | Operation p50 | 31.2 µs | 31.6 µs | 140 µs | 141 µs | 0.222× | Loro |
| `crdt` | Operation p95 | 42.9 µs | 58.4 µs | 154 µs | 166 µs | 0.279× | Loro |
| `crdt` | Delivery p50 | 10.8 µs | 11.2 µs | 13.7 µs | 13.8 µs | 0.784× | Loro |
| `crdt` | Delivery p95 | 16 µs | 27.1 µs | 17.8 µs | 19.4 µs | 0.9× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.84 ms | 2.86 ms | 7.91 ms | 8.08 ms | 0.359× | Loro |
| `notebook` | Operation p50 | 42.6 µs | 43.1 µs | 139 µs | 141 µs | 0.306× | Loro |
| `notebook` | Operation p95 | 56.3 µs | 59.1 µs | 156 µs | 176 µs | 0.361× | Loro |
| `notebook` | Delivery p50 | 10.8 µs | 11.1 µs | 15.1 µs | 15.3 µs | 0.716× | Loro |
| `notebook` | Delivery p95 | 15.1 µs | 15.9 µs | 21 µs | 23.2 µs | 0.721× | Loro |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 10.6 ms | 10.6 ms | 21.8 ms | 22.1 ms | 0.484× | Loro |
| `wire` | Operation p50 | 47.5 µs | 48.3 µs | 147 µs | 147 µs | 0.323× | Loro |
| `wire` | Operation p95 | 64.5 µs | 73.6 µs | 167 µs | 182 µs | 0.386× | Loro |
| `wire` | Delivery p50 | 150 µs | 150 µs | 282 µs | 286 µs | 0.529× | Loro |
| `wire` | Delivery p95 | 207 µs | 215 µs | 319 µs | 359 µs | 0.65× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 27.7 µs | 28.7 µs | 27.9 µs | 28.6 µs | 0.991× |  |
| `crdt` | Operation p95 | 38.4 µs | 46.5 µs | 33.6 µs | 38.8 µs | 1.14× |  |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 31.5 µs | 32.7 µs | 35.7 µs | 36.8 µs | 0.881× | Loro |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 30 µs | 33.5 µs | 29.6 µs | 31.3 µs | 1.01× |  |
| `notebook` | Operation p95 | 50.8 µs | 72.9 µs | 38.8 µs | 46.6 µs | 1.31× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 30.9 µs | 32.8 µs | 37.5 µs | 40.7 µs | 0.822× | Loro |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 39.6 µs | 40 µs | 32.6 µs | 33.9 µs | 1.21× | Yjs |
| `wire` | Operation p95 | 51.5 µs | 58.8 µs | 37.1 µs | 58.3 µs | 1.39× |  |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 208 µs | 215 µs | 373 µs | 377 µs | 0.556× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 23.5 µs | 23.9 µs | 22.3 µs | 22.6 µs | 1.05× |  |
| `crdt` | Operation p95 | 37.3 µs | 41.5 µs | 30.5 µs | 31.9 µs | 1.22× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 40.3 µs | 41 µs | 15.4 µs | 15.6 µs | 2.61× | Yjs |
| `crdt` | Delivery p95 | 62.3 µs | 64.5 µs | 18.7 µs | 20 µs | 3.33× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 43.5 µs | 43.8 µs | 41.8 µs | 41.9 µs | 1.04× |  |
| `notebook` | Operation p95 | 65.1 µs | 66 µs | 52.3 µs | 59.4 µs | 1.24× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 42.8 µs | 43.3 µs | 22.7 µs | 23 µs | 1.88× | Yjs |
| `notebook` | Delivery p95 | 64.2 µs | 64.9 µs | 28.9 µs | 33.7 µs | 2.22× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 75.9 µs | 76 µs | 63.3 µs | 64.3 µs | 1.2× | Yjs |
| `wire` | Operation p95 | 101 µs | 102 µs | 84.2 µs | 88.1 µs | 1.19× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 257 µs | 259 µs | 336 µs | 340 µs | 0.763× | Loro |
| `wire` | Delivery p95 | 313 µs | 319 µs | 401 µs | 412 µs | 0.779× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 4.3 µs | 4.32 µs | 8.49 µs | 8.95 µs | 0.506× | Loro |
| `crdt` | Operation p95 | 6.37 µs | 6.54 µs | 10.1 µs | 11.3 µs | 0.627× | Loro |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 24.3 µs | 24.3 µs | 14.3 µs | 14.6 µs | 1.7× | Yjs |
| `crdt` | Delivery p95 | 30.3 µs | 32.6 µs | 16.3 µs | 20.6 µs | 1.86× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 7.01 µs | 7.17 µs | 8.09 µs | 8.21 µs | 0.867× | Loro |
| `notebook` | Operation p95 | 10.3 µs | 11.9 µs | 10.1 µs | 10.3 µs | 1.02× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 17.3 µs | 17.4 µs | 14.8 µs | 14.8 µs | 1.17× | Yjs |
| `notebook` | Delivery p95 | 23 µs | 27.5 µs | 18.1 µs | 19.8 µs | 1.27× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 13.4 µs | 13.5 µs | 14.7 µs | 15.6 µs | 0.912× |  |
| `wire` | Operation p95 | 22.3 µs | 25.2 µs | 18.9 µs | 25.4 µs | 1.18× |  |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 162 µs | 163 µs | 370 µs | 391 µs | 0.439× | Loro |
| `wire` | Delivery p95 | 213 µs | 232 µs | 427 µs | 474 µs | 0.498× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.61 µs | 3.64 µs | 41.7 µs | 41.8 µs | 0.0865× | Loro |
| `crdt` | Operation p95 | 5.91 µs | 6.36 µs | 53.5 µs | 64 µs | 0.11× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 29.2 µs | 29.2 µs | 18.1 µs | 18.3 µs | 1.61× | Yjs |
| `crdt` | Delivery p95 | 39.3 µs | 41.7 µs | 20.9 µs | 29.8 µs | 1.88× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 7.04 µs | 7.13 µs | 101 µs | 102 µs | 0.0699× | Loro |
| `notebook` | Operation p95 | 10 µs | 10.6 µs | 120 µs | 124 µs | 0.0836× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 15.9 µs | 16 µs | 30.5 µs | 30.8 µs | 0.522× | Loro |
| `notebook` | Delivery p95 | 19.6 µs | 21.6 µs | 39.4 µs | 43.5 µs | 0.497× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 13.2 µs | 13.3 µs | 136 µs | 138 µs | 0.0972× | Loro |
| `wire` | Operation p95 | 19.1 µs | 21.7 µs | 164 µs | 166 µs | 0.116× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 157 µs | 159 µs | 396 µs | 403 µs | 0.397× | Loro |
| `wire` | Delivery p95 | 192 µs | 228 µs | 466 µs | 473 µs | 0.413× | Loro |
| `wire` | Document growth | 2.63 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 15.4 ms | 15.6 ms | 125 ms | 132 ms | 0.123× | Loro |
| `crdt` | Operation p50 | 4.37 µs | 4.45 µs | 53.4 µs | 55.7 µs | 0.0817× | Loro |
| `crdt` | Operation p95 | 7.71 µs | 8.36 µs | 81.4 µs | 87.1 µs | 0.0946× | Loro |
| `crdt` | Delivery p50 | 10.2 µs | 10.3 µs | 71.7 µs | 74.5 µs | 0.142× | Loro |
| `crdt` | Delivery p95 | 13.6 µs | 13.9 µs | 127 µs | 129 µs | 0.107× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 18.4 ms | 18.6 ms | 133 ms | 133 ms | 0.139× | Loro |
| `notebook` | Operation p50 | 6.73 µs | 6.75 µs | 58.7 µs | 59.2 µs | 0.115× | Loro |
| `notebook` | Operation p95 | 12.6 µs | 12.7 µs | 86.6 µs | 87.1 µs | 0.145× | Loro |
| `notebook` | Delivery p50 | 10.4 µs | 10.5 µs | 73.4 µs | 73.8 µs | 0.142× | Loro |
| `notebook` | Delivery p95 | 14 µs | 14.2 µs | 129 µs | 129 µs | 0.109× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 160 ms | 164 ms | 406 ms | 407 ms | 0.394× | Loro |
| `wire` | Operation p50 | 12.5 µs | 12.5 µs | 69.6 µs | 70.4 µs | 0.179× | Loro |
| `wire` | Operation p95 | 17.5 µs | 21.4 µs | 98.3 µs | 99.5 µs | 0.178× | Loro |
| `wire` | Delivery p50 | 141 µs | 142 µs | 333 µs | 335 µs | 0.423× | Loro |
| `wire` | Delivery p95 | 166 µs | 184 µs | 400 µs | 408 µs | 0.415× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.28 ms | 2.3 ms | 18.2 ms | 18.7 ms | 0.125× | Loro |
| `crdt` | Delivery p50 | 74.5 µs | 81.2 µs | 102 µs | 107 µs | 0.73× | Loro |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.19 ms | 4.27 ms | 21.2 ms | 21.4 ms | 0.197× | Loro |
| `notebook` | Delivery p50 | 73.5 µs | 77.5 µs | 117 µs | 125 µs | 0.63× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 5.21 ms | 5.27 ms | 22.7 ms | 23.2 ms | 0.23× | Loro |
| `wire` | Delivery p50 | 433 µs | 476 µs | 768 µs | 813 µs | 0.564× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 154 ms | 154 ms | 9.53 s | 9.54 s | 0.0161× | Loro |
| `crdt` | Operation p50 | 4.46 µs | 4.49 µs | 332 µs | 334 µs | 0.0134× | Loro |
| `crdt` | Operation p95 | 7.75 µs | 7.83 µs | 609 µs | 609 µs | 0.0127× | Loro |
| `crdt` | Delivery p50 | 10.2 µs | 10.2 µs | 619 µs | 620 µs | 0.0165× | Loro |
| `crdt` | Delivery p95 | 13.6 µs | 13.7 µs | 1.17 ms | 1.17 ms | 0.0116× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 182 ms | 182 ms | 9.63 s | 9.65 s | 0.0188× | Loro |
| `notebook` | Operation p50 | 6.68 µs | 6.73 µs | 337 µs | 347 µs | 0.0198× | Loro |
| `notebook` | Operation p95 | 12.3 µs | 12.5 µs | 617 µs | 617 µs | 0.02× | Loro |
| `notebook` | Delivery p50 | 10.4 µs | 10.5 µs | 624 µs | 646 µs | 0.0167× | Loro |
| `notebook` | Delivery p95 | 14.2 µs | 14.3 µs | 1.18 ms | 1.18 ms | 0.012× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 1.66 s | 1.68 s | 12.8 s | 12.8 s | 0.13× | Loro |
| `wire` | Operation p50 | 13.8 µs | 13.9 µs | 348 µs | 349 µs | 0.0398× | Loro |
| `wire` | Operation p95 | 19.8 µs | 19.9 µs | 626 µs | 628 µs | 0.0315× | Loro |
| `wire` | Delivery p50 | 147 µs | 148 µs | 928 µs | 937 µs | 0.158× | Loro |
| `wire` | Delivery p95 | 174 µs | 176 µs | 1.52 ms | 1.52 ms | 0.114× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 21.3 ms | 21.6 ms | 199 ms | 201 ms | 0.107× | Loro |
| `crdt` | Delivery p50 | 69.6 µs | 70.2 µs | 682 µs | 688 µs | 0.102× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 39.5 ms | 39.9 ms | 229 ms | 233 ms | 0.172× | Loro |
| `notebook` | Delivery p50 | 69.9 µs | 70.5 µs | 690 µs | 696 µs | 0.101× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 46.8 ms | 47.6 ms | 245 ms | 249 ms | 0.191× | Loro |
| `wire` | Delivery p50 | 361 µs | 393 µs | 1.3 ms | 1.44 ms | 0.278× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 5.42 ms | 5.43 ms | 1.4 ms | 1.64 ms | 3.86× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 5.47 ms | 5.54 ms | 1.43 ms | 1.55 ms | 3.83× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 7.49 ms | 7.55 ms | 3.15 ms | 3.21 ms | 2.38× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.391× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.994× |  |
