# Loro and Yjs: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `fe0a5f1` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 3 min 3 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `fe0a5f1` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 6 min 27 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `fe0a5f1` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 7 min 36 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `fe0a5f1` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 3 min 33 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `fe0a5f1` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 6 min 14 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `fe0a5f1` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 4 min 25 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.6× | **Yjs** 2.5× | **Yjs** 4.3× |
| Open a notebook of 100 cells | Encode time | **Yjs** 14× | **Yjs** 7.5× | **Yjs** 14× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3.3× | **Yjs** 3.4× | **Yjs** 4.4× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.9× | **Loro** 3.1× | **Yjs** 1.2× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.2× | **Yjs** 1.3× | **Yjs** 2.2× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 3.6× | **Loro** 2.6× | **Loro** 1.9× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Loro** 1.2× | **Yjs** 2.5× | **Yjs** 1.6× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.5× | **Yjs** 2× |
| Delete cells | Operation p50 | **Loro** 2.1× | **Loro** 1.6× | **Yjs** 2.3× |
| Move cells | Operation p50 | **Loro** 13× | **Loro** 7.3× | **Loro** 2.4× |
| Streamed output, one update per chunk | Measured time | **Loro** 7.2× | **Loro** 12× | **Loro** 2× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 6.1× | **Loro** 7.3× | **Loro** 8.4× |
| Long streamed output, one update per chunk | Measured time | **Loro** 51× | **Loro** 114× | **Loro** 13× |
| Long streamed output, coalesced | Measured time | **Loro** 8.2× | **Loro** 10× | **Loro** 9.2× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.6× | **Yjs** 4× | **Yjs** 4.1× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 10, Yjs 9, ≈ 2 | Loro 9, Yjs 11, ≈ 1 | Loro 7, Yjs 13, ≈ 1 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.3× | **Yjs** 2× | **Yjs** 3.1× |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 8.2× | **Yjs** 15× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.1× | ≈ | **Loro** 1.3× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.3× | **Yjs** 2.6× | **Yjs** 2.8× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.3× | **Loro** 2.7× | **Yjs** 1.3× |
| Typing, one keystroke per update | Delivery p50 | ≈ | ≈ | **Yjs** 1.8× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.9× | **Loro** 2.3× | **Loro** 1.7× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | ≈ | **Yjs** 1.4× | **Yjs** 1.6× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.4× | **Yjs** 1.5× |
| Delete cells | Operation p50 | **Loro** 1.2× | ≈ | **Yjs** 2.1× |
| Move cells | Operation p50 | **Loro** 13× | **Loro** 7.8× | **Loro** 4.4× |
| Streamed output, one update per chunk | Measured time | **Loro** 6.4× | **Loro** 9.8× | **Loro** 2× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4.4× | **Loro** 3.4× | **Loro** 5.3× |
| Long streamed output, one update per chunk | Measured time | **Loro** 45× | **Loro** 107× | **Loro** 11× |
| Long streamed output, coalesced | Measured time | **Loro** 5.4× | **Loro** 5.7× | **Loro** 5.6× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.4× | **Yjs** 3.7× | **Yjs** 3.9× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 9, ≈ 3 | Loro 8, Yjs 10, ≈ 3 | Loro 8, Yjs 13, ≈ 0 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.3× | **Yjs** 1.5× | ≈ |
| Open a notebook of 100 cells | Encode time | **Yjs** 10× | **Yjs** 8.7× | **Yjs** 9× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.2× | **Loro** 1.2× | **Loro** 1.3× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2× | ≈ | **Yjs** 2.1× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.6× | **Loro** 1.7× | **Yjs** 1.3× |
| Typing, one keystroke per update | Delivery p50 | **Loro** 1.9× | **Loro** 1.2× | **Loro** 1.4× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 2× | ≈ | **Loro** 1.5× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | ≈ | ≈ | **Yjs** 1.5× |
| Insert cells | Operation p50 | **Yjs** 1.2× | **Yjs** 1.3× | **Yjs** 1.3× |
| Delete cells | Operation p50 | ≈ | ≈ | **Yjs** 1.9× |
| Move cells | Operation p50 | **Loro** 8.6× | **Loro** 6.1× | **Loro** 4× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.4× | **Loro** 1.6× | **Loro** 1.6× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 3.8× | **Loro** 5.4× | **Loro** 4.8× |
| Long streamed output, one update per chunk | Measured time | **Loro** 6× | **Loro** 6.2× | **Loro** 3.4× |
| Long streamed output, coalesced | Measured time | **Loro** 4.9× | **Loro** 5× | **Loro** 5.1× |
| Catch-up after an offline period | Catch-up time | **Yjs** 2.3× | **Yjs** 3.4× | **Yjs** 2.1× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 9, Yjs 10, ≈ 2 | Loro 9, Yjs 8, ≈ 4 | Loro 9, Yjs 11, ≈ 1 |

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
| Every client types in the same cell | 2 | 2.36 ms, 3.06 ms: **Loro** 1.3× | 6.44 ms, 9.46 ms: **Loro** 1.5× | 6.31 ms, 8.28 ms: **Loro** 1.3× |
| Every client types in the same cell | 10 | 26.9 ms, 40.1 ms: **Loro** 1.5× | 32.5 ms, 51.3 ms: **Loro** 1.6× | 54.4 ms, 114 ms: **Loro** 2.1× |
| Every client types in the same cell | 50 | 662 ms, 814 ms: **Loro** 1.2× | 881 ms, 1.09 s: **Loro** 1.2× | 1.03 s, 2.39 s: **Loro** 2.3× |
| Every client types in the same cell | 100 | 3.08 s, 3.54 s: **Loro** 1.1× | – | – |
| Every client edits across the notebook | 2 | 3.32 ms, 3.82 ms: **Loro** 1.2× | 8.65 ms, 9.75 ms: ≈ | 8.29 ms, 10.6 ms: **Loro** 1.3× |
| Every client edits across the notebook | 10 | 38.2 ms, 48.4 ms: **Loro** 1.3× | 59.9 ms, 74.4 ms: **Loro** 1.2× | 77.2 ms, 138 ms: **Loro** 1.8× |
| Every client edits across the notebook | 50 | 985 ms, 1 s: ≈ | 1.27 s, 1.69 s: **Loro** 1.3× | 1.51 s, 3 s: **Loro** 2× |
| Every client edits across the notebook | 100 | 4.47 s, 4.78 s: ≈ | – | – |
| Every client inserts cells | 2 | 2.17 ms, 1.57 ms: **Yjs** 1.4× | 2.28 ms, 1.64 ms: **Yjs** 1.4× | 4.23 ms, 4.1 ms: ≈ |
| Every client inserts cells | 10 | 21.5 ms, 18.4 ms: **Yjs** 1.2× | 27.5 ms, 19.2 ms: ≈ | 39.7 ms, 51.9 ms: **Loro** 1.3× |
| Every client inserts cells | 50 | 424 ms, 377 ms: **Yjs** 1.1× | 776 ms, 697 ms: ≈ | 764 ms, 1.07 s: **Loro** 1.4× |
| Every client inserts cells | 100 | 2.03 s, 1.69 s: **Yjs** 1.2× | – | – |
| Every client deletes cells | 2 | 4.17 ms, 1.39 ms: **Yjs** 3× | 4.24 ms, 2.98 ms: **Yjs** 1.4× | 7.51 ms, 3.42 ms: **Yjs** 2.2× |
| Every client deletes cells | 10 | 30.2 ms, 16.8 ms: **Yjs** 1.8× | 29.6 ms, 22.6 ms: **Yjs** 1.3× | 46.4 ms, 46.2 ms: ≈ |
| Every client deletes cells | 50 | 304 ms, 317 ms: ≈ | 344 ms, 427 ms: **Loro** 1.2× | 488 ms, 877 ms: **Loro** 1.8× |
| Every client deletes cells | 100 | 1.16 s, 1.14 s: ≈ | – | – |
| Every client moves cells | 2 | 1.34 ms, 2 ms: **Loro** 1.5× | 2.41 ms, 1.92 ms: **Yjs** 1.3× | 2.72 ms, 4.83 ms: **Loro** 1.8× |
| Every client moves cells | 10 | 12.3 ms, no figure: **Loro** only | 15.6 ms, no figure: **Loro** only | 21.2 ms, no figure: **Loro** only |
| Every client moves cells | 50 | 216 ms, no figure: **Loro** only | 257 ms, no figure: **Loro** only | 354 ms, no figure: **Loro** only |
| Every client moves cells | 100 | 983 ms, no figure: **Loro** only | – | – |
| Cells are inserted and deleted while others type in them | 2 | 5 ms, 4.34 ms: **Yjs** 1.2× | 7.93 ms, 7.16 ms: ≈ | 11.1 ms, 11.2 ms: ≈ |
| Cells are inserted and deleted while others type in them | 10 | 56.6 ms, 48.1 ms: **Yjs** 1.2× | 72.8 ms, 55.2 ms: **Yjs** 1.3× | 116 ms, 140 ms: **Loro** 1.2× |
| Cells are inserted and deleted while others type in them | 50 | 1.54 s, 993 ms: **Yjs** 1.6× | 2.78 s, 1.61 s: **Yjs** 1.7× | 2.38 s, 2.74 s: **Loro** 1.2× |
| Cells are inserted and deleted while others type in them | 100 | 8.37 s, 4.82 s: **Yjs** 1.7× | – | – |
| Cells are moved while others edit them | 2 | 6.73 ms, no figure: **Loro** only | 33.4 ms, no figure: **Loro** only | 15.6 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 10 | 74.7 ms, no figure: **Loro** only | 137 ms, no figure: **Loro** only | 155 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 50 | 2.19 s, no figure: **Loro** only | 2.98 s, no figure: **Loro** only | 3.31 s, no figure: **Loro** only |
| Cells are moved while others edit them | 100 | 12.7 s, no figure: **Loro** only | – | – |
| Clients go offline, edit and come back together | 2 | 10.1 ms, 11.3 ms: **Loro** 1.1× | 19.4 ms, 15.6 ms: **Yjs** 1.2× | 25.1 ms, 30.1 ms: **Loro** 1.2× |
| Clients go offline, edit and come back together | 10 | 102 ms, 98.7 ms: ≈ | 129 ms, 117 ms: ≈ | 212 ms, 269 ms: **Loro** 1.3× |
| Clients go offline, edit and come back together | 50 | 2.5 s, 1.81 s: **Yjs** 1.4× | 3.03 s, 2.71 s: **Yjs** 1.1× | 6.57 s, 5.23 s: **Yjs** 1.3× |
| A few clients paste while the others type, one reads late | 2 | 28.5 ms, 26.1 ms: ≈ | 28.7 ms, 27.5 ms: ≈ | 29.5 ms, 27.9 ms: ≈ |
| A few clients paste while the others type, one reads late | 10 | 36.9 ms, 29.1 ms: **Yjs** 1.3× | 39.1 ms, 28.8 ms: **Yjs** 1.4× | 61.6 ms, 95.2 ms: **Loro** 1.5× |
| A few clients paste while the others type, one reads late | 50 | 1.35 s, 595 ms: **Yjs** 2.3× | 1.66 s, 681 ms: **Yjs** 2.4× | 2.33 s, 1.71 s: **Yjs** 1.4× |
| A few clients paste while the others type, one reads late | 100 | 8.1 s, 2.57 s: **Yjs** 3.1× | – | – |
| Outputs, metadata and execution counts change while the source is typed | 2 | 4.27 ms, 4.66 ms: ≈ | 8.26 ms, 8.48 ms: ≈ | 14.5 ms, 12.3 ms: ≈ |
| Outputs, metadata and execution counts change while the source is typed | 10 | 46.1 ms, 54 ms: **Loro** 1.2× | 62.4 ms, 63.3 ms: ≈ | 109 ms, 175 ms: **Loro** 1.6× |
| Outputs, metadata and execution counts change while the source is typed | 50 | 1.15 s, 1.13 s: ≈ | 2.54 s, 1.96 s: **Yjs** 1.3× | 2.19 s, 3.74 s: **Loro** 1.7× |
| A long session: 150 rounds on one notebook | 2 | 73.9 ms, 131 ms: **Loro** 1.8× | 180 ms, 301 ms: **Loro** 1.7× | 213 ms, 380 ms: **Loro** 1.8× |
| A long session: 150 rounds on one notebook | 10 | 2.03 s, 1.91 s: ≈ | 2.37 s, 2.69 s: ≈ | 3.64 s, 5.27 s: **Loro** 1.4× |
