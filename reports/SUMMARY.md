# Loro and Yjs: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `bdffdad` | Intel(R) Xeon(R) 6973P-C, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 3 min 55 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `bdffdad` | Intel(R) Xeon(R) 6973P-C, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 4 min 55 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `bdffdad` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 9 min 51 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `bdffdad` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 3 min 2 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `bdffdad` | AMD EPYC 9V74 80-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 7 min 2 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `bdffdad` | AMD EPYC 9V74 80-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 3 min 29 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 4.4× | **Yjs** 2.3× | **Yjs** 3.8× |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 17× | **Yjs** 12× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.4× | **Yjs** 1.5× | **Yjs** 1.2× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 5.1× | **Yjs** 6× | **Yjs** 4× |
| Typing, one keystroke per update | Operation p50 | **Loro** 1.7× | **Loro** 1.3× | **Loro** 1.2× |
| Typing, one keystroke per update | Delivery p50 | ≈ | **Yjs** 1.2× | **Yjs** 1.3× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.6× | **Loro** 1.7× | **Loro** 2.2× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.9× | **Yjs** 2.2× | **Yjs** 2× |
| Insert cells | Operation p50 | **Yjs** 1.2× | ≈ | **Yjs** 1.9× |
| Delete cells | Operation p50 | **Yjs** 1.2× | **Yjs** 1.5× | **Yjs** 1.7× |
| Move cells | Operation p50 | **Loro** 4.1× | ≈ | **Loro** 2.9× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.9× | **Loro** 3.1× | **Loro** 2.9× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 5.3× | **Loro** 6.5× | **Loro** 6.6× |
| Long streamed output, one update per chunk | Measured time | **Loro** 5× | **Loro** 5× | **Loro** 5.2× |
| Long streamed output, coalesced | Measured time | **Loro** 5× | **Loro** 6.5× | **Loro** 6.3× |
| Catch-up after an offline period | Catch-up time | **Yjs** 6.3× | **Yjs** 6.9× | **Yjs** 5.9× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 8, Yjs 12, ≈ 1 | Loro 7, Yjs 12, ≈ 2 | Loro 8, Yjs 13, ≈ 0 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 3× | **Yjs** 3.1× | **Yjs** 2.4× |
| Open a notebook of 100 cells | Encode time | **Yjs** 13× | **Yjs** 11× | **Yjs** 12× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.2× | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3.2× | **Yjs** 4.3× | **Yjs** 2.8× |
| Typing, one keystroke per update | Operation p50 | **Loro** 1.4× | **Loro** 1.2× | **Loro** 1.2× |
| Typing, one keystroke per update | Delivery p50 | ≈ | **Yjs** 1.1× | **Yjs** 1.2× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 1.9× | **Loro** 1.9× | **Loro** 1.8× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.9× | **Yjs** 2.2× | **Yjs** 2× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.4× | **Yjs** 1.4× |
| Delete cells | Operation p50 | **Yjs** 1.5× | **Yjs** 1.8× | **Yjs** 1.7× |
| Move cells | Operation p50 | **Loro** 8.5× | **Loro** 5.5× | **Loro** 5.7× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.4× | **Loro** 4.1× | **Loro** 2.8× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 3.4× | **Loro** 3.3× | **Loro** 4.6× |
| Long streamed output, one update per chunk | Measured time | **Loro** 4.5× | **Loro** 6.1× | **Loro** 5.1× |
| Long streamed output, coalesced | Measured time | **Loro** 3.6× | **Loro** 3.9× | **Loro** 4.4× |
| Catch-up after an offline period | Catch-up time | **Yjs** 6.2× | **Yjs** 7.3× | **Yjs** 5.8× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 8, Yjs 11, ≈ 2 | Loro 8, Yjs 12, ≈ 1 | Loro 8, Yjs 12, ≈ 1 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.6× | ≈ | **Yjs** 1.6× |
| Open a notebook of 100 cells | Encode time | **Yjs** 14× | **Yjs** 11× | **Yjs** 12× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.9× | **Yjs** 1.9× | **Yjs** 2.4× |
| Typing, one keystroke per update | Operation p50 | **Loro** 1.2× | **Yjs** 2.5× | **Yjs** 1.5× |
| Typing, one keystroke per update | Delivery p50 | **Loro** 2× | ≈ | **Loro** 1.5× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 1.8× | ≈ | **Loro** 1.6× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | **Yjs** 2.1× | **Yjs** 2.5× | **Yjs** 2× |
| Insert cells | Operation p50 | ≈ | ≈ | **Yjs** 1.2× |
| Delete cells | Operation p50 | **Yjs** 1.2× | **Yjs** 3.6× | **Yjs** 2.2× |
| Move cells | Operation p50 | **Loro** 7× | **Loro** 2× | **Loro** 3.9× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.1× | **Loro** 1.4× | **Loro** 1.7× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 3.3× | **Loro** 3.4× | **Loro** 4.1× |
| Long streamed output, one update per chunk | Measured time | **Loro** 3.3× | **Loro** 2.7× | **Loro** 3× |
| Long streamed output, coalesced | Measured time | **Loro** 3.4× | **Loro** 3.6× | **Loro** 4.1× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.4× | **Yjs** 3× | **Yjs** 3× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 9, Yjs 10, ≈ 2 | Loro 6, Yjs 10, ≈ 5 | Loro 8, Yjs 12, ≈ 1 |

