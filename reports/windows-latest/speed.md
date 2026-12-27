# Speed, single consumer: windows-latest

Yjs and Loro through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-27, commit `eaede86`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-27, commit `eaede86` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Loro stack | loro 1.18.0, loro-sync 2.1.0 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 3 min 1 s |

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
| `crdt` | Load time | 1.47 ms | 1.55 ms | 1.93 ms | 2.06 ms | 1.31× | Yjs |
| `crdt` | Join time | 450 µs | 625 µs | 2.04 ms | 2.26 ms | 4.53× | Yjs |
| `crdt` | Join bytes | 85.5 KiB | 85.5 KiB | 88.1 KiB | 88.1 KiB | 1.03× |  |
| `crdt` | Document size | 85.5 KiB | 85.5 KiB | 179 KiB | 179 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 84.2 µs | 136 µs | 1.18 ms | 1.24 ms | 14.1× | Yjs |
| `crdt` | Decode time | 365 µs | 433 µs | 110 µs | 127 µs | 0.301× | Loro |
| `notebook` | Load time | 3.09 ms | 3.14 ms | 3.25 ms | 3.51 ms | 1.05× |  |
| `notebook` | Join time | 943 µs | 984 µs | 2.19 ms | 2.49 ms | 2.33× | Yjs |
| `notebook` | Join bytes | 100 KiB | 100 KiB | 96.6 KiB | 96.6 KiB | 0.962× |  |
| `notebook` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 99.3 µs | 104 µs | 1.6 ms | 1.6 ms | 16.1× | Yjs |
| `notebook` | Decode time | 632 µs | 780 µs | 99.4 µs | 106 µs | 0.157× | Loro |
| `wire` | Load time | 3.33 ms | 4.69 ms | 3.38 ms | 3.69 ms | 1.01× |  |
| `wire` | Join time | 2.49 ms | 3.41 ms | 2.87 ms | 3.49 ms | 1.15× |  |
| `wire` | Join bytes | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Document size | 100 KiB | 100 KiB | 191 KiB | 191 KiB | 1.91× | Yjs |
| `wire` | Encode time | 103 µs | 194 µs | 1.68 ms | 1.78 ms | 16.3× | Yjs |
| `wire` | Decode time | 794 µs | 1.05 ms | 91.4 µs | 105 µs | 0.115× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 16.5 ms | 20.1 ms | 20.4 ms | 24.7 ms | 1.24× |  |
| `crdt` | Join time | 4.66 ms | 5.04 ms | 19.6 ms | 34.3 ms | 4.21× | Yjs |
| `crdt` | Join bytes | 857 KiB | 857 KiB | 884 KiB | 884 KiB | 1.03× |  |
| `crdt` | Document size | 857 KiB | 857 KiB | 1.75 MiB | 1.75 MiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.56 ms | 1.66 ms | 13.9 ms | 17.3 ms | 8.94× | Yjs |
| `crdt` | Decode time | 3.45 ms | 3.98 ms | 740 µs | 939 µs | 0.215× | Loro |
| `crdt` | Peak memory | 126 MiB | 126 MiB | 190 MiB | 190 MiB | 1.5× | Yjs |
| `notebook` | Load time | 30.6 ms | 32.3 ms | 32 ms | 33.2 ms | 1.04× |  |
| `notebook` | Join time | 8.23 ms | 10.7 ms | 21.6 ms | 25.1 ms | 2.62× | Yjs |
| `notebook` | Join bytes | 1005 KiB | 1005 KiB | 967 KiB | 967 KiB | 0.962× |  |
| `notebook` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `notebook` | Encode time | 2.49 ms | 2.5 ms | 17.9 ms | 19.2 ms | 7.2× | Yjs |
| `notebook` | Decode time | 7.12 ms | 7.36 ms | 751 µs | 793 µs | 0.105× | Loro |
| `notebook` | Peak memory | 200 MiB | 200 MiB | 249 MiB | 249 MiB | 1.25× | Yjs |
| `wire` | Load time | 31.5 ms | 33.3 ms | 34.3 ms | 37.8 ms | 1.09× |  |
| `wire` | Join time | 11 ms | 13.3 ms | 24.8 ms | 25.1 ms | 2.24× | Yjs |
| `wire` | Join bytes | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Document size | 1005 KiB | 1005 KiB | 1.85 MiB | 1.85 MiB | 1.89× | Yjs |
| `wire` | Encode time | 2.52 ms | 2.64 ms | 18.2 ms | 18.8 ms | 7.22× | Yjs |
| `wire` | Decode time | 7.19 ms | 8.02 ms | 748 µs | 756 µs | 0.104× | Loro |
| `wire` | Peak memory | 213 MiB | 213 MiB | 217 MiB | 217 MiB | 1.02× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 7.8 µs | 8.1 µs | 6.3 µs | 6.6 µs | 0.808× | Loro |
| `crdt` | Operation p95 | 12.7 µs | 12.8 µs | 6.8 µs | 9.9 µs | 0.535× |  |
| `crdt` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 6.8 µs | 7.2 µs | 11.1 µs | 11.4 µs | 1.63× | Yjs |
| `crdt` | Delivery p95 | 11.1 µs | 11.7 µs | 12 µs | 16.4 µs | 1.08× |  |
| `crdt` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 1006 B | 1006 B | 2.04 KiB | 2.04 KiB | 2.08× | Yjs |
| `notebook` | Operation p50 | 8.4 µs | 8.5 µs | 6.7 µs | 6.9 µs | 0.798× | Loro |
| `notebook` | Operation p95 | 9 µs | 9.1 µs | 7.4 µs | 7.6 µs | 0.822× | Loro |
| `notebook` | Update bytes per edit | 11.8 B | 11.8 B | 82.7 B | 82.7 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 7.8 µs | 8 µs | 11.1 µs | 11.7 µs | 1.42× | Yjs |
| `notebook` | Delivery p95 | 8.9 µs | 9 µs | 12.6 µs | 12.9 µs | 1.42× | Yjs |
| `notebook` | Bytes on the wire | 23 KiB | 23 KiB | 162 KiB | 162 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 1006 B | 1006 B | 2.05 KiB | 2.05 KiB | 2.08× | Yjs |
| `wire` | Operation p50 | 10.3 µs | 10.7 µs | 9.7 µs | 10.1 µs | 0.942× |  |
| `wire` | Operation p95 | 11.6 µs | 11.7 µs | 12.4 µs | 14.7 µs | 1.07× |  |
| `wire` | Update bytes per edit | 14.8 B | 14.8 B | 83.7 B | 83.7 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 208 µs | 218 µs | 118 µs | 124 µs | 0.568× | Loro |
| `wire` | Delivery p95 | 241 µs | 250 µs | 147 µs | 162 µs | 0.609× | Loro |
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
| `crdt` | Measured time | 4.74 ms | 4.78 ms | 2 ms | 2.1 ms | 0.422× | Loro |
| `crdt` | Operation p50 | 85.5 µs | 86.2 µs | 25.3 µs | 25.7 µs | 0.296× | Loro |
| `crdt` | Operation p95 | 98 µs | 112 µs | 36.7 µs | 40.8 µs | 0.374× | Loro |
| `crdt` | Delivery p50 | 7.5 µs | 7.8 µs | 12.7 µs | 13.6 µs | 1.69× | Yjs |
| `crdt` | Delivery p95 | 8.7 µs | 12.4 µs | 16 µs | 21 µs | 1.84× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 1.5 KiB | 1.5 KiB | 4.98 KiB | 4.98 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 3.01 KiB | 3.01 KiB | 9.96 KiB | 9.96 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 4.87 ms | 4.96 ms | 2.32 ms | 2.39 ms | 0.475× | Loro |
| `notebook` | Operation p50 | 86.2 µs | 86.7 µs | 31.5 µs | 31.7 µs | 0.365× | Loro |
| `notebook` | Operation p95 | 98.7 µs | 99.7 µs | 41.5 µs | 54.3 µs | 0.42× | Loro |
| `notebook` | Delivery p50 | 8.4 µs | 8.7 µs | 12.2 µs | 12.6 µs | 1.45× | Yjs |
| `notebook` | Delivery p95 | 12.5 µs | 14.4 µs | 16.9 µs | 23.7 µs | 1.35× | Yjs |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 1.65 KiB | 1.65 KiB | 5.03 KiB | 5.03 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 4.95 KiB | 4.95 KiB | 10.1 KiB | 10.1 KiB | 2.03× | Yjs |
| `wire` | Measured time | 15.8 ms | 16.7 ms | 8.54 ms | 9.34 ms | 0.54× | Loro |
| `wire` | Operation p50 | 90.9 µs | 91.2 µs | 35.6 µs | 36.2 µs | 0.392× | Loro |
| `wire` | Operation p95 | 111 µs | 122 µs | 54 µs | 56 µs | 0.485× | Loro |
| `wire` | Delivery p50 | 216 µs | 222 µs | 126 µs | 129 µs | 0.584× | Loro |
| `wire` | Delivery p95 | 258 µs | 334 µs | 171 µs | 204 µs | 0.663× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 15.8 µs | 15.9 µs | 21.5 µs | 26 µs | 1.36× | Yjs |
| `crdt` | Operation p95 | 24.4 µs | 25 µs | 39.4 µs | 60.7 µs | 1.61× | Yjs |
| `crdt` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 20.2 µs | 20.8 µs | 24.1 µs | 26.9 µs | 1.19× | Yjs |
| `crdt` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 15.9 µs | 17.5 µs | 22.9 µs | 24.3 µs | 1.44× | Yjs |
| `notebook` | Operation p95 | 20.6 µs | 28.6 µs | 50.4 µs | 57.8 µs | 2.45× | Yjs |
| `notebook` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 21.5 µs | 22.3 µs | 23.7 µs | 25.7 µs | 1.1× |  |
| `notebook` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 18.1 µs | 18.9 µs | 28.4 µs | 29.3 µs | 1.57× | Yjs |
| `wire` | Operation p95 | 20.7 µs | 28.4 µs | 41.2 µs | 52.1 µs | 1.99× | Yjs |
| `wire` | Update bytes per edit | 4.9 KiB | 4.9 KiB | 4.97 KiB | 4.97 KiB | 1.01× |  |
| `wire` | Delivery p50 | 263 µs | 272 µs | 166 µs | 171 µs | 0.631× | Loro |
| `wire` | Document growth | 98 KiB | 98 KiB | 197 KiB | 197 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 12.1 µs | 12.1 µs | 18.8 µs | 19.1 µs | 1.55× | Yjs |
| `crdt` | Operation p95 | 14.8 µs | 20.9 µs | 31 µs | 34.7 µs | 2.09× | Yjs |
| `crdt` | Update bytes per edit | 86.6 B | 86.6 B | 173 B | 173 B | 2× | Yjs |
| `crdt` | Delivery p50 | 9.6 µs | 9.7 µs | 26.9 µs | 28.8 µs | 2.8× | Yjs |
| `crdt` | Delivery p95 | 12.5 µs | 19 µs | 44.5 µs | 47.6 µs | 3.56× | Yjs |
| `crdt` | Document growth | 23.6 KiB | 23.6 KiB | 41.2 KiB | 41.2 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 22.6 µs | 23.1 µs | 26.4 µs | 37.3 µs | 1.17× | Yjs |
| `notebook` | Operation p95 | 28.7 µs | 31.5 µs | 49.2 µs | 89.4 µs | 1.71× | Yjs |
| `notebook` | Update bytes per edit | 175 B | 175 B | 267 B | 267 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 14 µs | 14.4 µs | 26 µs | 33.9 µs | 1.86× | Yjs |
| `notebook` | Delivery p95 | 27.7 µs | 39.4 µs | 42.6 µs | 77.5 µs | 1.54× |  |
| `notebook` | Document growth | 49.4 KiB | 49.4 KiB | 54.4 KiB | 54.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 32.8 µs | 32.9 µs | 38.8 µs | 41.3 µs | 1.18× | Yjs |
| `wire` | Operation p95 | 42.9 µs | 47.5 µs | 61.5 µs | 66 µs | 1.43× | Yjs |
| `wire` | Update bytes per edit | 179 B | 179 B | 268 B | 268 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 249 µs | 250 µs | 169 µs | 173 µs | 0.678× | Loro |
| `wire` | Delivery p95 | 289 µs | 351 µs | 213 µs | 226 µs | 0.735× | Loro |
| `wire` | Document growth | 49.4 KiB | 49.4 KiB | 54.2 KiB | 54.2 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 4.8 µs | 4.9 µs | 7.5 µs | 8 µs | 1.56× | Yjs |
| `crdt` | Operation p95 | 5.6 µs | 5.7 µs | 8.6 µs | 9.4 µs | 1.54× | Yjs |
| `crdt` | Update bytes per edit | 7.54 B | 7.54 B | 101 B | 101 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 7.6 µs | 7.9 µs | 18.8 µs | 20.4 µs | 2.47× | Yjs |
| `crdt` | Delivery p95 | 8.6 µs | 8.8 µs | 21.3 µs | 23.1 µs | 2.48× | Yjs |
| `crdt` | Document growth | -4.54e+04 B | -4.54e+04 B | -121 B | -121 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 5.1 µs | 5.1 µs | 7.9 µs | 8 µs | 1.55× | Yjs |
| `notebook` | Operation p95 | 6.1 µs | 6.4 µs | 9.5 µs | 9.8 µs | 1.56× | Yjs |
| `notebook` | Update bytes per edit | 7.56 B | 7.56 B | 111 B | 111 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 8 µs | 8.4 µs | 11.4 µs | 11.7 µs | 1.43× | Yjs |
| `notebook` | Delivery p95 | 9.4 µs | 9.9 µs | 14.6 µs | 15.8 µs | 1.55× | Yjs |
| `notebook` | Document growth | 191 B | 191 B | 1.6 KiB | 1.6 KiB | 8.59× | Yjs |
| `wire` | Operation p50 | 9.5 µs | 10.1 µs | 11.4 µs | 11.5 µs | 1.2× | Yjs |
| `wire` | Operation p95 | 12.1 µs | 15.3 µs | 14.4 µs | 14.6 µs | 1.19× |  |
| `wire` | Update bytes per edit | 10.6 B | 10.6 B | 112 B | 112 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 528 µs | 543 µs | 117 µs | 119 µs | 0.222× | Loro |
| `wire` | Delivery p95 | 609 µs | 863 µs | 148 µs | 152 µs | 0.244× | Loro |
| `wire` | Document growth | 191 B | 191 B | 1.62 KiB | 1.62 KiB | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 23.4 µs | 34.4 µs | 6.3 µs | 7.5 µs | 0.269× | Loro |
| `crdt` | Operation p95 | 26.6 µs | 37.3 µs | 7.2 µs | 8.4 µs | 0.271× | Loro |
| `crdt` | Update bytes per edit | 174 B | 174 B | 88.2 B | 88.2 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 12.1 µs | 17.4 µs | 23.1 µs | 25.8 µs | 1.91× | Yjs |
| `crdt` | Delivery p95 | 13.6 µs | 18.6 µs | 25 µs | 27.9 µs | 1.84× | Yjs |
| `crdt` | Document growth | 3.49 KiB | 3.49 KiB | 1.67 KiB | 1.67 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 57.4 µs | 58.7 µs | 8.4 µs | 8.6 µs | 0.146× | Loro |
| `notebook` | Operation p95 | 78.1 µs | 81.7 µs | 10.1 µs | 10.6 µs | 0.129× | Loro |
| `notebook` | Update bytes per edit | 265 B | 265 B | 106 B | 106 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 17.3 µs | 18.2 µs | 12 µs | 12.4 µs | 0.694× | Loro |
| `notebook` | Delivery p95 | 28.5 µs | 40.1 µs | 14.6 µs | 15.2 µs | 0.512× | Loro |
| `notebook` | Document growth | 74.2 KiB | 74.2 KiB | 2.65 KiB | 2.65 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 74.8 µs | 76.5 µs | 12.5 µs | 12.5 µs | 0.167× | Loro |
| `wire` | Operation p95 | 94.4 µs | 106 µs | 16.3 µs | 20 µs | 0.173× | Loro |
| `wire` | Update bytes per edit | 269 B | 269 B | 107 B | 107 B | 0.396× | Loro |
| `wire` | Delivery p50 | 396 µs | 398 µs | 118 µs | 119 µs | 0.298× | Loro |
| `wire` | Delivery p95 | 449 µs | 583 µs | 145 µs | 163 µs | 0.322× | Loro |
| `wire` | Document growth | 74.2 KiB | 74.2 KiB | 2.63 KiB | 2.64 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 62.4 ms | 62.9 ms | 18.8 ms | 20.3 ms | 0.301× | Loro |
| `crdt` | Operation p50 | 27 µs | 27.2 µs | 6.8 µs | 7.2 µs | 0.252× | Loro |
| `crdt` | Operation p95 | 40.1 µs | 40.1 µs | 7.8 µs | 10 µs | 0.195× | Loro |
| `crdt` | Delivery p50 | 35 µs | 35.2 µs | 11 µs | 12.5 µs | 0.314× | Loro |
| `crdt` | Delivery p95 | 61.1 µs | 61.4 µs | 12.6 µs | 16.1 µs | 0.206× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 51 KiB | 51 KiB | 122 KiB | 122 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 102 KiB | 102 KiB | 244 KiB | 244 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 67 ms | 71.3 ms | 20.3 ms | 22.3 ms | 0.304× | Loro |
| `notebook` | Operation p50 | 30.4 µs | 32.8 µs | 8.3 µs | 8.4 µs | 0.273× | Loro |
| `notebook` | Operation p95 | 43.5 µs | 57.4 µs | 9.2 µs | 12.8 µs | 0.211× | Loro |
| `notebook` | Delivery p50 | 36.4 µs | 38.7 µs | 11.3 µs | 11.4 µs | 0.31× | Loro |
| `notebook` | Delivery p95 | 61.9 µs | 74.8 µs | 12.5 µs | 17.1 µs | 0.202× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 54 KiB | 54 KiB | 123 KiB | 123 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 162 KiB | 162 KiB | 246 KiB | 246 KiB | 1.52× | Yjs |
| `wire` | Measured time | 284 ms | 295 ms | 139 ms | 149 ms | 0.488× | Loro |
| `wire` | Operation p50 | 38.4 µs | 41.5 µs | 13.8 µs | 14.5 µs | 0.359× | Loro |
| `wire` | Operation p95 | 51.2 µs | 51.3 µs | 19.2 µs | 20.8 µs | 0.375× | Loro |
| `wire` | Delivery p50 | 245 µs | 258 µs | 120 µs | 127 µs | 0.491× | Loro |
| `wire` | Delivery p95 | 284 µs | 303 µs | 150 µs | 169 µs | 0.53× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.1 KiB | 39.1 KiB | 39.5 KiB | 39.5 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 78.2 KiB | 78.2 KiB | 79.1 KiB | 79.1 KiB | 1.01× |  |
| `crdt` | Measured time | 13.6 ms | 13.7 ms | 1.53 ms | 1.59 ms | 0.112× | Loro |
| `crdt` | Delivery p50 | 56.4 µs | 72.1 µs | 49.5 µs | 59.8 µs | 0.878× |  |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 78.3 KiB | 78.3 KiB | 79.2 KiB | 79.2 KiB | 1.01× |  |
| `notebook` | Measured time | 15.4 ms | 15.6 ms | 2.79 ms | 2.81 ms | 0.181× | Loro |
| `notebook` | Delivery p50 | 62 µs | 77.1 µs | 55.6 µs | 65.9 µs | 0.897× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.2 KiB | 39.2 KiB | 39.6 KiB | 39.6 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 117 KiB | 117 KiB | 79.2 KiB | 79.2 KiB | 0.674× | Loro |
| `wire` | Measured time | 16.2 ms | 16.5 ms | 3.21 ms | 3.23 ms | 0.198× | Loro |
| `wire` | Delivery p50 | 431 µs | 480 µs | 252 µs | 276 µs | 0.584× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 4.55 s | 4.58 s | 196 ms | 216 ms | 0.043× | Loro |
| `crdt` | Operation p50 | 158 µs | 158 µs | 7.3 µs | 7.9 µs | 0.0463× | Loro |
| `crdt` | Operation p95 | 288 µs | 290 µs | 8.4 µs | 11.9 µs | 0.0292× | Loro |
| `crdt` | Delivery p50 | 296 µs | 296 µs | 11.5 µs | 13.1 µs | 0.0389× | Loro |
| `crdt` | Delivery p95 | 557 µs | 561 µs | 14.3 µs | 19.2 µs | 0.0257× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 517 KiB | 517 KiB | 1.2 MiB | 1.2 MiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 1.01 MiB | 1.01 MiB | 2.4 MiB | 2.4 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 4.62 s | 4.63 s | 216 ms | 223 ms | 0.0466× | Loro |
| `notebook` | Operation p50 | 162 µs | 169 µs | 8.8 µs | 9.1 µs | 0.0542× | Loro |
| `notebook` | Operation p95 | 291 µs | 293 µs | 10.6 µs | 10.7 µs | 0.0364× | Loro |
| `notebook` | Delivery p50 | 297 µs | 312 µs | 11.9 µs | 12.5 µs | 0.0401× | Loro |
| `notebook` | Delivery p95 | 557 µs | 561 µs | 14.3 µs | 15.4 µs | 0.0257× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 546 KiB | 546 KiB | 1.21 MiB | 1.21 MiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 1.6 MiB | 1.6 MiB | 2.42 MiB | 2.42 MiB | 1.51× | Yjs |
| `wire` | Measured time | 7.05 s | 7.36 s | 1.43 s | 1.44 s | 0.202× | Loro |
| `wire` | Operation p50 | 170 µs | 170 µs | 13.7 µs | 13.8 µs | 0.0807× | Loro |
| `wire` | Operation p95 | 304 µs | 329 µs | 18.7 µs | 19.9 µs | 0.0616× | Loro |
| `wire` | Delivery p50 | 516 µs | 524 µs | 121 µs | 123 µs | 0.235× | Loro |
| `wire` | Delivery p95 | 799 µs | 964 µs | 158 µs | 159 µs | 0.198× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `crdt` | Measured time | 140 ms | 141 ms | 14.4 ms | 15.1 ms | 0.103× | Loro |
| `crdt` | Delivery p50 | 318 µs | 344 µs | 42.4 µs | 44.9 µs | 0.133× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 782 KiB | 782 KiB | 786 KiB | 786 KiB | 1.01× |  |
| `notebook` | Measured time | 155 ms | 157 ms | 25.8 ms | 26.3 ms | 0.166× | Loro |
| `notebook` | Delivery p50 | 320 µs | 336 µs | 44.2 µs | 48.2 µs | 0.138× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 391 KiB | 391 KiB | 393 KiB | 393 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 1.15 MiB | 1.15 MiB | 786 KiB | 786 KiB | 0.67× | Loro |
| `wire` | Measured time | 165 ms | 168 ms | 29.3 ms | 30.8 ms | 0.178× | Loro |
| `wire` | Delivery p50 | 696 µs | 715 µs | 212 µs | 238 µs | 0.305× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Yjs median | Yjs p95 | Loro median | Loro p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 1.11 ms | 1.15 ms | 3.87 ms | 3.99 ms | 3.47× | Yjs |
| `crdt` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.47× | Loro |
| `crdt` | Document size | 14 KiB | 14 KiB | 13.6 KiB | 13.6 KiB | 0.969× |  |
| `notebook` | Catch-up time | 1.07 ms | 1.09 ms | 3.84 ms | 4.06 ms | 3.6× | Yjs |
| `notebook` | Catch-up bytes | 20.2 KiB | 20.2 KiB | 9.48 KiB | 9.48 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.7 KiB | 14.7 KiB | 14.4 KiB | 14.4 KiB | 0.976× |  |
| `wire` | Catch-up time | 2.6 ms | 2.84 ms | 5.58 ms | 6.02 ms | 2.14× | Yjs |
| `wire` | Catch-up bytes | 24.3 KiB | 24.3 KiB | 9.51 KiB | 9.51 KiB | 0.391× | Loro |
| `wire` | Document size | 14.7 KiB | 14.7 KiB | 14.6 KiB | 14.6 KiB | 0.994× |  |
