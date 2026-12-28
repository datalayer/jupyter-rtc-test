# Speed, single consumer: ubuntu-latest

Loro and Yjs through the same scenarios. One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

Measured on 2026-12-28, commit `3675aa0`, CI (GitHub Actions ubuntu26 X64).

## Environment

| | |
|---|---|
| Platform | `ubuntu-latest` |
| Ran on | CI (GitHub Actions ubuntu26 X64) |
| Date, commit | 2026-12-28, commit `3675aa0` |
| OS | Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 |
| CPU | AMD EPYC 9V45 96-Core Processor, 4 logical CPUs, x86_64 |
| Memory | 15.6 GiB |
| Python | 3.13.18 (CPython) |
| Node.js | 22.24.0 (on the machine; these suites run in Python) |
| Loro stack | loro 1.19.0, loro-sync 2.2.0 |
| Yjs stack | pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1 |
| Transport | websockets 17.4 |
| Run | full mode, seed 1, 1 warm-up (not counted), 5 repetitions per cell, each cell in its own process |
| Duration | 2 min 58 s |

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
| `crdt` | Load time | 1.68 ms | 4.06 ms | 1.29 ms | 1.35 ms | 1.3× | Yjs |
| `crdt` | Join time | 1.19 ms | 2.75 ms | 399 µs | 407 µs | 2.98× | Yjs |
| `crdt` | Join bytes | 88.1 KiB | 88.1 KiB | 85.5 KiB | 85.5 KiB | 1.03× |  |
| `crdt` | Document size | 179 KiB | 179 KiB | 85.5 KiB | 85.5 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 913 µs | 930 µs | 65.2 µs | 67.3 µs | 14× | Yjs |
| `crdt` | Decode time | 94.5 µs | 102 µs | 221 µs | 236 µs | 0.428× | Loro |
| `notebook` | Load time | 2.83 ms | 3.16 ms | 2.99 ms | 3.14 ms | 0.947× |  |
| `notebook` | Join time | 1.69 ms | 2.46 ms | 733 µs | 771 µs | 2.3× | Yjs |
| `notebook` | Join bytes | 96.6 KiB | 96.6 KiB | 100 KiB | 100 KiB | 0.962× |  |
| `notebook` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.9× | Yjs |
| `notebook` | Encode time | 1.26 ms | 1.34 ms | 91.8 µs | 94.8 µs | 13.8× | Yjs |
| `notebook` | Decode time | 117 µs | 120 µs | 517 µs | 530 µs | 0.226× | Loro |
| `wire` | Load time | 2.9 ms | 3.11 ms | 2.96 ms | 3.07 ms | 0.982× |  |
| `wire` | Join time | 2.54 ms | 2.59 ms | 1.8 ms | 1.86 ms | 1.41× | Yjs |
| `wire` | Join bytes | 191 KiB | 191 KiB | 200 KiB | 200 KiB | 0.955× |  |
| `wire` | Document size | 191 KiB | 191 KiB | 100 KiB | 100 KiB | 1.91× | Yjs |
| `wire` | Encode time | 1.3 ms | 1.33 ms | 96.1 µs | 104 µs | 13.5× | Yjs |
| `wire` | Decode time | 93.6 µs | 110 µs | 523 µs | 538 µs | 0.179× | Loro |

## Open a notebook of 1,000 cells

The same with 1,000 cells.

