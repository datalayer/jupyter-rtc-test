# Loro and Yjs: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `262a0ea` | INTEL(R) XEON(R) PLATINUM 8573C, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 5 min 7 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `262a0ea` | INTEL(R) XEON(R) PLATINUM 8573C, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 8 min 30 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `262a0ea` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 8 min 23 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `262a0ea` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 3 min 47 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `262a0ea` | AMD EPYC 9V74 80-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 5 min 54 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `262a0ea` | AMD EPYC 9V74 80-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 3 min 44 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.9× | ≈ | **Yjs** 3.7× |
| Open a notebook of 100 cells | Encode time | **Yjs** 11× | **Yjs** 8× | **Yjs** 11× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.1× | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3.1× | **Yjs** 2.8× | **Yjs** 3.9× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.8× | **Loro** 3.2× | **Loro** 1.2× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.2× | **Yjs** 1.2× | **Yjs** 1.6× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 3.5× | **Loro** 3× | **Loro** 2.2× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | ≈ | **Yjs** 2× | **Yjs** 1.8× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.4× | **Yjs** 2.3× |
| Delete cells | Operation p50 | **Loro** 1.9× | **Loro** 1.5× | **Yjs** 1.8× |
| Move cells | Operation p50 | **Loro** 12× | **Loro** 7.7× | **Loro** 2.6× |
| Streamed output, one update per chunk | Measured time | **Loro** 8.2× | **Loro** 10× | **Loro** 3.7× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 7.8× | **Loro** 8.7× | **Loro** 8.4× |
| Long streamed output, one update per chunk | Measured time | **Loro** 62× | **Loro** 103× | **Loro** 25× |
| Long streamed output, coalesced | Measured time | **Loro** 9.1× | **Loro** 9.3× | **Loro** 9.2× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.8× | **Yjs** 3.6× | **Yjs** 4× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 10, ≈ 2 | Loro 9, Yjs 10, ≈ 2 | Loro 8, Yjs 12, ≈ 1 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.3× | ≈ | **Yjs** 2.3× |
| Open a notebook of 100 cells | Encode time | **Yjs** 11× | **Yjs** 12× | **Yjs** 10× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.4× | **Yjs** 2.9× | **Yjs** 2.6× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.2× | **Loro** 2.6× | ≈ |
| Typing, one keystroke per update | Delivery p50 | ≈ | ≈ | **Yjs** 1.5× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.8× | **Loro** 2.4× | **Loro** 1.9× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | ≈ | ≈ | **Yjs** 1.8× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.3× | **Yjs** 1.8× |
| Delete cells | Operation p50 | **Loro** 1.2× | ≈ | **Yjs** 1.6× |
| Move cells | Operation p50 | **Loro** 13× | **Loro** 7.1× | **Loro** 5.7× |
| Streamed output, one update per chunk | Measured time | **Loro** 7.3× | **Loro** 7.7× | **Loro** 3.5× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4.8× | **Loro** 5.5× | **Loro** 5.6× |
| Long streamed output, one update per chunk | Measured time | **Loro** 53× | **Loro** 88× | **Loro** 22× |
| Long streamed output, coalesced | Measured time | **Loro** 5.8× | **Loro** 8.8× | **Loro** 5.8× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.7× | **Yjs** 5× | **Yjs** 3.7× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 8, ≈ 4 | Loro 8, Yjs 8, ≈ 5 | Loro 7, Yjs 12, ≈ 2 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.6× | ≈ | **Yjs** 1.5× |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 8.5× | **Yjs** 10× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.2× | ≈ | **Yjs** 2× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.4× | ≈ | **Yjs** 1.4× |
| Typing, one keystroke per update | Delivery p50 | **Loro** 1.9× | ≈ | **Loro** 1.4× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 2.1× | **Loro** 1.4× | **Loro** 1.5× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | **Yjs** 1.1× | **Yjs** 1.8× | **Yjs** 1.6× |
| Insert cells | Operation p50 | **Yjs** 1.2× | **Yjs** 2.1× | **Yjs** 1.4× |
| Delete cells | Operation p50 | **Loro** 1.1× | ≈ | **Yjs** 2× |
| Move cells | Operation p50 | **Loro** 8.8× | **Loro** 3.8× | **Loro** 4.1× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.6× | **Loro** 1.5× | **Loro** 1.7× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 4.5× | **Loro** 3.8× | **Loro** 4.8× |
| Long streamed output, one update per chunk | Measured time | **Loro** 7.6× | **Loro** 4.3× | **Loro** 4.1× |
| Long streamed output, coalesced | Measured time | **Loro** 5.1× | **Loro** 4.8× | **Loro** 5.3× |
| Catch-up after an offline period | Catch-up time | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.2× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 10, Yjs 10, ≈ 1 | Loro 7, Yjs 8, ≈ 6 | Loro 8, Yjs 12, ≈ 1 |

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
| Every client types in the same cell | 2 | 2.96 ms, 4.23 ms: **Loro** 1.4× | 4.63 ms, 4.59 ms: ≈ | 4.74 ms, 5.58 ms: **Loro** 1.2× |
| Every client types in the same cell | 10 | 34.9 ms, 49.4 ms: **Loro** 1.4× | 45.2 ms, 47.5 ms: ≈ | 43.5 ms, 72.9 ms: **Loro** 1.7× |
| Every client types in the same cell | 50 | 856 ms, 1.1 s: **Loro** 1.3× | 851 ms, 1.07 s: ≈ | 907 ms, 1.57 s: **Loro** 1.7× |
| Every client types in the same cell | 100 | 4.3 s, 4.5 s: ≈ | – | – |
| Every client edits across the notebook | 2 | 4.8 ms, 5.33 ms: **Loro** 1.1× | 10.2 ms, 6.11 ms: ≈ | 6.27 ms, 6.93 ms: ≈ |
| Every client edits across the notebook | 10 | 52.2 ms, 62.6 ms: **Loro** 1.2× | 65.1 ms, 78.3 ms: ≈ | 61.4 ms, 89.9 ms: **Loro** 1.5× |
| Every client edits across the notebook | 50 | 1.26 s, 1.37 s: ≈ | 1.33 s, 1.66 s: ≈ | 1.35 s, 1.93 s: **Loro** 1.4× |
| Every client edits across the notebook | 100 | 6.32 s, 5.61 s: **Yjs** 1.1× | – | – |
| Every client inserts cells | 2 | 3.26 ms, 2.32 ms: **Yjs** 1.4× | 3.61 ms, 1.89 ms: ≈ | 3.61 ms, 2.98 ms: ≈ |
| Every client inserts cells | 10 | 31.4 ms, 25.1 ms: **Yjs** 1.3× | 38.2 ms, 23.5 ms: ≈ | 33.9 ms, 33 ms: ≈ |
| Every client inserts cells | 50 | 616 ms, 504 ms: **Yjs** 1.2× | 677 ms, 609 ms: ≈ | 715 ms, 716 ms: ≈ |
| Every client inserts cells | 100 | 2.75 s, 2.06 s: **Yjs** 1.3× | – | – |
| Every client deletes cells | 2 | 5.83 ms, 1.99 ms: **Yjs** 2.9× | 4.1 ms, 3.53 ms: ≈ | 6.96 ms, 2.5 ms: **Yjs** 2.8× |
| Every client deletes cells | 10 | 41 ms, 22.2 ms: **Yjs** 1.8× | 37.9 ms, 26.8 ms: ≈ | 43.3 ms, 31.2 ms: **Yjs** 1.4× |
| Every client deletes cells | 50 | 418 ms, 403 ms: ≈ | 499 ms, 625 ms: **Loro** 1.3× | 460 ms, 596 ms: **Loro** 1.3× |
| Every client deletes cells | 100 | 1.64 s, 1.39 s: **Yjs** 1.2× | – | – |
| Every client moves cells | 2 | 1.97 ms, 2.86 ms: **Loro** 1.5× | 3.6 ms, 3.59 ms: ≈ | 2.2 ms, 3.4 ms: **Loro** 1.5× |
| Every client moves cells | 10 | 16.4 ms, no figure: **Loro** only | 16.4 ms, no figure: **Loro** only | 18 ms, no figure: **Loro** only |
| Every client moves cells | 50 | 294 ms, no figure: **Loro** only | 320 ms, no figure: **Loro** only | 324 ms, no figure: **Loro** only |
| Every client moves cells | 100 | 1.35 s, no figure: **Loro** only | – | – |
| Cells are inserted and deleted while others type in them | 2 | 7.5 ms, 6.3 ms: **Yjs** 1.2× | 18.1 ms, 13.8 ms: ≈ | 9.34 ms, 8.38 ms: **Yjs** 1.1× |
| Cells are inserted and deleted while others type in them | 10 | 81 ms, 64.4 ms: **Yjs** 1.3× | 96.2 ms, 93.8 ms: ≈ | 100 ms, 91.1 ms: ≈ |
| Cells are inserted and deleted while others type in them | 50 | 2.09 s, 1.31 s: **Yjs** 1.6× | 2.83 s, 1.64 s: **Yjs** 1.7× | 2.2 s, 2.08 s: ≈ |
| Cells are inserted and deleted while others type in them | 100 | 11.7 s, 5.52 s: **Yjs** 2.1× | – | – |
| Cells are moved while others edit them | 2 | 9.67 ms, no figure: **Loro** only | 20.2 ms, no figure: **Loro** only | 12.9 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 10 | 106 ms, no figure: **Loro** only | 152 ms, no figure: **Loro** only | 134 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 50 | 2.95 s, no figure: **Loro** only | 4.03 s, no figure: **Loro** only | 3.07 s, no figure: **Loro** only |
| Cells are moved while others edit them | 100 | 18 s, no figure: **Loro** only | – | – |
| Clients go offline, edit and come back together | 2 | 14.7 ms, 16.2 ms: ≈ | 14.4 ms, 27 ms: **Loro** 1.9× | 21.7 ms, 21.7 ms: ≈ |
| Clients go offline, edit and come back together | 10 | 149 ms, 130 ms: **Yjs** 1.1× | 177 ms, 128 ms: ≈ | 183 ms, 186 ms: ≈ |
| Clients go offline, edit and come back together | 50 | 3.26 s, 2.38 s: **Yjs** 1.4× | 3.15 s, 2.78 s: **Yjs** 1.1× | 6.06 s, 3.43 s: **Yjs** 1.8× |
| A few clients paste while the others type, one reads late | 2 | 27.4 ms, 26.5 ms: ≈ | 29.1 ms, 28.4 ms: ≈ | 26.9 ms, 26.5 ms: ≈ |
| A few clients paste while the others type, one reads late | 10 | 46.2 ms, 37 ms: **Yjs** 1.2× | 39 ms, 30.3 ms: **Yjs** 1.3× | 56.6 ms, 57.5 ms: ≈ |
| A few clients paste while the others type, one reads late | 50 | 2.21 s, 823 ms: **Yjs** 2.7× | 1.71 s, 771 ms: **Yjs** 2.2× | 2.15 s, 1.22 s: **Yjs** 1.8× |
| A few clients paste while the others type, one reads late | 100 | 11.5 s, 3.31 s: **Yjs** 3.5× | – | – |
| Outputs, metadata and execution counts change while the source is typed | 2 | 6.24 ms, 6.47 ms: ≈ | 9.58 ms, 13.6 ms: ≈ | 8.19 ms, 8.38 ms: ≈ |
| Outputs, metadata and execution counts change while the source is typed | 10 | 65 ms, 73.3 ms: **Loro** 1.1× | 114 ms, 124 ms: ≈ | 85.6 ms, 103 ms: **Loro** 1.2× |
| Outputs, metadata and execution counts change while the source is typed | 50 | 1.54 s, 1.55 s: ≈ | 1.82 s, 1.59 s: ≈ | 1.74 s, 2.34 s: **Loro** 1.3× |
| A long session: 150 rounds on one notebook | 2 | 104 ms, 189 ms: **Loro** 1.8× | 226 ms, 292 ms: **Loro** 1.3× | 160 ms, 246 ms: **Loro** 1.5× |
| A long session: 150 rounds on one notebook | 10 | 2.92 s, 2.65 s: ≈ | 2.7 s, 3.7 s: ≈ | 3.56 s, 3.66 s: ≈ |