## Stress, many concurrent consumers

N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations. The first two scenarios are plain load and the next three are the cell operations of the speed suite done by every client at once; the others aim the clients at the same cells, take them offline, slow one down, mix outputs and metadata with the typing, or go on for many rounds.

### Scenarios

- **Every client types in the same cell** (`concurrent-typing`): Each client types 10 characters at random positions of one cell, 2 per round: 5 rounds in which all clients edit at once. Correct means every replica is equal to the server's and the cell holds every character typed, once.
- **Every client edits across the notebook** (`concurrent-notebook`): Each client types 10 characters in cells picked at random among 20, then inserts 2 cells, 2 operations per round. Correct means every replica is equal to the server's, every character typed is there once, and every inserted cell is there once.
- **Every client inserts cells** (`concurrent-cells`): Each client inserts 4 cells at random positions of a notebook of 50 cells, 2 per round. The many-client counterpart of the speed suite's Insert cells. Correct means every replica is equal to the server's, the 50 cells are there in their order and every inserted cell is there once.
- **Every client deletes cells** (`concurrent-cells`): Each client deletes 4 cells at random positions of a notebook of 450 cells, 2 per round; two clients may delete the same cell. The many-client counterpart of the speed suite's Delete cells. Correct means every replica is equal to the server's, every deleted cell is gone and every other cell is there once, in its order.
- **Every client moves cells** (`concurrent-cells`): Each client moves 4 cells between random positions of a notebook of 50 cells, 2 per round; two clients may move the same cell. The many-client counterpart of the speed suite's Move cells. Correct means every replica is equal to the server's, each of the 50 cells is there once, and the cells nobody moved are in their order. Yjs has no move: the cell is deleted and inserted again as a copy.
- **Cells are inserted and deleted while others type in them** (`structure-conflict`): Groups of clients aim at the same cell in every round: one types in it while another deletes it and a third inserts a cell after it, then two delete the same cell at once while others type in it and insert around it; the roles turn from round to round. Correct means every cell that nobody deleted is there once with every character typed into it, every inserted cell is there once, and every deleted cell is gone.
- **Cells are moved while others edit them** (`move-conflict`): Groups of clients aim at the same cell in every round: one moves it while another types in it, two move the same cell at once, one deletes it while another moves it, and a kernel streams output into it while it is moved. Correct means a moved cell is there once, with every character typed into it and every output chunk written to it; a cell deleted by one client and moved by another at the same time may be there or not.
- **Clients go offline, edit and come back together** (`offline-churn`): A third of the clients go offline and keep typing and inserting cells while the others do the same; meanwhile a new client joins and one leaves for good; then all the offline ones reconnect at once. This happens twice, with another third. Correct means every character typed and every cell inserted, online or offline, is there once, on the late joiners too. Up to 50 clients.
- **A few clients paste while the others type, one reads late** (`burst-skew`): In each of 6 rounds one client in ten pastes 1,000 characters while the others type one, all in the same 4 cells; the last client reads what the server sends 30 ms late and the rounds do not wait for it, so it types in a notebook that is behind the others'. Then it catches up. Correct means every character pasted or typed is there once.
- **Outputs, metadata and execution counts change while the source is typed** (`mixed-content`): Groups of clients aim at the same cell in every round: a kernel streams output into it and sets its execution count, others set its metadata, type in its source and insert cells after it; two clients set the same field at once. Correct means the source and the output hold every character written, once, and each execution count and metadata key holds the value of one of its last writers. Up to 50 clients.
- **A long session: 150 rounds on one notebook** (`long-history`): Each client types 2 characters twice per round, in cells picked at random among 8, and deletes one of the characters it has just typed half of the time: 150 rounds, so that the history of the document and its deleted characters keep growing. The two delivery rows give the time of a round at the start and at the end. Correct means every character typed and not deleted is there once. Up to 10 clients.

