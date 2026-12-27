# Method

What is compared, how it is measured, and what the figures do not say.

## What is compared

Two stacks that do the same job: keep the copies of a notebook that several people edit in agreement.

| Level | What runs | Yjs | Loro |
|---|---|---|---|
| `crdt` | The CRDT library alone, in one process. | `pycrdt` | `loro` |
| `notebook` | The notebook model, through its own API, in one process. | `jupyter_ydoc.YNotebook` | nbmodel `NotebookModel` |
| `wire` | A room server and its clients over websockets on localhost. | `pycrdt.websocket` | `loro_sync.rooms` |
| `jupyter` | A Jupyter server with its collaboration extension. | `jupyter-collaboration` | not there yet |

The speed suite measures the first three; the stress suite runs at `wire`. The levels answer different questions: `crdt` is what the library costs, `notebook` adds what the notebook model does with it, `wire` adds a real server, sockets and the sync protocol.

Both sides receive **the same operations**: a scenario and a seed fix every edit, position and text, and one small random generator (mulberry32) is implemented the same way in Python and in TypeScript. Both sides are **checked**: at the end of a run every replica must hold the same content, and that content must be the expected one. A figure from a run that ended wrong is not published.

Each side does an operation the way its library or model offers it; where they differ, the difference is part of what is measured:

- Yjs has no move: a cell is deleted and inserted again as a copy, as `YNotebook` and JupyterLab do. Loro moves the list item or the tree node.
- At the `crdt` level the cells are the library's own types: an array of maps holding a text (Yjs), a movable list of maps holding a text (Loro). At the `notebook` level the cells are what each model defines.
- Every edit is its own update: one Yjs transaction, one Loro commit. That is what a keystroke is. For typing and for streamed output the speed suite also measures the coalesced case, where many keystrokes or chunks are written in one transaction or commit, because a binding or a server can do that.

## How it is measured

- **An operation** is timed by two reads of a monotonic clock (`perf_counter_ns`) around the one call into the library or model. Its arguments are drawn before the clock starts. Nothing is logged during a run. A replica observes its document to collect the update of each edit, as a provider or a room server does: producing that update is part of the operation.
- **A delivery** is the time from sending a round of edits until every connected replica holds the same operations. In one process that is the time to apply the updates; over websockets it is the round trip through the server.
- **Bytes** are counted where they travel: updates sent by clients, updates fanned out by the server, the frames of initial syncs and catch-ups.
- **Document size** is the document as the library persists it (a Yjs update of the whole state, a Loro snapshot); encode and decode are timed on that.
- **Memory** is the peak resident memory of the process that ran one cell of the matrix, interpreter and libraries included, and the resident memory retained over the run.

Against noise:

- Each cell of the matrix (an entry, a level, a backend) runs in **its own process**: memory and the garbage collector start clean.
- A cell is **warmed up** once, then **repeated** (5 times in the speed suite, 3 in the stress suite). The warm-up is not counted. A collection is forced before each repetition; the collector then runs as usual and its runs are counted.
- A figure is the **median** of the repetitions, kept with its **p95** (nearest rank: with fewer than 20 repetitions, the slowest one), its minimum and its maximum. Latencies are themselves the p50, p95 and p99 of the operations of one repetition.
- A difference is called one only when it is larger than 10% **and** the two spreads do not overlap. Anything else is "within noise", and reports say which side is lower or higher.

## Many clients at once

The stress suite connects N clients (2, 10, 50, 100) to one room server over websockets and has all of them edit the same notebook in rounds: every client makes its edits, then the run sends them and waits until every client and the server hold the same operations. What the clients do within a round is concurrent. Two scenarios are plain load; six aim the clients at the same cells (typing in a cell another deletes or moves, two moves of one cell, a deletion against a move), take a third of them offline and bring them back at once, mix pastes with keystrokes beside a slow consumer, mix outputs, execution counts and metadata with the typing, or go on for 150 rounds ([scenarios](./scenarios.md)).

- **Correct** means two things held at the end of every repetition. Every replica is equal to the server's. And that notebook is the expected one, computed from the operations the clients issued, without any CRDT: the cells are the loaded and the inserted ones, each once (none missing, none doubled, none that nobody created, the initial ones in their order), and each cell's source holds the characters that were there and those typed into it, each once (as a multiset: none lost, doubled or invented), the initial ones in their order. A deleted cell is gone; the cells nobody moved are in the order they had; a cell's output is the text streamed into it, in the order written when one client wrote it all; its execution count and each metadata key hold the last value written. Where the libraries are free to choose, either choice is correct: where concurrent characters land between the others, whether a cell deleted by one client and moved by another at the same time is kept, which of two values written at the same time stays. "At the same time" means before a round was delivered to every client, with none offline or lagging. The same code checks Yjs and Loro, in one pass over the cells.
- **The time measured is the stacks'.** To know that a round was delivered the harness compares the replicas (a fingerprint of each: the version vector on Loro, the state vector and the delete set on Yjs). The time it spends doing so is taken out of the time of the round.
- **Time for all to agree** is the measured time of a repetition: the edits and the waits of every round. **Delivery** percentiles are over the rounds; **time to convergence** is the last round's wait. **Throughput** is edits per second over the measured time.
- **A failure is a result.** A wait that lasts more than 60 seconds ends the run as not converged; a level that takes more than 240 seconds is recorded as timed out; replicas that agree on another notebook than the one the operations define are recorded as converged to another value. The report shows which, and the levels above are not run for that backend.
- **Memory** is the peak resident memory of the one process that holds the server and the N clients. The server's share is not measured apart.
- **The top level** is 100 clients on the Linux runner and 50 on the macOS and Windows runners, which have less memory and fewer cores. The reports say which levels ran.

## Platforms

The same two suites run on `ubuntu-latest`, `macos-latest` and `windows-latest` in CI, with the same Python version and the same library versions. The machines differ (processor, cores, memory, the operating system's sockets and timers): compare the ratio of Yjs to Loro on each platform, not the absolute times of one platform with another's.

Run time is bounded: one platform starts no new measurement after 25 minutes, and what was not measured is recorded as skipped in the report.

## Limits

- **One machine, one run.** A report is one run on one CI runner, a shared virtual machine. Compare ratios, not absolute times, and expect the small differences to move from run to run.
- **Python bindings.** The suite measures `pycrdt` and `loro`, both Rust libraries behind Python bindings, as a Jupyter server uses them. A browser runs `yjs` in JavaScript and `loro-crdt` in WebAssembly: `npm run bench:node` measures those at the `crdt` and `notebook` levels, and its figures are not the suite's.
- **One process at the `wire` level.** The server and the clients share a process and an event loop: times include both sides, and localhost has no latency and no loss.
- **Small sizes.** A notebook of 1,000 cells, 10,000 output chunks and 100 clients are the largest cases. Larger sizes exist (`--size medium`, `large`) and are not part of the suite.
- **Not measured:** the browser (rendering, the editor bindings), the kernel, persistence to disk or a database, awareness (cursors, presence), undo, many rooms on one server, network latency, long-lived documents with months of history.
- **Memory is coarse.** Peak memory is dominated by the interpreter and the imported libraries; only large differences mean something.
