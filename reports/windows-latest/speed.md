# Speed, single consumer: windows-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-29, commit `13ff81f`, CI (GitHub Actions win25-vs2026 X64).

## Environment

| | |
|---|---|
| Platform | `windows-latest` |
| Ran on | CI (GitHub Actions win25-vs2026 X64) |
| Date, commit | 2026-12-29, commit `13ff81f` |
| OS | Windows-2025Server-10.0.26100-SP0 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, AMD64 |
| Memory | 16.0 GiB |
| Python | 3.13.17 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.21.3, loro-sync 2.2.2 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 3 min 12 s |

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
| `crdt` | Load time | 2.54 ms | 2.55 ms | 1.82 ms | 2.23 ms | 1.4× | Yjs |
| `crdt` | Join time | 1.83 ms | 1.88 ms | 609 µs | 723 µs | 3.01× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 178 KiB | 178 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 1.24 ms | 1.48 ms | 116 µs | 189 µs | 10.7× | Yjs |
| `crdt` | Decode time | 131 µs | 154 µs | 377 µs | 408 µs | 0.347× | Loro |
| `notebook` | Load time | 4.24 ms | 4.33 ms | 3.31 ms | 3.5 ms | 1.28× | Yjs |
| `notebook` | Join time | 2.13 ms | 2.23 ms | 956 µs | 990 µs | 2.23× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.84 ms | 1.88 ms | 110 µs | 164 µs | 16.6× | Yjs |
| `notebook` | Decode time | 156 µs | 163 µs | 711 µs | 913 µs | 0.219× | Loro |
| `wire` | Load time | 4.33 ms | 4.55 ms | 3.66 ms | 3.72 ms | 1.18× | Yjs |
| `wire` | Join time | 3.65 ms | 3.73 ms | 2.4 ms | 2.76 ms | 1.52× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `wire` | Encode time | 1.78 ms | 2 ms | 190 µs | 229 µs | 9.35× | Yjs |
| `wire` | Decode time | 129 µs | 164 µs | 757 µs | 849 µs | 0.171× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 23.1 ms | 23.9 ms | 18.3 ms | 20.3 ms | 1.26× | Yjs |
| `crdt` | Join time | 21.4 ms | 22.2 ms | 5.26 ms | 6.1 ms | 4.08× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.08× | Yjs |
| `crdt` | Encode time | 15 ms | 15.5 ms | 1.71 ms | 1.73 ms | 8.77× | Yjs |
| `crdt` | Decode time | 864 µs | 925 µs | 4 ms | 4.19 ms | 0.216× | Loro |
| `crdt` | Peak memory | 202 MiB | 202 MiB | 126 MiB | 126 MiB | 1.59× | Yjs |
| `notebook` | Load time | 41.3 ms | 43.9 ms | 36 ms | 41 ms | 1.15× |  |
| `notebook` | Join time | 26.8 ms | 34.5 ms | 10.3 ms | 12.2 ms | 2.61× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 22.1 ms | 23.2 ms | 2.72 ms | 2.74 ms | 8.12× | Yjs |
| `notebook` | Decode time | 1 ms | 1.1 ms | 7.73 ms | 10.4 ms | 0.13× | Loro |
| `notebook` | Peak memory | 259 MiB | 259 MiB | 200 MiB | 200 MiB | 1.3× | Yjs |
| `wire` | Load time | 40.5 ms | 43.1 ms | 36.8 ms | 41.4 ms | 1.1× |  |
| `wire` | Join time | 25.7 ms | 26.6 ms | 14 ms | 15.5 ms | 1.83× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 19.7 ms | 20.1 ms | 2.77 ms | 2.79 ms | 7.1× | Yjs |
| `wire` | Decode time | 978 µs | 1.15 ms | 9.45 ms | 10.7 ms | 0.104× | Loro |
| `wire` | Peak memory | 223 MiB | 223 MiB | 213 MiB | 213 MiB | 1.05× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.5 µs | 2.7 µs | 8.5 µs | 8.6 µs | 0.294× | Loro |
| `crdt` | Operation p95 | 2.7 µs | 2.8 µs | 8.9 µs | 13.8 µs | 0.303× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 7.9 µs | 8.2 µs | 7.4 µs | 7.8 µs | 1.07× |  |
| `crdt` | Delivery p95 | 8.9 µs | 9.1 µs | 8.1 µs | 12.3 µs | 1.1× |  |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.06× | Yjs |
| `notebook` | Operation p50 | 3.4 µs | 3.4 µs | 9.1 µs | 9.2 µs | 0.374× | Loro |
| `notebook` | Operation p95 | 3.7 µs | 4.5 µs | 9.6 µs | 9.7 µs | 0.385× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 7.8 µs | 7.9 µs | 8.5 µs | 8.7 µs | 0.918× |  |
| `notebook` | Delivery p95 | 9.1 µs | 10.5 µs | 9.6 µs | 9.6 µs | 0.948× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.03 KiB | 2.03 KiB | 1006 B | 1006 B | 2.07× | Yjs |
| `wire` | Operation p50 | 5.2 µs | 5.3 µs | 11.3 µs | 11.7 µs | 0.46× | Loro |
| `wire` | Operation p95 | 6.6 µs | 7.2 µs | 12.6 µs | 13 µs | 0.524× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 111 µs | 111 µs | 204 µs | 205 µs | 0.541× | Loro |
| `wire` | Delivery p95 | 143 µs | 148 µs | 240 µs | 245 µs | 0.595× | Loro |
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
| `crdt` | Measured time | 1.93 ms | 2.06 ms | 5.25 ms | 5.33 ms | 0.367× | Loro |
| `crdt` | Operation p50 | 27.3 µs | 27.8 µs | 94.2 µs | 95.6 µs | 0.29× | Loro |
| `crdt` | Operation p95 | 34.8 µs | 46.8 µs | 109 µs | 110 µs | 0.319× | Loro |
| `crdt` | Delivery p50 | 8.1 µs | 8.3 µs | 8.7 µs | 9.1 µs | 0.931× |  |
| `crdt` | Delivery p95 | 14 µs | 18.2 µs | 9.8 µs | 10.6 µs | 1.43× | Yjs |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 2.34 ms | 2.38 ms | 5.34 ms | 5.49 ms | 0.437× | Loro |
| `notebook` | Operation p50 | 35.5 µs | 35.5 µs | 94.8 µs | 95.3 µs | 0.374× | Loro |
| `notebook` | Operation p95 | 58.3 µs | 59.8 µs | 110 µs | 115 µs | 0.529× | Loro |
| `notebook` | Delivery p50 | 8.3 µs | 8.5 µs | 9.6 µs | 10 µs | 0.865× | Loro |
| `notebook` | Delivery p95 | 12.6 µs | 14.9 µs | 13.3 µs | 15.2 µs | 0.947× |  |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 8.49 ms | 8.79 ms | 16.2 ms | 16.5 ms | 0.525× | Loro |
| `wire` | Operation p50 | 39.2 µs | 39.3 µs | 102 µs | 104 µs | 0.382× | Loro |
| `wire` | Operation p95 | 61.9 µs | 70.4 µs | 125 µs | 157 µs | 0.497× | Loro |
| `wire` | Delivery p50 | 121 µs | 121 µs | 210 µs | 211 µs | 0.576× | Loro |
| `wire` | Delivery p95 | 157 µs | 166 µs | 249 µs | 273 µs | 0.633× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 21.9 µs | 23.6 µs | 17.6 µs | 18.8 µs | 1.24× | Yjs |
| `crdt` | Operation p95 | 40 µs | 51.5 µs | 21.5 µs | 32.6 µs | 1.86× |  |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 30.4 µs | 30.6 µs | 23.6 µs | 24.3 µs | 1.29× | Yjs |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 25.2 µs | 26.3 µs | 18.5 µs | 18.9 µs | 1.36× | Yjs |
| `notebook` | Operation p95 | 60.6 µs | 71.2 µs | 22.3 µs | 27.5 µs | 2.72× | Yjs |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 30.6 µs | 31.2 µs | 24.4 µs | 26.3 µs | 1.25× | Yjs |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 29.1 µs | 31.2 µs | 21 µs | 21.9 µs | 1.39× | Yjs |
| `wire` | Operation p95 | 55.7 µs | 62.9 µs | 23.9 µs | 26.9 µs | 2.33× | Yjs |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 182 µs | 184 µs | 276 µs | 280 µs | 0.66× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 18.1 µs | 18.5 µs | 13.6 µs | 13.8 µs | 1.33× | Yjs |
| `crdt` | Operation p95 | 31.5 µs | 40.2 µs | 16.4 µs | 64.7 µs | 1.92× |  |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 29.1 µs | 29.4 µs | 10.8 µs | 10.8 µs | 2.69× | Yjs |
| `crdt` | Delivery p95 | 48.4 µs | 65.5 µs | 13.6 µs | 63.4 µs | 3.56× |  |
| `crdt` | Document growth | 40.9 KiB | 40.9 KiB | 23.6 KiB | 23.6 KiB | 1.73× | Yjs |
| `notebook` | Operation p50 | 31.4 µs | 32 µs | 25.9 µs | 30.6 µs | 1.21× | Yjs |
| `notebook` | Operation p95 | 60.5 µs | 62.5 µs | 32.1 µs | 43.7 µs | 1.88× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 30.2 µs | 31.6 µs | 15.9 µs | 19 µs | 1.9× | Yjs |
| `notebook` | Delivery p95 | 51.2 µs | 56.4 µs | 38.8 µs | 40.3 µs | 1.32× | Yjs |
| `notebook` | Document growth | 55 KiB | 55 KiB | 49.4 KiB | 49.4 KiB | 1.11× | Yjs |
| `wire` | Operation p50 | 48.5 µs | 50.2 µs | 36.8 µs | 37.1 µs | 1.32× | Yjs |
| `wire` | Operation p95 | 79.7 µs | 87.7 µs | 51.4 µs | 53.4 µs | 1.55× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 184 µs | 188 µs | 232 µs | 234 µs | 0.79× | Loro |
| `wire` | Delivery p95 | 235 µs | 266 µs | 283 µs | 304 µs | 0.83× | Loro |
| `wire` | Document growth | 54.7 KiB | 54.7 KiB | 49.4 KiB | 49.4 KiB | 1.11× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.9 µs | 3 µs | 5.7 µs | 5.7 µs | 0.509× | Loro |
| `crdt` | Operation p95 | 4.2 µs | 4.3 µs | 6.9 µs | 7.4 µs | 0.609× | Loro |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 19.3 µs | 19.7 µs | 9.5 µs | 10.4 µs | 2.03× | Yjs |
| `crdt` | Delivery p95 | 23.9 µs | 25.6 µs | 12.4 µs | 12.7 µs | 1.93× | Yjs |
| `crdt` | Document growth | -62 B | -62 B | -4.54e+04 B | -4.54e+04 B | 0.00137× | Yjs |
| `notebook` | Operation p50 | 5.7 µs | 5.8 µs | 5.7 µs | 6 µs | 1× |  |
| `notebook` | Operation p95 | 7.2 µs | 7.4 µs | 6.9 µs | 7.1 µs | 1.04× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 14.3 µs | 14.8 µs | 9.2 µs | 9.5 µs | 1.55× | Yjs |
| `notebook` | Delivery p95 | 17.6 µs | 17.9 µs | 10.9 µs | 12.2 µs | 1.61× | Yjs |
| `notebook` | Document growth | 1.59 KiB | 1.59 KiB | 191 B | 191 B | 8.54× | Yjs |
| `wire` | Operation p50 | 9.5 µs | 9.6 µs | 8.6 µs | 9 µs | 1.1× |  |
| `wire` | Operation p95 | 15 µs | 15.8 µs | 10.6 µs | 17.5 µs | 1.42× |  |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 130 µs | 133 µs | 225 µs | 228 µs | 0.579× | Loro |
| `wire` | Delivery p95 | 188 µs | 207 µs | 260 µs | 431 µs | 0.723× | Loro |
| `wire` | Document growth | 1.64 KiB | 1.64 KiB | 191 B | 191 B | 8.8× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.2 µs | 2.2 µs | 25.1 µs | 25.6 µs | 0.0876× | Loro |
| `crdt` | Operation p95 | 3.1 µs | 3.1 µs | 27.5 µs | 29.3 µs | 0.113× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 21.8 µs | 24.2 µs | 12.8 µs | 13.5 µs | 1.7× | Yjs |
| `crdt` | Delivery p95 | 24.1 µs | 26.9 µs | 15 µs | 16 µs | 1.61× | Yjs |
| `crdt` | Document growth | 1.56 KiB | 1.56 KiB | 3.49 KiB | 3.49 KiB | 0.447× | Loro |
| `notebook` | Operation p50 | 6.9 µs | 7.2 µs | 63.2 µs | 63.8 µs | 0.109× | Loro |
| `notebook` | Operation p95 | 8.6 µs | 8.7 µs | 79.5 µs | 91.5 µs | 0.108× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 14.1 µs | 15.2 µs | 20.4 µs | 20.9 µs | 0.691× | Loro |
| `notebook` | Delivery p95 | 16.8 µs | 18 µs | 35.6 µs | 52.5 µs | 0.472× | Loro |
| `notebook` | Document growth | 2.74 KiB | 2.74 KiB | 74.2 KiB | 74.2 KiB | 0.0369× | Loro |
| `wire` | Operation p50 | 11.6 µs | 11.8 µs | 80.6 µs | 81.5 µs | 0.144× | Loro |
| `wire` | Operation p95 | 15.4 µs | 16.1 µs | 110 µs | 112 µs | 0.14× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 131 µs | 134 µs | 253 µs | 259 µs | 0.518× | Loro |
| `wire` | Delivery p95 | 161 µs | 164 µs | 305 µs | 329 µs | 0.527× | Loro |
| `wire` | Document growth | 2.75 KiB | 2.75 KiB | 74.2 KiB | 74.2 KiB | 0.037× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 11.9 ms | 12.1 ms | 68.2 ms | 68.4 ms | 0.175× | Loro |
| `crdt` | Operation p50 | 3.2 µs | 3.2 µs | 29.5 µs | 29.7 µs | 0.108× | Loro |
| `crdt` | Operation p95 | 3.8 µs | 3.8 µs | 43.3 µs | 43.6 µs | 0.0878× | Loro |
| `crdt` | Delivery p50 | 8.2 µs | 8.3 µs | 38.5 µs | 38.5 µs | 0.213× | Loro |
| `crdt` | Delivery p95 | 9.4 µs | 9.7 µs | 65.9 µs | 66.3 µs | 0.143× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 14.1 ms | 14.2 ms | 73.1 ms | 73.3 ms | 0.193× | Loro |
| `notebook` | Operation p50 | 5.1 µs | 5.1 µs | 33 µs | 33.2 µs | 0.155× | Loro |
| `notebook` | Operation p95 | 5.9 µs | 6 µs | 47.2 µs | 47.6 µs | 0.125× | Loro |
| `notebook` | Delivery p50 | 8.2 µs | 8.4 µs | 39.2 µs | 39.4 µs | 0.209× | Loro |
| `notebook` | Delivery p95 | 9.7 µs | 9.9 µs | 67.5 µs | 67.9 µs | 0.144× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 128 ms | 133 ms | 283 ms | 286 ms | 0.451× | Loro |
| `wire` | Operation p50 | 9.6 µs | 9.7 µs | 41.3 µs | 41.9 µs | 0.232× | Loro |
| `wire` | Operation p95 | 12.2 µs | 13.5 µs | 56.5 µs | 60.3 µs | 0.216× | Loro |
| `wire` | Delivery p50 | 113 µs | 114 µs | 238 µs | 240 µs | 0.476× | Loro |
| `wire` | Delivery p95 | 144 µs | 153 µs | 286 µs | 296 µs | 0.502× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 2.12 ms | 2.14 ms | 14.7 ms | 17.3 ms | 0.144× | Loro |
| `crdt` | Delivery p50 | 57.6 µs | 58.5 µs | 67.5 µs | 93.3 µs | 0.853× | Loro |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 3.72 ms | 3.94 ms | 17 ms | 17.3 ms | 0.219× | Loro |
| `notebook` | Delivery p50 | 61.2 µs | 176 µs | 81.2 µs | 84.9 µs | 0.754× |  |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 4.35 ms | 4.48 ms | 18 ms | 18.3 ms | 0.242× | Loro |
| `wire` | Delivery p50 | 328 µs | 380 µs | 544 µs | 600 µs | 0.604× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 126 ms | 130 ms | 4.89 s | 4.93 s | 0.0258× | Loro |
| `crdt` | Operation p50 | 3.4 µs | 3.5 µs | 169 µs | 170 µs | 0.0201× | Loro |
| `crdt` | Operation p95 | 4.1 µs | 4.7 µs | 311 µs | 312 µs | 0.0132× | Loro |
| `crdt` | Delivery p50 | 8.7 µs | 8.8 µs | 318 µs | 318 µs | 0.0274× | Loro |
| `crdt` | Delivery p95 | 10.4 µs | 12.2 µs | 600 µs | 603 µs | 0.0173× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 146 ms | 146 ms | 4.95 s | 4.98 s | 0.0295× | Loro |
| `notebook` | Operation p50 | 5.4 µs | 5.5 µs | 174 µs | 174 µs | 0.0311× | Loro |
| `notebook` | Operation p95 | 6.2 µs | 6.4 µs | 313 µs | 315 µs | 0.0198× | Loro |
| `notebook` | Delivery p50 | 8.7 µs | 8.7 µs | 320 µs | 322 µs | 0.0272× | Loro |
| `notebook` | Delivery p95 | 10.2 µs | 10.2 µs | 597 µs | 605 µs | 0.0171× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 1.32 s | 1.33 s | 7.09 s | 7.13 s | 0.186× | Loro |
| `wire` | Operation p50 | 9.7 µs | 9.8 µs | 179 µs | 182 µs | 0.0541× | Loro |
| `wire` | Operation p95 | 12.1 µs | 12.2 µs | 321 µs | 325 µs | 0.0377× | Loro |
| `wire` | Delivery p50 | 118 µs | 119 µs | 525 µs | 531 µs | 0.224× | Loro |
| `wire` | Delivery p95 | 144 µs | 151 µs | 818 µs | 828 µs | 0.177× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 787 KiB | 787 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 20.3 ms | 20.9 ms | 151 ms | 156 ms | 0.134× | Loro |
| `crdt` | Delivery p50 | 70 µs | 82.6 µs | 339 µs | 356 µs | 0.206× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 788 KiB | 788 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 34.8 ms | 35.7 ms | 169 ms | 175 ms | 0.206× | Loro |
| `notebook` | Delivery p50 | 76.9 µs | 83.1 µs | 350 µs | 358 µs | 0.219× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 394 KiB | 394 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 788 KiB | 788 KiB | 1.15 MiB | 1.15 MiB | 0.671× | Loro |
| `wire` | Measured time | 39.7 ms | 41.1 ms | 183 ms | 186 ms | 0.217× | Loro |
| `wire` | Delivery p50 | 287 µs | 288 µs | 797 µs | 856 µs | 0.36× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 3.7 ms | 5.85 ms | 1.24 ms | 1.26 ms | 2.98× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.4 KiB | 13.4 KiB | 14 KiB | 14 KiB | 0.956× |  |
| `notebook` | Catch-up time | 3.57 ms | 4.44 ms | 1.21 ms | 1.25 ms | 2.95× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 13.9 KiB | 13.9 KiB | 14.7 KiB | 14.7 KiB | 0.947× |  |
| `wire` | Catch-up time | 5.15 ms | 5.46 ms | 2.98 ms | 3.01 ms | 1.73× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.392× | Loro |
| `wire` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.977× |  |