### Limits reached

The largest number of clients with which a run ended correct: every replica equal to the server's, on the notebook the operations define (no edit lost, doubled or invented), within the time allowed. A run whose replicas agree on another notebook is a failure of its own, shown as `converged to another value`. The levels above a failed one are not run.

| Platform | Scenario | Levels run | Loro correct up to | Yjs correct up to | What stopped it |
|---|---|---|---|---|---|
| `ubuntu-latest` | Every client types in the same cell | 2, 10, 50, 100 | 100 | 100 | nothing: every level run was correct |
| `ubuntu-latest` | Every client edits across the notebook | 2, 10, 50, 100 | 100 | 100 | nothing: every level run was correct |
| `ubuntu-latest` | Every client inserts cells | 2, 10, 50, 100 | 100 | 100 | nothing: every level run was correct |
| `ubuntu-latest` | Every client deletes cells | 2, 10, 50, 100 | 100 | 100 | nothing: every level run was correct |
| `ubuntu-latest` | Every client moves cells | 2, 10, 50, 100 | 100 | 2 | Yjs at 10 clients: converged to another value: 5 duplicated cell ids |
| `ubuntu-latest` | Cells are inserted and deleted while others type in them | 2, 10, 50, 100 | 100 | 100 | nothing: every level run was correct |
| `ubuntu-latest` | Cells are moved while others edit them | 2, 10, 50, 100 | 100 | none | Yjs at 2 clients: converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 |
| `ubuntu-latest` | Clients go offline, edit and come back together | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `ubuntu-latest` | A few clients paste while the others type, one reads late | 2, 10, 50, 100 | 100 | 100 | nothing: every level run was correct |
| `ubuntu-latest` | Outputs, metadata and execution counts change while the source is typed | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `ubuntu-latest` | A long session: 150 rounds on one notebook | 2, 10 | 10 | 10 | nothing: every level run was correct |
| `macos-latest` | Every client types in the same cell | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `macos-latest` | Every client edits across the notebook | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `macos-latest` | Every client inserts cells | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `macos-latest` | Every client deletes cells | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `macos-latest` | Every client moves cells | 2, 10, 50 | 50 | 2 | Yjs at 10 clients: converged to another value: 5 duplicated cell ids |
| `macos-latest` | Cells are inserted and deleted while others type in them | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `macos-latest` | Cells are moved while others edit them | 2, 10, 50 | 50 | none | Yjs at 2 clients: converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 |
| `macos-latest` | Clients go offline, edit and come back together | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `macos-latest` | A few clients paste while the others type, one reads late | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `macos-latest` | Outputs, metadata and execution counts change while the source is typed | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `macos-latest` | A long session: 150 rounds on one notebook | 2, 10 | 10 | 10 | nothing: every level run was correct |
| `windows-latest` | Every client types in the same cell | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `windows-latest` | Every client edits across the notebook | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `windows-latest` | Every client inserts cells | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `windows-latest` | Every client deletes cells | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `windows-latest` | Every client moves cells | 2, 10, 50 | 50 | 2 | Yjs at 10 clients: converged to another value: 5 duplicated cell ids |
| `windows-latest` | Cells are inserted and deleted while others type in them | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `windows-latest` | Cells are moved while others edit them | 2, 10, 50 | 50 | none | Yjs at 2 clients: converged to another value: 1 duplicated cell ids; 1 deleted cell still there (cell-8); 18 characters missing in cells 5, 10, 17 and 3 more; 80 output characters missing in cells 6, 19 |
| `windows-latest` | Clients go offline, edit and come back together | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `windows-latest` | A few clients paste while the others type, one reads late | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `windows-latest` | Outputs, metadata and execution counts change while the source is typed | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `windows-latest` | A long session: 150 rounds on one notebook | 2, 10 | 10 | 10 | nothing: every level run was correct |

