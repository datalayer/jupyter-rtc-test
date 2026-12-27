# Yjs and Loro: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `local` | speed | local run (a laptop under a 5 GiB memory cap, with other work running) | 2026-12-27, commit `03fdb18+dirty` | AMD Ryzen 7 PRO 7840U w/ Radeon 780M Graphics, 16 CPUs, Linux-6.8.0-149-generic-x86_64-with-glibc2.35 | 3.13.11 | full | 3 min 38 s | [speed](./local/speed.md) |
| `local` | stress | local run (a laptop under a 5 GiB memory cap, with other work running) | 2026-12-27, commit `03fdb18+dirty` | AMD Ryzen 7 PRO 7840U w/ Radeon 780M Graphics, 16 CPUs, Linux-6.8.0-149-generic-x86_64-with-glibc2.35 | 3.13.11 | full | 1 min 16 s | [stress](./local/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `local` |
|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 3.8× |
| Open a notebook of 100 cells | Encode time | **Yjs** 13× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.4× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 6× |
| Typing, one keystroke per update | Operation p50 | **Loro** 1.3× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.4× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.2× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× |
| Bulk paste | Operation p50 | ≈ |
| Insert cells | Operation p50 | **Yjs** 2× |
| Delete cells | Operation p50 | **Yjs** 1.4× |
| Move cells | Operation p50 | **Loro** 3.3× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.4× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4.5× |
| Long streamed output, one update per chunk | Measured time | **Loro** 4.4× |
| Long streamed output, coalesced | Measured time | **Loro** 3.9× |
| Catch-up after an offline period | Catch-up time | **Yjs** 5.7× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× |
| **Better in** | | Loro 8, Yjs 12, ≈ 1 |

### Notebook model (`notebook`)

| Operation | Metric | `local` |
|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 3.3× |
| Open a notebook of 100 cells | Encode time | **Yjs** 22× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.2× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3.8× |
| Typing, one keystroke per update | Operation p50 | **Loro** 1.2× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.3× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 1.8× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.6× |
| Insert cells | Operation p50 | **Yjs** 1.4× |
| Delete cells | Operation p50 | **Yjs** 3.4× |
| Move cells | Operation p50 | **Loro** 5.4× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.3× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 3.3× |
| Long streamed output, one update per chunk | Measured time | **Loro** 4.2× |
| Long streamed output, coalesced | Measured time | **Loro** 3.6× |
| Catch-up after an offline period | Catch-up time | **Yjs** 5.9× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× |
| **Better in** | | Loro 8, Yjs 13, ≈ 0 |

### Room server, websockets (`wire`)

| Operation | Metric | `local` |
|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.8× |
| Open a notebook of 100 cells | Encode time | **Yjs** 16× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.5× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3× |
| Typing, one keystroke per update | Operation p50 | **Yjs** 1.4× |
| Typing, one keystroke per update | Delivery p50 | **Loro** 1.8× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 1.9× |
| Typing, coalesced | Update bytes | **Yjs** 3× |
| Bulk paste | Operation p50 | **Yjs** 1.8× |
| Insert cells | Operation p50 | ≈ |
| Delete cells | Operation p50 | **Yjs** 2.4× |
| Move cells | Operation p50 | **Loro** 4.4× |
| Streamed output, one update per chunk | Measured time | **Loro** 1.9× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 3.2× |
| Long streamed output, one update per chunk | Measured time | **Loro** 2.8× |
| Long streamed output, coalesced | Measured time | **Loro** 3.2× |
| Catch-up after an offline period | Catch-up time | **Yjs** 4.1× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× |
| **Better in** | | Loro 8, Yjs 12, ≈ 1 |

## Stress, many concurrent consumers

N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

### Limits reached

The largest number of clients with which a run ended correct: every replica equal to the server's, no edit lost or doubled, within the time allowed. The levels above a failed one are not run.

| Platform | Scenario | Levels run | Yjs correct up to | Loro correct up to | What stopped it |
|---|---|---|---|---|---|
| `local` | Every client types in the same cell | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `local` | Every client edits across the notebook | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |

### Time for all clients to agree

Measured time of a run (every round of edits and the wait until every replica agrees): Yjs, Loro, then the better side.

| Scenario | Clients | `local` |
|---|---|---|
| Every client types in the same cell | 2 | 3.27 ms, 2.28 ms: **Loro** 1.4× |
| Every client types in the same cell | 10 | 39.6 ms, 50.2 ms: **Yjs** 1.3× |
| Every client types in the same cell | 50 | 1.15 s, 7.27 s: **Yjs** 6.3× |
| Every client edits across the notebook | 2 | 3.96 ms, 3.33 ms: **Loro** 1.2× |
| Every client edits across the notebook | 10 | 80.8 ms, 93.3 ms: **Yjs** 1.2× |
| Every client edits across the notebook | 50 | 1.47 s, 13.6 s: **Yjs** 9.3× |
