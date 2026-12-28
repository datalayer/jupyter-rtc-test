# Loro and Yjs: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `f0e6d40` | Intel(R) Xeon(R) 6975P-C, 4 CPUs, Linux-7.0.0-1021-aws-x86_64-with-glibc2.43 | 3.13.18 | full | 4 min 1 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `f0e6d40` | Intel(R) Xeon(R) 6975P-C, 4 CPUs, Linux-7.0.0-1021-aws-x86_64-with-glibc2.43 | 3.13.18 | full | 4 min 43 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `f0e6d40` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 6 min 53 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `f0e6d40` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 2 min 30 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `f0e6d40` | INTEL(R) XEON(R) PLATINUM 8573C, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 5 min 52 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `f0e6d40` | INTEL(R) XEON(R) PLATINUM 8573C, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 3 min 2 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 4.2× | **Yjs** 3.6× | **Yjs** 4.4× |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 11× | **Yjs** 16× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.3× | **Yjs** 1.2× | **Yjs** 1.5× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 4.6× | **Yjs** 4.2× | **Yjs** 4.4× |
| Typing, one keystroke per update | Operation p50 | **Loro** 1.5× | **Loro** 1.2× | **Loro** 1.1× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.2× | **Yjs** 1.3× | **Yjs** 1.4× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.5× | **Loro** 2.2× | **Loro** 2.2× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.9× | **Yjs** 2.2× | **Yjs** 2.1× |
| Insert cells | Operation p50 | **Yjs** 1.2× | **Yjs** 1.6× | **Yjs** 1.4× |
| Delete cells | Operation p50 | **Yjs** 1.3× | **Yjs** 1.7× | **Yjs** 1.6× |
| Move cells | Operation p50 | **Loro** 4.6× | **Loro** 3.1× | **Loro** 3.5× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.9× | **Loro** 3.5× | **Loro** 2.4× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 5.2× | **Loro** 5.6× | **Loro** 6.5× |
| Long streamed output, one update per chunk | Measured time | **Loro** 4.8× | **Loro** 6.1× | **Loro** 4.5× |
| Long streamed output, coalesced | Measured time | **Loro** 5.1× | **Loro** 5.8× | **Loro** 6× |
| Catch-up after an offline period | Catch-up time | **Yjs** 6.5× | **Yjs** 6.7× | **Yjs** 6.3× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 8, Yjs 13, ≈ 0 | Loro 8, Yjs 13, ≈ 0 | Loro 8, Yjs 13, ≈ 0 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 3× | **Yjs** 2.8× | **Yjs** 2.8× |
| Open a notebook of 100 cells | Encode time | **Yjs** 15× | **Yjs** 11× | **Yjs** 17× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | **Yjs** 1.1× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3× | **Yjs** 3.4× | **Yjs** 3.2× |
| Typing, one keystroke per update | Operation p50 | **Loro** 1.4× | **Loro** 1.2× | ≈ |
| Typing, one keystroke per update | Delivery p50 | ≈ | **Yjs** 1.2× | **Yjs** 1.3× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 1.9× | **Loro** 2× | **Loro** 1.8× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.9× | **Yjs** 2.1× | **Yjs** 2.1× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.3× | **Yjs** 1.1× |
| Delete cells | Operation p50 | **Yjs** 1.5× | **Yjs** 1.5× | **Yjs** 1.6× |
| Move cells | Operation p50 | **Loro** 7.4× | **Loro** 5.3× | **Loro** 5.5× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.9× | **Loro** 3.5× | **Loro** 2.4× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 3.4× | **Loro** 4.3× | **Loro** 4.3× |
| Long streamed output, one update per chunk | Measured time | **Loro** 4.8× | **Loro** 5.8× | **Loro** 4.6× |
| Long streamed output, coalesced | Measured time | **Loro** 3.5× | **Loro** 4.8× | **Loro** 3.9× |
| Catch-up after an offline period | Catch-up time | **Yjs** 6.3× | **Yjs** 6.7× | **Yjs** 6.2× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 8, Yjs 10, ≈ 3 | Loro 8, Yjs 12, ≈ 1 | Loro 7, Yjs 13, ≈ 1 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.9× | ≈ | **Yjs** 1.7× |
| Open a notebook of 100 cells | Encode time | **Yjs** 16× | **Yjs** 9.2× | **Yjs** 18× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | **Yjs** 1.2× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.4× | **Yjs** 2.5× | **Yjs** 3.2× |
| Typing, one keystroke per update | Operation p50 | ≈ | ≈ | ≈ |
| Typing, one keystroke per update | Delivery p50 | **Loro** 1.8× | **Loro** 1.3× | **Loro** 1.8× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 1.8× | **Loro** 1.3× | **Loro** 1.7× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | **Yjs** 2.2× | **Yjs** 2.3× | **Yjs** 2.3× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.2× | **Yjs** 1.2× |
| Delete cells | Operation p50 | **Yjs** 1.1× | **Yjs** 2.4× | **Yjs** 1.4× |
| Move cells | Operation p50 | **Loro** 6.5× | **Loro** 4.2× | **Loro** 5.2× |
| Streamed output, one update per chunk | Measured time | **Loro** 2× | **Loro** 1.7× | **Loro** 1.9× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 3.2× | **Loro** 3.5× | **Loro** 4.1× |
| Long streamed output, one update per chunk | Measured time | **Loro** 3.3× | **Loro** 3.3× | **Loro** 3× |
| Long streamed output, coalesced | Measured time | **Loro** 3.4× | **Loro** 3.5× | **Loro** 4.1× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.4× | **Yjs** 3.2× | **Yjs** 3.1× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 8, Yjs 10, ≈ 3 | Loro 8, Yjs 10, ≈ 3 | Loro 8, Yjs 12, ≈ 1 |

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
| Every client types in the same cell | 2 | 2.13 ms, 3.14 ms: **Loro** 1.5× | 3.41 ms, 6.24 ms: **Loro** 1.8× | 3.99 ms, 6.09 ms: **Loro** 1.5× |
| Every client types in the same cell | 10 | 13 ms, 38.6 ms: **Loro** 3× | 16.2 ms, 41 ms: **Loro** 2.5× | 23.7 ms, 85 ms: **Loro** 3.6× |
| Every client types in the same cell | 50 | 191 ms, 906 ms: **Loro** 4.7× | 213 ms, 1.04 s: **Loro** 4.9× | 339 ms, 1.73 s: **Loro** 5.1× |
| Every client types in the same cell | 100 | 795 ms, 3.87 s: **Loro** 4.9× | – | – |
| Every client edits across the notebook | 2 | 3.2 ms, 4 ms: **Loro** 1.2× | 3.49 ms, 4.67 ms: **Loro** 1.3× | 5.8 ms, 7.3 ms: **Loro** 1.3× |
| Every client edits across the notebook | 10 | 22.1 ms, 50.4 ms: **Loro** 2.3× | 24.6 ms, 48.9 ms: **Loro** 2× | 58.4 ms, 107 ms: **Loro** 1.8× |
| Every client edits across the notebook | 50 | 363 ms, 1.12 s: **Loro** 3.1× | 380 ms, 1.18 s: **Loro** 3.1× | 569 ms, 2.1 s: **Loro** 3.7× |
| Every client edits across the notebook | 100 | 1.6 s, 4.63 s: **Loro** 2.9× | – | – |
| Every client inserts cells | 2 | 2.12 ms, 1.74 ms: **Yjs** 1.2× | 2.53 ms, 1.7 ms: **Yjs** 1.5× | 3.37 ms, 3.13 ms: ≈ |
| Every client inserts cells | 10 | 15.9 ms, 19.4 ms: **Loro** 1.2× | 13.5 ms, 21.7 ms: **Loro** 1.6× | 26 ms, 36.1 ms: **Loro** 1.4× |
| Every client inserts cells | 50 | 291 ms, 409 ms: **Loro** 1.4× | 250 ms, 443 ms: **Loro** 1.8× | 450 ms, 752 ms: **Loro** 1.7× |
| Every client inserts cells | 100 | 1.22 s, 1.67 s: **Loro** 1.4× | – | – |
| Every client deletes cells | 2 | 3.78 ms, 1.61 ms: **Yjs** 2.3× | 3.6 ms, 1.78 ms: **Yjs** 2× | 5.27 ms, 2.77 ms: **Yjs** 1.9× |
| Every client deletes cells | 10 | 23.1 ms, 18.2 ms: **Yjs** 1.3× | 18.1 ms, 22.8 ms: **Loro** 1.3× | 35.1 ms, 30.9 ms: **Yjs** 1.1× |
| Every client deletes cells | 50 | 160 ms, 339 ms: **Loro** 2.1× | 122 ms, 364 ms: **Loro** 3× | 246 ms, 595 ms: **Loro** 2.4× |
| Every client deletes cells | 100 | 452 ms, 1.16 s: **Loro** 2.6× | – | – |
| Every client moves cells | 2 | 1.24 ms, 2.21 ms: **Loro** 1.8× | 1.42 ms, 2.16 ms: **Loro** 1.5× | 2.05 ms, 3.68 ms: **Loro** 1.8× |
| Every client moves cells | 10 | 6.36 ms, no figure: **Loro** only | 5.9 ms, no figure: **Loro** only | 11 ms, no figure: **Loro** only |
| Every client moves cells | 50 | 70.4 ms, no figure: **Loro** only | 60.4 ms, no figure: **Loro** only | 116 ms, no figure: **Loro** only |
| Every client moves cells | 100 | 261 ms, no figure: **Loro** only | – | – |
| Cells are inserted and deleted while others type in them | 2 | 5.75 ms, 4.71 ms: **Yjs** 1.2× | 5.43 ms, 4.96 ms: ≈ | 9.38 ms, 8.51 ms: ≈ |
| Cells are inserted and deleted while others type in them | 10 | 37.9 ms, 50.7 ms: **Loro** 1.3× | 34.4 ms, 47.9 ms: **Loro** 1.4× | 64.1 ms, 92.6 ms: **Loro** 1.4× |
| Cells are inserted and deleted while others type in them | 50 | 627 ms, 1.05 s: **Loro** 1.7× | 524 ms, 1.12 s: **Loro** 2.1× | 1.02 s, 1.85 s: **Loro** 1.8× |
| Cells are inserted and deleted while others type in them | 100 | 2.84 s, 4.3 s: **Loro** 1.5× | – | – |
| Cells are moved while others edit them | 2 | 7.7 ms, no figure: **Loro** only | 9.39 ms, no figure: **Loro** only | 12.7 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 10 | 47.7 ms, no figure: **Loro** only | 61.8 ms, no figure: **Loro** only | 81.1 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 50 | 784 ms, no figure: **Loro** only | 770 ms, no figure: **Loro** only | 1.23 s, no figure: **Loro** only |
| Cells are moved while others edit them | 100 | 3.42 s, no figure: **Loro** only | – | – |
| Clients go offline, edit and come back together | 2 | 11.2 ms, 12.1 ms: ≈ | 14 ms, 15 ms: ≈ | 19.1 ms, 22 ms: **Loro** 1.2× |
| Clients go offline, edit and come back together | 10 | 72 ms, 101 ms: **Loro** 1.4× | 82.9 ms, 90.7 ms: ≈ | 127 ms, 190 ms: **Loro** 1.5× |
| Clients go offline, edit and come back together | 50 | 1.33 s, 1.93 s: **Loro** 1.5× | 1.72 s, 2.15 s: **Loro** 1.3× | 5.39 s, 3.46 s: **Yjs** 1.6× |
| A few clients paste while the others type, one reads late | 2 | 28.1 ms, 28.1 ms: ≈ | 29.2 ms, 28.1 ms: ≈ | 28.2 ms, 28 ms: ≈ |
| A few clients paste while the others type, one reads late | 10 | 28.4 ms, 28.5 ms: ≈ | 28.9 ms, 34.3 ms: **Loro** 1.2× | 39.9 ms, 54.2 ms: **Loro** 1.4× |
| A few clients paste while the others type, one reads late | 50 | 373 ms, 651 ms: **Loro** 1.7× | 471 ms, 879 ms: **Loro** 1.9× | 564 ms, 1.16 s: **Loro** 2.1× |
| A few clients paste while the others type, one reads late | 100 | 1.79 s, 2.62 s: **Loro** 1.5× | – | – |
| Outputs, metadata and execution counts change while the source is typed | 2 | 4.66 ms, 4.8 ms: ≈ | 8.05 ms, 6.23 ms: ≈ | 8.28 ms, 8.91 ms: ≈ |
| Outputs, metadata and execution counts change while the source is typed | 10 | 34.7 ms, 57.4 ms: **Loro** 1.7× | 40.4 ms, 72.3 ms: **Loro** 1.8× | 58 ms, 106 ms: **Loro** 1.8× |
| Outputs, metadata and execution counts change while the source is typed | 50 | 570 ms, 1.24 s: **Loro** 2.2× | 509 ms, 1.34 s: **Loro** 2.6× | 930 ms, 2.21 s: **Loro** 2.4× |
| A long session: 150 rounds on one notebook | 2 | 74.5 ms, 140 ms: **Loro** 1.9× | 90.8 ms, 175 ms: **Loro** 1.9× | 135 ms, 258 ms: **Loro** 1.9× |
| A long session: 150 rounds on one notebook | 10 | 530 ms, 2.1 s: **Loro** 4× | 470 ms, 2.27 s: **Loro** 4.8× | 891 ms, 3.66 s: **Loro** 4.1× |