Scenario `large-notebook-load` with cells=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Load time | 18.2 ms | 19 ms | 16.1 ms | 17.1 ms | 1.13× | Yjs |
| `crdt` | Join time | 13.5 ms | 15.3 ms | 3.75 ms | 3.88 ms | 3.59× | Yjs |
| `crdt` | Join bytes | 884 KiB | 884 KiB | 857 KiB | 857 KiB | 1.03× |  |
| `crdt` | Document size | 1.75 MiB | 1.75 MiB | 857 KiB | 857 KiB | 2.09× | Yjs |
| `crdt` | Encode time | 12.8 ms | 14.7 ms | 915 µs | 939 µs | 14× | Yjs |
| `crdt` | Decode time | 540 µs | 562 µs | 2.15 ms | 2.25 ms | 0.252× | Loro |
| `crdt` | Peak memory | 194 MiB | 194 MiB | 125 MiB | 125 MiB | 1.56× | Yjs |
| `notebook` | Load time | 32.7 ms | 33 ms | 30.2 ms | 30.3 ms | 1.08× |  |
| `notebook` | Join time | 15.3 ms | 15.4 ms | 7.4 ms | 7.47 ms | 2.07× | Yjs |
| `notebook` | Join bytes | 967 KiB | 967 KiB | 1005 KiB | 1005 KiB | 0.962× |  |
| `notebook` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `notebook` | Encode time | 18.1 ms | 19.1 ms | 1.64 ms | 1.68 ms | 11.1× | Yjs |
| `notebook` | Decode time | 556 µs | 579 µs | 5.58 ms | 5.69 ms | 0.0996× | Loro |
| `notebook` | Peak memory | 253 MiB | 253 MiB | 196 MiB | 196 MiB | 1.29× | Yjs |
| `wire` | Load time | 32 ms | 33 ms | 30.3 ms | 30.9 ms | 1.05× |  |
| `wire` | Join time | 18.3 ms | 25.4 ms | 9.53 ms | 9.67 ms | 1.92× | Yjs |
| `wire` | Join bytes | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Document size | 1.85 MiB | 1.85 MiB | 1005 KiB | 1005 KiB | 1.89× | Yjs |
| `wire` | Encode time | 18.3 ms | 18.9 ms | 1.06 ms | 1.11 ms | 17.3× | Yjs |
| `wire` | Decode time | 521 µs | 554 µs | 5.19 ms | 5.24 ms | 0.1× | Loro |
| `wire` | Peak memory | 223 MiB | 223 MiB | 211 MiB | 211 MiB | 1.06× |  |

## Typing, one keystroke per update

1,000 keystrokes at the end of a cell, each its own update; a second, passive client receives each one.

