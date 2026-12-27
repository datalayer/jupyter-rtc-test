[![Datalayer](https://images.datalayer.io/legacy/datalayer-25.svg)](https://datalayer.ai)

[![Become a Sponsor](https://img.shields.io/static/v1?label=Become%20a%20Sponsor&message=%E2%9D%A4&logo=GitHub&style=flat&color=1ABC9C)](https://github.com/sponsors/datalayer)

# 🪐 🧑‍🤝‍🧑 💪 Jupyter RTC Test

> Yjs versus Loro for real-time collaboration on Jupyter notebooks, measured.

Jupyter keeps the copies of a notebook that several people edit in agreement with a CRDT. Today that is Yjs, through `jupyter-collaboration`. [loro-sync](https://github.com/datalayer/loro-sync) does the same job on [Loro](https://loro.dev). This repository runs **the same operations on both** and publishes what it measures: how fast, how many bytes, and whether the notebook is right at the end.

## What is compared

| Level | Yjs | Loro |
|---|---|---|
| CRDT library | `pycrdt` | `loro` |
| Notebook model | `jupyter_ydoc.YNotebook` | loro-sync `NotebookModel` |
| Room server, clients over websockets on localhost | `pycrdt.websocket` | `loro_sync.rooms` |

On each: cold open of a notebook of 100 and 1,000 cells, typing one character at a time, bulk paste, cell insert, delete and move, streamed output (1,000 and 10,000 chunks, one update per chunk and coalesced), two clients typing in one cell, catch-up after an offline period; document size, encode and decode time, memory. Every edit is drawn from a seeded generator, so both sides receive the same ones, and every run is checked: the replicas must agree, on the expected content.

## Results

<!-- BENCHMARK:BEGIN -->
Measured on 2026-12-27, commit `e502d1b+dirty`, local run (a laptop under a 5 GiB memory cap, with other work running; loro-sync from its unreleased working tree, which still reports 1.0.9).

- Machine: AMD Ryzen 7 PRO 7840U w/ Radeon 780M Graphics, 16 CPUs, Linux-6.8.0-149-generic-x86_64-with-glibc2.35, memory cap 5.0 GiB
- Python 3.13.11; pycrdt 0.14.13, pycrdt-websocket 0.16.9, jupyter-ydoc 4.2.1, loro 1.10.3, loro-sync 1.0.9
- Seed 1, 1 warm-up, 5 repetitions; every figure is the median of the repetitions.

Each cell reads **Yjs / Loro**. The better of the two is in bold when the difference is larger than 10% and the two spreads do not overlap; no bold means the run cannot tell them apart.

**Cold open of a notebook of 100 cells**

One client writes the notebook (load), a second one opens it (join). Each cell has 400 characters of source and one output of 400 characters.

| | CRDT library | Notebook model | Room server, websockets |
|---|---|---|---|
| Load time | **1.95 ms** / 2.95 ms | 3.97 ms / 4.75 ms | **3.57 ms** / 4.18 ms |
| Join time | **715 µs** / 2.43 ms | **1.17 ms** / 2.97 ms | **2.11 ms** / 3.85 ms |
| Join bytes | 85.5 KiB / 88.1 KiB | 100 KiB / 96.6 KiB | 100 KiB / 191 KiB |
| Document size | **85.5 KiB** / 179 KiB | **100 KiB** / 191 KiB | **100 KiB** / 191 KiB |
| Encode time | **128 µs** / 1.31 ms | **180 µs** / 2.21 ms | **110 µs** / 2.18 ms |
| Decode time | 376 µs / **134 µs** | 828 µs / **109 µs** | 708 µs / **102 µs** |

**Cold open of a notebook of 1,000 cells**

The same with 1,000 cells.

| | CRDT library | Notebook model | Room server, websockets |
|---|---|---|---|
| Load time | **20.7 ms** / 26.7 ms | **35.8 ms** / 41.4 ms | **34.5 ms** / 40.6 ms |
| Join time | **5.19 ms** / 24.1 ms | **9.73 ms** / 34.5 ms | **12.8 ms** / 33.4 ms |
| Join bytes | 857 KiB / 884 KiB | 1005 KiB / 967 KiB | **1005 KiB** / 1.85 MiB |
| Document size | **857 KiB** / 1.75 MiB | **1005 KiB** / 1.85 MiB | **1005 KiB** / 1.85 MiB |
| Encode time | **971 µs** / 18.7 ms | **1.93 ms** / 30.9 ms | **2.31 ms** / 29.8 ms |
| Decode time | 2.83 ms / **454 µs** | 6.72 ms / **850 µs** | 6.24 ms / **588 µs** |
| Peak memory | **171 MiB** / 379 MiB | **242 MiB** / 375 MiB | **213 MiB** / 300 MiB |

**Typing, one character at a time**

1,000 keystrokes at the end of a cell; a second client receives each one.

| | CRDT library | Notebook model | Room server, websockets |
|---|---|---|---|
| Operation p50 | 9.04 µs / **6.39 µs** | 9.3 µs / **7.49 µs** | **11.5 µs** / 16 µs |
| Operation p95 | 9.52 µs / **6.82 µs** | 11.6 µs / **8.12 µs** | **14.4 µs** / 20.8 µs |
| Update bytes per edit | **11.8 B** / 82.7 B | **11.8 B** / 82.7 B | **14.8 B** / 83.7 B |
| Delivery p50 | **7.38 µs** / 9.87 µs | **8.09 µs** / 9.96 µs | 203 µs / **115 µs** |
| Delivery p95 | **8.12 µs** / 10.5 µs | 10.6 µs / 10.7 µs | 231 µs / **140 µs** |
| Document growth | **1006 B** / 2.04 KiB | **1006 B** / 2.05 KiB | **1006 B** / 2.06 KiB |

**Bulk paste**

20 pastes of 5,000 characters at random positions of a cell.

| | CRDT library | Notebook model | Room server, websockets |
|---|---|---|---|
| Operation p50 | **25.9 µs** / 43.8 µs | 25.1 µs / 38.5 µs | **21.8 µs** / 45.7 µs |
| Operation p95 | **38.2 µs** / 62.9 µs | 43.8 µs / 57.3 µs | **24.9 µs** / 51.5 µs |
| Update bytes per edit | 4.9 KiB / 4.97 KiB | 4.9 KiB / 4.97 KiB | 4.9 KiB / 4.97 KiB |
| Delivery p50 | **25.1 µs** / 54.6 µs | **25.5 µs** / 50.3 µs | 290 µs / **194 µs** |
| Document growth | **98 KiB** / 197 KiB | **98 KiB** / 197 KiB | **98 KiB** / 197 KiB |

**Cell insert, delete and move**

300 operations on a notebook of 50 cells (4 inserts for 3 deletes and 3 moves), by one client.

| | CRDT library | Notebook model | Room server, websockets |
|---|---|---|---|
| Operation p50 | 13.1 µs / 13.3 µs | 25.9 µs / **19.2 µs** | 40.3 µs / **28 µs** |
| Operation p95 | **29.1 µs** / 34 µs | 69 µs / **43.8 µs** | 94.6 µs / **55.1 µs** |
| Update bytes per edit | **73.2 B** / 126 B | **136 B** / 175 B | **140 B** / 176 B |
| Delivery p50 | **9.71 µs** / 35.6 µs | 16.3 µs / **13.5 µs** | 363 µs / **141 µs** |
| Document growth | **2.56 KiB** / 19 KiB | 37.8 KiB / **25.4 KiB** | 37.8 KiB / **25.4 KiB** |

**Streamed output, 1,000 chunks, one update per chunk**

1,000 chunks of 40 characters appended to one stream output; every chunk is its own update.

| | CRDT library | Notebook model | Room server, websockets |
|---|---|---|---|
| Update messages | 1,000 / 1,000 | 1,000 / 1,000 | 1,000 / 1,000 |
| Update bytes | **51 KiB** / 122 KiB | **51 KiB** / 122 KiB | **54 KiB** / 123 KiB |
| Measured time | 67.7 ms / **28.2 ms** | 77.6 ms / **33.1 ms** | 293 ms / **157 ms** |
| Operation p50 | 30.6 µs / **10.8 µs** | 36.5 µs / **14.2 µs** | 41.7 µs / **24.6 µs** |
| Delivery p50 | 38 µs / **15.5 µs** | 41.3 µs / **16.5 µs** | 245 µs / **127 µs** |

**Streamed output, 1,000 chunks, coalesced by 500**

The same chunks written 500 at a time in one transaction (Yjs) or one commit (Loro), as a server that coalesces a burst does.

| | CRDT library | Notebook model | Room server, websockets |
|---|---|---|---|
| Update messages | 2 / 2 | 2 / 2 | 2 / 2 |
| Update bytes | 39.1 KiB / 39.5 KiB | 39.2 KiB / 39.6 KiB | 39.2 KiB / 39.6 KiB |
| Measured time | 12.6 ms / **2.85 ms** | 15.7 ms / **4.5 ms** | 16 ms / **5.27 ms** |
| Delivery p50 | **75.2 µs** / 185 µs | **92.3 µs** / 208 µs | 624 µs / 560 µs |

**Streamed output, 10,000 chunks, one update per chunk**

10,000 chunks of 40 characters.

| | CRDT library | Notebook model | Room server, websockets |
|---|---|---|---|
| Update messages | 10,000 / 10,000 | 10,000 / 10,000 | 10,000 / 10,000 |
| Update bytes | **517 KiB** / 1.2 MiB | **517 KiB** / 1.2 MiB | **546 KiB** / 1.21 MiB |
| Measured time | 4.79 s / **1.08 s** | 4.81 s / **1.08 s** | 7.21 s / **2.29 s** |
| Operation p50 | 165 µs / **34.5 µs** | 170 µs / **35.5 µs** | 183 µs / **47.1 µs** |
| Delivery p50 | 305 µs / **61.1 µs** | 310 µs / **59.7 µs** | 506 µs / **171 µs** |

**Streamed output, 10,000 chunks, coalesced by 500**

10,000 chunks written 500 at a time.

| | CRDT library | Notebook model | Room server, websockets |
|---|---|---|---|
| Update messages | 20 / 20 | 20 / 20 | 20 / 20 |
| Update bytes | 391 KiB / 393 KiB | 391 KiB / 393 KiB | 391 KiB / 393 KiB |
| Measured time | 139 ms / **27.3 ms** | 148 ms / **48 ms** | 167 ms / **50.1 ms** |
| Delivery p50 | 390 µs / **237 µs** | 359 µs / **297 µs** | 998 µs / **512 µs** |

**Two clients typing in the same cell**

Both clients type a character at a random position, then wait until both hold the same text; 500 times. At the real-server level this is the round trip through the room server.

| | CRDT library | Notebook model | Room server, websockets |
|---|---|---|---|
| Delivery p50 | **13.3 µs** / 46.1 µs | **14.4 µs** / 51.3 µs | 345 µs / **220 µs** |
| Delivery p95 | **16.1 µs** / 54.8 µs | **18.4 µs** / 62.9 µs | 390 µs / **247 µs** |
| Time to convergence | **13.4 µs** / 47.6 µs | **14 µs** / 59.6 µs | 350 µs / **216 µs** |
| Update bytes per edit | **14.1 B** / 94.7 B | **14.1 B** / 94.7 B | **17.1 B** / 95.7 B |
| Bytes on the wire | **27.5 KiB** / 185 KiB | **27.5 KiB** / 185 KiB | **50 KiB** / 187 KiB |

**Catch-up after an offline period**

Three clients each type 500 characters while one of them is offline; it then reconnects and both sides catch up.

| | CRDT library | Notebook model | Room server, websockets |
|---|---|---|---|
| Catch-up time | **1.24 ms** / 7.12 ms | **1.27 ms** / 6.93 ms | **2.36 ms** / 8.04 ms |
| Catch-up bytes | 20.2 KiB / **9.49 KiB** | 20.2 KiB / **9.49 KiB** | 24.3 KiB / **9.51 KiB** |
| Document size | 14 KiB / 13.7 KiB | 14.7 KiB / 14.4 KiB | 14.7 KiB / 14.7 KiB |
<!-- BENCHMARK:END -->

### Reproduce

```bash
pip install pycrdt pycrdt-websocket jupyter_ydoc loro "loro-sync>=1.1.0" websockets psutil
python -m jupyter_rtc_test suite --output benchmark.json
```

A few minutes on a laptop. `python -m jupyter_rtc_test readme benchmark.json` writes the section above from that file. The [Benchmark workflow](./.github/workflows/benchmark.yaml) runs both on every push to `main` and every week, keeps `benchmark.json` as an artifact, and commits this section when the figures changed.

### Read the numbers

- A cell reads **Yjs / Loro**: the median of 5 repetitions after a warm-up. Bold marks the better one only when the difference is larger than 10% and the two spreads do not overlap; no bold means this run cannot tell them apart.
- **One run on one shared runner.** Trust ratios more than absolute times, and large differences more than small ones. The JSON artifact has every repetition.
- **Python bindings of two Rust libraries**, as a Jupyter server runs them. A browser runs `yjs` in JavaScript and `loro-crdt` in WebAssembly: `npm run bench:node` measures those, and they are not in the table.
- **Room server level:** server and clients share one process on localhost, so times include both sides and no network.
- **Not measured:** the browser and its editor, the kernel, persistence, presence, undo, many rooms on one server, network latency, documents with a long history. The Jupyter server level runs on Yjs only (`--level jupyter`): the Loro server path is not there yet.
- **Coalescing is a choice of the server, not of the library.** "One update per chunk" is what both libraries do when each output chunk is its own transaction or commit; "coalesced by 500" is the same chunks grouped. Compare like with like.

[Method](./docs/method.md) has the details and the limits.

## Correctness

The same harness checks the result of every run. Where the two stacks differ ([details](./docs/correctness.md)):

| | Yjs | Loro |
|---|---|---|
| Two clients move the same cell | the cell is there twice | once |
| A cell is moved while another client types in it | the typing is lost | kept |
| The server rebuilds a room from the file, clients come back with their copy | every cell twice | notebook model: once; a plain list of cells: twice |
| Two clients set the same source at once | the text twice | the text twice |

```bash
python -m jupyter_rtc_test run --scenario trouble --level crdt,notebook,wire
```

## More

- [Method](./docs/method.md): what is compared, how it is measured, the limits.
- [Scenarios](./docs/scenarios.md): the suite, the scenario format, how to add one.
- [Results](./docs/results.md): the result file, the metrics, your own runs, comparing two runs, the dashboard.
- [Correctness](./docs/correctness.md): the trouble spots and why they happen.
- [Architecture](./docs/architecture.md): the two paths behind one interface.
- [Command line](./docs/cli.md).
- [Tests](./docs/tests.md) and [development environment](./docs/environment.md).

The measured stacks: [Yjs](https://github.com/yjs/yjs) and [Yrs](https://github.com/y-crdt/y-crdt), [pycrdt](https://github.com/y-crdt/pycrdt), [Jupyter YDoc](https://github.com/jupyter-server/jupyter_ydoc), [Jupyter Collaboration](https://github.com/jupyterlab/jupyter-collaboration); [Loro](https://github.com/loro-dev/loro), [loro-sync](https://github.com/datalayer/loro-sync).

The stress tests of Jupyter collaboration are discussed [in an issue on the JupyterLab repository](https://github.com/jupyterlab/jupyterlab/issues/14532).

## ⚖️ License

Copyright (c) 2023 Datalayer, Inc.

Released under the terms of the BSD 3-Clause license (see [LICENSE](./LICENSE)).

This repository contains source code taken from the various repositories under `BSD-3` or `MIT` license. 
