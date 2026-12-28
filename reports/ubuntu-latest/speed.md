# Speed, single consumer: ubuntu-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `d38be46`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `d38be46` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V74 80-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 4 min 52 s |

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
| `crdt` | Load time | 2.59 ms | 2.6 ms | 2.07 ms | 2.09 ms | 1.25× | Yjs |
| `crdt` | Join time | 1.46 ms | 1.49 ms | 640 µs | 655 µs | 2.28× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 178 KiB | 178 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.16 ms | 1.22 ms | 134 µs | 144 µs | 8.68× | Yjs |
| `crdt` | Decode time | 145 µs | 148 µs | 317 µs | 341 µs | 0.456× | Loro |
| `notebook` | Load time | 4.36 ms | 4.38 ms | 4.05 ms | 4.14 ms | 1.08× |  |
| `notebook` | Join time | 2.14 ms | 2.19 ms | 1.04 ms | 1.06 ms | 2.05× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.57 ms | 1.59 ms | 160 µs | 167 µs | 9.78× | Yjs |
| `notebook` | Decode time | 161 µs | 174 µs | 688 µs | 694 µs | 0.234× | Loro |
| `wire` | Load time | 4.28 ms | 4.39 ms | 4.07 ms | 4.1 ms | 1.05× |  |
| `wire` | Join time | 3.09 ms | 3.19 ms | 2.01 ms | 2.14 ms | 1.54× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `wire` | Encode time | 1.53 ms | 1.66 ms | 163 µs | 176 µs | 9.37× | Yjs |
| `wire` | Decode time | 161 µs | 168 µs | 684 µs | 703 µs | 0.235× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 23.1 ms | 23.5 ms | 22 ms | 22.3 ms | 1.05× |  |
| `crdt` | Join time | 14.4 ms | 15.5 ms | 5.35 ms | 5.39 ms | 2.7× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.08× | Yjs |
| `crdt` | Encode time | 13 ms | 13.3 ms | 1.28 ms | 1.31 ms | 10.2× | Yjs |
| `crdt` | Decode time | 1.02 ms | 1.03 ms | 2.78 ms | 2.85 ms | 0.367× | Loro |
| `crdt` | Peak memory | 198 MiB | 198 MiB | 124 MiB | 124 MiB | 1.59× | Yjs |
| `notebook` | Load time | 44 ms | 44.3 ms | 42.4 ms | 42.7 ms | 1.04× |  |
| `notebook` | Join time | 21.1 ms | 21.5 ms | 9.87 ms | 9.91 ms | 2.13× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 20 ms | 20.1 ms | 2.17 ms | 2.35 ms | 9.24× | Yjs |
| `notebook` | Decode time | 1.3 ms | 1.32 ms | 6.6 ms | 6.66 ms | 0.197× | Loro |
| `notebook` | Peak memory | 257 MiB | 257 MiB | 196 MiB | 196 MiB | 1.31× | Yjs |
| `wire` | Load time | 44.5 ms | 46.4 ms | 41.9 ms | 43 ms | 1.06× |  |
| `wire` | Join time | 22.9 ms | 23.7 ms | 12.5 ms | 12.6 ms | 1.83× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 21 ms | 21.1 ms | 1.68 ms | 1.79 ms | 12.5× | Yjs |
| `wire` | Decode time | 1.19 ms | 1.2 ms | 6.31 ms | 6.35 ms | 0.189× | Loro |
| `wire` | Peak memory | 223 MiB | 223 MiB | 210 MiB | 210 MiB | 1.06× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.08 µs | 3.1 µs | 11.5 µs | 11.5 µs | 0.268× | Loro |
| `crdt` | Operation p95 | 3.4 µs | 3.71 µs | 12.2 µs | 12.3 µs | 0.278× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 8.6 µs | 8.66 µs | 9.39 µs | 9.51 µs | 0.916× |  |
| `crdt` | Delivery p95 | 9.34 µs | 11.2 µs | 10.8 µs | 10.8 µs | 0.867× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.06× | Yjs |
| `notebook` | Operation p50 | 4.23 µs | 4.24 µs | 12 µs | 12.2 µs | 0.352× | Loro |
| `notebook` | Operation p95 | 4.74 µs | 4.78 µs | 15.2 µs | 24.6 µs | 0.311× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 8.58 µs | 8.63 µs | 10.5 µs | 10.9 µs | 0.816× | Loro |
| `notebook` | Delivery p95 | 9.75 µs | 9.93 µs | 13.9 µs | 21.1 µs | 0.703× | Loro |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.07× | Yjs |
| `wire` | Operation p50 | 10 µs | 10.3 µs | 14.9 µs | 15 µs | 0.673× | Loro |
| `wire` | Operation p95 | 11.3 µs | 11.9 µs | 17.4 µs | 19.2 µs | 0.651× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 152 µs | 159 µs | 247 µs | 248 µs | 0.613× | Loro |
| `wire` | Delivery p95 | 181 µs | 196 µs | 274 µs | 275 µs | 0.662× | Loro |
| `wire` | Bytes on the wire | 164 KiB | 164 KiB | 43.3 KiB | 43.3 KiB | 3.78× | Yjs |
| `wire` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.07× | Yjs |

