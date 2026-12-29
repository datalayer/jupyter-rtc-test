# Speed, single consumer: ubuntu-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-29, commit `13ff81f`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-29, commit `13ff81f` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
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

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 2.46 ms | 2.53 ms | 1.95 ms | 2.01 ms | 1.26× | Yjs |
| `crdt` | Join time | 1.47 ms | 1.5 ms | 617 µs | 630 µs | 2.38× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 178 KiB | 178 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.14 ms | 1.18 ms | 137 µs | 144 µs | 8.38× | Yjs |
| `crdt` | Decode time | 143 µs | 146 µs | 311 µs | 321 µs | 0.46× | Loro |
| `notebook` | Load time | 4.48 ms | 4.71 ms | 4.33 ms | 4.37 ms | 1.04× |  |
| `notebook` | Join time | 2.08 ms | 2.1 ms | 1.04 ms | 1.06 ms | 2× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.57 ms | 1.61 ms | 145 µs | 155 µs | 10.8× | Yjs |
| `notebook` | Decode time | 161 µs | 173 µs | 678 µs | 694 µs | 0.237× | Loro |
| `wire` | Load time | 4.38 ms | 4.47 ms | 4.21 ms | 4.29 ms | 1.04× |  |
| `wire` | Join time | 3.08 ms | 3.22 ms | 2.07 ms | 2.17 ms | 1.49× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `wire` | Encode time | 1.51 ms | 1.53 ms | 163 µs | 169 µs | 9.29× | Yjs |
| `wire` | Decode time | 153 µs | 172 µs | 684 µs | 699 µs | 0.223× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 23.3 ms | 23.4 ms | 21.3 ms | 22.1 ms | 1.09× |  |
| `crdt` | Join time | 14.5 ms | 15.1 ms | 5.35 ms | 5.38 ms | 2.71× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.08× | Yjs |
| `crdt` | Encode time | 13 ms | 13.7 ms | 1.26 ms | 1.39 ms | 10.3× | Yjs |
| `crdt` | Decode time | 1.02 ms | 1.04 ms | 2.68 ms | 2.7 ms | 0.379× | Loro |
| `crdt` | Peak memory | 198 MiB | 198 MiB | 124 MiB | 124 MiB | 1.59× | Yjs |
| `notebook` | Load time | 44.1 ms | 44.5 ms | 41.5 ms | 42 ms | 1.06× |  |
| `notebook` | Join time | 21 ms | 23.6 ms | 9.8 ms | 9.88 ms | 2.14× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 19.2 ms | 20 ms | 2.11 ms | 2.15 ms | 9.11× | Yjs |
| `notebook` | Decode time | 1.29 ms | 1.29 ms | 6.56 ms | 6.86 ms | 0.197× | Loro |
| `notebook` | Peak memory | 257 MiB | 257 MiB | 196 MiB | 196 MiB | 1.31× | Yjs |
| `wire` | Load time | 44.6 ms | 45.4 ms | 41 ms | 42.5 ms | 1.09× |  |
| `wire` | Join time | 22.6 ms | 23.5 ms | 12.4 ms | 12.5 ms | 1.83× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 20 ms | 20.2 ms | 1.59 ms | 1.62 ms | 12.5× | Yjs |
| `wire` | Decode time | 1.19 ms | 1.2 ms | 6.24 ms | 6.32 ms | 0.19× | Loro |
| `wire` | Peak memory | 223 MiB | 223 MiB | 211 MiB | 211 MiB | 1.06× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.13 µs | 3.18 µs | 11.4 µs | 11.5 µs | 0.275× | Loro |
| `crdt` | Operation p95 | 3.5 µs | 3.67 µs | 12.2 µs | 12.4 µs | 0.286× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 8.7 µs | 8.76 µs | 9.35 µs | 9.4 µs | 0.93× |  |
| `crdt` | Delivery p95 | 9.84 µs | 10.8 µs | 10.7 µs | 10.8 µs | 0.919× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.06× | Yjs |
| `notebook` | Operation p50 | 4.32 µs | 4.36 µs | 12.1 µs | 12.2 µs | 0.356× | Loro |
| `notebook` | Operation p95 | 4.75 µs | 4.92 µs | 14.7 µs | 14.9 µs | 0.324× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 8.56 µs | 8.61 µs | 10.5 µs | 10.6 µs | 0.815× | Loro |
| `notebook` | Delivery p95 | 9.68 µs | 9.98 µs | 13.6 µs | 13.7 µs | 0.713× | Loro |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.07× | Yjs |
| `wire` | Operation p50 | 9.91 µs | 10.1 µs | 15 µs | 15.3 µs | 0.66× | Loro |
| `wire` | Operation p95 | 11.1 µs | 11.1 µs | 18.8 µs | 19.1 µs | 0.59× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 153 µs | 160 µs | 262 µs | 264 µs | 0.583× | Loro |
| `wire` | Delivery p95 | 175 µs | 181 µs | 287 µs | 289 µs | 0.61× | Loro |
| `wire` | Bytes on the wire | 164 KiB | 164 KiB | 43.3 KiB | 43.3 KiB | 3.78× | Yjs |
| `wire` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |

