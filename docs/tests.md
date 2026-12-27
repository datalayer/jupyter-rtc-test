# Tests

The correctness suites are fast and separate from the benchmark runs: `npm test` never runs a benchmark.

```bash
# Python: pycrdt, loro, jupyter_ydoc, loro-sync, the room servers.
npm run test:py
# TypeScript: yjs, loro-crdt, @jupyter/ydoc, loro-sync's notebook model.
npm run test:js
```

They are layered as the backends are, and each layer runs the same checks on Yjs and on Loro.

## 1. CRDT library

`pycrdt` and `loro` in Python, `yjs` and `loro-crdt` in TypeScript: edits, updates, catch-up from a version, snapshots, concurrent edits.

```bash
npm run test:py:crdt
npm run test:js:crdt
```

## 2. Notebook model

`jupyter_ydoc.YNotebook` and loro-sync's `NotebookModel` in Python, `@jupyter/ydoc` and `@datalayer/loro-sync/notebook` in TypeScript: the same checks, the nbformat each model holds, and what happens to a cell two clients move, or that one moves while the other types in it.

```bash
npm run test:py:notebook
npm run test:js:notebook
```

## 3. Wire

A `pycrdt.websocket` room and a `loro_sync.rooms` room, each with clients over websockets on a free localhost port: initial sync, an edit reaching every client, concurrent typing, a late joiner, offline edits exchanged on reconnect, a room rebuilt from its content.

```bash
npm run test:py:wire
```

## 4. Jupyter

A Jupyter server with `jupyter-collaboration`, started on a free localhost port, and clients on a notebook file. It starts a server, so it takes a few seconds.

```bash
npm run test:py:jupyter
```

## The harness

The seeded generator (the same numbers in both runtimes), the scenario format, the verdicts, result sets, comparisons, the command line, and every scenario on every in-process backend. `test_reports.py` covers the two suites and their Markdown with made-up figures: what each suite runs, the quick mode, a stress level that fails being a result, the time budget, the detailed report, the summary across platforms and the README table.

```bash
npm run test:py:harness
npm run test:js:harness
```

`jupyter_rtc_test/tests/harness/test_scenarios.py` holds the table of the trouble spots' known verdicts. When a library or a model changes one of them, that test says so: update the table and [the correctness page](./correctness.md) together.