Scenario `sequential-typing` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 1.97 µs | 1.97 µs | 7.76 µs | 7.8 µs | 0.254× | Loro |
| `crdt` | Operation p95 | 2.04 µs | 2.05 µs | 8.07 µs | 8.15 µs | 0.253× | Loro |
| `crdt` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.04× | Yjs |
| `crdt` | Delivery p50 | 7.1 µs | 7.17 µs | 6.09 µs | 6.11 µs | 1.17× | Yjs |
| `crdt` | Delivery p95 | 8.85 µs | 8.89 µs | 6.66 µs | 6.76 µs | 1.33× | Yjs |
| `crdt` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.04× | Yjs |
| `crdt` | Document growth | 2.04 KiB | 2.04 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `notebook` | Operation p50 | 2.43 µs | 2.47 µs | 7.97 µs | 8.05 µs | 0.305× | Loro |
| `notebook` | Operation p95 | 2.53 µs | 2.56 µs | 9.55 µs | 9.7 µs | 0.265× | Loro |
| `notebook` | Update bytes per edit | 82.7 B | 82.7 B | 11.8 B | 11.8 B | 7.03× | Yjs |
| `notebook` | Delivery p50 | 7.36 µs | 7.39 µs | 6.57 µs | 6.72 µs | 1.12× | Yjs |
| `notebook` | Delivery p95 | 9.24 µs | 9.25 µs | 8.45 µs | 8.56 µs | 1.09× |  |
| `notebook` | Bytes on the wire | 162 KiB | 162 KiB | 23 KiB | 23 KiB | 7.03× | Yjs |
| `notebook` | Document growth | 2.05 KiB | 2.05 KiB | 1006 B | 1006 B | 2.08× | Yjs |
| `wire` | Operation p50 | 4.14 µs | 4.28 µs | 10.3 µs | 10.5 µs | 0.402× | Loro |
| `wire` | Operation p95 | 5.41 µs | 5.89 µs | 12.1 µs | 12.8 µs | 0.448× | Loro |
| `wire` | Update bytes per edit | 83.7 B | 83.7 B | 14.8 B | 14.8 B | 5.67× | Yjs |
| `wire` | Delivery p50 | 96.2 µs | 98.6 µs | 173 µs | 178 µs | 0.556× | Loro |
| `wire` | Delivery p95 | 114 µs | 123 µs | 195 µs | 196 µs | 0.584× | Loro |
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
| `crdt` | Measured time | 1.4 ms | 1.48 ms | 4.86 ms | 4.92 ms | 0.289× | Loro |
| `crdt` | Operation p50 | 20.4 µs | 20.7 µs | 88.4 µs | 89.5 µs | 0.231× | Loro |
| `crdt` | Operation p95 | 30.3 µs | 38.8 µs | 96.2 µs | 103 µs | 0.315× | Loro |
| `crdt` | Delivery p50 | 5.74 µs | 5.86 µs | 6.98 µs | 7.23 µs | 0.822× | Loro |
| `crdt` | Delivery p95 | 8.12 µs | 10.4 µs | 7.92 µs | 8.81 µs | 1.03× |  |
| `notebook` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `notebook` | Update bytes | 4.98 KiB | 4.98 KiB | 1.5 KiB | 1.5 KiB | 3.31× | Yjs |
| `notebook` | Bytes on the wire | 9.96 KiB | 9.96 KiB | 3.01 KiB | 3.01 KiB | 3.31× | Yjs |
| `notebook` | Measured time | 1.73 ms | 1.73 ms | 4.91 ms | 5.02 ms | 0.351× | Loro |
| `notebook` | Operation p50 | 27.1 µs | 27.2 µs | 89.3 µs | 90 µs | 0.304× | Loro |
| `notebook` | Operation p95 | 33.7 µs | 34.2 µs | 101 µs | 108 µs | 0.334× | Loro |
| `notebook` | Delivery p50 | 5.92 µs | 5.99 µs | 7.56 µs | 7.76 µs | 0.783× | Loro |
| `notebook` | Delivery p95 | 7.93 µs | 8.46 µs | 10.2 µs | 10.9 µs | 0.779× | Loro |
| `wire` | Update messages | 50 | 50 | 50 | 50 | 1× |  |
| `wire` | Update bytes | 5.03 KiB | 5.03 KiB | 1.65 KiB | 1.65 KiB | 3.05× | Yjs |
| `wire` | Bytes on the wire | 10.1 KiB | 10.1 KiB | 4.95 KiB | 4.95 KiB | 2.03× | Yjs |
| `wire` | Measured time | 6.54 ms | 6.68 ms | 13.7 ms | 13.7 ms | 0.479× | Loro |
| `wire` | Operation p50 | 28.7 µs | 29.2 µs | 91.8 µs | 92.6 µs | 0.312× | Loro |
| `wire` | Operation p95 | 37.9 µs | 46.2 µs | 104 µs | 105 µs | 0.366× | Loro |
| `wire` | Delivery p50 | 95.5 µs | 96.7 µs | 177 µs | 177 µs | 0.541× | Loro |
| `wire` | Delivery p95 | 123 µs | 136 µs | 197 µs | 201 µs | 0.625× | Loro |

## Bulk paste

20 pastes of 5,000 characters at random positions of a cell.

