# Architecture

One idea: **the same scenarios run against interchangeable backends and produce comparable measurements.**

```
suites/*.json ─┐
               ├─> runner ──> session (level × backend) ──> records ──> <platform>/speed.json, stress.json ──> reports, summary, README
scenario ──────┘     │                                          └────> results/*.jsonl ──> report, compare, dashboard
  + seed          └─ oracle: a plain list of cells that receives the same edits (the expected result)
```

## The two paths

| | Yjs | Loro |
|---|---|---|
| Library | `pycrdt` (Yrs, the Rust port of Yjs) | `loro` |
| A cell at the `crdt` level | a `Map` in an `Array`, its source a `Text`, its outputs an `Array` of `Text` | a `LoroMap` in a `LoroMovableList`, its source a `LoroText`, its outputs a `LoroList` of `LoroText` |
| Notebook model | `jupyter_ydoc.YNotebook`: cells in an array, nbformat fields in maps | loro-sync `NotebookModel`: cells as nodes of one `LoroTree` |
| Move a cell | delete, insert a copy | move the item or the node |
| An update | the bytes of one transaction | the bytes of one commit |
| What a replica has | a state vector, and a delete set beside it | a version vector that covers deletions |
| Room server | `pycrdt.websocket` `WebsocketServer` and `YRoom` | `loro_sync.rooms` `RoomServer` |
| Protocol | y-protocol: sync step 1 (state vector), step 2 (update), updates | loro-sync frames: join with a version, catch-up both ways, updates |
| Jupyter server | `jupyter-collaboration` | not there yet (`bench/backends/jupyter_loro.py` is the slot) |

## One interface

A backend is a **session**: a server (the hub) and the clients connected to it. A client edits its own **replica**, synchronously. Nothing travels until the session settles: it sends what the clients produced and returns when every connected replica holds the same operations.

- `Replica` (`jupyter_rtc_test/bench/model.py`): the edits (`insert_text`, `delete_text`, `set_source`, `insert_cell`, `delete_cell`, `move_cell`, `append_output`, `load`, `to_json`, `batch`) and what a transport needs (`version`, `updates_since`, `apply_update`, `take_updates`, `snapshot`, `decode_snapshot`, `has_more_than`, `fingerprint`).
- `Session` (`jupyter_rtc_test/bench/backends/base.py`): `start`, `settle`, `join`, `disconnect`, `reconnect`, `leave`, `reseed`, `stop`, and the bytes it put on the wire.

| Level | Session | Replicas |
|---|---|---|
| `crdt` | `InProcessSession`: a hub replica relays updates, as a room server does, without a network | `YjsCrdtReplica`, `LoroCrdtReplica` |
| `notebook` | `InProcessSession` | `YNotebookReplica`, `LoroNotebookReplica` |
| `wire` | `YjsWireSession`, `LoroWireSession`: the real room server on a free localhost port, one websocket per client | the notebook replicas |
| `jupyter` | `JupyterCollaborationSession`: a Jupyter server started as a process, a notebook file, one websocket per client | `YNotebookReplica` |

The wire clients are thin: they speak each protocol directly (sync, then updates) so that every frame is counted, and they behave as the real clients do. The Yjs client never sends back an update it received, as the browser provider does not. Neither server persists anything during a run.

Convergence is decided on **fingerprints**: the state vector and delete set of a Yjs document, the version vector of a Loro document, both compared as values (two encodings of one vector may order peers differently). A settle over websockets wakes on every frame received.

## Code

| | |
|---|---|
| `jupyter_rtc_test/scenarios/*.json` | The scenarios, read by both runtimes. |
| `jupyter_rtc_test/suites/speed.json`, `stress.json` | The entries of the two suites. |
| `jupyter_rtc_test/bench/` | `rng`, `model` (replica, oracle), `scenarios`, `runner` (the steps, the checks, the metrics of one repetition), `worker` (one cell of the matrix in its own process), `results`, `metrics`, `compare`, `suite` (what a suite runs), `report` (the Markdown: detailed report, summary, README table), `cli`. |
| `jupyter_rtc_test/bench/backends/` | `docs` (the transport half per library), `crdt`, `notebook`, `inprocess`, `wire`, `wire_yjs`, `wire_loro`, `jupyter_yjs`, `jupyter_loro`. |
| `jupyter_rtc_test/tests/` | The correctness suites: `crdt`, `notebook`, `wire`, `jupyter`, `harness`. |
| `src/bench/` | The same harness in TypeScript for `yjs`, `@jupyter/ydoc`, `loro-crdt` and loro-sync's notebook model, at the `crdt` and `notebook` levels. |
| `src/components/dashboard/` | The dashboard. |
| `jupyter_rtc_test/application.py`, `handlers.py` | The server extension: it serves the dashboard and the result sets. |

The Python runtime has the four levels, because the room servers Jupyter runs are the Python ones. The TypeScript runtime measures what a browser runs, in Node.
