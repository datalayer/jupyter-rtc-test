# Yjs and Loro: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `c66c33f` | AMD EPYC 9V74 80-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 4 min 50 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `c66c33f` | AMD EPYC 9V74 80-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 8 min 35 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `c66c33f` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 7 min 8 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `c66c33f` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 5 min 51 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `c66c33f` | AMD EPYC 9V74 80-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 4 min 59 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `c66c33f` | AMD EPYC 9V74 80-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 7 min 39 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.4× | **Yjs** 3.3× | **Yjs** 3.5× |
| Open a notebook of 100 cells | Encode time | **Yjs** 8.7× | **Yjs** 14× | **Yjs** 10× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3× | **Yjs** 4.3× | **Yjs** 4.3× |
| Typing, one keystroke per update | Operation p50 | **Loro** 4× | **Loro** 3.3× | **Loro** 1.2× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.3× | **Yjs** 1.1× | **Yjs** 1.6× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 3.6× | **Loro** 3× | **Loro** 2.3× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Loro** 1.2× | ≈ | **Yjs** 1.5× |
| Insert cells | Operation p50 | **Yjs** 1.7× | **Yjs** 1.5× | **Yjs** 2.2× |
| Delete cells | Operation p50 | **Loro** 1.6× | **Loro** 1.7× | **Yjs** 1.8× |
| Move cells | Operation p50 | **Loro** 8.6× | **Loro** 7× | **Loro** 2.7× |
| Streamed output, one update per chunk | Measured time | **Loro** 9× | **Loro** 12× | **Loro** 3.9× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 7.6× | **Loro** 4.8× | **Loro** 8.1× |
| Long streamed output, one update per chunk | Measured time | **Loro** 63× | **Loro** 102× | **Loro** 26× |
| Long streamed output, coalesced | Measured time | **Loro** 8.2× | **Loro** 11× | **Loro** 9.2× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.7× | **Yjs** 3.8× | **Yjs** 3.9× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 10, Yjs 10, ≈ 1 | Loro 9, Yjs 10, ≈ 2 | Loro 8, Yjs 12, ≈ 1 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.9× | ≈ | **Yjs** 2.4× |
| Open a notebook of 100 cells | Encode time | **Yjs** 9.2× | **Yjs** 11× | **Yjs** 9.2× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.3× | **Yjs** 3.8× | **Yjs** 2.7× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3× | **Loro** 2.7× | **Loro** 1.2× |
| Typing, one keystroke per update | Delivery p50 | ≈ | ≈ | **Yjs** 1.5× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.7× | ≈ | **Loro** 1.8× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | ≈ | ≈ | **Yjs** 1.5× |
| Insert cells | Operation p50 | **Yjs** 1.6× | **Yjs** 1.3× | **Yjs** 1.7× |
| Delete cells | Operation p50 | **Yjs** 2.6× | ≈ | **Yjs** 2.9× |
| Move cells | Operation p50 | **Loro** 8.5× | **Loro** 5.7× | **Loro** 4.9× |
| Streamed output, one update per chunk | Measured time | **Loro** 8× | **Loro** 10× | **Loro** 3.5× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4.4× | **Loro** 3.6× | **Loro** 5.1× |
| Long streamed output, one update per chunk | Measured time | **Loro** 53× | **Loro** 102× | **Loro** 23× |
| Long streamed output, coalesced | Measured time | **Loro** 5.1× | **Loro** 6.5× | **Loro** 5.5× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.7× | **Yjs** 4× | **Yjs** 3.8× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 8, Yjs 10, ≈ 3 | Loro 7, Yjs 8, ≈ 6 | Loro 8, Yjs 12, ≈ 1 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.5× | ≈ | **Yjs** 1.5× |
| Open a notebook of 100 cells | Encode time | **Yjs** 9.4× | **Yjs** 5.4× | **Yjs** 8.2× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 1.8× | **Yjs** 1.9× | **Yjs** 1.7× |
| Typing, one keystroke per update | Operation p50 | **Loro** 1.7× | **Loro** 1.7× | **Yjs** 1.4× |
| Typing, one keystroke per update | Delivery p50 | **Loro** 2× | **Loro** 2.1× | **Loro** 1.5× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 2.1× | **Loro** 1.8× | **Loro** 1.6× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | ≈ | ≈ | **Yjs** 1.2× |
| Insert cells | Operation p50 | **Yjs** 1.3× | **Yjs** 1.8× | **Yjs** 1.3× |
| Delete cells | Operation p50 | **Yjs** 2.1× | **Yjs** 1.7× | **Yjs** 2.3× |
| Move cells | Operation p50 | **Loro** 5.4× | **Loro** 5.4× | **Loro** 4× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.5× | **Loro** 2.1× | **Loro** 1.8× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 4.1× | **Loro** 2.9× | **Loro** 4.5× |
| Long streamed output, one update per chunk | Measured time | **Loro** 6.8× | **Loro** 5.3× | **Loro** 4.5× |
| Long streamed output, coalesced | Measured time | **Loro** 4.4× | **Loro** 5.5× | **Loro** 4.9× |
| Catch-up after an offline period | Catch-up time | **Yjs** 2.2× | **Yjs** 1.9× | **Yjs** 2.2× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 9, Yjs 10, ≈ 2 | Loro 9, Yjs 9, ≈ 3 | Loro 8, Yjs 12, ≈ 1 |