Scenario `bulk-paste`.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 11.5 µs | 12.1 µs | 14.2 µs | 14.6 µs | 0.815× | Loro |
| `crdt` | Operation p95 | 16.2 µs | 22.9 µs | 16.5 µs | 21.9 µs | 0.98× |  |
| `crdt` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `crdt` | Delivery p50 | 14.9 µs | 15.7 µs | 17.4 µs | 17.8 µs | 0.854× | Loro |
| `crdt` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `notebook` | Operation p50 | 12.5 µs | 13.6 µs | 14.9 µs | 15.8 µs | 0.835× | Loro |
| `notebook` | Operation p95 | 24.5 µs | 39.6 µs | 17.8 µs | 23.8 µs | 1.38× |  |
| `notebook` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `notebook` | Delivery p50 | 14.1 µs | 14.9 µs | 18.1 µs | 18.8 µs | 0.78× | Loro |
| `notebook` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |
| `wire` | Operation p50 | 16.8 µs | 17.1 µs | 17.4 µs | 18.4 µs | 0.961× |  |
| `wire` | Operation p95 | 26.8 µs | 41.1 µs | 20.1 µs | 25.8 µs | 1.33× |  |
| `wire` | Update bytes per edit | 4.97 KiB | 4.97 KiB | 4.9 KiB | 4.9 KiB | 1.01× |  |
| `wire` | Delivery p50 | 124 µs | 128 µs | 228 µs | 233 µs | 0.542× | Loro |
| `wire` | Document growth | 197 KiB | 197 KiB | 98 KiB | 98 KiB | 2.01× | Yjs |

## Insert cells

300 cells inserted at random positions of a notebook of 50 cells, by one client.

Scenario `cell-operations` with delete=0, insert=1, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 12.4 µs | 12.5 µs | 12.1 µs | 12.5 µs | 1.02× |  |
| `crdt` | Operation p95 | 20.5 µs | 21.1 µs | 14.9 µs | 15.6 µs | 1.38× | Yjs |
| `crdt` | Update bytes per edit | 173 B | 173 B | 86.6 B | 86.6 B | 2× | Yjs |
| `crdt` | Delivery p50 | 23.1 µs | 23.2 µs | 8.93 µs | 9.15 µs | 2.58× | Yjs |
| `crdt` | Delivery p95 | 33.2 µs | 36.8 µs | 11.9 µs | 12.1 µs | 2.8× | Yjs |
| `crdt` | Document growth | 41.2 KiB | 41.2 KiB | 23.6 KiB | 23.6 KiB | 1.75× | Yjs |
| `notebook` | Operation p50 | 23.8 µs | 24.7 µs | 24.8 µs | 25.6 µs | 0.963× |  |
| `notebook` | Operation p95 | 32.7 µs | 35.1 µs | 28.8 µs | 29.2 µs | 1.14× | Yjs |
| `notebook` | Update bytes per edit | 267 B | 267 B | 175 B | 175 B | 1.53× | Yjs |
| `notebook` | Delivery p50 | 24.6 µs | 25.4 µs | 13.9 µs | 14.3 µs | 1.77× | Yjs |
| `notebook` | Delivery p95 | 34.7 µs | 39.4 µs | 17.6 µs | 18 µs | 1.97× | Yjs |
| `notebook` | Document growth | 54.4 KiB | 54.4 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |
| `wire` | Operation p50 | 40.6 µs | 41.6 µs | 33.4 µs | 34 µs | 1.21× | Yjs |
| `wire` | Operation p95 | 54.5 µs | 55.4 µs | 40.3 µs | 43.9 µs | 1.35× | Yjs |
| `wire` | Update bytes per edit | 268 B | 268 B | 179 B | 179 B | 1.5× | Yjs |
| `wire` | Delivery p50 | 162 µs | 166 µs | 198 µs | 202 µs | 0.816× | Loro |
| `wire` | Delivery p95 | 187 µs | 191 µs | 223 µs | 274 µs | 0.836× | Loro |
| `wire` | Document growth | 54.2 KiB | 54.2 KiB | 49.4 KiB | 49.4 KiB | 1.1× |  |

## Delete cells