## Typing, coalesced

The same 1,000 keystrokes written 20 at a time in one transaction (Yjs) or one commit (Loro), as a binding or a server that coalesces a burst does. An operation is one batch of 20.

Scenario `sequential-typing` with batch=20, ops=1000, round=20.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `crdt` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.32× | Yjs |
| `crdt` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3 KiB | 3 KiB | 3.32× | Yjs |
| `crdt` | Measured time | 2.44 ms | 2.53 ms | 7.03 ms | 7.4 ms | 0.347× | Loro |
| `crdt` | Operation p50 | 35.9 µs | 37.4 µs | 128 µs | 133 µs | 0.281× | Loro |
| `crdt` | Operation p95 | 45.9 µs | 52.8 µs | 140 µs | 154 µs | 0.327× | Loro |
| `crdt` | Delivery p50 | 10.3 µs | 10.9 µs | 10.4 µs | 10.9 µs | 0.991× |  |
| `crdt` | Delivery p95 | 17.5 µs | 23.2 µs | 12.8 µs | 14.7 µs | 1.37× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 3.09 ms | 3.2 ms | 7.17 ms | 7.29 ms | 0.431× | Loro |
| `notebook` | Operation p50 | 48.6 µs | 49 µs | 129 µs | 131 µs | 0.377× | Loro |
| `notebook` | Operation p95 | 60.6 µs | 71.5 µs | 141 µs | 145 µs | 0.43× | Loro |
| `notebook` | Delivery p50 | 10.5 µs | 10.8 µs | 12.2 µs | 12.3 µs | 0.864× | Loro |
| `notebook` | Delivery p95 | 17.7 µs | 20.6 µs | 16.3 µs | 18.8 µs | 1.08× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 11.2 ms | 11.5 ms | 20.2 ms | 20.3 ms | 0.555× | Loro |
| `wire` | Operation p50 | 51.7 µs | 51.9 µs | 132 µs | 133 µs | 0.391× | Loro |
| `wire` | Operation p95 | 67.6 µs | 73.4 µs | 150 µs | 152 µs | 0.451× | Loro |
| `wire` | Delivery p50 | 165 µs | 166 µs | 266 µs | 269 µs | 0.622× | Loro |
| `wire` | Delivery p95 | 209 µs | 224 µs | 296 µs | 301 µs | 0.706× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 27.3 µs | 30.1 µs | 25.9 µs | 26.8 µs | 1.06× |  |
| `crdt` | Operation p95 | 41.3 µs | 42.3 µs | 30.4 µs | 31.4 µs | 1.36× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 33.9 µs | 35.6 µs | 31.9 µs | 33.8 µs | 1.06× |  |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 30.5 µs | 31.8 µs | 26.1 µs | 26.8 µs | 1.17× | Yjs |
| `notebook` | Operation p95 | 49.6 µs | 57.6 µs | 32.6 µs | 36.8 µs | 1.52× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 34.7 µs | 35.1 µs | 34 µs | 35.9 µs | 1.02× |  |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 33.5 µs | 35.1 µs | 28.2 µs | 29.2 µs | 1.19× | Yjs |
| `wire` | Operation p95 | 47.7 µs | 50.5 µs | 33.7 µs | 34.2 µs | 1.42× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 236 µs | 242 µs | 342 µs | 346 µs | 0.691× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 35.6 µs | 35.7 µs | 17.5 µs | 18.1 µs | 2.03× | Yjs |
| `crdt` | Operation p95 | 50.3 µs | 51.5 µs | 22.4 µs | 23.6 µs | 2.25× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 55.1 µs | 55.4 µs | 12.9 µs | 13.2 µs | 4.28× | Yjs |
| `crdt` | Delivery p95 | 74.6 µs | 76.4 µs | 16.3 µs | 17.1 µs | 4.58× | Yjs |
| `crdt` | Document growth | 40.9 KiB | 40.9 KiB | 23.6 KiB | 23.6 KiB | 1.73× | Yjs |
| `notebook` | Operation p50 | 61.3 µs | 61.4 µs | 32.9 µs | 33.1 µs | 1.86× | Yjs |
| `notebook` | Operation p95 | 76.3 µs | 76.7 µs | 40.2 µs | 43.5 µs | 1.9× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 57.6 µs | 57.8 µs | 19.1 µs | 19.1 µs | 3.01× | Yjs |
| `notebook` | Delivery p95 | 75.3 µs | 76.5 µs | 23.1 µs | 23.4 µs | 3.25× | Yjs |
| `notebook` | Document growth | 55 KiB | 55 KiB | 49.4 KiB | 49.4 KiB | 1.11× | Yjs |
| `wire` | Operation p50 | 69.1 µs | 69.2 µs | 49.6 µs | 50 µs | 1.39× | Yjs |
| `wire` | Operation p95 | 84.5 µs | 85.7 µs | 63.5 µs | 64.5 µs | 1.33× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 271 µs | 272 µs | 289 µs | 291 µs | 0.937× |  |
| `wire` | Delivery p95 | 297 µs | 302 µs | 315 µs | 323 µs | 0.942× |  |
| `wire` | Document growth | 54.7 KiB | 54.7 KiB | 49.4 KiB | 49.4 KiB | 1.11× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 4.01 µs | 4.05 µs | 6.69 µs | 6.73 µs | 0.599× | Loro |
| `crdt` | Operation p95 | 5.28 µs | 5.64 µs | 7.72 µs | 7.9 µs | 0.684× | Loro |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 21.9 µs | 22 µs | 10.3 µs | 10.4 µs | 2.12× | Yjs |
| `crdt` | Delivery p95 | 26.1 µs | 27.3 µs | 11.3 µs | 11.8 µs | 2.3× | Yjs |
| `crdt` | Document growth | -62 B | -62 B | -4.54e+04 B | -4.54e+04 B | 0.00137× | Yjs |
| `notebook` | Operation p50 | 7.1 µs | 7.14 µs | 6.22 µs | 6.27 µs | 1.14× | Yjs |
| `notebook` | Operation p95 | 9.11 µs | 9.19 µs | 7.94 µs | 8.04 µs | 1.15× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 16.1 µs | 16.5 µs | 10.6 µs | 10.7 µs | 1.52× | Yjs |
| `notebook` | Delivery p95 | 20.1 µs | 21.9 µs | 13.2 µs | 13.5 µs | 1.52× | Yjs |
| `notebook` | Document growth | 1.59 KiB | 1.59 KiB | 191 B | 191 B | 8.54× | Yjs |
| `wire` | Operation p50 | 16.2 µs | 16.6 µs | 10.3 µs | 10.5 µs | 1.57× | Yjs |
| `wire` | Operation p95 | 22.6 µs | 23.7 µs | 11.9 µs | 12.5 µs | 1.91× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 201 µs | 202 µs | 274 µs | 277 µs | 0.734× | Loro |
| `wire` | Delivery p95 | 245 µs | 249 µs | 301 µs | 302 µs | 0.814× | Loro |
| `wire` | Document growth | 1.64 KiB | 1.64 KiB | 191 B | 191 B | 8.8× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.75 µs | 3.76 µs | 34.3 µs | 34.5 µs | 0.11× | Loro |
| `crdt` | Operation p95 | 5.05 µs | 5.24 µs | 41.5 µs | 44.8 µs | 0.122× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 26 µs | 26.3 µs | 14.4 µs | 14.7 µs | 1.8× | Yjs |
| `crdt` | Delivery p95 | 33.7 µs | 34.5 µs | 18 µs | 19.9 µs | 1.87× | Yjs |
| `crdt` | Document growth | 1.56 KiB | 1.56 KiB | 3.49 KiB | 3.49 KiB | 0.447× | Loro |
| `notebook` | Operation p50 | 9.35 µs | 9.38 µs | 88.5 µs | 90.3 µs | 0.106× | Loro |
| `notebook` | Operation p95 | 12.2 µs | 13.5 µs | 104 µs | 106 µs | 0.118× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 16.5 µs | 16.6 µs | 25.1 µs | 25.6 µs | 0.659× | Loro |
| `notebook` | Delivery p95 | 22.3 µs | 23.8 µs | 32.7 µs | 34.4 µs | 0.682× | Loro |
| `notebook` | Document growth | 2.74 KiB | 2.74 KiB | 74.2 KiB | 74.2 KiB | 0.0369× | Loro |
| `wire` | Operation p50 | 20.3 µs | 20.4 µs | 106 µs | 107 µs | 0.191× | Loro |
| `wire` | Operation p95 | 25.5 µs | 27.1 µs | 125 µs | 126 µs | 0.205× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 201 µs | 202 µs | 316 µs | 318 µs | 0.637× | Loro |
| `wire` | Delivery p95 | 228 µs | 230 µs | 341 µs | 347 µs | 0.669× | Loro |
| `wire` | Document growth | 2.75 KiB | 2.75 KiB | 74.2 KiB | 74.2 KiB | 0.037× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 14.6 ms | 14.7 ms | 119 ms | 119 ms | 0.122× | Loro |
| `crdt` | Operation p50 | 4.61 µs | 4.64 µs | 49.8 µs | 50.1 µs | 0.0925× | Loro |
| `crdt` | Operation p95 | 5.73 µs | 6.27 µs | 77.4 µs | 77.8 µs | 0.0741× | Loro |
| `crdt` | Delivery p50 | 9.26 µs | 9.35 µs | 68.7 µs | 69.4 µs | 0.135× | Loro |
| `crdt` | Delivery p95 | 11.1 µs | 12 µs | 124 µs | 124 µs | 0.0898× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 17.7 ms | 17.7 ms | 125 ms | 126 ms | 0.141× | Loro |
| `notebook` | Operation p50 | 7.5 µs | 7.54 µs | 54.5 µs | 55.3 µs | 0.138× | Loro |
| `notebook` | Operation p95 | 8.97 µs | 9.08 µs | 82.3 µs | 82.6 µs | 0.109× | Loro |
| `notebook` | Delivery p50 | 9.41 µs | 9.46 µs | 69.8 µs | 71.4 µs | 0.135× | Loro |
| `notebook` | Delivery p95 | 11.1 µs | 11.4 µs | 126 µs | 126 µs | 0.0883× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 184 ms | 184 ms | 383 ms | 386 ms | 0.48× | Loro |
| `wire` | Operation p50 | 18.1 µs | 18.2 µs | 66 µs | 66.2 µs | 0.274× | Loro |
| `wire` | Operation p95 | 20.7 µs | 21.4 µs | 93.9 µs | 94.7 µs | 0.221× | Loro |
| `wire` | Delivery p50 | 161 µs | 161 µs | 317 µs | 319 µs | 0.507× | Loro |
| `wire` | Delivery p95 | 184 µs | 185 µs | 377 µs | 378 µs | 0.487× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.64 ms | 2.66 ms | 15.7 ms | 16 ms | 0.168× | Loro |
| `crdt` | Delivery p50 | 76 µs | 83.1 µs | 91.2 µs | 96.3 µs | 0.834× | Loro |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.44 ms | 4.54 ms | 18.4 ms | 18.5 ms | 0.241× | Loro |
| `notebook` | Delivery p50 | 75.1 µs | 81.9 µs | 99.3 µs | 117 µs | 0.756× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 5.01 ms | 5.05 ms | 19.5 ms | 20 ms | 0.258× | Loro |
| `wire` | Delivery p50 | 339 µs | 361 µs | 544 µs | 598 µs | 0.623× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 160 ms | 161 ms | 8.97 s | 9.03 s | 0.0178× | Loro |
| `crdt` | Operation p50 | 5.27 µs | 5.31 µs | 307 µs | 312 µs | 0.0171× | Loro |
| `crdt` | Operation p95 | 6.21 µs | 6.29 µs | 581 µs | 584 µs | 0.0107× | Loro |
| `crdt` | Delivery p50 | 10.4 µs | 10.5 µs | 592 µs | 595 µs | 0.0175× | Loro |
| `crdt` | Delivery p95 | 12.6 µs | 12.8 µs | 1.11 ms | 1.13 ms | 0.0113× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 196 ms | 199 ms | 9.12 s | 9.15 s | 0.0215× | Loro |
| `notebook` | Operation p50 | 8.44 µs | 8.56 µs | 316 µs | 318 µs | 0.0267× | Loro |
| `notebook` | Operation p95 | 9.88 µs | 9.94 µs | 592 µs | 592 µs | 0.0167× | Loro |
| `notebook` | Delivery p50 | 10.8 µs | 10.9 µs | 596 µs | 600 µs | 0.0181× | Loro |
| `notebook` | Delivery p95 | 13.1 µs | 13.2 µs | 1.12 ms | 1.13 ms | 0.0117× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 1.86 s | 1.87 s | 11.3 s | 11.3 s | 0.165× | Loro |
| `wire` | Operation p50 | 18.2 µs | 18.2 µs | 325 µs | 326 µs | 0.0559× | Loro |
| `wire` | Operation p95 | 20.9 µs | 21.1 µs | 590 µs | 595 µs | 0.0354× | Loro |
| `wire` | Delivery p50 | 164 µs | 164 µs | 804 µs | 807 µs | 0.204× | Loro |
| `wire` | Delivery p95 | 186 µs | 186 µs | 1.28 ms | 1.3 ms | 0.145× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 787 KiB | 787 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 26.4 ms | 26.5 ms | 170 ms | 173 ms | 0.156× | Loro |
| `crdt` | Delivery p50 | 89.4 µs | 94.4 µs | 651 µs | 665 µs | 0.137× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 788 KiB | 788 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 44.5 ms | 44.7 ms | 196 ms | 199 ms | 0.227× | Loro |
| `notebook` | Delivery p50 | 96.1 µs | 98.4 µs | 630 µs | 653 µs | 0.152× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 788 KiB | 788 KiB | 1.15 MiB | 1.15 MiB | 0.671× | Loro |
| `wire` | Measured time | 52.3 ms | 53.7 ms | 211 ms | 213 ms | 0.248× | Loro |
| `wire` | Delivery p50 | 362 µs | 386 µs | 996 µs | 1.02 ms | 0.363× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 4.06 ms | 4.21 ms | 1.27 ms | 1.57 ms | 3.2× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.4 KiB | 13.4 KiB | 14 KiB | 14 KiB | 0.956× |  |
| `notebook` | Catch-up time | 4.01 ms | 4.16 ms | 1.27 ms | 1.3 ms | 3.15× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 13.9 KiB | 13.9 KiB | 14.7 KiB | 14.7 KiB | 0.947× |  |
| `wire` | Catch-up time | 5.26 ms | 5.29 ms | 2.79 ms | 3.01 ms | 1.89× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.391× | Loro |
| `wire` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.977× |  |