## Stress, many concurrent consumers

N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

### Limits reached

The largest number of clients with which a run ended correct: every replica equal to the server's, no edit lost or doubled, within the time allowed. The levels above a failed one are not run.

| Platform | Scenario | Levels run | Yjs correct up to | Loro correct up to | What stopped it |
|---|---|---|---|---|---|
| `ubuntu-latest` | Every client types in the same cell | 2, 10, 50, 100 | 100 | 50 | Loro at 100 clients: error: timed out after 240 s |
| `ubuntu-latest` | Every client edits across the notebook | 2, 10, 50, 100 | 50 | 10 | Loro at 50 clients: error: timed out after 30 s |
| `macos-latest` | Every client types in the same cell | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `macos-latest` | Every client edits across the notebook | 2, 10, 50 | 50 | 10 | Loro at 50 clients: error: timed out after 124 s |
| `windows-latest` | Every client types in the same cell | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `windows-latest` | Every client edits across the notebook | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |

### Time for all clients to agree

Measured time of a run (every round of edits and the wait until every replica agrees): Yjs, Loro, then the better side.

| Scenario | Clients | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Every client types in the same cell | 2 | 4.37 ms, 3.44 ms: **Loro** 1.3× | 4.27 ms, 2.92 ms: **Loro** 1.5× | 5.15 ms, 4.67 ms: ≈ |
| Every client types in the same cell | 10 | 54.9 ms, 113 ms: **Yjs** 2.1× | 43.1 ms, 109 ms: **Yjs** 2.5× | 69 ms, 133 ms: **Yjs** 1.9× |
| Every client types in the same cell | 50 | 1.53 s, 66 s: **Yjs** 43× | 1.38 s, 71.5 s: **Yjs** 52× | 1.73 s, 68.9 s: **Yjs** 40× |
| Every client types in the same cell | 100 | 10.1 s, no figure: **Yjs** only | – | – |
| Every client edits across the notebook | 2 | 5.56 ms, 4.6 ms: **Loro** 1.2× | 5.31 ms, 3.89 ms: **Loro** 1.4× | 6.41 ms, 5.99 ms: ≈ |
| Every client edits across the notebook | 10 | 71.5 ms, 110 ms: **Yjs** 1.5× | 53.7 ms, 81.6 ms: **Yjs** 1.5× | 87.1 ms, 121 ms: **Yjs** 1.4× |
| Every client edits across the notebook | 50 | 2.12 s, no figure: **Yjs** only | 1.42 s, no figure: **Yjs** only | 2.21 s, 77.6 s: **Yjs** 35× |
| Every client edits across the notebook | 100 | no figure, no figure: neither | – | – |