300 cells deleted at random positions of a notebook of 350 cells, by one client.

Scenario `cell-operations` with cells=350, delete=1, insert=0, move=0, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.28 µs | 2.33 µs | 4.6 µs | 4.77 µs | 0.497× | Loro |
| `crdt` | Operation p95 | 2.96 µs | 3.12 µs | 5.47 µs | 5.6 µs | 0.542× | Loro |
| `crdt` | Update bytes per edit | 101 B | 101 B | 7.54 B | 7.54 B | 13.4× | Yjs |
| `crdt` | Delivery p50 | 13.6 µs | 13.9 µs | 6.85 µs | 7.29 µs | 1.99× | Yjs |
| `crdt` | Delivery p95 | 15 µs | 15.9 µs | 7.44 µs | 8.36 µs | 2.01× | Yjs |
| `crdt` | Document growth | -121 B | -121 B | -4.54e+04 B | -4.54e+04 B | 0.00267× | Yjs |
| `notebook` | Operation p50 | 3.92 µs | 4.09 µs | 4.46 µs | 4.54 µs | 0.879× | Loro |
| `notebook` | Operation p95 | 5.08 µs | 5.54 µs | 5.64 µs | 5.65 µs | 0.9× |  |
| `notebook` | Update bytes per edit | 111 B | 111 B | 7.56 B | 7.56 B | 14.6× | Yjs |
| `notebook` | Delivery p50 | 10.6 µs | 12.2 µs | 7.11 µs | 7.36 µs | 1.49× | Yjs |
| `notebook` | Delivery p95 | 13.1 µs | 14.9 µs | 8.97 µs | 9.13 µs | 1.46× | Yjs |
| `notebook` | Document growth | 1.6 KiB | 1.6 KiB | 191 B | 191 B | 8.59× | Yjs |
| `wire` | Operation p50 | 8.7 µs | 11.1 µs | 8.55 µs | 8.75 µs | 1.02× |  |
| `wire` | Operation p95 | 17.9 µs | 25.3 µs | 10 µs | 10.4 µs | 1.79× | Yjs |
| `wire` | Update bytes per edit | 112 B | 112 B | 10.6 B | 10.6 B | 10.6× | Yjs |
| `wire` | Delivery p50 | 119 µs | 148 µs | 210 µs | 212 µs | 0.569× | Loro |
| `wire` | Delivery p95 | 154 µs | 195 µs | 230 µs | 246 µs | 0.671× | Loro |
| `wire` | Document growth | 1.62 KiB | 1.62 KiB | 191 B | 191 B | 8.71× | Yjs |

## Move cells

300 moves between random positions of a notebook of 50 cells, by one client. Yjs has no move: the cell is deleted and inserted again as a copy.

