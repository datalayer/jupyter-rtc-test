# Changelog

<!-- <START NEW CHANGELOG ENTRY> -->

<!-- <END NEW CHANGELOG ENTRY> -->

## Unreleased

Redesign: the same scenarios run against interchangeable backends and produce comparable measurements, to compare the Yjs stack with the Loro stack. Nothing of the previous version is kept compatible.

### Added

- Backends at four levels, on Yjs and on Loro: `crdt` (`pycrdt`, `yjs` / `loro`, `loro-crdt`), `notebook` (`jupyter_ydoc`, `@jupyter/ydoc` / loro-sync's notebook model), `wire` (`pycrdt.websocket` / `loro_sync.rooms`, clients over websockets on localhost), `jupyter` (`jupyter-collaboration`; the Loro server is a slot).
- Declarative, seeded scenarios (`jupyter_rtc_test/scenarios/*.json`), read by the Python and the Node runtimes, with the trouble spots as scenarios.
- Measurements: convergence and expectations, time to convergence, latency percentiles, throughput, bytes on the wire, document size and growth, memory, CPU time; environment and versions in every result.
- The comparison suite (`jupyter rtc-test suite`): a fixed list of measurements at the `crdt`, `notebook` and `wire` levels, written as one JSON file with the environment; `jupyter rtc-test readme` writes the results section of the README from it.
- The Benchmark workflow runs the suite on every push to `main`, every week and on demand, keeps the JSON as an artifact and refreshes the README.
- `jupyter rtc-test run | report | compare | list`, result sets as JSON lines under `results/`.
- A comparison dashboard: Yjs and Loro side by side per scenario and metric.
- Correctness suites per layer, the same checks on both backends (pytest and jest).

### Removed

- The `y_py` / `ypy_websocket` tests and clients, the copy of the jupyter-collaboration rooms (`rtc`), `rtc_legacy`, the echo, relay and stresser handlers, the WebRTC and websocket helper servers, the stress UI, the Playwright jest preset, `setup.py`.

