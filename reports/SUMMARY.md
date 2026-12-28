# Loro and Yjs: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `7b5f0f2` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 5 min 45 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `7b5f0f2` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 10 min 33 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `7b5f0f2` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 8 min 7 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `7b5f0f2` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 3 min 17 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `7b5f0f2` | INTEL(R) XEON(R) PLATINUM 8573C, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 5 min 41 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `7b5f0f2` | INTEL(R) XEON(R) PLATINUM 8573C, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 4 min 4 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.9× | ≈ | **Yjs** 3.9× |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 7.6× | **Yjs** 13× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | **Yjs** 1.2× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3.3× | **Yjs** 3.9× | **Yjs** 4.7× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.6× | **Loro** 3.2× | **Loro** 1.3× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.3× | **Yjs** 1.3× | **Yjs** 1.3× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 3× | **Loro** 2.8× | **Loro** 2.5× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.2× | **Yjs** 2× | **Yjs** 1.9× |
| Insert cells | Operation p50 | **Yjs** 1.4× | **Yjs** 1.4× | **Yjs** 1.4× |
| Delete cells | Operation p50 | ≈ | **Loro** 1.5× | **Yjs** 1.5× |
| Move cells | Operation p50 | **Loro** 5.8× | **Loro** 7.6× | **Loro** 4× |
| Streamed output, one update per chunk | Measured time | **Loro** 5× | **Loro** 14× | **Loro** 3.4× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 7.6× | **Loro** 9.2× | **Loro** 9.1× |
| Long streamed output, one update per chunk | Measured time | **Loro** 34× | **Loro** 122× | **Loro** 26× |
| Long streamed output, coalesced | Measured time | **Loro** 8.6× | **Loro** 10× | **Loro** 10× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.9× | **Yjs** 3.7× | **Yjs** 4× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 8, Yjs 11, ≈ 2 | Loro 9, Yjs 10, ≈ 2 | Loro 8, Yjs 13, ≈ 0 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.3× | ≈ | **Yjs** 2.4× |
| Open a notebook of 100 cells | Encode time | **Yjs** 13× | **Yjs** 10× | **Yjs** 12× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Loro** 1.2× | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.2× | **Yjs** 2.8× | **Yjs** 3.2× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.1× | **Loro** 2.8× | **Loro** 1.2× |
| Typing, one keystroke per update | Delivery p50 | ≈ | ≈ | **Yjs** 1.3× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.6× | **Loro** 2.4× | **Loro** 2× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.2× | ≈ | **Yjs** 1.5× |
| Insert cells | Operation p50 | **Yjs** 1.4× | **Yjs** 1.6× | **Yjs** 1.3× |
| Delete cells | Operation p50 | **Yjs** 1.5× | ≈ | **Yjs** 1.5× |
| Move cells | Operation p50 | **Loro** 7.6× | **Loro** 7.2× | **Loro** 6.5× |
| Streamed output, one update per chunk | Measured time | **Loro** 4.2× | **Loro** 9.4× | **Loro** 3.6× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 5.1× | **Loro** 6.2× | **Loro** 5.7× |
| Long streamed output, one update per chunk | Measured time | **Loro** 28× | **Loro** 89× | **Loro** 24× |
| Long streamed output, coalesced | Measured time | **Loro** 5.4× | **Loro** 6.3× | **Loro** 6.1× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.7× | **Yjs** 4× | **Yjs** 4× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 11, ≈ 1 | Loro 8, Yjs 8, ≈ 5 | Loro 8, Yjs 12, ≈ 1 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.5× | ≈ | **Yjs** 1.5× |
| Open a notebook of 100 cells | Encode time | **Yjs** 14× | **Yjs** 9.3× | **Yjs** 12× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Loro** 1.2× | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 1.9× | ≈ | **Yjs** 2.4× |
| Typing, one keystroke per update | Operation p50 | **Loro** 1.5× | ≈ | ≈ |
| Typing, one keystroke per update | Delivery p50 | **Loro** 1.6× | ≈ | **Loro** 1.7× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 1.9× | **Loro** 1.5× | **Loro** 1.7× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | **Yjs** 1.2× | **Yjs** 2.1× | **Yjs** 1.8× |
| Insert cells | Operation p50 | **Yjs** 1.2× | **Yjs** 2.1× | **Yjs** 1.4× |
| Delete cells | Operation p50 | **Yjs** 1.4× | **Yjs** 2.6× | **Yjs** 1.4× |
| Move cells | Operation p50 | **Loro** 5.8× | **Loro** 4× | **Loro** 5.4× |
| Streamed output, one update per chunk | Measured time | **Loro** 1.9× | **Loro** 1.4× | **Loro** 1.9× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 4.5× | **Loro** 4× | **Loro** 4.7× |
| Long streamed output, one update per chunk | Measured time | **Loro** 4.6× | **Loro** 3.7× | **Loro** 4.8× |
| Long streamed output, coalesced | Measured time | **Loro** 5.1× | **Loro** 5.2× | **Loro** 5.3× |
| Catch-up after an offline period | Catch-up time | **Yjs** 2.3× | **Yjs** 2× | **Yjs** 2.3× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 10, Yjs 11, ≈ 0 | Loro 7, Yjs 9, ≈ 5 | Loro 8, Yjs 11, ≈ 2 |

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
| Every client types in the same cell | 2 | 4.44 ms, 6.74 ms: **Loro** 1.5× | 3.02 ms, 4.11 ms: **Loro** 1.4× | 4.73 ms, 6.07 ms: **Loro** 1.3× |
| Every client types in the same cell | 10 | 48.8 ms, 82.6 ms: **Loro** 1.7× | 31.1 ms, 37.1 ms: ≈ | 47.1 ms, 77.2 ms: **Loro** 1.6× |
| Every client types in the same cell | 50 | 1.04 s, 1.69 s: **Loro** 1.6× | 697 ms, 1.02 s: **Loro** 1.5× | 971 ms, 1.72 s: **Loro** 1.8× |
| Every client types in the same cell | 100 | 4.81 s, 7.02 s: **Loro** 1.5× | – | – |
| Every client edits across the notebook | 2 | 6.43 ms, 8.16 ms: **Loro** 1.3× | 4.66 ms, 7.95 ms: ≈ | 7.04 ms, 7.58 ms: ≈ |
| Every client edits across the notebook | 10 | 68.8 ms, 99.6 ms: **Loro** 1.4× | 44 ms, 51.4 ms: ≈ | 70.5 ms, 97.2 ms: **Loro** 1.4× |
| Every client edits across the notebook | 50 | 1.49 s, 2.13 s: **Loro** 1.4× | 1.17 s, 1.26 s: ≈ | 1.44 s, 2.15 s: **Loro** 1.5× |
| Every client edits across the notebook | 100 | 6.93 s, 8.66 s: **Loro** 1.2× | – | – |
| Every client inserts cells | 2 | 3.8 ms, 3.24 ms: **Yjs** 1.2× | 2.53 ms, 1.93 ms: **Yjs** 1.3× | 3.97 ms, 3.05 ms: **Yjs** 1.3× |
| Every client inserts cells | 10 | 37.9 ms, 38.5 ms: ≈ | 26.8 ms, 18.4 ms: **Yjs** 1.5× | 38.4 ms, 37.5 ms: ≈ |
| Every client inserts cells | 50 | 692 ms, 776 ms: **Loro** 1.1× | 587 ms, 478 ms: **Yjs** 1.2× | 765 ms, 799 ms: ≈ |
| Every client inserts cells | 100 | 2.99 s, 3.17 s: ≈ | – | – |
| Every client deletes cells | 2 | 6.59 ms, 2.76 ms: **Yjs** 2.4× | 4.48 ms, 2.01 ms: **Yjs** 2.2× | 7.89 ms, 2.87 ms: **Yjs** 2.8× |
| Every client deletes cells | 10 | 45.6 ms, 33 ms: **Yjs** 1.4× | 30.6 ms, 29.8 ms: ≈ | 53.8 ms, 47.2 ms: **Yjs** 1.1× |
| Every client deletes cells | 50 | 471 ms, 619 ms: **Loro** 1.3× | 410 ms, 417 ms: ≈ | 522 ms, 718 ms: **Loro** 1.4× |
| Every client deletes cells | 100 | 1.81 s, 2.17 s: **Loro** 1.2× | – | – |
| Every client moves cells | 2 | 2.37 ms, 4.1 ms: **Loro** 1.7× | 1.97 ms, 2.15 ms: ≈ | 3.03 ms, 3.8 ms: **Loro** 1.3× |
| Every client moves cells | 10 | 22.1 ms, no figure: **Loro** only | 14.5 ms, no figure: **Loro** only | 23.8 ms, no figure: **Loro** only |
| Every client moves cells | 50 | 355 ms, no figure: **Loro** only | 258 ms, no figure: **Loro** only | 383 ms, no figure: **Loro** only |
| Every client moves cells | 100 | 1.52 s, no figure: **Loro** only | – | – |
| Cells are inserted and deleted while others type in them | 2 | 9.31 ms, 9.02 ms: ≈ | 13.5 ms, 12 ms: **Yjs** 1.1× | 10.3 ms, 8.73 ms: ≈ |
| Cells are inserted and deleted while others type in them | 10 | 104 ms, 99.6 ms: ≈ | 80 ms, 63.1 ms: **Yjs** 1.3× | 122 ms, 104 ms: **Yjs** 1.2× |
| Cells are inserted and deleted while others type in them | 50 | 2.4 s, 2.11 s: **Yjs** 1.1× | 2.12 s, 1.6 s: **Yjs** 1.3× | 2.4 s, 2.2 s: ≈ |
| Cells are inserted and deleted while others type in them | 100 | 12.1 s, 8.78 s: **Yjs** 1.4× | – | – |
| Cells are moved while others edit them | 2 | 12.4 ms, no figure: **Loro** only | 10.5 ms, no figure: **Loro** only | 15.8 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 10 | 136 ms, no figure: **Loro** only | 99.7 ms, no figure: **Loro** only | 157 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 50 | 3.44 s, no figure: **Loro** only | 3.05 s, no figure: **Loro** only | 3.68 s, no figure: **Loro** only |
| Cells are moved while others edit them | 100 | 18.4 s, no figure: **Loro** only | – | – |
| Clients go offline, edit and come back together | 2 | 18.3 ms, 23.3 ms: **Loro** 1.3× | 17.4 ms, 17.9 ms: ≈ | 30.6 ms, 24.7 ms: **Yjs** 1.2× |
| Clients go offline, edit and come back together | 10 | 181 ms, 205 ms: **Loro** 1.1× | 142 ms, 130 ms: ≈ | 224 ms, 210 ms: ≈ |
| Clients go offline, edit and come back together | 50 | 3.79 s, 3.66 s: ≈ | 3 s, 2.52 s: **Yjs** 1.2× | 6.53 s, 4.2 s: **Yjs** 1.6× |
| A few clients paste while the others type, one reads late | 2 | 26.5 ms, 26.4 ms: ≈ | 26.2 ms, 25.1 ms: ≈ | 40.9 ms, 40 ms: ≈ |
| A few clients paste while the others type, one reads late | 10 | 54.4 ms, 60.7 ms: **Loro** 1.1× | 41.3 ms, 36.8 ms: ≈ | 56.8 ms, 56.5 ms: ≈ |
| A few clients paste while the others type, one reads late | 50 | 2.47 s, 1.24 s: **Yjs** 2× | 1.98 s, 744 ms: **Yjs** 2.7× | 2.11 s, 1.26 s: **Yjs** 1.7× |
| A few clients paste while the others type, one reads late | 100 | 12.3 s, 5.25 s: **Yjs** 2.3× | – | – |
| Outputs, metadata and execution counts change while the source is typed | 2 | 8.45 ms, 9.83 ms: **Loro** 1.2× | 15.3 ms, 13.3 ms: ≈ | 8.95 ms, 9.02 ms: ≈ |
| Outputs, metadata and execution counts change while the source is typed | 10 | 87.1 ms, 114 ms: **Loro** 1.3× | 54.2 ms, 78.2 ms: ≈ | 91.5 ms, 111 ms: **Loro** 1.2× |
| Outputs, metadata and execution counts change while the source is typed | 50 | 1.9 s, 2.36 s: **Loro** 1.2× | 1.37 s, 1.63 s: **Loro** 1.2× | 1.87 s, 2.55 s: **Loro** 1.4× |
| A long session: 150 rounds on one notebook | 2 | 150 ms, 285 ms: **Loro** 1.9× | 127 ms, 195 ms: ≈ | 169 ms, 268 ms: **Loro** 1.6× |
| A long session: 150 rounds on one notebook | 10 | 3.38 s, 3.83 s: **Loro** 1.1× | 2.48 s, 2.84 s: **Loro** 1.1× | 3.69 s, 4.12 s: **Loro** 1.1× |