Scenario `cell-operations` with delete=0, insert=0, move=1, ops=300.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Operation p50 | 2.01 µs | 2.11 µs | 25.8 µs | 26 µs | 0.0782× | Loro |
| `crdt` | Operation p95 | 2.61 µs | 3.05 µs | 30.3 µs | 34.1 µs | 0.0862× | Loro |
| `crdt` | Update bytes per edit | 88.2 B | 88.2 B | 174 B | 174 B | 0.506× | Loro |
| `crdt` | Delivery p50 | 18.3 µs | 19.1 µs | 11.1 µs | 11.5 µs | 1.65× | Yjs |
| `crdt` | Delivery p95 | 20.7 µs | 24.3 µs | 13.8 µs | 16.4 µs | 1.49× | Yjs |
| `crdt` | Document growth | 1.67 KiB | 1.67 KiB | 3.49 KiB | 3.49 KiB | 0.477× | Loro |
| `notebook` | Operation p50 | 4.81 µs | 4.86 µs | 66.1 µs | 66.4 µs | 0.0727× | Loro |
| `notebook` | Operation p95 | 5.97 µs | 6.34 µs | 76.4 µs | 82 µs | 0.0781× | Loro |
| `notebook` | Update bytes per edit | 106 B | 106 B | 265 B | 265 B | 0.399× | Loro |
| `notebook` | Delivery p50 | 10 µs | 10.7 µs | 22 µs | 22.7 µs | 0.456× | Loro |
| `notebook` | Delivery p95 | 12.2 µs | 13.1 µs | 30.2 µs | 32.7 µs | 0.404× | Loro |
| `notebook` | Document growth | 2.65 KiB | 2.65 KiB | 74.2 KiB | 74.2 KiB | 0.0357× | Loro |
| `wire` | Operation p50 | 8.49 µs | 9.12 µs | 76.5 µs | 77.9 µs | 0.111× | Loro |
| `wire` | Operation p95 | 11.6 µs | 12.3 µs | 88.6 µs | 90.2 µs | 0.131× | Loro |
| `wire` | Update bytes per edit | 107 B | 107 B | 269 B | 269 B | 0.396× | Loro |
| `wire` | Delivery p50 | 107 µs | 113 µs | 222 µs | 225 µs | 0.481× | Loro |
| `wire` | Delivery p95 | 129 µs | 132 µs | 240 µs | 247 µs | 0.538× | Loro |
| `wire` | Document growth | 2.63 KiB | 2.64 KiB | 74.2 KiB | 74.2 KiB | 0.0355× | Loro |

## Streamed output, one update per chunk

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

Scenario `output-streaming` with ops=1000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `crdt` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `crdt` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `crdt` | Measured time | 8.98 ms | 9.05 ms | 61.9 ms | 62.8 ms | 0.145× | Loro |
| `crdt` | Operation p50 | 2.6 µs | 2.63 µs | 27.1 µs | 27.5 µs | 0.0962× | Loro |
| `crdt` | Operation p95 | 2.71 µs | 2.79 µs | 40.4 µs | 42 µs | 0.0672× | Loro |
| `crdt` | Delivery p50 | 6.13 µs | 6.21 µs | 34.2 µs | 34.8 µs | 0.179× | Loro |
| `crdt` | Delivery p95 | 6.58 µs | 6.62 µs | 60.5 µs | 63.7 µs | 0.109× | Loro |
| `notebook` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `notebook` | Update bytes | 122 KiB | 122 KiB | 51 KiB | 51 KiB | 2.39× | Yjs |
| `notebook` | Bytes on the wire | 244 KiB | 244 KiB | 102 KiB | 102 KiB | 2.39× | Yjs |
| `notebook` | Measured time | 10.2 ms | 10.3 ms | 65.7 ms | 72.1 ms | 0.155× | Loro |
| `notebook` | Operation p50 | 3.89 µs | 3.96 µs | 30.7 µs | 32.5 µs | 0.127× | Loro |
| `notebook` | Operation p95 | 4.09 µs | 4.12 µs | 43.4 µs | 47.9 µs | 0.0942× | Loro |
| `notebook` | Delivery p50 | 6.03 µs | 6.08 µs | 35.6 µs | 38.3 µs | 0.169× | Loro |
| `notebook` | Delivery p95 | 6.33 µs | 6.44 µs | 61.8 µs | 69.1 µs | 0.102× | Loro |
| `wire` | Update messages | 1,000 | 1,000 | 1,000 | 1,000 | 1× |  |
| `wire` | Update bytes | 123 KiB | 123 KiB | 54 KiB | 54 KiB | 2.28× | Yjs |
| `wire` | Bytes on the wire | 246 KiB | 246 KiB | 162 KiB | 162 KiB | 1.52× | Yjs |
| `wire` | Measured time | 107 ms | 108 ms | 243 ms | 246 ms | 0.442× | Loro |
| `wire` | Operation p50 | 7.79 µs | 7.86 µs | 38.5 µs | 39.1 µs | 0.202× | Loro |
| `wire` | Operation p95 | 9.28 µs | 9.61 µs | 51.1 µs | 52.7 µs | 0.182× | Loro |
| `wire` | Delivery p50 | 96.8 µs | 97.6 µs | 203 µs | 209 µs | 0.478× | Loro |
| `wire` | Delivery p95 | 111 µs | 113 µs | 234 µs | 239 µs | 0.477× | Loro |

