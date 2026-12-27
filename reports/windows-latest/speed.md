# Speed, single consumer: windows-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `26ecc71`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `26ecc71` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 1.1.2 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 3 min 8 s |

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
| `crdt` | Load time | 1.7 ms | 2.05 ms | 2.39 ms | 2.45 ms | 1.41× | Yjs |
| `crdt` | Join time | 578 µs | 709 µs | 2.13 ms | 2.17 ms | 3.68× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 139 µs | 165 µs | 1.32 ms | 1.4 ms | 9.48× | Yjs |
| `crdt` | Decode time | 446 µs | 583 µs | 118 µs | 172 µs | 0.264× | Loro |
| `notebook` | Load time | 3.4 ms | 3.52 ms | 3.91 ms | 3.95 ms | 1.15× | Yjs |
| `notebook` | Join time | 985 µs | 1.05 ms | 2.57 ms | 2.94 ms | 2.61× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 140 µs | 176 µs | 1.88 ms | 2.13 ms | 13.5× | Yjs |
| `notebook` | Decode time | 755 µs | 864 µs | 127 µs | 138 µs | 0.169× | Loro |
| `wire` | Load time | 3.59 ms | 3.69 ms | 3.99 ms | 9.06 ms | 1.11× | Yjs |
| `wire` | Join time | 2.53 ms | 2.7 ms | 3.74 ms | 8.58 ms | 1.48× | Yjs |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 214 µs | 250 µs | 1.83 ms | 2.07 ms | 8.53× | Yjs |
| `wire` | Decode time | 860 µs | 987 µs | 102 µs | 123 µs | 0.119× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 18.4 ms | 18.8 ms | 21.8 ms | 23.2 ms | 1.18× | Yjs |
| `crdt` | Join time | 4.63 ms | 5.83 ms | 24.3 ms | 29.3 ms | 5.26× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.62 ms | 1.66 ms | 14.5 ms | 15.4 ms | 8.96× | Yjs |
| `crdt` | Decode time | 3.53 ms | 4.04 ms | 800 µs | 876 µs | 0.227× | Loro |
| `crdt` | Peak memory | 125 MiB | 125 MiB | 193 MiB | 193 MiB | 1.54× | Yjs |
| `notebook` | Load time | 35.1 ms | 39.7 ms | 36.6 ms | 40.6 ms | 1.04× |  |
| `notebook` | Join time | 12.6 ms | 13.2 ms | 31 ms | 34.6 ms | 2.46× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 2.7 ms | 2.83 ms | 21.4 ms | 22.7 ms | 7.96× | Yjs |
| `notebook` | Decode time | 9.55 ms | 13.2 ms | 866 µs | 913 µs | 0.0907× | Loro |
| `notebook` | Peak memory | 198 MiB | 198 MiB | 249 MiB | 249 MiB | 1.26× | Yjs |
| `wire` | Load time | 34.4 ms | 34.8 ms | 37.7 ms | 38.9 ms | 1.09× |  |
| `wire` | Join time | 13.6 ms | 13.9 ms | 28.3 ms | 32.6 ms | 2.08× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 2.71 ms | 2.77 ms | 21 ms | 22.5 ms | 7.74× | Yjs |
| `wire` | Decode time | 8.35 ms | 9.29 ms | 825 µs | 943 µs | 0.0988× | Loro |
| `wire` | Peak memory | 212 MiB | 212 MiB | 213 MiB | 213 MiB | 1.01× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 8.3 µs | 8.7 µs | 6.5 µs | 7 µs | 0.783× | Loro |
| `crdt` | Operation p95 | 8.8 µs | 9.1 µs | 7.1 µs | 7.6 µs | 0.807× | Loro |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 7 µs | 7.7 µs | 11.3 µs | 12.1 µs | 1.61× | Yjs |
| `crdt` | Delivery p95 | 7.7 µs | 8.4 µs | 12.7 µs | 13.3 µs | 1.65× | Yjs |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 8.8 µs | 8.9 µs | 7.2 µs | 7.5 µs | 0.818× | Loro |
| `notebook` | Operation p95 | 9.4 µs | 9.6 µs | 8.1 µs | 8.1 µs | 0.862× | Loro |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 8 µs | 8.3 µs | 11.7 µs | 12.1 µs | 1.46× | Yjs |
| `notebook` | Delivery p95 | 9.2 µs | 9.4 µs | 13.5 µs | 13.8 µs | 1.47× | Yjs |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 11.6 µs | 11.7 µs | 10.1 µs | 10.2 µs | 0.871× | Loro |
| `wire` | Operation p95 | 12.4 µs | 15.9 µs | 12.6 µs | 14.5 µs | 1.02× |  |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 217 µs | 218 µs | 117 µs | 119 µs | 0.541× | Loro |
| `wire` | Delivery p95 | 253 µs | 275 µs | 142 µs | 157 µs | 0.561× | Loro |
| `wire` | Bytes on the wire | 43.3 KiB | 43.3 KiB | 164 KiB | 164 KiB | 3.78× | Yjs |
| `wire` | Document growth | 1006 B | 1006 B | 2.06 KiB | 2.07 KiB | 2.1× | Yjs |

