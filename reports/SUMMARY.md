# Loro and Yjs: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `9a0e4a3` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 5 min 43 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `9a0e4a3` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 10 min 16 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `9a0e4a3` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 8 min 24 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `9a0e4a3` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 3 min 44 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `9a0e4a3` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 3 min 18 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `9a0e4a3` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 2 min 31 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.8× | ≈ | **Yjs** 3.3× |
| Open a notebook of 100 cells | Encode time | **Yjs** 13× | **Yjs** 7.4× | **Yjs** 8.9× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3.2× | **Yjs** 2.9× | **Yjs** 4.8× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.5× | **Loro** 3× | **Loro** 1.3× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.3× | **Yjs** 1.3× | **Yjs** 1.6× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 3× | **Loro** 3.6× | **Loro** 2.5× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.1× | **Yjs** 1.7× | **Yjs** 1.4× |
| Insert cells | Operation p50 | **Yjs** 1.5× | **Yjs** 1.4× | **Yjs** 1.6× |
| Delete cells | Operation p50 | ≈ | **Loro** 1.4× | **Yjs** 1.5× |
| Move cells | Operation p50 | **Loro** 5.9× | **Loro** 7.5× | **Loro** 3.6× |
| Streamed output, one update per chunk | Measured time | **Loro** 5.1× | **Loro** 8.6× | **Loro** 3.3× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 7.5× | **Loro** 9.1× | **Loro** 7.9× |
| Long streamed output, one update per chunk | Measured time | **Loro** 34× | **Loro** 60× | **Loro** 23× |
| Long streamed output, coalesced | Measured time | **Loro** 8.6× | **Loro** 10× | **Loro** 8.7× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.8× | **Yjs** 3.7× | **Yjs** 3.9× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 8, Yjs 11, ≈ 2 | Loro 9, Yjs 10, ≈ 2 | Loro 8, Yjs 12, ≈ 1 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.2× | **Yjs** 2.4× | **Yjs** 2.6× |
| Open a notebook of 100 cells | Encode time | **Yjs** 14× | **Yjs** 10× | **Yjs** 9.2× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Loro** 1.1× | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.3× | **Yjs** 2.2× | **Yjs** 2.6× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.1× | **Loro** 2.7× | **Loro** 1.2× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.1× | ≈ | **Yjs** 1.4× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.5× | **Loro** 2.3× | **Loro** 2.1× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.2× | ≈ | **Yjs** 1.4× |
| Insert cells | Operation p50 | **Yjs** 1.3× | **Yjs** 1.4× | **Yjs** 1.2× |
| Delete cells | Operation p50 | **Yjs** 1.4× | ≈ | **Yjs** 1.5× |
| Move cells | Operation p50 | **Loro** 7.5× | **Loro** 7.3× | **Loro** 6.6× |
| Streamed output, one update per chunk | Measured time | **Loro** 4.3× | **Loro** 11× | **Loro** 3.4× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4.9× | **Loro** 4.6× | **Loro** 5.1× |
| Long streamed output, one update per chunk | Measured time | **Loro** 27× | **Loro** 58× | **Loro** 22× |
| Long streamed output, coalesced | Measured time | **Loro** 5.5× | **Loro** 6.6× | **Loro** 6× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.8× | **Yjs** 3.3× | **Yjs** 3.8× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 12, ≈ 0 | Loro 8, Yjs 9, ≈ 4 | Loro 8, Yjs 12, ≈ 1 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.6× | **Yjs** 1.8× | **Yjs** 1.5× |
| Open a notebook of 100 cells | Encode time | **Yjs** 14× | **Yjs** 9.8× | **Yjs** 6.5× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Loro** 1.2× | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2× | **Yjs** 2.4× | **Yjs** 1.9× |
| Typing, one keystroke per update | Operation p50 | **Loro** 1.5× | **Loro** 1.5× | ≈ |
| Typing, one keystroke per update | Delivery p50 | **Loro** 1.6× | ≈ | **Loro** 1.7× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 1.8× | **Loro** 1.5× | **Loro** 1.8× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | **Yjs** 1.2× | ≈ | **Yjs** 1.5× |
| Insert cells | Operation p50 | **Yjs** 1.2× | **Yjs** 1.5× | **Yjs** 1.3× |
| Delete cells | Operation p50 | **Yjs** 1.4× | **Yjs** 1.4× | **Yjs** 1.6× |
| Move cells | Operation p50 | **Loro** 5.8× | **Loro** 5.7× | **Loro** 5.4× |
| Streamed output, one update per chunk | Measured time | **Loro** 1.9× | **Loro** 1.7× | **Loro** 2× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 4.5× | **Loro** 4.7× | **Loro** 4.9× |
| Long streamed output, one update per chunk | Measured time | **Loro** 4.7× | **Loro** 3.9× | **Loro** 5× |
| Long streamed output, coalesced | Measured time | **Loro** 4.7× | **Loro** 4.9× | **Loro** 5.6× |
| Catch-up after an offline period | Catch-up time | **Yjs** 2.3× | **Yjs** 1.9× | **Yjs** 2.2× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 10, Yjs 11, ≈ 0 | Loro 8, Yjs 10, ≈ 3 | Loro 8, Yjs 11, ≈ 2 |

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
| Every client types in the same cell | 2 | 4.32 ms, 6.48 ms: **Loro** 1.5× | 6.68 ms, 5.24 ms: ≈ | 2.8 ms, 3.48 ms: **Loro** 1.2× |
| Every client types in the same cell | 10 | 47.3 ms, 80 ms: **Loro** 1.7× | 36.2 ms, 73.3 ms: **Loro** 2× | 30.9 ms, 51 ms: **Loro** 1.7× |
| Every client types in the same cell | 50 | 1.02 s, 1.65 s: **Loro** 1.6× | 771 ms, 1.12 s: **Loro** 1.4× | 633 ms, 1.19 s: **Loro** 1.9× |
| Every client types in the same cell | 100 | 4.77 s, 6.8 s: **Loro** 1.4× | – | – |
| Every client edits across the notebook | 2 | 6.39 ms, 8.01 ms: **Loro** 1.3× | 6.11 ms, 6.44 ms: ≈ | 4.1 ms, 4.44 ms: ≈ |
| Every client edits across the notebook | 10 | 66.8 ms, 99.5 ms: **Loro** 1.5× | 71.3 ms, 54 ms: ≈ | 41.5 ms, 58.5 ms: **Loro** 1.4× |
| Every client edits across the notebook | 50 | 1.48 s, 2.05 s: **Loro** 1.4× | 1.34 s, 1.42 s: ≈ | 928 ms, 1.27 s: **Loro** 1.4× |
| Every client edits across the notebook | 100 | 6.96 s, 8.44 s: **Loro** 1.2× | – | – |
| Every client inserts cells | 2 | 3.7 ms, 3.19 ms: **Yjs** 1.2× | 3.85 ms, 3.31 ms: ≈ | 2.33 ms, 1.77 ms: **Yjs** 1.3× |
| Every client inserts cells | 10 | 38.3 ms, 38.1 ms: ≈ | 39.4 ms, 28.9 ms: ≈ | 22.7 ms, 21.7 ms: ≈ |
| Every client inserts cells | 50 | 684 ms, 778 ms: **Loro** 1.1× | 885 ms, 821 ms: ≈ | 480 ms, 438 ms: ≈ |
| Every client inserts cells | 100 | 2.96 s, 3.12 s: ≈ | – | – |
| Every client deletes cells | 2 | 5.88 ms, 2.6 ms: **Yjs** 2.3× | 6.28 ms, 3.34 ms: **Yjs** 1.9× | 5.09 ms, 1.63 ms: **Yjs** 3.1× |
| Every client deletes cells | 10 | 45 ms, 33 ms: **Yjs** 1.4× | 41.5 ms, 31.8 ms: ≈ | 33 ms, 20.4 ms: **Yjs** 1.6× |
| Every client deletes cells | 50 | 460 ms, 597 ms: **Loro** 1.3× | 337 ms, 627 ms: **Loro** 1.9× | 331 ms, 396 ms: **Loro** 1.2× |
| Every client deletes cells | 100 | 1.78 s, 2.05 s: **Loro** 1.2× | – | – |
| Every client moves cells | 2 | 2.36 ms, 3.94 ms: **Loro** 1.7× | 2.32 ms, 3.11 ms: **Loro** 1.3× | 1.39 ms, 2.25 ms: **Loro** 1.6× |
| Every client moves cells | 10 | 21.5 ms, no figure: **Loro** only | 16.6 ms, no figure: **Loro** only | 13.4 ms, no figure: **Loro** only |
| Every client moves cells | 50 | 353 ms, no figure: **Loro** only | 241 ms, no figure: **Loro** only | 222 ms, no figure: **Loro** only |
| Every client moves cells | 100 | 1.5 s, no figure: **Loro** only | – | – |
| Cells are inserted and deleted while others type in them | 2 | 8.99 ms, 8.89 ms: ≈ | 7.61 ms, 6.62 ms: ≈ | 6 ms, 5.09 ms: ≈ |
| Cells are inserted and deleted while others type in them | 10 | 98 ms, 99.8 ms: ≈ | 72.1 ms, 55 ms: **Yjs** 1.3× | 69.6 ms, 58 ms: **Yjs** 1.2× |
| Cells are inserted and deleted while others type in them | 50 | 2.4 s, 1.96 s: **Yjs** 1.2× | 2.17 s, 1.55 s: **Yjs** 1.4× | 1.6 s, 1.5 s: ≈ |
| Cells are inserted and deleted while others type in them | 100 | 12.1 s, 8.34 s: **Yjs** 1.5× | – | – |
| Cells are moved while others edit them | 2 | 12.4 ms, no figure: **Loro** only | 16 ms, no figure: **Loro** only | 7.97 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 10 | 134 ms, no figure: **Loro** only | 158 ms, no figure: **Loro** only | 91.1 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 50 | 3.42 s, no figure: **Loro** only | 3.09 s, no figure: **Loro** only | 2.12 s, no figure: **Loro** only |
| Cells are moved while others edit them | 100 | 18.3 s, no figure: **Loro** only | – | – |
| Clients go offline, edit and come back together | 2 | 18.2 ms, 22.8 ms: **Loro** 1.3× | 29.5 ms, 33.6 ms: ≈ | 13.6 ms, 13.6 ms: ≈ |
| Clients go offline, edit and come back together | 10 | 174 ms, 199 ms: **Loro** 1.1× | 160 ms, 130 ms: **Yjs** 1.2× | 127 ms, 121 ms: ≈ |
| Clients go offline, edit and come back together | 50 | 3.71 s, 3.51 s: ≈ | 3.47 s, 2.76 s: ≈ | 4.22 s, 2.39 s: **Yjs** 1.8× |
| A few clients paste while the others type, one reads late | 2 | 26.5 ms, 26.3 ms: ≈ | 29.5 ms, 27.8 ms: ≈ | 36.1 ms, 34.9 ms: ≈ |
| A few clients paste while the others type, one reads late | 10 | 54.2 ms, 59.2 ms: ≈ | 46.4 ms, 57.9 ms: ≈ | 35.7 ms, 34.4 ms: ≈ |
| A few clients paste while the others type, one reads late | 50 | 2.45 s, 1.19 s: **Yjs** 2.1× | 2.23 s, 816 ms: **Yjs** 2.7× | 1.11 s, 710 ms: **Yjs** 1.6× |
| A few clients paste while the others type, one reads late | 100 | 12.2 s, 4.87 s: **Yjs** 2.5× | – | – |
| Outputs, metadata and execution counts change while the source is typed | 2 | 8.29 ms, 9.62 ms: **Loro** 1.2× | 9.71 ms, 8.9 ms: ≈ | 5.04 ms, 5.2 ms: ≈ |
| Outputs, metadata and execution counts change while the source is typed | 10 | 86 ms, 111 ms: **Loro** 1.3× | 62 ms, 61.7 ms: ≈ | 53.7 ms, 65.5 ms: **Loro** 1.2× |
| Outputs, metadata and execution counts change while the source is typed | 50 | 1.87 s, 2.33 s: **Loro** 1.2× | 1.64 s, 1.54 s: ≈ | 1.21 s, 1.35 s: **Loro** 1.1× |
| A long session: 150 rounds on one notebook | 2 | 151 ms, 285 ms: **Loro** 1.9× | 151 ms, 370 ms: **Loro** 2.4× | 98.7 ms, 155 ms: **Loro** 1.6× |
| A long session: 150 rounds on one notebook | 10 | 3.35 s, 3.78 s: **Loro** 1.1× | 2.45 s, 3.35 s: **Loro** 1.4× | 2.6 s, 2.41 s: ≈ |