## Streamed output, coalesced

The same 1,000 chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

Scenario `output-streaming` with batch=500, ops=1000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `crdt` | Update bytes | 39.5 KiB | 39.5 KiB | 39.1 KiB | 39.1 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 79.1 KiB | 79.1 KiB | 78.2 KiB | 78.2 KiB | 1.01× |  |
| `crdt` | Measured time | 1.46 ms | 1.56 ms | 10.2 ms | 10.7 ms | 0.143× | Loro |
| `crdt` | Delivery p50 | 39.2 µs | 43.7 µs | 47.7 µs | 50.2 µs | 0.823× | Loro |
| `notebook` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `notebook` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 78.3 KiB | 78.3 KiB | 1.01× |  |
| `notebook` | Measured time | 2.48 ms | 2.52 ms | 12.2 ms | 12.3 ms | 0.203× | Loro |
| `notebook` | Delivery p50 | 39 µs | 43.5 µs | 48.3 µs | 55.2 µs | 0.807× | Loro |
| `wire` | Update messages | 2 | 2 | 2 | 2 | 1× |  |
| `wire` | Update bytes | 39.6 KiB | 39.6 KiB | 39.2 KiB | 39.2 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 79.2 KiB | 79.2 KiB | 117 KiB | 117 KiB | 0.674× | Loro |
| `wire` | Measured time | 3.1 ms | 3.13 ms | 13.3 ms | 13.7 ms | 0.234× | Loro |
| `wire` | Delivery p50 | 214 µs | 232 µs | 360 µs | 371 µs | 0.595× | Loro |

## Long streamed output, one update per chunk

10,000 chunks of 40 characters, every chunk its own update.

Scenario `output-streaming` with ops=10000.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `crdt` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `crdt` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `crdt` | Measured time | 93.1 ms | 97.3 ms | 4.7 s | 4.99 s | 0.0198× | Loro |
| `crdt` | Operation p50 | 2.74 µs | 2.83 µs | 166 µs | 173 µs | 0.0165× | Loro |
| `crdt` | Operation p95 | 3.17 µs | 3.25 µs | 298 µs | 328 µs | 0.0106× | Loro |
| `crdt` | Delivery p50 | 6.27 µs | 6.38 µs | 312 µs | 323 µs | 0.0201× | Loro |
| `crdt` | Delivery p95 | 7.28 µs | 7.82 µs | 576 µs | 632 µs | 0.0126× | Loro |
| `notebook` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `notebook` | Update bytes | 1.2 MiB | 1.2 MiB | 517 KiB | 517 KiB | 2.38× | Yjs |
| `notebook` | Bytes on the wire | 2.4 MiB | 2.4 MiB | 1.01 MiB | 1.01 MiB | 2.38× | Yjs |
| `notebook` | Measured time | 104 ms | 105 ms | 4.74 s | 5.03 s | 0.0219× | Loro |
| `notebook` | Operation p50 | 4.02 µs | 4.06 µs | 166 µs | 169 µs | 0.0242× | Loro |
| `notebook` | Operation p95 | 4.34 µs | 4.54 µs | 301 µs | 346 µs | 0.0144× | Loro |
| `notebook` | Delivery p50 | 6.17 µs | 6.21 µs | 305 µs | 312 µs | 0.0202× | Loro |
| `notebook` | Delivery p95 | 6.58 µs | 6.73 µs | 575 µs | 666 µs | 0.0115× | Loro |
| `wire` | Update messages | 10,000 | 10,000 | 10,000 | 10,000 | 1× |  |
| `wire` | Update bytes | 1.21 MiB | 1.21 MiB | 546 KiB | 546 KiB | 2.27× | Yjs |
| `wire` | Bytes on the wire | 2.42 MiB | 2.42 MiB | 1.6 MiB | 1.6 MiB | 1.51× | Yjs |
| `wire` | Measured time | 1.12 s | 1.12 s | 6.6 s | 6.66 s | 0.169× | Loro |
| `wire` | Operation p50 | 8.23 µs | 8.33 µs | 172 µs | 175 µs | 0.0478× | Loro |
| `wire` | Operation p95 | 9.56 µs | 10.1 µs | 306 µs | 316 µs | 0.0313× | Loro |
| `wire` | Delivery p50 | 102 µs | 102 µs | 487 µs | 490 µs | 0.209× | Loro |
| `wire` | Delivery p95 | 114 µs | 116 µs | 758 µs | 781 µs | 0.151× | Loro |

