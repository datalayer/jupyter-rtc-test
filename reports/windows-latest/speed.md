# Speed, single consumer: windows-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `3675aa0`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-28, commit `3675aa0` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.18.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 3 min 15 s |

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
| `crdt` | Load time | 2.42 ms | 2.57 ms | 1.62 ms | 1.67 ms | 1.5× | Yjs |
| `crdt` | Join time | 2.12 ms | 2.52 ms | 488 µs | 611 µs | 4.35× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.34 ms | 1.56 ms | 92.5 µs | 101 µs | 14.5× | Yjs |
| `crdt` | Decode time | 122 µs | 158 µs | 330 µs | 444 µs | 0.371× | Loro |
| `notebook` | Load time | 3.88 ms | 3.99 ms | 3.47 ms | 3.58 ms | 1.12× | Yjs |
| `notebook` | Join time | 2.41 ms | 2.75 ms | 1.07 ms | 1.11 ms | 2.25× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.87 ms | 2 ms | 232 µs | 454 µs | 8.04× | Yjs |
| `notebook` | Decode time | 125 µs | 143 µs | 926 µs | 1.06 ms | 0.135× | Loro |
| `wire` | Load time | 4 ms | 4.24 ms | 3.53 ms | 3.72 ms | 1.13× | Yjs |
| `wire` | Join time | 3.74 ms | 3.98 ms | 2.41 ms | 2.46 ms | 1.55× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 1.88 ms | 1.97 ms | 196 µs | 228 µs | 9.56× | Yjs |
| `wire` | Decode time | 110 µs | 128 µs | 779 µs | 813 µs | 0.141× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 22.4 ms | 32.7 ms | 18.5 ms | 24.1 ms | 1.21× |  |
| `crdt` | Join time | 29.8 ms | 34.4 ms | 5.73 ms | 5.92 ms | 5.19× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 15.2 ms | 21.7 ms | 1.64 ms | 1.77 ms | 9.29× | Yjs |
| `crdt` | Decode time | 833 µs | 1.31 ms | 3.97 ms | 4.36 ms | 0.21× | Loro |
| `crdt` | Peak memory | 191 MiB | 191 MiB | 126 MiB | 126 MiB | 1.51× | Yjs |
| `notebook` | Load time | 35.2 ms | 39.8 ms | 34.1 ms | 42.5 ms | 1.03× |  |
| `notebook` | Join time | 27.5 ms | 35 ms | 11.4 ms | 13.4 ms | 2.4× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 20.2 ms | 21.1 ms | 2.63 ms | 2.69 ms | 7.67× | Yjs |
| `notebook` | Decode time | 796 µs | 818 µs | 8.92 ms | 9.38 ms | 0.0893× | Loro |
| `notebook` | Peak memory | 248 MiB | 248 MiB | 199 MiB | 199 MiB | 1.25× | Yjs |
| `wire` | Load time | 37.7 ms | 39.5 ms | 34.1 ms | 35.1 ms | 1.1× |  |
| `wire` | Join time | 27.9 ms | 28.5 ms | 13.4 ms | 14.9 ms | 2.08× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 21.2 ms | 21.5 ms | 2.61 ms | 2.68 ms | 8.12× | Yjs |
| `wire` | Decode time | 852 µs | 871 µs | 9.02 ms | 9.55 ms | 0.0944× | Loro |
| `wire` | Peak memory | 216 MiB | 216 MiB | 213 MiB | 213 MiB | 1.01× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 7.3 µs | 7.6 µs | 8.3 µs | 8.4 µs | 0.88× | Loro |
| `crdt` | Operation p95 | 7.8 µs | 8.8 µs | 8.8 µs | 8.8 µs | 0.886× |  |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 12.5 µs | 13.6 µs | 7.4 µs | 7.5 µs | 1.69× | Yjs |
| `crdt` | Delivery p95 | 14.5 µs | 17.1 µs | 7.9 µs | 8.2 µs | 1.84× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 7.2 µs | 7.6 µs | 8.8 µs | 9.1 µs | 0.818× | Loro |
| `notebook` | Operation p95 | 8 µs | 8.4 µs | 9.4 µs | 9.7 µs | 0.851× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 11.9 µs | 12.7 µs | 8.1 µs | 8.6 µs | 1.47× | Yjs |
| `notebook` | Delivery p95 | 13.8 µs | 14 µs | 9.2 µs | 9.7 µs | 1.5× | Yjs |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 10.2 µs | 10.2 µs | 10.9 µs | 11.3 µs | 0.936× |  |
| `wire` | Operation p95 | 13.1 µs | 13.7 µs | 12.4 µs | 12.6 µs | 1.06× |  |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 119 µs | 121 µs | 198 µs | 204 µs | 0.601× | Loro |
| `wire` | Delivery p95 | 151 µs | 155 µs | 235 µs | 237 µs | 0.642× | Loro |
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
| `crdt` | Measured time | 2.21 ms | 2.38 ms | 5.13 ms | 5.17 ms | 0.432× | Loro |
| `crdt` | Operation p50 | 27.7 µs | 30.4 µs | 92.5 µs | 92.9 µs | 0.299× | Loro |
| `crdt` | Operation p95 | 32.5 µs | 48.6 µs | 112 µs | 113 µs | 0.291× | Loro |
| `crdt` | Delivery p50 | 13.4 µs | 15.1 µs | 8.5 µs | 9.2 µs | 1.58× | Yjs |
| `crdt` | Delivery p95 | 17.2 µs | 19.7 µs | 9.5 µs | 10.2 µs | 1.81× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.4 ms | 2.43 ms | 5.38 ms | 5.39 ms | 0.447× | Loro |
| `notebook` | Operation p50 | 32.5 µs | 32.7 µs | 93.4 µs | 95.6 µs | 0.348× | Loro |
| `notebook` | Operation p95 | 39.6 µs | 48.5 µs | 111 µs | 116 µs | 0.358× | Loro |
| `notebook` | Delivery p50 | 12.9 µs | 14.1 µs | 9.5 µs | 9.7 µs | 1.36× | Yjs |
| `notebook` | Delivery p95 | 16.7 µs | 24.7 µs | 12.6 µs | 13 µs | 1.33× | Yjs |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 8.67 ms | 9.35 ms | 15.8 ms | 16.1 ms | 0.547× | Loro |
| `wire` | Operation p50 | 36.8 µs | 40.2 µs | 98.1 µs | 100 µs | 0.375× | Loro |
| `wire` | Operation p95 | 45.2 µs | 71.7 µs | 116 µs | 136 µs | 0.39× | Loro |
| `wire` | Delivery p50 | 127 µs | 139 µs | 210 µs | 210 µs | 0.605× | Loro |
| `wire` | Delivery p95 | 170 µs | 177 µs | 244 µs | 259 µs | 0.696× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 26.5 µs | 28.6 µs | 17.6 µs | 18.6 µs | 1.51× | Yjs |
| `crdt` | Operation p95 | 55.3 µs | 68.1 µs | 28.2 µs | 32.5 µs | 1.96× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 29 µs | 32 µs | 23.8 µs | 24.5 µs | 1.22× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 27.4 µs | 29.7 µs | 18.1 µs | 18.8 µs | 1.51× | Yjs |
| `notebook` | Operation p95 | 61.9 µs | 71.6 µs | 22.9 µs | 32.1 µs | 2.7× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 29.6 µs | 30.9 µs | 23.5 µs | 24.2 µs | 1.26× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 33.4 µs | 43.8 µs | 20.8 µs | 22.3 µs | 1.61× | Yjs |
| `wire` | Operation p95 | 77.3 µs | 147 µs | 23.5 µs | 35.3 µs | 3.29× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 195 µs | 288 µs | 267 µs | 289 µs | 0.728× |  |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 20.3 µs | 21.1 µs | 13.4 µs | 13.7 µs | 1.51× | Yjs |
| `crdt` | Operation p95 | 36.3 µs | 42.3 µs | 16 µs | 21.3 µs | 2.27× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 29.5 µs | 31.2 µs | 10.4 µs | 10.8 µs | 2.84× | Yjs |
| `crdt` | Delivery p95 | 51.3 µs | 64.9 µs | 13.8 µs | 17.1 µs | 3.72× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 30.9 µs | 41.4 µs | 25.4 µs | 25.9 µs | 1.22× | Yjs |
| `notebook` | Operation p95 | 55.9 µs | 128 µs | 32.8 µs | 36.7 µs | 1.7× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 30.5 µs | 39.7 µs | 16.4 µs | 16.9 µs | 1.86× | Yjs |
| `notebook` | Delivery p95 | 49 µs | 142 µs | 31.4 µs | 36.8 µs | 1.56× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 47.1 µs | 48 µs | 36.9 µs | 37.8 µs | 1.28× | Yjs |
| `wire` | Operation p95 | 71.7 µs | 79.7 µs | 51.6 µs | 56 µs | 1.39× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 181 µs | 185 µs | 230 µs | 234 µs | 0.788× | Loro |
| `wire` | Delivery p95 | 233 µs | 262 µs | 279 µs | 349 µs | 0.835× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 8.2 µs | 8.7 µs | 5.7 µs | 5.8 µs | 1.44× | Yjs |
| `crdt` | Operation p95 | 9.5 µs | 12.8 µs | 6.7 µs | 8.6 µs | 1.42× | Yjs |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 20.7 µs | 21.3 µs | 10.7 µs | 11.2 µs | 1.93× | Yjs |
| `crdt` | Delivery p95 | 25.3 µs | 31.1 µs | 12.7 µs | 15.9 µs | 1.99× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 8.6 µs | 8.9 µs | 6 µs | 6.2 µs | 1.43× | Yjs |
| `notebook` | Operation p95 | 10.7 µs | 10.8 µs | 7.1 µs | 7.4 µs | 1.51× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 12.7 µs | 13.1 µs | 10.1 µs | 11.7 µs | 1.26× | Yjs |
| `notebook` | Delivery p95 | 16.6 µs | 18.5 µs | 12 µs | 13.3 µs | 1.38× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 12.7 µs | 12.8 µs | 9.3 µs | 9.5 µs | 1.37× | Yjs |
| `wire` | Operation p95 | 16.4 µs | 19.4 µs | 11 µs | 12.3 µs | 1.49× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 122 µs | 124 µs | 222 µs | 224 µs | 0.551× | Loro |
| `wire` | Delivery p95 | 158 µs | 171 µs | 259 µs | 266 µs | 0.608× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 6.7 µs | 8 µs | 23.4 µs | 24.1 µs | 0.286× | Loro |
| `crdt` | Operation p95 | 7.7 µs | 10.5 µs | 25.3 µs | 26.1 µs | 0.304× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 23.5 µs | 25.9 µs | 12.2 µs | 12.5 µs | 1.93× | Yjs |
| `crdt` | Delivery p95 | 26.3 µs | 34.5 µs | 14.7 µs | 15.1 µs | 1.79× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 9.7 µs | 9.9 µs | 62.6 µs | 63.9 µs | 0.155× | Loro |
| `notebook` | Operation p95 | 11.6 µs | 14.8 µs | 84.1 µs | 107 µs | 0.138× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 12.6 µs | 13.2 µs | 22.5 µs | 23.5 µs | 0.56× | Loro |
| `notebook` | Delivery p95 | 15.6 µs | 16.9 µs | 47.1 µs | 48.7 µs | 0.331× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 14.2 µs | 14.6 µs | 78.4 µs | 79 µs | 0.181× | Loro |
| `wire` | Operation p95 | 18.3 µs | 25.2 µs | 100 µs | 106 µs | 0.182× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 124 µs | 126 µs | 249 µs | 252 µs | 0.497× | Loro |
| `wire` | Delivery p95 | 162 µs | 204 µs | 291 µs | 305 µs | 0.558× | Loro |
| `wire` | Document growth | 2.64 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 20.2 ms | 20.5 ms | 67.5 ms | 68.8 ms | 0.299× | Loro |
| `crdt` | Operation p50 | 7.3 µs | 7.4 µs | 28.9 µs | 30.1 µs | 0.253× | Loro |
| `crdt` | Operation p95 | 8.1 µs | 8.4 µs | 42.8 µs | 43.8 µs | 0.189× | Loro |
| `crdt` | Delivery p50 | 12.2 µs | 12.3 µs | 37.2 µs | 38.4 µs | 0.328× | Loro |
| `crdt` | Delivery p95 | 13.7 µs | 14.6 µs | 64.9 µs | 65.8 µs | 0.211× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 21.9 ms | 31 ms | 70.8 ms | 77.1 ms | 0.309× | Loro |
| `notebook` | Operation p50 | 8.7 µs | 9.3 µs | 32 µs | 34.7 µs | 0.272× | Loro |
| `notebook` | Operation p95 | 10.2 µs | 35.5 µs | 45.4 µs | 55.8 µs | 0.225× | Loro |
| `notebook` | Delivery p50 | 12 µs | 12.1 µs | 38.3 µs | 42.7 µs | 0.313× | Loro |
| `notebook` | Delivery p95 | 14.2 µs | 38.9 µs | 64.9 µs | 73.4 µs | 0.219× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 146 ms | 147 ms | 279 ms | 285 ms | 0.524× | Loro |
| `wire` | Operation p50 | 14.7 µs | 15 µs | 40.7 µs | 41.1 µs | 0.361× | Loro |
| `wire` | Operation p95 | 19.9 µs | 20.1 µs | 55.7 µs | 76.4 µs | 0.357× | Loro |
| `wire` | Delivery p50 | 125 µs | 127 µs | 236 µs | 239 µs | 0.528× | Loro |
| `wire` | Delivery p95 | 154 µs | 158 µs | 280 µs | 351 µs | 0.551× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 1.92 ms | 2.14 ms | 14.7 ms | 15.1 ms | 0.131× | Loro |
| `crdt` | Delivery p50 | 83.2 µs | 121 µs | 79.9 µs | 128 µs | 1.04× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 3.33 ms | 3.5 ms | 17.3 ms | 17.9 ms | 0.193× | Loro |
| `notebook` | Delivery p50 | 108 µs | 146 µs | 95.1 µs | 128 µs | 1.14× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 3.91 ms | 4.03 ms | 18.8 ms | 19.1 ms | 0.208× | Loro |
| `wire` | Delivery p50 | 388 µs | 452 µs | 795 µs | 824 µs | 0.488× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 211 ms | 220 ms | 4.81 s | 4.86 s | 0.0439× | Loro |
| `crdt` | Operation p50 | 7.7 µs | 7.9 µs | 168 µs | 169 µs | 0.0459× | Loro |
| `crdt` | Operation p95 | 8.9 µs | 9.3 µs | 304 µs | 310 µs | 0.0293× | Loro |
| `crdt` | Delivery p50 | 12.7 µs | 13.2 µs | 314 µs | 315 µs | 0.0405× | Loro |
| `crdt` | Delivery p95 | 14.8 µs | 16.6 µs | 586 µs | 595 µs | 0.0252× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 238 ms | 252 ms | 4.89 s | 4.97 s | 0.0487× | Loro |
| `notebook` | Operation p50 | 9.6 µs | 9.8 µs | 170 µs | 173 µs | 0.0564× | Loro |
| `notebook` | Operation p95 | 11 µs | 14.5 µs | 308 µs | 312 µs | 0.0358× | Loro |
| `notebook` | Delivery p50 | 12.9 µs | 13.6 µs | 315 µs | 319 µs | 0.0409× | Loro |
| `notebook` | Delivery p95 | 15.6 µs | 18.4 µs | 590 µs | 599 µs | 0.0264× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 1.46 s | 1.5 s | 6.92 s | 7.08 s | 0.212× | Loro |
| `wire` | Operation p50 | 14.7 µs | 15.1 µs | 175 µs | 176 µs | 0.0838× | Loro |
| `wire` | Operation p95 | 19.1 µs | 20 µs | 309 µs | 318 µs | 0.0617× | Loro |
| `wire` | Delivery p50 | 126 µs | 127 µs | 516 µs | 521 µs | 0.244× | Loro |
| `wire` | Delivery p95 | 162 µs | 169 µs | 793 µs | 818 µs | 0.204× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 18.1 ms | 19.3 ms | 152 ms | 159 ms | 0.119× | Loro |
| `crdt` | Delivery p50 | 87.2 µs | 101 µs | 384 µs | 386 µs | 0.227× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 30.4 ms | 32.5 ms | 176 ms | 187 ms | 0.173× | Loro |
| `notebook` | Delivery p50 | 88.4 µs | 95.7 µs | 388 µs | 393 µs | 0.228× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 40.5 ms | 43.5 ms | 197 ms | 202 ms | 0.206× | Loro |
| `wire` | Delivery p50 | 556 µs | 579 µs | 1.19 ms | 1.22 ms | 0.469× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 4.58 ms | 4.7 ms | 1.29 ms | 1.32 ms | 3.56× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 4.56 ms | 4.68 ms | 1.3 ms | 1.33 ms | 3.52× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 6.43 ms | 6.87 ms | 3.27 ms | 3.7 ms | 1.97× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
