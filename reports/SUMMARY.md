# Loro and Yjs: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `dda4c8d` | Intel(R) Xeon(R) 6975P-C, 4 CPUs, Linux-7.0.0-1021-aws-x86_64-with-glibc2.43 | 3.13.18 | full | 3 min 38 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-28, commit `dda4c8d` | Intel(R) Xeon(R) 6975P-C, 4 CPUs, Linux-7.0.0-1021-aws-x86_64-with-glibc2.43 | 3.13.18 | full | 6 min 46 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `dda4c8d` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 6 min 48 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-28, commit `dda4c8d` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 3 min 26 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `dda4c8d` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 3 min 15 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-28, commit `dda4c8d` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 2 min 44 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.9× | ≈ | **Yjs** 3.8× |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 8.1× | **Yjs** 11× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3.1× | **Yjs** 4× | **Yjs** 3.6× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.6× | **Loro** 3.2× | **Loro** 1.3× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.2× | **Yjs** 1.2× | **Yjs** 1.7× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 3.5× | **Loro** 3.1× | **Loro** 2.5× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | ≈ | **Yjs** 1.9× | **Yjs** 1.5× |
| Insert cells | Operation p50 | **Yjs** 1.1× | **Yjs** 1.4× | **Yjs** 1.4× |
| Delete cells | Operation p50 | **Loro** 1.9× | **Loro** 1.5× | **Yjs** 1.4× |
| Move cells | Operation p50 | **Loro** 11× | **Loro** 7.4× | **Loro** 3.5× |
| Streamed output, one update per chunk | Measured time | **Loro** 7.1× | **Loro** 15× | **Loro** 3.1× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 7.8× | **Loro** 9.5× | **Loro** 8.9× |
| Long streamed output, one update per chunk | Measured time | **Loro** 52× | **Loro** 122× | **Loro** 23× |
| Long streamed output, coalesced | Measured time | **Loro** 8.9× | **Loro** 11× | **Loro** 8.7× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.8× | **Yjs** 3.4× | **Yjs** 3.7× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 10, ≈ 2 | Loro 9, Yjs 10, ≈ 2 | Loro 8, Yjs 12, ≈ 1 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.2× | **Yjs** 2× | **Yjs** 2.5× |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 10× | **Yjs** 12× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.3× | **Yjs** 2.8× | **Yjs** 3.2× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.1× | **Loro** 2.7× | **Loro** 1.2× |
| Typing, one keystroke per update | Delivery p50 | ≈ | ≈ | **Yjs** 1.5× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.9× | **Loro** 2.5× | **Loro** 2.2× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | ≈ | **Yjs** 2× | **Yjs** 1.6× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.3× | ≈ |
| Delete cells | Operation p50 | **Loro** 1.2× | ≈ | **Yjs** 1.4× |
| Move cells | Operation p50 | **Loro** 12× | **Loro** 7.4× | **Loro** 6.5× |
| Streamed output, one update per chunk | Measured time | **Loro** 6.7× | **Loro** 11× | **Loro** 3.4× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4.7× | **Loro** 4.7× | **Loro** 6× |
| Long streamed output, one update per chunk | Measured time | **Loro** 45× | **Loro** 84× | **Loro** 22× |
| Long streamed output, coalesced | Measured time | **Loro** 5.3× | **Loro** 6.5× | **Loro** 6.3× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.8× | **Yjs** 4× | **Yjs** 3.8× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 8, ≈ 4 | Loro 8, Yjs 10, ≈ 3 | Loro 8, Yjs 11, ≈ 2 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.7× | ≈ | **Yjs** 1.5× |
| Open a notebook of 100 cells | Encode time | **Yjs** 13× | **Yjs** 10× | **Yjs** 6.8× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.2× | **Yjs** 1.9× | **Yjs** 2.2× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.2× | **Loro** 1.7× | ≈ |
| Typing, one keystroke per update | Delivery p50 | **Loro** 1.8× | **Loro** 1.3× | **Loro** 1.7× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 2.1× | **Loro** 1.5× | **Loro** 1.8× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | **Yjs** 1.4× | **Yjs** 1.9× | **Yjs** 1.6× |
| Insert cells | Operation p50 | **Yjs** 1.2× | ≈ | **Yjs** 1.2× |
| Delete cells | Operation p50 | **Loro** 1.2× | **Yjs** 1.7× | **Yjs** 1.4× |
| Move cells | Operation p50 | **Loro** 8.7× | **Loro** 5× | **Loro** 5.6× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.4× | **Loro** 2.1× | **Loro** 1.9× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 4.2× | **Loro** 5.3× | **Loro** 5.1× |
| Long streamed output, one update per chunk | Measured time | **Loro** 6.7× | **Loro** 5.2× | **Loro** 4.7× |
| Long streamed output, coalesced | Measured time | **Loro** 5× | **Loro** 5.5× | **Loro** 5.3× |
| Catch-up after an offline period | Catch-up time | **Yjs** 2.3× | **Yjs** 2.2× | **Yjs** 2.1× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 10, Yjs 10, ≈ 1 | Loro 9, Yjs 9, ≈ 3 | Loro 8, Yjs 11, ≈ 2 |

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
| Every client types in the same cell | 2 | 2.27 ms, 3.12 ms: **Loro** 1.4× | 2.98 ms, 4.5 ms: **Loro** 1.5× | 3.1 ms, 3.7 ms: **Loro** 1.2× |
| Every client types in the same cell | 10 | 27.2 ms, 38.5 ms: **Loro** 1.4× | 28.9 ms, 37.9 ms: ≈ | 30.4 ms, 50.7 ms: **Loro** 1.7× |
| Every client types in the same cell | 50 | 670 ms, 896 ms: **Loro** 1.3× | 817 ms, 922 ms: **Loro** 1.1× | 638 ms, 1.06 s: **Loro** 1.7× |
| Every client types in the same cell | 100 | 3.34 s, 3.71 s: **Loro** 1.1× | – | – |
| Every client edits across the notebook | 2 | 3.69 ms, 4 ms: ≈ | 4.1 ms, 9.12 ms: **Loro** 2.2× | 4.21 ms, 4.62 ms: ≈ |
| Every client edits across the notebook | 10 | 40.2 ms, 49.1 ms: **Loro** 1.2× | 47 ms, 58.9 ms: **Loro** 1.3× | 44.1 ms, 61.5 ms: **Loro** 1.4× |
| Every client edits across the notebook | 50 | 995 ms, 1.1 s: ≈ | 1.13 s, 1.47 s: **Loro** 1.3× | 935 ms, 1.38 s: **Loro** 1.5× |
| Every client edits across the notebook | 100 | 4.92 s, 4.55 s: ≈ | – | – |
| Every client inserts cells | 2 | 2.56 ms, 1.75 ms: **Yjs** 1.5× | 2.88 ms, 2.17 ms: **Yjs** 1.3× | 2.55 ms, 1.9 ms: **Yjs** 1.3× |
| Every client inserts cells | 10 | 24.1 ms, 19.2 ms: **Yjs** 1.3× | 23.5 ms, 19.2 ms: **Yjs** 1.2× | 24.8 ms, 24.3 ms: ≈ |
| Every client inserts cells | 50 | 480 ms, 411 ms: **Yjs** 1.2× | 763 ms, 482 ms: **Yjs** 1.6× | 512 ms, 539 ms: ≈ |
| Every client inserts cells | 100 | 2.16 s, 1.63 s: **Yjs** 1.3× | – | – |
| Every client deletes cells | 2 | 4.62 ms, 1.59 ms: **Yjs** 2.9× | 8.39 ms, 4.32 ms: **Yjs** 1.9× | 5.03 ms, 1.72 ms: **Yjs** 2.9× |
| Every client deletes cells | 10 | 31.9 ms, 18.1 ms: **Yjs** 1.8× | 28.7 ms, 24.6 ms: ≈ | 32.4 ms, 21.1 ms: **Yjs** 1.5× |
| Every client deletes cells | 50 | 332 ms, 332 ms: ≈ | 301 ms, 443 ms: **Loro** 1.5× | 325 ms, 476 ms: **Loro** 1.5× |
| Every client deletes cells | 100 | 1.29 s, 1.11 s: **Yjs** 1.2× | – | – |
| Every client moves cells | 2 | 1.56 ms, 2.18 ms: **Loro** 1.4× | 1.52 ms, 2.12 ms: **Loro** 1.4× | 1.52 ms, 2.41 ms: **Loro** 1.6× |
| Every client moves cells | 10 | 13 ms, no figure: **Loro** only | 11.6 ms, no figure: **Loro** only | 12.5 ms, no figure: **Loro** only |
| Every client moves cells | 50 | 228 ms, no figure: **Loro** only | 225 ms, no figure: **Loro** only | 234 ms, no figure: **Loro** only |
| Every client moves cells | 100 | 1.05 s, no figure: **Loro** only | – | – |
| Cells are inserted and deleted while others type in them | 2 | 6 ms, 4.62 ms: **Yjs** 1.3× | 6.99 ms, 6.5 ms: ≈ | 6 ms, 5.32 ms: **Yjs** 1.1× |
| Cells are inserted and deleted while others type in them | 10 | 62.9 ms, 50.9 ms: **Yjs** 1.2× | 63.2 ms, 51.1 ms: **Yjs** 1.2× | 80.7 ms, 63.4 ms: **Yjs** 1.3× |
| Cells are inserted and deleted while others type in them | 50 | 1.67 s, 1.05 s: **Yjs** 1.6× | 3.11 s, 1.55 s: **Yjs** 2× | 1.54 s, 1.5 s: ≈ |
| Cells are inserted and deleted while others type in them | 100 | 9.18 s, 4.42 s: **Yjs** 2.1× | – | – |
| Cells are moved while others edit them | 2 | 7.7 ms, no figure: **Loro** only | 29 ms, no figure: **Loro** only | 7.84 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 10 | 84.3 ms, no figure: **Loro** only | 169 ms, no figure: **Loro** only | 91.3 ms, no figure: **Loro** only |
| Cells are moved while others edit them | 50 | 2.39 s, no figure: **Loro** only | 4.14 s, no figure: **Loro** only | 2.13 s, no figure: **Loro** only |
| Cells are moved while others edit them | 100 | 14 s, no figure: **Loro** only | – | – |
| Clients go offline, edit and come back together | 2 | 11.4 ms, 12.2 ms: ≈ | 18 ms, 26.4 ms: ≈ | 13.8 ms, 13.5 ms: ≈ |
| Clients go offline, edit and come back together | 10 | 117 ms, 102 ms: **Yjs** 1.1× | 145 ms, 111 ms: ≈ | 130 ms, 122 ms: ≈ |
| Clients go offline, edit and come back together | 50 | 2.66 s, 1.97 s: **Yjs** 1.3× | 3.33 s, 2.71 s: **Yjs** 1.2× | 4.4 s, 2.33 s: **Yjs** 1.9× |
| A few clients paste while the others type, one reads late | 2 | 28.1 ms, 28 ms: ≈ | 29 ms, 29.3 ms: ≈ | 28.8 ms, 29.6 ms: ≈ |
| A few clients paste while the others type, one reads late | 10 | 39.5 ms, 28.8 ms: **Yjs** 1.4× | 38 ms, 28.4 ms: **Yjs** 1.3× | 40.2 ms, 35.5 ms: **Yjs** 1.1× |
| A few clients paste while the others type, one reads late | 50 | 1.49 s, 653 ms: **Yjs** 2.3× | 1.92 s, 656 ms: **Yjs** 2.9× | 1.18 s, 889 ms: **Yjs** 1.3× |
| A few clients paste while the others type, one reads late | 100 | 9.12 s, 2.61 s: **Yjs** 3.5× | – | – |
| Outputs, metadata and execution counts change while the source is typed | 2 | 4.87 ms, 4.84 ms: ≈ | 7.38 ms, 7.15 ms: ≈ | 5.54 ms, 5.81 ms: ≈ |
| Outputs, metadata and execution counts change while the source is typed | 10 | 51.2 ms, 57.5 ms: **Loro** 1.1× | 57 ms, 59.2 ms: ≈ | 61.6 ms, 72.3 ms: **Loro** 1.2× |
| Outputs, metadata and execution counts change while the source is typed | 50 | 1.22 s, 1.23 s: ≈ | 1.64 s, 1.71 s: ≈ | 1.23 s, 1.83 s: **Loro** 1.5× |
| A long session: 150 rounds on one notebook | 2 | 77.2 ms, 142 ms: **Loro** 1.8× | 121 ms, 173 ms: **Loro** 1.4× | 94.9 ms, 166 ms: **Loro** 1.7× |
| A long session: 150 rounds on one notebook | 10 | 2.23 s, 2.1 s: ≈ | 2.67 s, 2.63 s: ≈ | 2.47 s, 2.8 s: **Loro** 1.1× |