## Typing, coalesced

The same 1,000 keystrokes written 20 at a time in one transaction (Yjs) or one commit (Loro), as a binding or a server that coalesces a burst does. An operation is one batch of 20.

Scenario `sequential-typing` with batch=20, ops=1000, round=20.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `crdt` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.32× | Yjs |
| `crdt` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3 KiB | 3 KiB | 3.32× | Yjs |
| `crdt` | Measured time | 2.51 ms | 2.54 ms | 6.9 ms | 7.17 ms | 0.364× | Loro |
| `crdt` | Operation p50 | 36.5 µs | 37.8 µs | 125 µs | 127 µs | 0.292× | Loro |
| `crdt` | Operation p95 | 49.7 µs | 57.1 µs | 136 µs | 169 µs | 0.365× | Loro |
| `crdt` | Delivery p50 | 10 µs | 10.3 µs | 10.5 µs | 10.9 µs | 0.951× |  |
| `crdt` | Delivery p95 | 16.4 µs | 27.1 µs | 13 µs | 13.9 µs | 1.26× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 3.01 ms | 3.04 ms | 6.9 ms | 6.94 ms | 0.436× | Loro |
| `notebook` | Operation p50 | 47.4 µs | 47.7 µs | 123 µs | 124 µs | 0.384× | Loro |
| `notebook` | Operation p95 | 58.4 µs | 61.1 µs | 137 µs | 151 µs | 0.426× | Loro |
| `notebook` | Delivery p50 | 9.91 µs | 10.2 µs | 11.3 µs | 11.6 µs | 0.878× | Loro |
| `notebook` | Delivery p95 | 17.5 µs | 22 µs | 16.2 µs | 16.5 µs | 1.08× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 11.3 ms | 11.4 ms | 20.4 ms | 20.7 ms | 0.557× | Loro |
| `wire` | Operation p50 | 51.8 µs | 51.9 µs | 135 µs | 137 µs | 0.384× | Loro |
| `wire` | Operation p95 | 67.5 µs | 69.1 µs | 158 µs | 161 µs | 0.428× | Loro |
| `wire` | Delivery p50 | 167 µs | 169 µs | 264 µs | 270 µs | 0.633× | Loro |
| `wire` | Delivery p95 | 200 µs | 221 µs | 299 µs | 301 µs | 0.667× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 29.6 µs | 31.3 µs | 27.2 µs | 27.9 µs | 1.09× |  |
| `crdt` | Operation p95 | 48.5 µs | 55.4 µs | 36.6 µs | 44.1 µs | 1.33× | Yjs |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 36.8 µs | 38.8 µs | 33.9 µs | 34.4 µs | 1.09× |  |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 30.7 µs | 32.5 µs | 26 µs | 27.6 µs | 1.18× | Yjs |
| `notebook` | Operation p95 | 53.3 µs | 57.3 µs | 31.9 µs | 40.7 µs | 1.67× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 36 µs | 36.9 µs | 35.4 µs | 36.1 µs | 1.02× |  |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 36.6 µs | 39.1 µs | 28.5 µs | 29.6 µs | 1.28× | Yjs |
| `wire` | Operation p95 | 52.1 µs | 58.5 µs | 34.8 µs | 36.4 µs | 1.5× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 241 µs | 247 µs | 340 µs | 344 µs | 0.709× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 36.3 µs | 36.3 µs | 18.2 µs | 18.4 µs | 1.99× | Yjs |
| `crdt` | Operation p95 | 55.6 µs | 58.3 µs | 24.8 µs | 37.1 µs | 2.24× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 55.7 µs | 56 µs | 13.1 µs | 13.2 µs | 4.25× | Yjs |
| `crdt` | Delivery p95 | 88.8 µs | 95.3 µs | 16.9 µs | 25.4 µs | 5.26× | Yjs |
| `crdt` | Document growth | 40.9 KiB | 40.9 KiB | 23.6 KiB | 23.6 KiB | 1.73× | Yjs |
| `notebook` | Operation p50 | 61 µs | 62.3 µs | 33.8 µs | 35.5 µs | 1.8× | Yjs |
| `notebook` | Operation p95 | 91.4 µs | 97.5 µs | 43.5 µs | 87 µs | 2.1× |  |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 58.7 µs | 60 µs | 19.5 µs | 19.9 µs | 3× | Yjs |
| `notebook` | Delivery p95 | 89.8 µs | 97.6 µs | 24.2 µs | 55.6 µs | 3.71× | Yjs |
| `notebook` | Document growth | 55 KiB | 55 KiB | 49.4 KiB | 49.4 KiB | 1.11× | Yjs |
| `wire` | Operation p50 | 69 µs | 69.8 µs | 49.1 µs | 49.4 µs | 1.41× | Yjs |
| `wire` | Operation p95 | 84.4 µs | 86.5 µs | 66.7 µs | 73.8 µs | 1.26× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 270 µs | 273 µs | 286 µs | 288 µs | 0.944× |  |
| `wire` | Delivery p95 | 301 µs | 304 µs | 328 µs | 377 µs | 0.918× |  |
| `wire` | Document growth | 54.7 KiB | 54.7 KiB | 49.4 KiB | 49.4 KiB | 1.11× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.98 µs | 4.06 µs | 6.58 µs | 6.67 µs | 0.604× | Loro |
| `crdt` | Operation p95 | 5.28 µs | 5.32 µs | 7.6 µs | 7.63 µs | 0.694× | Loro |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 21.7 µs | 22.1 µs | 10.3 µs | 10.4 µs | 2.1× | Yjs |
| `crdt` | Delivery p95 | 25.8 µs | 25.9 µs | 11.3 µs | 11.4 µs | 2.28× | Yjs |
| `crdt` | Document growth | -62 B | -62 B | -4.54e+04 B | -4.54e+04 B | 0.00137× | Yjs |
| `notebook` | Operation p50 | 7.17 µs | 7.28 µs | 6.1 µs | 6.16 µs | 1.18× | Yjs |
| `notebook` | Operation p95 | 9.13 µs | 13.4 µs | 7.58 µs | 8.26 µs | 1.2× | Yjs |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 16.1 µs | 16.3 µs | 10.4 µs | 10.6 µs | 1.55× | Yjs |
| `notebook` | Delivery p95 | 20.5 µs | 29.5 µs | 13.1 µs | 13.5 µs | 1.57× | Yjs |
| `notebook` | Document growth | 1.59 KiB | 1.59 KiB | 191 B | 191 B | 8.54× | Yjs |
| `wire` | Operation p50 | 16.3 µs | 16.5 µs | 10.4 µs | 11.5 µs | 1.57× | Yjs |
| `wire` | Operation p95 | 23.5 µs | 27.6 µs | 11.7 µs | 18.4 µs | 2× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 199 µs | 202 µs | 273 µs | 319 µs | 0.729× | Loro |
| `wire` | Delivery p95 | 239 µs | 250 µs | 298 µs | 344 µs | 0.804× | Loro |
| `wire` | Document growth | 1.64 KiB | 1.64 KiB | 191 B | 191 B | 8.8× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 3.69 µs | 3.71 µs | 33.7 µs | 34.2 µs | 0.109× | Loro |
| `crdt` | Operation p95 | 4.88 µs | 5.11 µs | 41.5 µs | 44.2 µs | 0.118× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 25.7 µs | 25.9 µs | 14.1 µs | 14.2 µs | 1.83× | Yjs |
| `crdt` | Delivery p95 | 32.9 µs | 36.3 µs | 18 µs | 20.2 µs | 1.83× | Yjs |
| `crdt` | Document growth | 1.56 KiB | 1.56 KiB | 3.49 KiB | 3.49 KiB | 0.447× | Loro |
| `notebook` | Operation p50 | 9.55 µs | 9.6 µs | 86.8 µs | 88 µs | 0.11× | Loro |
| `notebook` | Operation p95 | 12 µs | 13.1 µs | 102 µs | 105 µs | 0.118× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 16.6 µs | 16.8 µs | 25.2 µs | 25.3 µs | 0.659× | Loro |
| `notebook` | Delivery p95 | 22.2 µs | 24.6 µs | 32.3 µs | 35.4 µs | 0.688× | Loro |
| `notebook` | Document growth | 2.74 KiB | 2.74 KiB | 74.2 KiB | 74.2 KiB | 0.0369× | Loro |
| `wire` | Operation p50 | 20.1 µs | 20.1 µs | 111 µs | 111 µs | 0.181× | Loro |
| `wire` | Operation p95 | 24.1 µs | 25 µs | 127 µs | 129 µs | 0.19× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 203 µs | 204 µs | 325 µs | 328 µs | 0.624× | Loro |
| `wire` | Delivery p95 | 230 µs | 232 µs | 349 µs | 352 µs | 0.661× | Loro |
| `wire` | Document growth | 2.75 KiB | 2.75 KiB | 74.2 KiB | 74.2 KiB | 0.037× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 14.3 ms | 14.5 ms | 119 ms | 119 ms | 0.121× | Loro |
| `crdt` | Operation p50 | 4.53 µs | 4.56 µs | 49.8 µs | 50.3 µs | 0.0908× | Loro |
| `crdt` | Operation p95 | 5.39 µs | 5.45 µs | 77.4 µs | 77.8 µs | 0.0696× | Loro |
| `crdt` | Delivery p50 | 9.21 µs | 9.29 µs | 68.5 µs | 69 µs | 0.134× | Loro |
| `crdt` | Delivery p95 | 10.9 µs | 11.5 µs | 124 µs | 125 µs | 0.0881× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 17.8 ms | 18 ms | 125 ms | 125 ms | 0.142× | Loro |
| `notebook` | Operation p50 | 7.57 µs | 7.67 µs | 54.5 µs | 55.1 µs | 0.139× | Loro |
| `notebook` | Operation p95 | 9.08 µs | 9.27 µs | 82 µs | 82.3 µs | 0.111× | Loro |
| `notebook` | Delivery p50 | 9.5 µs | 9.53 µs | 71.1 µs | 71.4 µs | 0.134× | Loro |
| `notebook` | Delivery p95 | 11.3 µs | 11.6 µs | 126 µs | 127 µs | 0.0897× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 182 ms | 183 ms | 378 ms | 379 ms | 0.482× | Loro |
| `wire` | Operation p50 | 18.1 µs | 18.2 µs | 64.9 µs | 65.5 µs | 0.279× | Loro |
| `wire` | Operation p95 | 20.2 µs | 20.7 µs | 92.6 µs | 93.1 µs | 0.218× | Loro |
| `wire` | Delivery p50 | 160 µs | 160 µs | 313 µs | 315 µs | 0.509× | Loro |
| `wire` | Delivery p95 | 182 µs | 183 µs | 369 µs | 370 µs | 0.494× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.61 ms | 2.66 ms | 15.8 ms | 16.1 ms | 0.165× | Loro |
| `crdt` | Delivery p50 | 72.6 µs | 86.4 µs | 88.5 µs | 93.6 µs | 0.82× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 4.61 ms | 4.76 ms | 18.4 ms | 18.7 ms | 0.25× | Loro |
| `notebook` | Delivery p50 | 74.7 µs | 85.9 µs | 92.9 µs | 100 µs | 0.804× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 5.26 ms | 5.33 ms | 19.3 ms | 19.8 ms | 0.273× | Loro |
| `wire` | Delivery p50 | 345 µs | 381 µs | 549 µs | 557 µs | 0.628× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 158 ms | 159 ms | 9.12 s | 9.13 s | 0.0173× | Loro |
| `crdt` | Operation p50 | 5.15 µs | 5.21 µs | 312 µs | 316 µs | 0.0165× | Loro |
| `crdt` | Operation p95 | 6.07 µs | 6.16 µs | 590 µs | 591 µs | 0.0103× | Loro |
| `crdt` | Delivery p50 | 10.3 µs | 10.3 µs | 599 µs | 603 µs | 0.0172× | Loro |
| `crdt` | Delivery p95 | 12.4 µs | 12.4 µs | 1.13 ms | 1.14 ms | 0.011× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 195 ms | 197 ms | 9.32 s | 9.35 s | 0.0209× | Loro |
| `notebook` | Operation p50 | 8.28 µs | 8.31 µs | 325 µs | 326 µs | 0.0255× | Loro |
| `notebook` | Operation p95 | 9.63 µs | 9.79 µs | 598 µs | 602 µs | 0.0161× | Loro |
| `notebook` | Delivery p50 | 10.8 µs | 10.9 µs | 608 µs | 614 µs | 0.0178× | Loro |
| `notebook` | Delivery p95 | 13.1 µs | 13.5 µs | 1.15 ms | 1.16 ms | 0.0115× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 1.86 s | 1.86 s | 11.2 s | 11.2 s | 0.166× | Loro |
| `wire` | Operation p50 | 18.1 µs | 18.2 µs | 310 µs | 312 µs | 0.0584× | Loro |
| `wire` | Operation p95 | 20.6 µs | 20.7 µs | 563 µs | 566 µs | 0.0366× | Loro |
| `wire` | Delivery p50 | 163 µs | 164 µs | 807 µs | 821 µs | 0.202× | Loro |
| `wire` | Delivery p95 | 185 µs | 186 µs | 1.29 ms | 1.31 ms | 0.144× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 787 KiB | 787 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 26.4 ms | 27.5 ms | 171 ms | 173 ms | 0.155× | Loro |
| `crdt` | Delivery p50 | 94.5 µs | 98.5 µs | 626 µs | 654 µs | 0.151× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 788 KiB | 788 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 43 ms | 43.4 ms | 199 ms | 201 ms | 0.217× | Loro |
| `notebook` | Delivery p50 | 98.5 µs | 99.5 µs | 635 µs | 672 µs | 0.155× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 788 KiB | 788 KiB | 1.15 MiB | 1.15 MiB | 0.671× | Loro |
| `wire` | Measured time | 49.6 ms | 51.2 ms | 205 ms | 207 ms | 0.242× | Loro |
| `wire` | Delivery p50 | 362 µs | 423 µs | 974 µs | 1.03 ms | 0.371× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 4.01 ms | 4.09 ms | 1.33 ms | 1.37 ms | 3.01× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.4 KiB | 13.4 KiB | 14 KiB | 14 KiB | 0.956× |  |
| `notebook` | Catch-up time | 3.97 ms | 4.12 ms | 1.28 ms | 1.33 ms | 3.09× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 13.9 KiB | 13.9 KiB | 14.7 KiB | 14.7 KiB | 0.947× |  |
| `wire` | Catch-up time | 5.19 ms | 5.23 ms | 2.69 ms | 2.76 ms | 1.93× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.977× |  |