### Time for all clients to agree

Measured time of a run (every round of edits and the wait until every replica agrees): Loro, Yjs, then the better side.

| Scenario | Clients | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Every client types in the same cell | 2 | 1.95 ms, 3.06 ms: **Loro** 1.6× | 4.35 ms, 4.08 ms: ≈ | 4.45 ms, 6.35 ms: **Loro** 1.4× |
| Every client types in the same cell | 10 | 12.5 ms, 36 ms: **Loro** 2.9× | 26.8 ms, 62.1 ms: **Loro** 2.3× | 27.5 ms, 86.2 ms: **Loro** 3.1× |
| Every client types in the same cell | 50 | 181 ms, 848 ms: **Loro** 4.7× | 214 ms, 1.13 s: **Loro** 5.3× | 331 ms, 1.74 s: **Loro** 5.2× |
| Every client types in the same cell | 100 | 829 ms, 3.75 s: **Loro** 4.5× | – | – |
| Every client edits across the notebook | 2 | 3.07 ms, 4.2 ms: **Loro** 1.4× | 5.35 ms, 6.96 ms: **Loro** 1.3× | 6.26 ms, 7.99 ms: **Loro** 1.3× |
| Every client edits across the notebook | 10 | 24.1 ms, 47.5 ms: **Loro** 2× | 30.3 ms, 55.2 ms: **Loro** 1.8× | 41.6 ms, 102 ms: **Loro** 2.5× |
| Every client edits across the notebook | 50 | 359 ms, 1.13 s: **Loro** 3.2× | 488 ms, 1.86 s: **Loro** 3.8× | 615 ms, 2.16 s: **Loro** 3.5× |
| Every client edits across the notebook | 100 | 1.61 s, 4.76 s: **Loro** 3× | – | – |
| Every client inserts cells | 2 | 2.08 ms, 1.94 ms: ≈ | 3.8 ms, 3.36 ms: ≈ | 3.41 ms, 3.28 ms: ≈ |
| Every client inserts cells | 10 | 15.6 ms, 18.4 ms: **Loro** 1.2× | 17.6 ms, 36.7 ms: **Loro** 2.1× | 26.8 ms, 38.2 ms: **Loro** 1.4× |
| Every client inserts cells | 50 | 291 ms, 399 ms: **Loro** 1.4× | 316 ms, 587 ms: **Loro** 1.9× | 460 ms, 797 ms: **Loro** 1.7× |
| Every client inserts cells | 100 | 1.23 s, 1.7 s: **Loro** 1.4× | – | – |
| Every client deletes cells | 2 | 4.08 ms, 1.54 ms: **Yjs** 2.6× | 5.19 ms, 2.76 ms: **Yjs** 1.9× | 5.67 ms, 2.84 ms: **Yjs** 2× |
| Every client deletes cells | 10 | 25.3 ms, 19.6 ms: **Yjs** 1.3× | 25.5 ms, 26.1 ms: ≈ | 34.7 ms, 34.1 ms: ≈ |
| Every client deletes cells | 50 | 160 ms, 320 ms: **Loro** 2× | 183 ms, 461 ms: **Loro** 2.5× | 259 ms, 725 ms: **Loro** 2.8× |
| Every client deletes cells | 100 | 440 ms, 1.17 s: **Loro** 2.7× | – | – |
| Every client moves cells | 2 | 1.18 ms, 2.09 ms: **Loro** 1.8× | 2.41 ms, 3.07 ms: **Loro** 1.3× | 2.14 ms, 5.47 ms: **Loro** 2.6× |
| Every client moves cells | 10 | 6.04 ms, no figure: **Loro** only | 8.1 ms, no figure: **Loro** only | 18 ms, no figure: **Loro** only |
| Every client moves cells | 50 | 67.3 ms, no figure: **Loro** only | 110 ms, no figure: **Loro** only | 141 ms, no figure: **Loro** only |
| Every client moves cells | 100 | 256 ms, no figure: **Loro** only | – | – |
| Cells are inserted and deleted while others type in them | 2 | 6.17 ms, 4.55 ms: **Yjs** 1.4× | 21.5 ms, 14.4 ms: **Yjs** 1.5× | 13 ms, 9.11 ms: ≈ |
| Cells are inserted and deleted while others type in them | 10 | 35.8 ms, 50.4 ms: **Loro** 1.4× | 52 ms, 64.1 ms: **Loro** 1.2× | 68.1 ms, 120 ms: **Loro** 1.8× |
| Cells are inserted and deleted while others type in them | 50 | 645 ms, 1.03 s: **Loro** 1.6× | 761 ms, 1.46 s: **Loro** 1.9× | 1.07 s, 2.17 s: **Loro** 2× |
| Cells are inserted and deleted while others type in them | 100 | 2.85 s, 4.91 s: **Loro** 1.7× | – | – |
| Cells are moved while others edit them | 2 | 7.9 ms, no figure: **Loro** only | 13.1 ms, no figure: **Loro** only | 14.4 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 10 | 46.1 ms, no figure: **Loro** only | 93.3 ms, no figure: **Loro** only | 89.2 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 50 | 760 ms, no figure: **Loro** only | 1 s, no figure: **Loro** only | 1.39 s, no figure: **Loro** only |
| Cells are moved while others edit them | 100 | 3.36 s, no figure: **Loro** only | – | – |
| Clients go offline, edit and come back together | 2 | 12 ms, 13.4 ms: **Loro** 1.1× | 24.4 ms, 26.8 ms: ≈ | 21.3 ms, 24.2 ms: **Loro** 1.1× |
| Clients go offline, edit and come back together | 10 | 70.5 ms, 95.8 ms: **Loro** 1.4× | 133 ms, 125 ms: ≈ | 142 ms, 218 ms: **Loro** 1.5× |
| Clients go offline, edit and come back together | 50 | 1.33 s, 1.93 s: **Loro** 1.4× | 1.95 s, 2.77 s: **Loro** 1.4× | 6.39 s, 4.2 s: **Yjs** 1.5× |
| A few clients paste while the others type, one reads late | 2 | 28.2 ms, 27.8 ms: ≈ | 28.2 ms, 28.5 ms: ≈ | 26.3 ms, 26.2 ms: ≈ |
| A few clients paste while the others type, one reads late | 10 | 29.2 ms, 29.6 ms: ≈ | 30.8 ms, 34.6 ms: ≈ | 36.8 ms, 59.6 ms: **Loro** 1.6× |
| A few clients paste while the others type, one reads late | 50 | 388 ms, 621 ms: **Loro** 1.6× | 480 ms, 886 ms: **Loro** 1.8× | 664 ms, 1.25 s: **Loro** 1.9× |
| A few clients paste while the others type, one reads late | 100 | 1.73 s, 2.62 s: **Loro** 1.5× | – | – |
| Outputs, metadata and execution counts change while the source is typed | 2 | 4.5 ms, 4.67 ms: ≈ | 12.4 ms, 9.55 ms: ≈ | 10.1 ms, 9.88 ms: ≈ |
| Outputs, metadata and execution counts change while the source is typed | 10 | 32.8 ms, 55.1 ms: **Loro** 1.7× | 48.8 ms, 71.5 ms: **Loro** 1.5× | 63.7 ms, 116 ms: **Loro** 1.8× |
| Outputs, metadata and execution counts change while the source is typed | 50 | 606 ms, 1.22 s: **Loro** 2× | 648 ms, 1.79 s: **Loro** 2.8× | 1.02 s, 2.43 s: **Loro** 2.4× |
| A long session: 150 rounds on one notebook | 2 | 77.6 ms, 133 ms: **Loro** 1.7× | 155 ms, 234 ms: **Loro** 1.5× | 154 ms, 279 ms: **Loro** 1.8× |
| A long session: 150 rounds on one notebook | 10 | 526 ms, 2.05 s: **Loro** 3.9× | 746 ms, 3.35 s: **Loro** 4.5× | 974 ms, 4.11 s: **Loro** 4.2× |
