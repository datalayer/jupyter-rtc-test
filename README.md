[![Datalayer](https://images.datalayer.io/legacy/datalayer-25.svg)](https://datalayer.ai)

[![Become a Sponsor](https://img.shields.io/static/v1?label=Become%20a%20Sponsor&message=%E2%9D%A4&logo=GitHub&style=flat&color=1ABC9C)](https://github.com/sponsors/datalayer)

# 🪐 🧑‍🤝‍🧑 💪 Jupyter RTC Test

> Yjs versus Loro for real-time collaboration on Jupyter notebooks, measured: first whether the notebook is right at the end, then how fast.

<!-- BENCHMARK:BEGIN -->
**Loro versus Yjs at a glance.** A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

> **Overall, over 3 platforms:** with many concurrent consumers, at the largest level reached, **Loro** is the faster one (ahead in 13 of 27 comparisons, Yjs in 8, 6 too close to call) (6 more are not compared: only Loro ended them on the right notebook, Yjs diverged); with a single consumer **Loro** is the faster one (ahead in 20 of 39 comparisons, Yjs in 14, 5 too close to call).

**Reliability first.** A slow notebook is an annoyance; a wrong one is lost work. In the run of commit `7b5f0f2`, on the 3 platforms: Loro ended every level of 33 of 33 stress scenarios on the right notebook. Yjs failed 6 stress scenarios to converge and ended every level of 27 of 33 stress scenarios on the right notebook.

```text
How many times faster, measure by measure, on ubuntu-latest. Bars start at 1×, where both take the same time.

     Yjs faster │ Loro faster
                │                                       One consumer, over a room server
         1.6× ██│                                         Open a notebook of 100 cells
                ≈                                         Open a notebook of 1,000 cells
                │██████ 2.4×                              Typing, one keystroke per update
                │████ 2.1×                                Typing, coalesced
          1.1× █│                                         Bulk paste
          1.2× █│                                         Insert cells
                │█ 1.1×                                   Delete cells
                │███████████████████████████████ 8.8×     Move cells
                │██████ 2.6×                              Streamed output, one update per chunk
                │██████████████ 4.5×                      Streamed output, coalesced
                │██████████████████████████ 7.6×          Long streamed output, one update per chunk
                │████████████████ 5.1×                    Long streamed output, coalesced
      2.3× █████│                                         Catch-up after an offline period
                │                                       Many consumers, time for all to agree, at the largest level reached
                ≈                                         Every client types in the same cell, 100 clients
          1.1× █│                                         Every client edits across the notebook, 100 clients
          1.3× █│                                         Every client inserts cells, 100 clients
          1.2× █│                                         Every client deletes cells, 100 clients
                │ only Loro ended right                   Every client moves cells, 100 clients
       2.1× ████│                                         Cells are inserted and deleted while others type in them, 100 clients
                │ only Loro ended right                   Cells are moved while others edit them, 100 clients
         1.4× ██│                                         Clients go offline, edit and come back together, 50 clients
 3.5× ██████████│                                         A few clients paste while the others type, one reads late, 100 clients
                ≈                                         Outputs, metadata and execution counts change while the source is typed, 50 clients
                ≈                                         A long session: 150 rounds on one notebook, 10 clients
```

| | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|
| Measured on | CI (GitHub Actions ubuntu26 X64), 2026-12-28, commit `7b5f0f2`, AMD EPYC 7763 64-Core Processor | CI (GitHub Actions macos26 ARM64), 2026-12-28, commit `7b5f0f2`, Apple M1 (Virtual) | CI (GitHub Actions win25-vs2026 X64), 2026-12-28, commit `7b5f0f2`, INTEL(R) XEON(R) PLATINUM 8573C |
| **Speed, single consumer** (room server, websockets) |  |  |  |
| Open a notebook of 100 cells: join time | **Yjs** 1.5× | ≈ | **Yjs** 1.5× |
| Open a notebook of 1,000 cells: load time | **Loro** 1.2× | ≈ | ≈ |
| Typing, one keystroke per update: operation p50 | **Loro** 1.5× | ≈ | ≈ |
| Typing, coalesced: measured time | **Loro** 1.9× | **Loro** 1.5× | **Loro** 1.7× |
| Bulk paste: operation p50 | **Yjs** 1.2× | **Yjs** 2.1× | **Yjs** 1.8× |
| Insert cells: operation p50 | **Yjs** 1.2× | **Yjs** 2.1× | **Yjs** 1.4× |
| Delete cells: operation p50 | **Yjs** 1.4× | **Yjs** 2.6× | **Yjs** 1.4× |
| Move cells: operation p50 | **Loro** 5.8× | **Loro** 4× | **Loro** 5.4× |
| Streamed output, one update per chunk: measured time | **Loro** 1.9× | **Loro** 1.4× | **Loro** 1.9× |
| Streamed output, coalesced: measured time | **Loro** 4.5× | **Loro** 4× | **Loro** 4.7× |
| Long streamed output, one update per chunk: measured time | **Loro** 4.6× | **Loro** 3.7× | **Loro** 4.8× |
| Long streamed output, coalesced: measured time | **Loro** 5.1× | **Loro** 5.2× | **Loro** 5.3× |
| Catch-up after an offline period: catch-up time | **Yjs** 2.3× | **Yjs** 2× | **Yjs** 2.3× |
| Better in | Loro 8, Yjs 5, ≈ 0 | Loro 6, Yjs 4, ≈ 3 | Loro 6, Yjs 5, ≈ 2 |
| **Stress, many concurrent consumers** (time for all to agree, by number of clients) |  |  |  |
| Every client types in the same cell | 2: **Loro** 1.5× · 10: **Loro** 1.7× · 50: **Loro** 1.6× · 100: **Loro** 1.5× | 2: **Loro** 1.4× · 10: ≈ · 50: **Loro** 1.5× | 2: **Loro** 1.3× · 10: **Loro** 1.6× · 50: **Loro** 1.8× |
| Every client edits across the notebook | 2: **Loro** 1.3× · 10: **Loro** 1.4× · 50: **Loro** 1.4× · 100: **Loro** 1.2× | 2: ≈ · 10: ≈ · 50: ≈ | 2: ≈ · 10: **Loro** 1.4× · 50: **Loro** 1.5× |
| Every client inserts cells | 2: **Yjs** 1.2× · 10: ≈ · 50: **Loro** 1.1× · 100: ≈ | 2: **Yjs** 1.3× · 10: **Yjs** 1.5× · 50: **Yjs** 1.2× | 2: **Yjs** 1.3× · 10: ≈ · 50: ≈ |
| Every client deletes cells | 2: **Yjs** 2.4× · 10: **Yjs** 1.4× · 50: **Loro** 1.3× · 100: **Loro** 1.2× | 2: **Yjs** 2.2× · 10: ≈ · 50: ≈ | 2: **Yjs** 2.8× · 10: **Yjs** 1.1× · 50: **Loro** 1.4× |
| Every client moves cells | 2: **Loro** 1.7× · 10: **Loro** only (Yjs converged to another value) · 50: **Loro** only · 100: **Loro** only | 2: ≈ · 10: **Loro** only (Yjs converged to another value) · 50: **Loro** only | 2: **Loro** 1.3× · 10: **Loro** only (Yjs converged to another value) · 50: **Loro** only |
| Cells are inserted and deleted while others type in them | 2: ≈ · 10: ≈ · 50: **Yjs** 1.1× · 100: **Yjs** 1.4× | 2: **Yjs** 1.1× · 10: **Yjs** 1.3× · 50: **Yjs** 1.3× | 2: ≈ · 10: **Yjs** 1.2× · 50: ≈ |
| Cells are moved while others edit them | 2: **Loro** only (Yjs converged to another value) · 10: **Loro** only · 50: **Loro** only · 100: **Loro** only | 2: **Loro** only (Yjs converged to another value) · 10: **Loro** only · 50: **Loro** only | 2: **Loro** only (Yjs converged to another value) · 10: **Loro** only · 50: **Loro** only |
| Clients go offline, edit and come back together | 2: **Loro** 1.3× · 10: **Loro** 1.1× · 50: ≈ | 2: ≈ · 10: ≈ · 50: **Yjs** 1.2× | 2: **Yjs** 1.2× · 10: ≈ · 50: **Yjs** 1.6× |
| A few clients paste while the others type, one reads late | 2: ≈ · 10: **Loro** 1.1× · 50: **Yjs** 2× · 100: **Yjs** 2.3× | 2: ≈ · 10: ≈ · 50: **Yjs** 2.7× | 2: ≈ · 10: ≈ · 50: **Yjs** 1.7× |
| Outputs, metadata and execution counts change while the source is typed | 2: **Loro** 1.2× · 10: **Loro** 1.3× · 50: **Loro** 1.2× | 2: ≈ · 10: ≈ · 50: **Loro** 1.2× | 2: ≈ · 10: **Loro** 1.2× · 50: **Loro** 1.4× |
| A long session: 150 rounds on one notebook | 2: **Loro** 1.9× · 10: **Loro** 1.1× | 2: ≈ · 10: **Loro** 1.1× | 2: **Loro** 1.6× · 10: **Loro** 1.1× |
| Largest level that ended correct | Loro: the top level in all 11 scenarios. Yjs: the top level in 9 of 11 scenarios; every client moves cells: 2 of 100; cells are moved while others edit them: none of 100 | Loro: the top level in all 11 scenarios. Yjs: the top level in 9 of 11 scenarios; every client moves cells: 2 of 50; cells are moved while others edit them: none of 50 | Loro: the top level in all 11 scenarios. Yjs: the top level in 9 of 11 scenarios; every client moves cells: 2 of 50; cells are moved while others edit them: none of 50 |
| **Converged to another value than expected** | Yjs at 10 clients, every client moves cells: 5 duplicated cell ids; Yjs at 2 clients, cells are moved while others edit them: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | Yjs at 10 clients, every client moves cells: 5 duplicated cell ids; Yjs at 2 clients, cells are moved while others edit them: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 | Yjs at 10 clients, every client moves cells: 5 duplicated cell ids; Yjs at 2 clients, cells are moved while others edit them: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 |
| Detailed reports | [speed](reports/ubuntu-latest/speed.md) · [stress](reports/ubuntu-latest/stress.md) | [speed](reports/macos-latest/speed.md) · [stress](reports/macos-latest/stress.md) | [speed](reports/windows-latest/speed.md) · [stress](reports/windows-latest/stress.md) |

Every figure, with medians and p95, is in the detailed reports; [the summary](reports/SUMMARY.md) has the three levels of the speed suite and the stress limits. A column named `local` was measured on a developer machine, not in CI.
<!-- BENCHMARK:END -->

Jupyter keeps the copies of a notebook that several people edit in agreement with a CRDT. Today that is Yjs, through `jupyter-collaboration`. [loro-sync](https://github.com/datalayer/loro-sync) does the same job on [Loro](https://loro.dev). This repository runs **the same operations on both**, on Linux, macOS and Windows, and publishes what it measures: how fast, how many bytes, how many clients at once, and whether the notebook is right at the end.

The table above is written by a program from the last complete run. Each column says where it was measured: a CI platform, or `local` (a developer machine) until CI has published a run.

## What is compared

| Level | Yjs | Loro |
|---|---|---|
| `crdt`: the CRDT library | `pycrdt` | `loro` |
| `notebook`: the notebook model | `jupyter_ydoc.YNotebook` | nbmodel `NotebookModel` |
| `wire`: a room server, clients over websockets on localhost | `pycrdt.websocket` | `loro_sync.rooms` |

Every edit is drawn from a seeded generator, so both sides receive the same ones, and every run is checked: the replicas must agree, on the expected content.

**A tree, not a list.** Loro has a data structure Yjs does not have: a movable tree. In nbmodel a notebook is a tree and every cell is a node with its own identity, so the API works on nodes: insert, delete and move are each one operation that keeps the cell's id, text, outputs and metadata together. Yjs offers lists, maps and text, and no move: `jupyter_ydoc` moves a cell by deleting it and inserting a copy, so two concurrent moves of one cell leave two copies. The stress suite measures both sides of this, in the cell insert, delete and move scenarios.

## The two suites

**Speed, single consumer.** One client edits and a second, passive one receives, so nothing is concurrent: this is the cost of each operation. Opening a notebook (load, join, save, read back, document size), typing one keystroke per update and coalesced, bulk paste, inserting, deleting and moving cells, streaming output per chunk and coalesced, catching up after an offline period, with the bytes each one puts on the wire. Each is run at the three levels above, once to warm up and then 5 times; the reports give the median and the p95 of those repetitions.

**Stress, many concurrent consumers.** 2, 10, 50 and 100 clients on one room server over websockets, all editing the same notebook at once: in one cell, and across the notebook; then aimed at the same cells (typing in a cell another client deletes or moves, two moves of one cell, a deletion against a move), going offline by thirds and coming back together with a late joiner and a leaver, pasting among keystrokes beside a slow consumer, streaming outputs and setting execution counts and metadata under the typing, and for 150 rounds on one notebook. For each level: whether every replica ended equal with no edit lost, doubled or invented, the time for all of them to agree, throughput, delivery percentiles, bytes, memory. A level that does not converge, ends wrong or runs out of time is reported as that; the levels above it are not run for that side. The top level is 100 on Linux and 50 on macOS and Windows, whose CI runners are smaller.

[Scenarios](./docs/scenarios.md) lists every entry of both suites.

## Platforms and reports

The [Benchmark workflow](./.github/workflows/benchmark.yaml) runs both suites on `ubuntu-latest`, `macos-latest` and `windows-latest`: on every push to `main`, on pull requests, every week and on demand. Each platform takes at most 25 minutes of measurement.

| Report | What it holds |
|---|---|
| [`reports/SUMMARY.md`](./reports/SUMMARY.md) | Both solutions across the platforms: which side is better per operation and by how much, at each level; the stress limits reached. |
| `reports/<platform>/speed.md` | The environment (OS, CPU, Python, Node.js, library versions), then one table per operation: Yjs and Loro side by side, median and p95, their ratio. |
| `reports/<platform>/stress.md` | The same per number of clients, with the result of each level. |

Each job also shows its two reports in the run's summary page and keeps them, with the JSON they were written from, as artifacts. On `main`, when the three platforms ran both suites, the workflow commits `reports/` and the table at the top of this page.

### Read the numbers

- A cell of the summary names the better side and the ratio of the two medians. It names a side only when the difference is larger than 10% and the spreads of the repetitions do not overlap; `≈` means that run cannot tell them apart.
- **One run on one shared runner per platform.** Trust ratios more than absolute times, and large differences more than small ones. Do not compare absolute times across platforms: the machines differ.
- **Python bindings of two Rust libraries**, as a Jupyter server runs them. A browser runs `yjs` in JavaScript and `loro-crdt` in WebAssembly: `npm run bench:node` measures those, and they are not in these reports.
- **Room server level:** server and clients share one process on localhost, so times include both sides and no network, and memory is that of the whole process.
- **Not measured:** the browser and its editor, the kernel, persistence, presence, undo, many rooms on one server, network latency, documents with a long history. The Jupyter server level runs on Yjs only (`run --level jupyter`): the Loro server path is not there yet.
- **Coalescing is a choice of the server, not of the library.** "One update per chunk" is what both libraries do when each edit is its own transaction or commit; "coalesced" is the same edits grouped. Compare like with like.

[Method](./docs/method.md) has the details and the limits; [Results](./docs/results.md) explains every column.

## Run it yourself

```bash
pip install pycrdt pycrdt-websocket jupyter_ydoc loro "loro-sync>=2.1.0" "nbmodel>=2.1.1" websockets psutil

# Everything works? Small sizes, under a minute.
python -m jupyter_rtc_test bench --quick

# The two suites as CI runs them (stress up to 50 clients; --max-clients 100 for the top level).
python -m jupyter_rtc_test bench
```

Both write the same files as CI into `local-reports/`: `local/speed.md`, `local/stress.md` (and the `.json` they come from) and `SUMMARY.md`. The full run takes a few minutes on a laptop and stops starting new measurements after 25 minutes. `--suite speed` or `--suite stress` runs one of the two. [Command line](./docs/cli.md) has the other commands.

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

## Known regression in Loro's Python binding

From `loro` 1.13 to 1.19.0 (the latest on PyPI), importing a round of concurrent edits costs more with every round already imported; 1.10.3 stays flat. It is what puts Loro behind Yjs at 100 clients in *cells are inserted and deleted while others type in them* and *a few clients paste while the others type*. The Rust and JavaScript packages fixed it in 1.21.2; the Python binding has no release with the fix yet, so this benchmark moves to `loro` below 1.13 meanwhile (the figures above were measured on 1.19.0). [The figures and a reproduction with loro alone](./docs/loro-import-regression.md). Tracked upstream in [loro-py#40](https://github.com/loro-dev/loro-py/issues/40).

## More

- [Method](./docs/method.md): what is compared, how it is measured, the limits.
- [Scenarios](./docs/scenarios.md): the two suites, the scenario format, how to add one.
- [Results](./docs/results.md): the reports and how to read them, the result file, the metrics, your own runs, comparing two runs, the dashboard.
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