## Typing, coalesced

The same 1,000 keystrokes written 20 at a time in one transaction (Yjs) or one commit (Loro), as a binding or a server that coalesces a burst does. An operation is one batch of 20.

Scenario `sequential-typing` with batch=20, ops=1000, round=20.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `crdt` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.32× | Yjs |
| `crdt` | Bytes on the wire | 3 KiB | 3 KiB | 9.96 KiB | 9.96 KiB | 3.32× | Yjs |
| `crdt` | Measured time | 4.83 ms | 4.93 ms | 2.28 ms | 2.58 ms | 0.472× | Loro |
| `crdt` | Operation p50 | 86.8 µs | 88.4 µs | 27.4 µs | 32.7 µs | 0.316× | Loro |
| `crdt` | Operation p95 | 101 µs | 112 µs | 38.9 µs | 45.8 µs | 0.384× | Loro |
| `crdt` | Delivery p50 | 7.8 µs | 8.6 µs | 14.1 µs | 16.1 µs | 1.81× | Yjs |
| `crdt` | Delivery p95 | 9.5 µs | 12.8 µs | 20.1 µs | 23.9 µs | 2.12× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 5.15 ms | 5.29 ms | 2.7 ms | 2.79 ms | 0.526× | Loro |
| `notebook` | Operation p50 | 89.9 µs | 90.8 µs | 35.8 µs | 36.2 µs | 0.398× | Loro |
| `notebook` | Operation p95 | 104 µs | 112 µs | 61.2 µs | 63.9 µs | 0.591× | Loro |
| `notebook` | Delivery p50 | 8.8 µs | 10.3 µs | 13.5 µs | 14.1 µs | 1.53× | Yjs |
| `notebook` | Delivery p95 | 13.7 µs | 18.7 µs | 23.3 µs | 24.7 µs | 1.7× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 16.6 ms | 17.1 ms | 9.07 ms | 9.64 ms | 0.545× | Loro |
| `wire` | Operation p50 | 97.9 µs | 98.8 µs | 41.4 µs | 42.2 µs | 0.423× | Loro |
| `wire` | Operation p95 | 112 µs | 115 µs | 61.6 µs | 71.2 µs | 0.551× | Loro |
| `wire` | Delivery p50 | 228 µs | 232 µs | 129 µs | 144 µs | 0.563× | Loro |
| `wire` | Delivery p95 | 271 µs | 297 µs | 164 µs | 194 µs | 0.605× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 18.7 µs | 19.5 µs | 29.9 µs | 31.7 µs | 1.6× | Yjs |
| `crdt` | Operation p95 | 23 µs | 36.4 µs | 56.8 µs | 80.9 µs | 2.47× | Yjs |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 22.9 µs | 23.9 µs | 29.5 µs | 29.8 µs | 1.29× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 19.3 µs | 20.1 µs | 27.3 µs | 30.7 µs | 1.41× | Yjs |
| `notebook` | Operation p95 | 28.7 µs | 37.5 µs | 49.6 µs | 104 µs | 1.73× | Yjs |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 23.4 µs | 24.2 µs | 27.4 µs | 30.9 µs | 1.17× | Yjs |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 23 µs | 26.9 µs | 32.2 µs | 33.7 µs | 1.4× | Yjs |
| `wire` | Operation p95 | 28.4 µs | 34.6 µs | 43.5 µs | 60.2 µs | 1.53× | Yjs |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 288 µs | 329 µs | 174 µs | 177 µs | 0.605× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 12.5 µs | 12.6 µs | 19.7 µs | 20.3 µs | 1.58× | Yjs |
| `crdt` | Operation p95 | 15 µs | 15.4 µs | 40.9 µs | 67.6 µs | 2.73× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 9.8 µs | 10 µs | 27.8 µs | 29.5 µs | 2.84× | Yjs |
| `crdt` | Delivery p95 | 12 µs | 20.7 µs | 46.9 µs | 107 µs | 3.91× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 23.6 µs | 23.9 µs | 28.4 µs | 28.8 µs | 1.2× | Yjs |
| `notebook` | Operation p95 | 28.9 µs | 34.7 µs | 52.1 µs | 59.3 µs | 1.8× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 14.4 µs | 14.6 µs | 27.5 µs | 27.7 µs | 1.91× | Yjs |
| `notebook` | Delivery p95 | 39.8 µs | 40.9 µs | 47 µs | 52.5 µs | 1.18× |  |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 36.1 µs | 36.4 µs | 44 µs | 44.9 µs | 1.22× | Yjs |
| `wire` | Operation p95 | 44.3 µs | 49.8 µs | 73.4 µs | 81.2 µs | 1.66× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 272 µs | 273 µs | 176 µs | 177 µs | 0.647× | Loro |
| `wire` | Delivery p95 | 314 µs | 339 µs | 230 µs | 247 µs | 0.73× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 5.7 µs | 6.2 µs | 8.2 µs | 8.7 µs | 1.44× | Yjs |
| `crdt` | Operation p95 | 6.7 µs | 7.2 µs | 9.6 µs | 13.5 µs | 1.43× | Yjs |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 9.4 µs | 10.7 µs | 20.9 µs | 21.7 µs | 2.22× | Yjs |
| `crdt` | Delivery p95 | 10.9 µs | 12.3 µs | 24.5 µs | 32.7 µs | 2.25× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 5.8 µs | 6.1 µs | 14.3 µs | 15 µs | 2.47× | Yjs |
| `notebook` | Operation p95 | 7.1 µs | 7.4 µs | 19.4 µs | 45.8 µs | 2.73× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 9.3 µs | 10 µs | 13 µs | 13.1 µs | 1.4× | Yjs |
| `notebook` | Delivery p95 | 11.3 µs | 11.7 µs | 16.7 µs | 34.1 µs | 1.48× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 10.9 µs | 11.2 µs | 19.4 µs | 20.7 µs | 1.78× | Yjs |
| `wire` | Operation p95 | 14.1 µs | 15.2 µs | 25.3 µs | 30.4 µs | 1.79× | Yjs |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 561 µs | 572 µs | 120 µs | 122 µs | 0.215× | Loro |
| `wire` | Delivery p95 | 653 µs | 772 µs | 153 µs | 209 µs | 0.234× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 24.7 µs | 25.2 µs | 6.9 µs | 8.3 µs | 0.279× | Loro |
| `crdt` | Operation p95 | 27.4 µs | 28.9 µs | 7.9 µs | 9.3 µs | 0.288× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 12.2 µs | 12.6 µs | 23.5 µs | 27 µs | 1.93× | Yjs |
| `crdt` | Delivery p95 | 14.6 µs | 15.5 µs | 26.5 µs | 29 µs | 1.82× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 62 µs | 63.1 µs | 10.9 µs | 11.1 µs | 0.176× | Loro |
| `notebook` | Operation p95 | 77.8 µs | 80.4 µs | 12.5 µs | 13.5 µs | 0.161× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 19.9 µs | 20.3 µs | 12.7 µs | 13 µs | 0.638× | Loro |
| `notebook` | Delivery p95 | 40.5 µs | 54.5 µs | 14.9 µs | 16.2 µs | 0.368× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 81.1 µs | 81.9 µs | 15.5 µs | 15.5 µs | 0.191× | Loro |
| `wire` | Operation p95 | 106 µs | 112 µs | 19.7 µs | 19.9 µs | 0.186× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 423 µs | 425 µs | 118 µs | 119 µs | 0.279× | Loro |
| `wire` | Delivery p95 | 498 µs | 610 µs | 143 µs | 145 µs | 0.288× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.63 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 66.5 ms | 68.1 ms | 19.8 ms | 21.8 ms | 0.298× | Loro |
| `crdt` | Operation p50 | 28.8 µs | 29.1 µs | 7.2 µs | 7.8 µs | 0.25× | Loro |
| `crdt` | Operation p95 | 42.4 µs | 44.1 µs | 8.1 µs | 9.5 µs | 0.191× | Loro |
| `crdt` | Delivery p50 | 36.8 µs | 37.2 µs | 11.9 µs | 12.7 µs | 0.323× | Loro |
| `crdt` | Delivery p95 | 64.3 µs | 65.7 µs | 13.2 µs | 15.8 µs | 0.205× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 69 ms | 70.2 ms | 22 ms | 22.6 ms | 0.319× | Loro |
| `notebook` | Operation p50 | 31 µs | 32.1 µs | 9 µs | 9.2 µs | 0.29× | Loro |
| `notebook` | Operation p95 | 44.5 µs | 45.4 µs | 10.1 µs | 10.7 µs | 0.227× | Loro |
| `notebook` | Delivery p50 | 37.1 µs | 38.1 µs | 12 µs | 12.1 µs | 0.323× | Loro |
| `notebook` | Delivery p95 | 63.9 µs | 64.7 µs | 13.8 µs | 14.9 µs | 0.216× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 300 ms | 302 ms | 139 ms | 143 ms | 0.465× | Loro |
| `wire` | Operation p50 | 40 µs | 40.2 µs | 14.4 µs | 14.8 µs | 0.36× | Loro |
| `wire` | Operation p95 | 53.8 µs | 54.4 µs | 18.8 µs | 19.4 µs | 0.349× | Loro |
| `wire` | Delivery p50 | 257 µs | 259 µs | 120 µs | 123 µs | 0.468× | Loro |
| `wire` | Delivery p95 | 302 µs | 307 µs | 151 µs | 154 µs | 0.5× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 15 ms | 43.7 ms | 2.67 ms | 2.96 ms | 0.178× | Loro |
| `crdt` | Delivery p50 | 90.5 µs | 148 µs | 168 µs | 192 µs | 1.85× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 16.8 ms | 17.1 ms | 3.58 ms | 3.84 ms | 0.213× | Loro |
| `notebook` | Delivery p50 | 97.6 µs | 104 µs | 121 µs | 136 µs | 1.24× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 19.3 ms | 19.7 ms | 4.36 ms | 4.78 ms | 0.226× | Loro |
| `wire` | Delivery p50 | 888 µs | 928 µs | 536 µs | 579 µs | 0.604× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 4.77 s | 5.14 s | 201 ms | 211 ms | 0.0422× | Loro |
| `crdt` | Operation p50 | 165 µs | 170 µs | 7.6 µs | 7.8 µs | 0.0462× | Loro |
| `crdt` | Operation p95 | 296 µs | 373 µs | 8.7 µs | 12.5 µs | 0.0294× | Loro |
| `crdt` | Delivery p50 | 308 µs | 316 µs | 11.9 µs | 12.8 µs | 0.0386× | Loro |
| `crdt` | Delivery p95 | 571 µs | 722 µs | 14.2 µs | 18.5 µs | 0.0249× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 4.78 s | 4.84 s | 227 ms | 239 ms | 0.0476× | Loro |
| `notebook` | Operation p50 | 167 µs | 170 µs | 9.4 µs | 9.8 µs | 0.0563× | Loro |
| `notebook` | Operation p95 | 304 µs | 307 µs | 11.4 µs | 14.2 µs | 0.0376× | Loro |
| `notebook` | Delivery p50 | 308 µs | 312 µs | 12.3 µs | 13.2 µs | 0.0399× | Loro |
| `notebook` | Delivery p95 | 577 µs | 588 µs | 15.8 µs | 18.5 µs | 0.0274× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 7 s | 7.1 s | 1.4 s | 1.42 s | 0.2× | Loro |
| `wire` | Operation p50 | 172 µs | 175 µs | 14.5 µs | 14.6 µs | 0.0841× | Loro |
| `wire` | Operation p95 | 305 µs | 311 µs | 18.8 µs | 19.3 µs | 0.0616× | Loro |
| `wire` | Delivery p50 | 526 µs | 535 µs | 121 µs | 123 µs | 0.23× | Loro |
| `wire` | Delivery p95 | 806 µs | 815 µs | 148 µs | 154 µs | 0.183× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 156 ms | 159 ms | 17.3 ms | 17.7 ms | 0.111× | Loro |
| `crdt` | Delivery p50 | 366 µs | 384 µs | 69.3 µs | 71.2 µs | 0.19× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 174 ms | 175 ms | 31.6 ms | 32.6 ms | 0.182× | Loro |
| `notebook` | Delivery p50 | 353 µs | 406 µs | 77.3 µs | 84 µs | 0.219× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 187 ms | 193 ms | 37.5 ms | 40.7 ms | 0.201× | Loro |
| `wire` | Delivery p50 | 1.04 ms | 1.13 ms | 362 µs | 490 µs | 0.347× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.19 ms | 1.47 ms | 4.67 ms | 4.89 ms | 3.92× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.17 ms | 1.21 ms | 4.52 ms | 4.72 ms | 3.85× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 3.13 ms | 3.42 ms | 6.56 ms | 6.64 ms | 2.09× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.391× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.994× |  |
