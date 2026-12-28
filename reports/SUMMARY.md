# Loro and Yjs: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `d38be46` | AMD EPYC 9V74 80-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 4 min 52 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `d38be46` | AMD EPYC 9V74 80-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 5 min 52 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `d38be46` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 9 min 15 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `d38be46` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 2 min 49 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `d38be46` | AMD EPYC 9V74 80-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 4 min 58 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `d38be46` | AMD EPYC 9V74 80-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 3 min 19 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.3× | **Yjs** 4× | **Yjs** 2.7× |
| Open a notebook of 100 cells | Encode time | **Yjs** 8.7× | **Yjs** 9.6× | **Yjs** 7.8× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | **Yjs** 1.2× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.7× | **Yjs** 2.9× | **Yjs** 3.4× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.7× | **Loro** 1.2× | **Loro** 3.5× |
| Typing, one keystroke per update | Delivery p50 | ≈ | **Yjs** 1.3× | ≈ |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.8× | **Loro** 2× | **Loro** 2.6× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | ≈ | **Yjs** 2.5× | **Yjs** 1.5× |
| Insert cells | Operation p50 | **Yjs** 2× | **Yjs** 1.7× | **Yjs** 2.1× |
| Delete cells | Operation p50 | **Loro** 1.7× | **Yjs** 1.5× | **Loro** 1.6× |
| Move cells | Operation p50 | **Loro** 9.1× | **Loro** 3.1× | **Loro** 8.3× |
| Streamed output, one update per chunk | Measured time | **Loro** 8.3× | **Loro** 4.4× | **Loro** 6.5× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 6.1× | **Loro** 4.7× | **Loro** 6.4× |
| Long streamed output, one update per chunk | Measured time | **Loro** 58× | **Loro** 4.9× | **Loro** 46× |
| Long streamed output, coalesced | Measured time | **Loro** 6.5× | **Loro** 6.1× | **Loro** 6.7× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3× | **Yjs** 6.6× | **Yjs** 3.1× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 9, ≈ 3 | Loro 8, Yjs 12, ≈ 1 | Loro 9, Yjs 11, ≈ 1 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2× | ≈ | **Yjs** 1.9× |
| Open a notebook of 100 cells | Encode time | **Yjs** 9.8× | **Yjs** 11× | **Yjs** 10× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.1× | **Yjs** 2.7× | **Yjs** 2.1× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.8× | **Loro** 1.2× | **Loro** 2.7× |
| Typing, one keystroke per update | Delivery p50 | **Loro** 1.2× | **Yjs** 1.2× | **Loro** 1.2× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.3× | **Loro** 1.7× | **Loro** 2.2× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.2× | **Yjs** 2.2× | **Yjs** 1.5× |
| Insert cells | Operation p50 | **Yjs** 1.8× | **Yjs** 1.2× | **Yjs** 1.8× |
| Delete cells | Operation p50 | **Yjs** 1.2× | **Yjs** 1.9× | **Yjs** 1.2× |
| Move cells | Operation p50 | **Loro** 9.1× | **Loro** 5.4× | **Loro** 7.5× |
| Streamed output, one update per chunk | Measured time | **Loro** 7× | **Loro** 3× | **Loro** 6× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4× | **Loro** 3.8× | **Loro** 4.4× |
| Long streamed output, one update per chunk | Measured time | **Loro** 48× | **Loro** 6.1× | **Loro** 37× |
| Long streamed output, coalesced | Measured time | **Loro** 4.6× | **Loro** 4.2× | **Loro** 4.6× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.1× | **Yjs** 6.2× | **Yjs** 3.3× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 11, ≈ 1 | Loro 8, Yjs 11, ≈ 2 | Loro 9, Yjs 11, ≈ 1 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.5× | ≈ | **Yjs** 1.5× |
| Open a notebook of 100 cells | Encode time | **Yjs** 9.4× | **Yjs** 11× | **Yjs** 9.6× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | **Yjs** 1.1× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 1.8× | **Yjs** 2.7× | **Yjs** 2× |
| Typing, one keystroke per update | Operation p50 | **Loro** 1.5× | **Yjs** 1.2× | **Loro** 1.5× |
| Typing, one keystroke per update | Delivery p50 | **Loro** 1.6× | **Loro** 1.2× | **Loro** 1.6× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 1.8× | ≈ | **Loro** 1.7× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | **Yjs** 1.3× | **Yjs** 2.7× | **Yjs** 1.5× |
| Insert cells | Operation p50 | **Yjs** 1.4× | **Yjs** 2.1× | **Yjs** 1.4× |
| Delete cells | Operation p50 | **Yjs** 1.6× | **Yjs** 2× | **Yjs** 1.6× |
| Move cells | Operation p50 | **Loro** 5.5× | **Loro** 1.8× | **Loro** 4.9× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.1× | **Loro** 1.9× | **Loro** 1.9× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 3.7× | **Loro** 4.2× | **Loro** 3.9× |
| Long streamed output, one update per chunk | Measured time | **Loro** 6× | **Loro** 3.4× | **Loro** 4.9× |
| Long streamed output, coalesced | Measured time | **Loro** 4.1× | **Loro** 3.3× | **Loro** 4× |
| Catch-up after an offline period | Catch-up time | **Yjs** 1.9× | ≈ | **Yjs** 1.9× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 9, Yjs 11, ≈ 1 | Loro 7, Yjs 10, ≈ 4 | Loro 9, Yjs 12, ≈ 0 |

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
| Every client types in the same cell | 2 | 2.81 ms, 4.14 ms: **Loro** 1.5× | 3.05 ms, 3.92 ms: **Loro** 1.3× | 3.59 ms, 5.03 ms: **Loro** 1.4× |
| Every client types in the same cell | 10 | 17 ms, 49.4 ms: **Loro** 2.9× | 22.7 ms, 56.4 ms: **Loro** 2.5× | 24.8 ms, 65 ms: **Loro** 2.6× |
| Every client types in the same cell | 50 | 267 ms, 1.08 s: **Loro** 4× | 240 ms, 1.23 s: **Loro** 5.1× | 356 ms, 1.73 s: **Loro** 4.9× |
| Every client types in the same cell | 100 | 1.2 s, 4.57 s: **Loro** 3.8× | – | – |
| Every client edits across the notebook | 2 | 4.32 ms, 5.04 ms: **Loro** 1.2× | 10.6 ms, 12.3 ms: ≈ | 6.3 ms, 6.33 ms: ≈ |
| Every client edits across the notebook | 10 | 29.1 ms, 62.1 ms: **Loro** 2.1× | 32.2 ms, 79.1 ms: **Loro** 2.5× | 41.3 ms, 80 ms: **Loro** 1.9× |
| Every client edits across the notebook | 50 | 478 ms, 1.35 s: **Loro** 2.8× | 440 ms, 1.41 s: **Loro** 3.2× | 613 ms, 2.07 s: **Loro** 3.4× |
| Every client edits across the notebook | 100 | 2.01 s, 5.66 s: **Loro** 2.8× | – | – |
| Every client inserts cells | 2 | 2.75 ms, 2.18 ms: **Yjs** 1.3× | 2.43 ms, 2.29 ms: ≈ | 3.33 ms, 2.57 ms: **Yjs** 1.3× |
| Every client inserts cells | 10 | 19.4 ms, 24.2 ms: **Loro** 1.2× | 16.7 ms, 20.6 ms: **Loro** 1.2× | 26.8 ms, 31.4 ms: **Loro** 1.2× |
| Every client inserts cells | 50 | 303 ms, 498 ms: **Loro** 1.6× | 279 ms, 469 ms: **Loro** 1.7× | 440 ms, 807 ms: **Loro** 1.8× |
| Every client inserts cells | 100 | 1.21 s, 2.18 s: **Loro** 1.8× | – | – |
| Every client deletes cells | 2 | 5.48 ms, 1.71 ms: **Yjs** 3.2× | 4 ms, 2.74 ms: **Yjs** 1.5× | 8.32 ms, 2.61 ms: **Yjs** 3.2× |
| Every client deletes cells | 10 | 29.1 ms, 20.8 ms: **Yjs** 1.4× | 20 ms, 20.6 ms: ≈ | 39.7 ms, 31.8 ms: **Yjs** 1.2× |
| Every client deletes cells | 50 | 195 ms, 415 ms: **Loro** 2.1× | 130 ms, 421 ms: **Loro** 3.2× | 261 ms, 743 ms: **Loro** 2.9× |
| Every client deletes cells | 100 | 574 ms, 1.44 s: **Loro** 2.5× | – | – |
| Every client moves cells | 2 | 1.69 ms, 2.57 ms: **Loro** 1.5× | 1.73 ms, 2.28 ms: ≈ | 2.94 ms, 3.25 ms: ≈ |
| Every client moves cells | 10 | 9.16 ms, no figure: **Loro** only | 6.96 ms, no figure: **Loro** only | 20.7 ms, no figure: **Loro** only |
| Every client moves cells | 50 | 112 ms, no figure: **Loro** only | 74.1 ms, no figure: **Loro** only | 185 ms, no figure: **Loro** only |
| Every client moves cells | 100 | 471 ms, no figure: **Loro** only | – | – |
| Cells are inserted and deleted while others type in them | 2 | 7.1 ms, 5.82 ms: **Yjs** 1.2× | 9.07 ms, 7.8 ms: ≈ | 8.92 ms, 7.62 ms: **Yjs** 1.2× |
| Cells are inserted and deleted while others type in them | 10 | 49.6 ms, 61.3 ms: **Loro** 1.2× | 40.2 ms, 59.8 ms: **Loro** 1.5× | 79.5 ms, 83.7 ms: ≈ |
| Cells are inserted and deleted while others type in them | 50 | 869 ms, 1.25 s: **Loro** 1.4× | 673 ms, 1.25 s: **Loro** 1.9× | 1.15 s, 2.32 s: **Loro** 2× |
| Cells are inserted and deleted while others type in them | 100 | 3.82 s, 5.81 s: **Loro** 1.5× | – | – |
| Cells are moved while others edit them | 2 | 9.62 ms, no figure: **Loro** only | 22.7 ms, no figure: **Loro** only | 12.7 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 10 | 63 ms, no figure: **Loro** only | 113 ms, no figure: **Loro** only | 104 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 50 | 1.11 s, no figure: **Loro** only | 1.16 s, no figure: **Loro** only | 1.52 s, no figure: **Loro** only |
| Cells are moved while others edit them | 100 | 5.13 s, no figure: **Loro** only | – | – |
| Clients go offline, edit and come back together | 2 | 13 ms, 15.7 ms: **Loro** 1.2× | 48 ms, 43.2 ms: ≈ | 19.5 ms, 21.3 ms: ≈ |
| Clients go offline, edit and come back together | 10 | 84.5 ms, 126 ms: **Loro** 1.5× | 110 ms, 133 ms: ≈ | 135 ms, 183 ms: **Loro** 1.4× |
| Clients go offline, edit and come back together | 50 | 1.52 s, 2.3 s: **Loro** 1.5× | 1.82 s, 2.71 s: **Loro** 1.5× | 3.77 s, 3.47 s: ≈ |
| A few clients paste while the others type, one reads late | 2 | 27.6 ms, 27.4 ms: ≈ | 28.1 ms, 27.7 ms: ≈ | 28.3 ms, 28.2 ms: ≈ |
| A few clients paste while the others type, one reads late | 10 | 28.8 ms, 36.5 ms: **Loro** 1.3× | 29.1 ms, 30.6 ms: ≈ | 39.7 ms, 48.3 ms: **Loro** 1.2× |
| A few clients paste while the others type, one reads late | 50 | 522 ms, 768 ms: **Loro** 1.5× | 467 ms, 738 ms: **Loro** 1.6× | 632 ms, 1.17 s: **Loro** 1.8× |
| A few clients paste while the others type, one reads late | 100 | 2.37 s, 3.23 s: **Loro** 1.4× | – | – |
| Outputs, metadata and execution counts change while the source is typed | 2 | 6.24 ms, 6.03 ms: ≈ | 13.6 ms, 7.06 ms: ≈ | 7.85 ms, 7.87 ms: ≈ |
| Outputs, metadata and execution counts change while the source is typed | 10 | 42.7 ms, 70 ms: **Loro** 1.6× | 39 ms, 93.1 ms: **Loro** 2.4× | 62.3 ms, 91 ms: **Loro** 1.5× |
| Outputs, metadata and execution counts change while the source is typed | 50 | 734 ms, 1.49 s: **Loro** 2× | 574 ms, 1.65 s: **Loro** 2.9× | 918 ms, 2.42 s: **Loro** 2.6× |
| A long session: 150 rounds on one notebook | 2 | 91 ms, 180 ms: **Loro** 2× | 119 ms, 198 ms: **Loro** 1.7× | 115 ms, 216 ms: **Loro** 1.9× |
| A long session: 150 rounds on one notebook | 10 | 652 ms, 2.43 s: **Loro** 3.7× | 600 ms, 2.88 s: **Loro** 4.8× | 882 ms, 4.18 s: **Loro** 4.7× |
