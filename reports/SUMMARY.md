# Loro and Yjs: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `18c974e` | Intel(R) Xeon(R) 6973P-C, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 3 min 34 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `18c974e` | Intel(R) Xeon(R) 6973P-C, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 4 min 58 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `18c974e` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 8 min 1 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `18c974e` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 2 min 41 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `18c974e` | INTEL(R) XEON(R) PLATINUM 8573C, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 5 min 37 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `18c974e` | INTEL(R) XEON(R) PLATINUM 8573C, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 3 min 28 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 3× | ≈ | **Yjs** 3.1× |
| Open a notebook of 100 cells | Encode time | **Yjs** 13× | **Yjs** 8.5× | **Yjs** 12× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.2× | ≈ | **Yjs** 1.3× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3.3× | **Yjs** 3.1× | **Yjs** 3.6× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.5× | **Loro** 3.1× | **Loro** 3.7× |
| Typing, one keystroke per update | Delivery p50 | ≈ | ≈ | ≈ |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 3× | **Loro** 2.6× | **Loro** 2.8× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | ≈ | ≈ | **Yjs** 1.6× |
| Insert cells | Operation p50 | **Yjs** 1.1× | **Yjs** 1.6× | **Yjs** 1.3× |
| Delete cells | Operation p50 | **Loro** 2× | **Loro** 1.5× | **Loro** 2× |
| Move cells | Operation p50 | **Loro** 12× | **Loro** 7.9× | **Loro** 12× |
| Streamed output, one update per chunk | Measured time | **Loro** 6.1× | **Loro** 10× | **Loro** 6.2× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 5.9× | **Loro** 6.4× | **Loro** 7.2× |
| Long streamed output, one update per chunk | Measured time | **Loro** 48× | **Loro** 58× | **Loro** 30× |
| Long streamed output, coalesced | Measured time | **Loro** 6.4× | **Loro** 8.4× | **Loro** 7.5× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.4× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 10, ≈ 2 | Loro 9, Yjs 8, ≈ 4 | Loro 9, Yjs 11, ≈ 1 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.3× | ≈ | **Yjs** 2.4× |
| Open a notebook of 100 cells | Encode time | **Yjs** 11× | **Yjs** 21× | **Yjs** 13× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | **Yjs** 1.1× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.1× | **Yjs** 2.7× | **Yjs** 2.6× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.9× | **Loro** 2.4× | **Loro** 2.9× |
| Typing, one keystroke per update | Delivery p50 | **Loro** 1.3× | ≈ | **Loro** 1.2× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.4× | **Loro** 2.1× | **Loro** 2.3× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.2× | **Yjs** 2.2× | **Yjs** 1.5× |
| Insert cells | Operation p50 | **Yjs** 1.4× | **Yjs** 1.4× | **Yjs** 1.3× |
| Delete cells | Operation p50 | ≈ | ≈ | ≈ |
| Move cells | Operation p50 | **Loro** 12× | **Loro** 7.2× | **Loro** 8.9× |
| Streamed output, one update per chunk | Measured time | **Loro** 6.1× | **Loro** 10× | **Loro** 5.7× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4.2× | **Loro** 3.9× | **Loro** 4.6× |
| Long streamed output, one update per chunk | Measured time | **Loro** 41× | **Loro** 52× | **Loro** 38× |
| Long streamed output, coalesced | Measured time | **Loro** 4.5× | **Loro** 5.1× | **Loro** 4.8× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.2× | **Yjs** 3.3× | **Yjs** 3.4× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 10, ≈ 2 | Loro 8, Yjs 9, ≈ 4 | Loro 9, Yjs 11, ≈ 1 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.5× | ≈ | **Yjs** 1.6× |
| Open a notebook of 100 cells | Encode time | **Yjs** 11× | **Yjs** 7.9× | **Yjs** 13× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.2× | ≈ | **Yjs** 1.2× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.2× | **Yjs** 1.8× | **Yjs** 2.5× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.2× | **Loro** 1.6× | **Loro** 2× |
| Typing, one keystroke per update | Delivery p50 | **Loro** 1.9× | ≈ | **Loro** 1.9× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 2× | ≈ | **Loro** 1.9× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | **Yjs** 1.5× | **Yjs** 2× | **Yjs** 1.7× |
| Insert cells | Operation p50 | **Yjs** 1.3× | **Yjs** 2.4× | **Yjs** 1.5× |
| Delete cells | Operation p50 | **Loro** 1.2× | ≈ | ≈ |
| Move cells | Operation p50 | **Loro** 8.6× | **Loro** 5.5× | **Loro** 6.5× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.3× | **Loro** 1.4× | **Loro** 2.3× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 3.8× | **Loro** 4.3× | **Loro** 4.1× |
| Long streamed output, one update per chunk | Measured time | **Loro** 6.5× | **Loro** 6.3× | **Loro** 5.6× |
| Long streamed output, coalesced | Measured time | **Loro** 4.1× | **Loro** 4.6× | **Loro** 4.3× |
| Catch-up after an offline period | Catch-up time | **Yjs** 1.9× | **Yjs** 1.7× | **Yjs** 1.9× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 10, Yjs 11, ≈ 0 | Loro 7, Yjs 9, ≈ 5 | Loro 9, Yjs 11, ≈ 1 |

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
| Every client types in the same cell | 2 | 2.15 ms, 3.53 ms: **Loro** 1.6× | 2.95 ms, 4.34 ms: **Loro** 1.5× | 4.32 ms, 6.08 ms: **Loro** 1.4× |
| Every client types in the same cell | 10 | 13.4 ms, 36.9 ms: **Loro** 2.8× | 14.9 ms, 40.6 ms: **Loro** 2.7× | 28.1 ms, 80.7 ms: **Loro** 2.9× |
| Every client types in the same cell | 50 | 227 ms, 863 ms: **Loro** 3.8× | 255 ms, 1.06 s: **Loro** 4.2× | 421 ms, 1.74 s: **Loro** 4.1× |
| Every client types in the same cell | 100 | 1.06 s, 3.75 s: **Loro** 3.5× | – | – |
| Every client edits across the notebook | 2 | 3.55 ms, 3.83 ms: ≈ | 4.34 ms, 5.15 ms: **Loro** 1.2× | 6.78 ms, 7.68 ms: **Loro** 1.1× |
| Every client edits across the notebook | 10 | 23.3 ms, 46.2 ms: **Loro** 2× | 23.7 ms, 52.2 ms: **Loro** 2.2× | 46.7 ms, 100 ms: **Loro** 2.1× |
| Every client edits across the notebook | 50 | 416 ms, 1.13 s: **Loro** 2.7× | 413 ms, 1.26 s: **Loro** 3× | 723 ms, 2.16 s: **Loro** 3× |
| Every client edits across the notebook | 100 | 1.84 s, 4.6 s: **Loro** 2.5× | – | – |
| Every client inserts cells | 2 | 3.31 ms, 1.65 ms: **Yjs** 2× | 2.84 ms, 2 ms: **Yjs** 1.4× | 4.19 ms, 3.25 ms: **Yjs** 1.3× |
| Every client inserts cells | 10 | 16.4 ms, 19.3 ms: ≈ | 16.3 ms, 19.3 ms: **Loro** 1.2× | 31.8 ms, 38.4 ms: **Loro** 1.2× |
| Every client inserts cells | 50 | 269 ms, 392 ms: **Loro** 1.5× | 258 ms, 445 ms: **Loro** 1.7× | 483 ms, 822 ms: **Loro** 1.7× |
| Every client inserts cells | 100 | 1.13 s, 1.64 s: **Loro** 1.5× | – | – |
| Every client deletes cells | 2 | 4.77 ms, 1.57 ms: **Yjs** 3× | 4.9 ms, 1.94 ms: **Yjs** 2.5× | 8.84 ms, 2.94 ms: **Yjs** 3× |
| Every client deletes cells | 10 | 23.7 ms, 17.2 ms: **Yjs** 1.4× | 21.7 ms, 21.1 ms: ≈ | 45.6 ms, 33.8 ms: **Yjs** 1.3× |
| Every client deletes cells | 50 | 162 ms, 314 ms: **Loro** 1.9× | 151 ms, 396 ms: **Loro** 2.6× | 288 ms, 657 ms: **Loro** 2.3× |
| Every client deletes cells | 100 | 494 ms, 1.11 s: **Loro** 2.2× | – | – |
| Every client moves cells | 2 | 1.47 ms, 2.09 ms: **Loro** 1.4× | 1.91 ms, 2.32 ms: **Loro** 1.2× | 2.7 ms, 3.9 ms: **Loro** 1.4× |
| Every client moves cells | 10 | 7.72 ms, no figure: **Loro** only | 7.63 ms, no figure: **Loro** only | 15.1 ms, no figure: **Loro** only |
| Every client moves cells | 50 | 94.7 ms, no figure: **Loro** only | 100 ms, no figure: **Loro** only | 177 ms, no figure: **Loro** only |
| Every client moves cells | 100 | 413 ms, no figure: **Loro** only | – | – |
| Cells are inserted and deleted while others type in them | 2 | 6.14 ms, 4.93 ms: **Yjs** 1.2× | 8.16 ms, 6.43 ms: **Yjs** 1.3× | 11 ms, 9.08 ms: **Yjs** 1.2× |
| Cells are inserted and deleted while others type in them | 10 | 40.9 ms, 50.2 ms: **Loro** 1.2× | 42.3 ms, 52.9 ms: **Loro** 1.3× | 80.5 ms, 99.5 ms: **Loro** 1.2× |
| Cells are inserted and deleted while others type in them | 50 | 805 ms, 1.02 s: **Loro** 1.3× | 834 ms, 1.33 s: **Loro** 1.6× | 1.33 s, 2.12 s: **Loro** 1.6× |
| Cells are inserted and deleted while others type in them | 100 | 3.48 s, 4.78 s: **Loro** 1.4× | – | – |
| Cells are moved while others edit them | 2 | 7.64 ms, no figure: **Loro** only | 8.45 ms, no figure: **Loro** only | 14.7 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 10 | 51.1 ms, no figure: **Loro** only | 46.4 ms, no figure: **Loro** only | 102 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 50 | 985 ms, no figure: **Loro** only | 876 ms, no figure: **Loro** only | 1.71 s, no figure: **Loro** only |
| Cells are moved while others edit them | 100 | 4.68 s, no figure: **Loro** only | – | – |
| Clients go offline, edit and come back together | 2 | 11 ms, 11.6 ms: ≈ | 11.8 ms, 12.9 ms: ≈ | 21.9 ms, 23.6 ms: ≈ |
| Clients go offline, edit and come back together | 10 | 74.3 ms, 95.5 ms: **Loro** 1.3× | 79.7 ms, 107 ms: **Loro** 1.3× | 145 ms, 202 ms: **Loro** 1.4× |
| Clients go offline, edit and come back together | 50 | 1.37 s, 1.93 s: **Loro** 1.4× | 1.56 s, 2.27 s: **Loro** 1.5× | 4.38 s, 3.82 s: **Yjs** 1.1× |
| A few clients paste while the others type, one reads late | 2 | 28.2 ms, 27.8 ms: ≈ | 28.8 ms, 28.5 ms: ≈ | 36.9 ms, 40 ms: ≈ |
| A few clients paste while the others type, one reads late | 10 | 29.1 ms, 30 ms: ≈ | 30.4 ms, 30.5 ms: ≈ | 44.7 ms, 57.3 ms: **Loro** 1.3× |
| A few clients paste while the others type, one reads late | 50 | 438 ms, 628 ms: **Loro** 1.4× | 512 ms, 679 ms: ≈ | 757 ms, 1.25 s: **Loro** 1.7× |
| A few clients paste while the others type, one reads late | 100 | 2.07 s, 2.71 s: **Loro** 1.3× | – | – |
| Outputs, metadata and execution counts change while the source is typed | 2 | 5.01 ms, 5.21 ms: ≈ | 10.8 ms, 8.18 ms: ≈ | 9.55 ms, 10.4 ms: ≈ |
| Outputs, metadata and execution counts change while the source is typed | 10 | 35.6 ms, 53.5 ms: **Loro** 1.5× | 40.7 ms, 77.7 ms: **Loro** 1.9× | 87.9 ms, 130 ms: **Loro** 1.5× |
| Outputs, metadata and execution counts change while the source is typed | 50 | 651 ms, 1.26 s: **Loro** 1.9× | 663 ms, 1.79 s: **Loro** 2.7× | 1.17 s, 2.9 s: **Loro** 2.5× |
| A long session: 150 rounds on one notebook | 2 | 67.7 ms, 137 ms: **Loro** 2× | 171 ms, 246 ms: ≈ | 143 ms, 281 ms: **Loro** 2× |
| A long session: 150 rounds on one notebook | 10 | 548 ms, 2.05 s: **Loro** 3.7× | 646 ms, 2.96 s: **Loro** 4.6× | 1.12 s, 4.52 s: **Loro** 4× |
