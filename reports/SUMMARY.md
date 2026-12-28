# Loro and Yjs: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `c66762b` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 3 min 4 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `c66762b` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 7 min 11 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `c66762b` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 7 min 14 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `c66762b` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 3 min 42 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `c66762b` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 6 min 15 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `c66762b` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 4 min 24 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.7× | **Yjs** 1.9× | **Yjs** 4× |
| Open a notebook of 100 cells | Encode time | **Yjs** 13× | **Yjs** 7.4× | **Yjs** 16× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | **Yjs** 1.1× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3.4× | **Yjs** 3× | **Yjs** 4.6× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.9× | **Loro** 3.1× | **Yjs** 1.2× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.2× | **Yjs** 1.3× | **Yjs** 2× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 3.5× | **Loro** 3.1× | **Loro** 1.8× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | ≈ | **Yjs** 1.7× | **Yjs** 1.6× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.3× | **Yjs** 1.9× |
| Delete cells | Operation p50 | **Loro** 2× | **Loro** 1.4× | **Yjs** 2.3× |
| Move cells | Operation p50 | **Loro** 12× | **Loro** 7.5× | **Loro** 2.4× |
| Streamed output, one update per chunk | Measured time | **Loro** 7.2× | **Loro** 13× | **Loro** 2.1× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 6.2× | **Loro** 8.7× | **Loro** 8.3× |
| Long streamed output, one update per chunk | Measured time | **Loro** 53× | **Loro** 66× | **Loro** 13× |
| Long streamed output, coalesced | Measured time | **Loro** 8.3× | **Loro** 12× | **Loro** 9.3× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.7× | **Yjs** 3.8× | **Yjs** 5.5× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 9, ≈ 3 | Loro 9, Yjs 11, ≈ 1 | Loro 7, Yjs 14, ≈ 0 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.2× | **Yjs** 1.7× | **Yjs** 3.2× |
| Open a notebook of 100 cells | Encode time | **Yjs** 14× | **Yjs** 8.4× | **Yjs** 13× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.1× | ≈ | **Loro** 1.3× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.4× | **Yjs** 2.9× | **Yjs** 3× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.2× | **Loro** 2.6× | **Yjs** 1.3× |
| Typing, one keystroke per update | Delivery p50 | ≈ | ≈ | **Yjs** 1.9× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.9× | **Loro** 2.3× | **Loro** 1.7× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | ≈ | ≈ | **Yjs** 1.7× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.3× | **Yjs** 1.4× |
| Delete cells | Operation p50 | **Loro** 1.2× | ≈ | **Yjs** 2.3× |
| Move cells | Operation p50 | **Loro** 14× | **Loro** 7.8× | **Loro** 4.6× |
| Streamed output, one update per chunk | Measured time | **Loro** 6.6× | **Loro** 11× | **Loro** 1.9× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4.3× | **Loro** 5.6× | **Loro** 5.4× |
| Long streamed output, one update per chunk | Measured time | **Loro** 46× | **Loro** 55× | **Loro** 12× |
| Long streamed output, coalesced | Measured time | **Loro** 5.2× | **Loro** 6.2× | **Loro** 5.5× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.6× | **Yjs** 4.4× | **Yjs** 4× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 9, ≈ 3 | Loro 8, Yjs 9, ≈ 4 | Loro 8, Yjs 13, ≈ 0 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.4× | **Yjs** 1.4× | **Yjs** 1.6× |
| Open a notebook of 100 cells | Encode time | **Yjs** 13× | **Yjs** 8× | **Yjs** 15× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.1× | ≈ | **Loro** 1.2× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.2× | **Yjs** 2.1× | **Yjs** 2.3× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.6× | **Loro** 1.6× | **Yjs** 1.4× |
| Typing, one keystroke per update | Delivery p50 | **Loro** 1.8× | **Loro** 1.4× | **Loro** 1.4× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 2.1× | ≈ | **Loro** 1.5× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | ≈ | **Yjs** 1.6× | **Yjs** 1.5× |
| Insert cells | Operation p50 | **Yjs** 1.2× | ≈ | **Yjs** 1.3× |
| Delete cells | Operation p50 | ≈ | **Yjs** 1.3× | **Yjs** 1.9× |
| Move cells | Operation p50 | **Loro** 8.4× | **Loro** 4.8× | **Loro** 4× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.4× | **Loro** 1.5× | **Loro** 1.6× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 4.2× | **Loro** 4.5× | **Loro** 4.7× |
| Long streamed output, one update per chunk | Measured time | **Loro** 5.8× | **Loro** 6.1× | **Loro** 3.1× |
| Long streamed output, coalesced | Measured time | **Loro** 5× | **Loro** 5.6× | **Loro** 5.4× |
| Catch-up after an offline period | Catch-up time | **Yjs** 2.2× | **Yjs** 2.9× | **Yjs** 2.1× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 9, Yjs 10, ≈ 2 | Loro 8, Yjs 10, ≈ 3 | Loro 9, Yjs 12, ≈ 0 |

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
| Every client types in the same cell | 2 | 2.15 ms, 3.06 ms: **Loro** 1.4× | 3.08 ms, 4.15 ms: **Loro** 1.3× | 6.83 ms, 10.6 ms: **Loro** 1.5× |
| Every client types in the same cell | 10 | 27.2 ms, 40 ms: **Loro** 1.5× | 45.2 ms, 50.7 ms: ≈ | 54.8 ms, 139 ms: **Loro** 2.5× |
| Every client types in the same cell | 50 | 650 ms, 816 ms: **Loro** 1.3× | 687 ms, 1.01 s: **Loro** 1.5× | 1.16 s, 2.85 s: **Loro** 2.4× |
| Every client types in the same cell | 100 | 3.11 s, 3.91 s: **Loro** 1.3× | – | – |
| Every client edits across the notebook | 2 | 3.32 ms, 3.83 ms: **Loro** 1.2× | 4.1 ms, 5.55 ms: **Loro** 1.4× | 8.38 ms, 12 ms: ≈ |
| Every client edits across the notebook | 10 | 38.9 ms, 48.7 ms: **Loro** 1.3× | 44.1 ms, 53.3 ms: **Loro** 1.2× | 77.5 ms, 138 ms: **Loro** 1.8× |
| Every client edits across the notebook | 50 | 947 ms, 1.02 s: ≈ | 1.34 s, 1.75 s: **Loro** 1.3× | 1.49 s, 3.02 s: **Loro** 2× |
| Every client edits across the notebook | 100 | 4.7 s, 4.96 s: ≈ | – | – |
| Every client inserts cells | 2 | 2.44 ms, 1.6 ms: **Yjs** 1.5× | 3.05 ms, 4.03 ms: ≈ | 4.33 ms, 4.04 ms: ≈ |
| Every client inserts cells | 10 | 23 ms, 18.7 ms: **Yjs** 1.2× | 29 ms, 33.8 ms: ≈ | 40.1 ms, 51.8 ms: **Loro** 1.3× |
| Every client inserts cells | 50 | 455 ms, 403 ms: **Yjs** 1.1× | 801 ms, 663 ms: ≈ | 760 ms, 1.09 s: **Loro** 1.4× |
| Every client inserts cells | 100 | 2.02 s, 1.89 s: ≈ | – | – |
| Every client deletes cells | 2 | 4.05 ms, 1.37 ms: **Yjs** 3× | 5.11 ms, 3.07 ms: ≈ | 7.38 ms, 3.5 ms: **Yjs** 2.1× |
| Every client deletes cells | 10 | 29.5 ms, 17.1 ms: **Yjs** 1.7× | 34.5 ms, 27.1 ms: **Yjs** 1.3× | 47.2 ms, 46.8 ms: ≈ |
| Every client deletes cells | 50 | 324 ms, 342 ms: ≈ | 399 ms, 481 ms: **Loro** 1.2× | 498 ms, 901 ms: **Loro** 1.8× |
| Every client deletes cells | 100 | 1.21 s, 1.44 s: **Loro** 1.2× | – | – |
| Every client moves cells | 2 | 1.56 ms, 2.06 ms: **Loro** 1.3× | 2.61 ms, 2.59 ms: ≈ | 2.68 ms, 4.92 ms: **Loro** 1.8× |
| Every client moves cells | 10 | 12.4 ms, no figure: **Loro** only | 16.6 ms, no figure: **Loro** only | 21.9 ms, no figure: **Loro** only |
| Every client moves cells | 50 | 220 ms, no figure: **Loro** only | 282 ms, no figure: **Loro** only | 364 ms, no figure: **Loro** only |
| Every client moves cells | 100 | 994 ms, no figure: **Loro** only | – | – |
| Cells are inserted and deleted while others type in them | 2 | 5.06 ms, 4.39 ms: **Yjs** 1.2× | 9.33 ms, 7.76 ms: ≈ | 12.5 ms, 11.6 ms: ≈ |
| Cells are inserted and deleted while others type in them | 10 | 58.4 ms, 48.8 ms: **Yjs** 1.2× | 82.3 ms, 65.8 ms: **Yjs** 1.2× | 122 ms, 138 ms: **Loro** 1.1× |
| Cells are inserted and deleted while others type in them | 50 | 1.58 s, 1.21 s: **Yjs** 1.3× | 2.27 s, 1.46 s: **Yjs** 1.6× | 2.4 s, 2.84 s: **Loro** 1.2× |
| Cells are inserted and deleted while others type in them | 100 | 8.85 s, 5.6 s: **Yjs** 1.6× | – | – |
| Cells are moved while others edit them | 2 | 6.82 ms, no figure: **Loro** only | 12.4 ms, no figure: **Loro** only | 15.6 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 10 | 79.9 ms, no figure: **Loro** only | 98 ms, no figure: **Loro** only | 155 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 50 | 2.32 s, no figure: **Loro** only | 2.83 s, no figure: **Loro** only | 3.34 s, no figure: **Loro** only |
| Cells are moved while others edit them | 100 | 13.4 s, no figure: **Loro** only | – | – |
| Clients go offline, edit and come back together | 2 | 10.6 ms, 11.5 ms: ≈ | 22.7 ms, 20.6 ms: ≈ | 25.1 ms, 29.7 ms: **Loro** 1.2× |
| Clients go offline, edit and come back together | 10 | 120 ms, 103 ms: **Yjs** 1.2× | 199 ms, 132 ms: **Yjs** 1.5× | 210 ms, 276 ms: **Loro** 1.3× |
| Clients go offline, edit and come back together | 50 | 2.56 s, 2.03 s: **Yjs** 1.3× | 3.27 s, 2.7 s: ≈ | 6.3 s, 5.04 s: **Yjs** 1.3× |
| A few clients paste while the others type, one reads late | 2 | 28.1 ms, 28.7 ms: ≈ | 28.7 ms, 28.2 ms: ≈ | 40.3 ms, 28.4 ms: ≈ |
| A few clients paste while the others type, one reads late | 10 | 38.1 ms, 28.6 ms: **Yjs** 1.3× | 38.4 ms, 28 ms: **Yjs** 1.4× | 61.6 ms, 93.4 ms: **Loro** 1.5× |
| A few clients paste while the others type, one reads late | 50 | 1.6 s, 638 ms: **Yjs** 2.5× | 2.07 s, 691 ms: **Yjs** 3× | 2.27 s, 1.74 s: **Yjs** 1.3× |
| A few clients paste while the others type, one reads late | 100 | 8.64 s, 3.56 s: **Yjs** 2.4× | – | – |
| Outputs, metadata and execution counts change while the source is typed | 2 | 4.45 ms, 4.69 ms: ≈ | 11.5 ms, 10.6 ms: ≈ | 10.6 ms, 12.4 ms: **Loro** 1.2× |
| Outputs, metadata and execution counts change while the source is typed | 10 | 48.6 ms, 56.1 ms: **Loro** 1.2× | 82.6 ms, 73 ms: ≈ | 102 ms, 155 ms: **Loro** 1.5× |
| Outputs, metadata and execution counts change while the source is typed | 50 | 1.25 s, 1.41 s: **Loro** 1.1× | 2.11 s, 2.21 s: ≈ | 1.94 s, 3.32 s: **Loro** 1.7× |
| A long session: 150 rounds on one notebook | 2 | 75.3 ms, 135 ms: **Loro** 1.8× | 175 ms, 311 ms: **Loro** 1.8× | 210 ms, 360 ms: **Loro** 1.7× |
| A long session: 150 rounds on one notebook | 10 | 2.42 s, 2.16 s: **Yjs** 1.1× | 3.11 s, 3.47 s: **Loro** 1.1× | 3.93 s, 5.31 s: **Loro** 1.4× |
