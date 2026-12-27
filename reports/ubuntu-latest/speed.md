# Speed, single consumer: ubuntu-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `fe0a5f1`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-27, commit `fe0a5f1` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 3 min 3 s |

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
| `crdt` | Load time | 1.9 ms | 1.92 ms | 1.53 ms | 1.92 ms | 1.24× |  |
| `crdt` | Join time | 1.16 ms | 1.21 ms | 448 µs | 454 µs | 2.58× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 992 µs | 1.61 ms | 73 µs | 93.8 µs | 13.6× | Yjs |
| `crdt` | Decode time | 100 µs | 137 µs | 237 µs | 247 µs | 0.423× | Loro |
| `notebook` | Load time | 3.46 ms | 3.6 ms | 3.3 ms | 3.42 ms | 1.05× |  |
| `notebook` | Join time | 1.81 ms | 1.86 ms | 803 µs | 846 µs | 2.26× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.44 ms | 1.51 ms | 120 µs | 146 µs | 12× | Yjs |
| `notebook` | Decode time | 132 µs | 158 µs | 541 µs | 580 µs | 0.244× | Loro |
| `wire` | Load time | 3.41 ms | 3.45 ms | 3.25 ms | 3.28 ms | 1.05× |  |
| `wire` | Join time | 2.88 ms | 2.9 ms | 2.26 ms | 2.27 ms | 1.28× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 200 KiB | 200 KiB | 0.955× |  |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 1.5 ms | 1.62 ms | 143 µs | 158 µs | 10.5× | Yjs |
| `wire` | Decode time | 93.3 µs | 138 µs | 556 µs | 575 µs | 0.168× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 18.1 ms | 25.1 ms | 17.5 ms | 17.8 ms | 1.03× |  |
| `crdt` | Join time | 12.2 ms | 13.7 ms | 3.72 ms | 3.91 ms | 3.28× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 11.8 ms | 13.8 ms | 868 µs | 903 µs | 13.6× | Yjs |
| `crdt` | Decode time | 535 µs | 578 µs | 2.13 ms | 2.18 ms | 0.252× | Loro |
| `crdt` | Peak memory | 194 MiB | 194 MiB | 124 MiB | 124 MiB | 1.56× | Yjs |
| `notebook` | Load time | 35.1 ms | 48.5 ms | 30.9 ms | 31.1 ms | 1.14× | Yjs |
| `notebook` | Join time | 18.1 ms | 18.9 ms | 7.89 ms | 11.6 ms | 2.29× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 19.9 ms | 20.2 ms | 1.66 ms | 1.78 ms | 12× | Yjs |
| `notebook` | Decode time | 580 µs | 592 µs | 5.4 ms | 5.47 ms | 0.107× | Loro |
| `notebook` | Peak memory | 253 MiB | 253 MiB | 196 MiB | 196 MiB | 1.29× | Yjs |
| `wire` | Load time | 36.2 ms | 48.4 ms | 31 ms | 31.4 ms | 1.17× | Yjs |
| `wire` | Join time | 20.3 ms | 24.1 ms | 10 ms | 10.3 ms | 2.02× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 20.9 ms | 24.8 ms | 1.17 ms | 1.28 ms | 17.8× | Yjs |
| `wire` | Decode time | 606 µs | 618 µs | 5.3 ms | 5.39 ms | 0.114× | Loro |
| `wire` | Peak memory | 223 MiB | 223 MiB | 211 MiB | 211 MiB | 1.06× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.09 µs | 2.1 µs | 8.18 µs | 8.22 µs | 0.256× | Loro |
| `crdt` | Operation p95 | 2.16 µs | 2.18 µs | 8.58 µs | 11.8 µs | 0.252× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 7.64 µs | 7.73 µs | 6.41 µs | 6.42 µs | 1.19× | Yjs |
| `crdt` | Delivery p95 | 9.51 µs | 9.54 µs | 7.11 µs | 9.4 µs | 1.34× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 2.59 µs | 2.6 µs | 8.66 µs | 9.12 µs | 0.299× | Loro |
| `notebook` | Operation p95 | 2.71 µs | 2.73 µs | 10.2 µs | 10.9 µs | 0.264× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 7.79 µs | 7.93 µs | 7.24 µs | 7.56 µs | 1.08× |  |
| `notebook` | Delivery p95 | 9.77 µs | 9.95 µs | 9.1 µs | 9.66 µs | 1.07× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 4.22 µs | 4.25 µs | 11 µs | 11.1 µs | 0.385× | Loro |
| `wire` | Operation p95 | 4.87 µs | 5.24 µs | 12.2 µs | 14 µs | 0.397× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 98.2 µs | 98.3 µs | 183 µs | 183 µs | 0.537× | Loro |
| `wire` | Delivery p95 | 111 µs | 112 µs | 205 µs | 212 µs | 0.542× | Loro |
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
| `crdt` | Measured time | 1.41 ms | 1.42 ms | 5.11 ms | 5.13 ms | 0.275× | Loro |
| `crdt` | Operation p50 | 20.8 µs | 20.9 µs | 93.3 µs | 94.1 µs | 0.223× | Loro |
| `crdt` | Operation p95 | 23.4 µs | 28.8 µs | 100 µs | 116 µs | 0.233× | Loro |
| `crdt` | Delivery p50 | 5.99 µs | 6.03 µs | 7.1 µs | 7.29 µs | 0.844× | Loro |
| `crdt` | Delivery p95 | 8.05 µs | 8.21 µs | 8.09 µs | 8.37 µs | 0.995× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 1.78 ms | 1.8 ms | 5.15 ms | 5.21 ms | 0.345× | Loro |
| `notebook` | Operation p50 | 28.1 µs | 28.3 µs | 92.9 µs | 93.2 µs | 0.303× | Loro |
| `notebook` | Operation p95 | 33.6 µs | 34.8 µs | 107 µs | 114 µs | 0.313× | Loro |
| `notebook` | Delivery p50 | 6.06 µs | 6.14 µs | 7.99 µs | 8.03 µs | 0.758× | Loro |
| `notebook` | Delivery p95 | 8.17 µs | 8.24 µs | 11.2 µs | 12.1 µs | 0.729× | Loro |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 7.35 ms | 7.97 ms | 14.8 ms | 15 ms | 0.497× | Loro |
| `wire` | Operation p50 | 31.1 µs | 31.6 µs | 98.9 µs | 99.6 µs | 0.314× | Loro |
| `wire` | Operation p95 | 49.7 µs | 72 µs | 113 µs | 119 µs | 0.44× | Loro |
| `wire` | Delivery p50 | 106 µs | 111 µs | 190 µs | 195 µs | 0.557× | Loro |
| `wire` | Delivery p95 | 148 µs | 174 µs | 228 µs | 240 µs | 0.647× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 13.7 µs | 14.9 µs | 15.8 µs | 16.3 µs | 0.868× | Loro |
| `crdt` | Operation p95 | 19.3 µs | 33.1 µs | 22.6 µs | 27.6 µs | 0.855× |  |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 16.7 µs | 17.8 µs | 19.3 µs | 19.6 µs | 0.863× | Loro |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 15.9 µs | 19 µs | 16.2 µs | 16.4 µs | 0.984× |  |
| `notebook` | Operation p95 | 34.3 µs | 44.5 µs | 20.1 µs | 25.1 µs | 1.71× |  |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 17.4 µs | 18 µs | 19.7 µs | 20.9 µs | 0.883× | Loro |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 20.8 µs | 22.5 µs | 19.5 µs | 20.4 µs | 1.06× |  |
| `wire` | Operation p95 | 29.3 µs | 33.5 µs | 22.9 µs | 26.4 µs | 1.28× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 142 µs | 147 µs | 254 µs | 258 µs | 0.559× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 13.7 µs | 13.9 µs | 13 µs | 13.2 µs | 1.06× |  |
| `crdt` | Operation p95 | 21.9 µs | 22.8 µs | 15.9 µs | 17.9 µs | 1.37× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 25.4 µs | 25.6 µs | 9.62 µs | 9.74 µs | 2.64× | Yjs |
| `crdt` | Delivery p95 | 37.4 µs | 39.6 µs | 12.5 µs | 12.7 µs | 3× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 25.5 µs | 25.7 µs | 26.1 µs | 26.3 µs | 0.978× |  |
| `notebook` | Operation p95 | 36.5 µs | 42.6 µs | 32.3 µs | 34.6 µs | 1.13× |  |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 26.3 µs | 26.8 µs | 14.4 µs | 14.6 µs | 1.83× | Yjs |
| `notebook` | Delivery p95 | 37.7 µs | 41.9 µs | 18.4 µs | 18.7 µs | 2.05× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 44.1 µs | 45.4 µs | 36.7 µs | 36.9 µs | 1.2× | Yjs |
| `wire` | Operation p95 | 57.7 µs | 65.9 µs | 43.6 µs | 44.8 µs | 1.32× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 172 µs | 174 µs | 215 µs | 217 µs | 0.8× | Loro |
| `wire` | Delivery p95 | 205 µs | 222 µs | 235 µs | 240 µs | 0.871× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.44 µs | 2.5 µs | 5.13 µs | 5.44 µs | 0.477× | Loro |
| `crdt` | Operation p95 | 3.29 µs | 3.33 µs | 6.09 µs | 6.45 µs | 0.539× | Loro |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 14.9 µs | 14.9 µs | 8.09 µs | 8.51 µs | 1.84× | Yjs |
| `crdt` | Delivery p95 | 16.7 µs | 17.2 µs | 8.99 µs | 9.95 µs | 1.86× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 4.42 µs | 4.5 µs | 5.16 µs | 5.58 µs | 0.856× | Loro |
| `notebook` | Operation p95 | 5.73 µs | 7.1 µs | 6.48 µs | 6.81 µs | 0.884× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 11.1 µs | 11.4 µs | 9.07 µs | 10.1 µs | 1.23× | Yjs |
| `notebook` | Delivery p95 | 14.4 µs | 15.8 µs | 11.5 µs | 13.2 µs | 1.25× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 7.98 µs | 8.25 µs | 8.2 µs | 8.4 µs | 0.973× |  |
| `wire` | Operation p95 | 13.7 µs | 14 µs | 9.45 µs | 9.86 µs | 1.45× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 115 µs | 117 µs | 206 µs | 208 µs | 0.561× | Loro |
| `wire` | Delivery p95 | 160 µs | 169 µs | 236 µs | 247 µs | 0.678× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 1.95 µs | 1.97 µs | 25.2 µs | 26 µs | 0.0776× | Loro |
| `crdt` | Operation p95 | 2.57 µs | 2.82 µs | 29.6 µs | 45.9 µs | 0.087× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 18 µs | 18 µs | 10.4 µs | 11 µs | 1.72× | Yjs |
| `crdt` | Delivery p95 | 20 µs | 23.7 µs | 12.3 µs | 20.2 µs | 1.63× |  |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 4.77 µs | 4.84 µs | 64.3 µs | 64.5 µs | 0.0741× | Loro |
| `notebook` | Operation p95 | 5.97 µs | 6.11 µs | 73.6 µs | 74.8 µs | 0.0811× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 9.86 µs | 10.3 µs | 19 µs | 19.2 µs | 0.518× | Loro |
| `notebook` | Delivery p95 | 11.7 µs | 11.9 µs | 25.7 µs | 28 µs | 0.454× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 9.4 µs | 9.61 µs | 80.5 µs | 82.8 µs | 0.117× | Loro |
| `wire` | Operation p95 | 12.8 µs | 13.3 µs | 95.5 µs | 97.3 µs | 0.134× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 113 µs | 114 µs | 237 µs | 242 µs | 0.476× | Loro |
| `wire` | Delivery p95 | 131 µs | 133 µs | 272 µs | 288 µs | 0.481× | Loro |
| `wire` | Document growth | 2.63 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 9.28 ms | 13.3 ms | 66.7 ms | 67.3 ms | 0.139× | Loro |
| `crdt` | Operation p50 | 2.68 µs | 2.7 µs | 29.4 µs | 29.6 µs | 0.0914× | Loro |
| `crdt` | Operation p95 | 2.98 µs | 4.03 µs | 43.2 µs | 43.2 µs | 0.0689× | Loro |
| `crdt` | Delivery p50 | 6.27 µs | 6.34 µs | 37.2 µs | 37.3 µs | 0.169× | Loro |
| `crdt` | Delivery p95 | 6.95 µs | 13.5 µs | 64.7 µs | 65.3 µs | 0.107× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 11.2 ms | 11.2 ms | 71 ms | 71.5 ms | 0.157× | Loro |
| `notebook` | Operation p50 | 4.14 µs | 4.21 µs | 32.7 µs | 33.1 µs | 0.127× | Loro |
| `notebook` | Operation p95 | 4.52 µs | 4.55 µs | 46.6 µs | 47.6 µs | 0.0968× | Loro |
| `notebook` | Delivery p50 | 6.5 µs | 6.54 µs | 37.8 µs | 38 µs | 0.172× | Loro |
| `notebook` | Delivery p95 | 7.13 µs | 7.27 µs | 65.6 µs | 66.3 µs | 0.109× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 110 ms | 113 ms | 260 ms | 303 ms | 0.425× | Loro |
| `wire` | Operation p50 | 8.06 µs | 8.22 µs | 41.1 µs | 41.6 µs | 0.196× | Loro |
| `wire` | Operation p95 | 9.97 µs | 10.1 µs | 55.1 µs | 94 µs | 0.181× | Loro |
| `wire` | Delivery p50 | 98.8 µs | 101 µs | 219 µs | 221 µs | 0.451× | Loro |
| `wire` | Delivery p95 | 114 µs | 117 µs | 254 µs | 514 µs | 0.448× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 1.85 ms | 1.95 ms | 11.4 ms | 11.5 ms | 0.163× | Loro |
| `crdt` | Delivery p50 | 77.7 µs | 90.9 µs | 68.9 µs | 75.3 µs | 1.13× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 3.03 ms | 3.07 ms | 13.4 ms | 13.4 ms | 0.227× | Loro |
| `notebook` | Delivery p50 | 59.4 µs | 79 µs | 84.9 µs | 88.4 µs | 0.7× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 3.95 ms | 4.02 ms | 14.9 ms | 15.6 ms | 0.264× | Loro |
| `wire` | Delivery p50 | 419 µs | 496 µs | 687 µs | 737 µs | 0.61× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 93.6 ms | 94.8 ms | 4.81 s | 4.82 s | 0.0195× | Loro |
| `crdt` | Operation p50 | 2.72 µs | 2.77 µs | 167 µs | 168 µs | 0.0163× | Loro |
| `crdt` | Operation p95 | 3.1 µs | 3.29 µs | 306 µs | 307 µs | 0.0102× | Loro |
| `crdt` | Delivery p50 | 6.36 µs | 6.46 µs | 313 µs | 313 µs | 0.0203× | Loro |
| `crdt` | Delivery p95 | 7.06 µs | 7.43 µs | 589 µs | 591 µs | 0.012× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 108 ms | 109 ms | 4.86 s | 5.37 s | 0.0222× | Loro |
| `notebook` | Operation p50 | 4.18 µs | 4.23 µs | 170 µs | 193 µs | 0.0245× | Loro |
| `notebook` | Operation p95 | 4.6 µs | 4.76 µs | 309 µs | 317 µs | 0.0149× | Loro |
| `notebook` | Delivery p50 | 6.34 µs | 6.42 µs | 314 µs | 357 µs | 0.0202× | Loro |
| `notebook` | Delivery p95 | 6.89 µs | 7.08 µs | 590 µs | 605 µs | 0.0117× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 1.11 s | 1.15 s | 6.67 s | 6.7 s | 0.167× | Loro |
| `wire` | Operation p50 | 8.17 µs | 8.23 µs | 176 µs | 178 µs | 0.0464× | Loro |
| `wire` | Operation p95 | 9.12 µs | 11.5 µs | 309 µs | 310 µs | 0.0295× | Loro |
| `wire` | Delivery p50 | 101 µs | 102 µs | 494 µs | 497 µs | 0.204× | Loro |
| `wire` | Delivery p95 | 114 µs | 129 µs | 761 µs | 766 µs | 0.15× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 14.8 ms | 15.8 ms | 121 ms | 123 ms | 0.122× | Loro |
| `crdt` | Delivery p50 | 39.1 µs | 51.1 µs | 330 µs | 348 µs | 0.118× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 26.7 ms | 27 ms | 145 ms | 147 ms | 0.185× | Loro |
| `notebook` | Delivery p50 | 37.2 µs | 40.1 µs | 361 µs | 382 µs | 0.103× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 31.2 ms | 38.5 ms | 153 ms | 156 ms | 0.203× | Loro |
| `wire` | Delivery p50 | 248 µs | 353 µs | 758 µs | 772 µs | 0.327× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 3.52 ms | 3.61 ms | 966 µs | 1.01 ms | 3.64× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 3.45 ms | 3.47 ms | 1 ms | 1.04 ms | 3.44× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 5.21 ms | 5.24 ms | 2.3 ms | 2.41 ms | 2.27× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