## Long streamed output, coalesced

The same 10,000 chunks written 500 at a time.

Scenario `output-streaming` with batch=500, ops=10000, round=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `crdt` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `crdt` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `crdt` | Measured time | 14.1 ms | 14.2 ms | 118 ms | 120 ms | 0.12× | Loro |
| `crdt` | Delivery p50 | 32.4 µs | 34.3 µs | 328 µs | 354 µs | 0.0985× | Loro |
| `notebook` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `notebook` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `notebook` | Bytes on the wire | 786 KiB | 786 KiB | 782 KiB | 782 KiB | 1.01× |  |
| `notebook` | Measured time | 25.1 ms | 25.9 ms | 138 ms | 141 ms | 0.182× | Loro |
| `notebook` | Delivery p50 | 36.2 µs | 44.2 µs | 328 µs | 356 µs | 0.11× | Loro |
| `wire` | Update messages | 20 | 20 | 20 | 20 | 1× |  |
| `wire` | Update bytes | 393 KiB | 393 KiB | 391 KiB | 391 KiB | 1.01× |  |
| `wire` | Bytes on the wire | 786 KiB | 786 KiB | 1.15 MiB | 1.15 MiB | 0.67× | Loro |
| `wire` | Measured time | 28.4 ms | 29.8 ms | 148 ms | 153 ms | 0.192× | Loro |
| `wire` | Delivery p50 | 179 µs | 218 µs | 745 µs | 809 µs | 0.24× | Loro |

## Catch-up after an offline period

Three clients each type 500 characters in their own cell while one of them is offline; it then reconnects and both sides catch up.

Scenario `offline-reconnect` with ops=500.

| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |
|---|---|---|---|---|---|---|---|
| `crdt` | Catch-up time | 3.45 ms | 3.47 ms | 951 µs | 991 µs | 3.63× | Yjs |
| `crdt` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.47× | Loro |
| `crdt` | Document size | 13.6 KiB | 13.6 KiB | 14 KiB | 14 KiB | 0.969× |  |
| `notebook` | Catch-up time | 3.4 ms | 3.41 ms | 966 µs | 978 µs | 3.52× | Yjs |
| `notebook` | Catch-up bytes | 9.48 KiB | 9.48 KiB | 20.2 KiB | 20.2 KiB | 0.469× | Loro |
| `notebook` | Document size | 14.4 KiB | 14.4 KiB | 14.7 KiB | 14.7 KiB | 0.976× |  |
| `wire` | Catch-up time | 4.86 ms | 5.03 ms | 2.15 ms | 2.21 ms | 2.25× | Yjs |
| `wire` | Catch-up bytes | 9.51 KiB | 9.51 KiB | 24.3 KiB | 24.3 KiB | 0.391× | Loro |
| `wire` | Document size | 14.6 KiB | 14.6 KiB | 14.7 KiB | 14.7 KiB | 0.995× |  |
