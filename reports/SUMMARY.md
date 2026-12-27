# Yjs and Loro: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `d178db3` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 5 min 49 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `d178db3` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 2 min 44 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `d178db3` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 8 min 14 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `d178db3` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 24 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `d178db3` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 6 min 10 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `d178db3` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 36 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.8× | ≈ | **Yjs** 3.9× |
| Open a notebook of 100 cells | Encode time | **Yjs** 11× | **Yjs** 17× | **Yjs** 14× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3.6× | ≈ | **Yjs** 4.7× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.5× | **Loro** 3.2× | **Yjs** 1.2× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.3× | **Yjs** 1.2× | **Yjs** 2.1× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 3× | ≈ | **Loro** 1.9× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.2× | **Yjs** 1.8× | **Yjs** 1.7× |
| Insert cells | Operation p50 | **Yjs** 1.4× | **Yjs** 1.6× | **Yjs** 2× |
| Delete cells | Operation p50 | ≈ | **Loro** 1.5× | **Yjs** 2.3× |
| Move cells | Operation p50 | **Loro** 6.5× | **Loro** 6.9× | **Loro** 2.7× |
| Streamed output, one update per chunk | Measured time | **Loro** 5.1× | **Loro** 9.7× | **Loro** 2× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 7.5× | **Loro** 9.6× | **Loro** 8.3× |
| Long streamed output, one update per chunk | Measured time | **Loro** 35× | **Loro** 110× | **Loro** 14× |
| Long streamed output, coalesced | Measured time | **Loro** 8× | **Loro** 9.6× | **Loro** 9.1× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.9× | **Yjs** 3.6× | **Yjs** 4× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 8, Yjs 11, ≈ 2 | Loro 8, Yjs 9, ≈ 4 | Loro 7, Yjs 13, ≈ 1 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.2× | ≈ | **Yjs** 2.8× |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 21× | **Yjs** 13× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | **Loro** 1.3× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.4× | **Yjs** 2.8× | **Yjs** 2.9× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.1× | **Loro** 2.6× | **Yjs** 1.2× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.2× | ≈ | **Yjs** 1.8× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.4× | **Loro** 2.2× | **Loro** 1.6× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.2× | **Yjs** 1.7× | **Yjs** 1.6× |
| Insert cells | Operation p50 | **Yjs** 1.3× | **Yjs** 1.3× | **Yjs** 1.4× |
| Delete cells | Operation p50 | **Yjs** 2.9× | **Yjs** 2.2× | **Yjs** 3.3× |
| Move cells | Operation p50 | **Loro** 7× | **Loro** 6.4× | **Loro** 4.5× |
| Streamed output, one update per chunk | Measured time | **Loro** 4.4× | **Loro** 9.8× | **Loro** 2× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4.4× | **Loro** 4.7× | **Loro** 4.9× |
| Long streamed output, one update per chunk | Measured time | **Loro** 28× | **Loro** 93× | **Loro** 12× |
| Long streamed output, coalesced | Measured time | **Loro** 4.7× | **Loro** 5.4× | **Loro** 5.3× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.7× | **Yjs** 2.7× | **Yjs** 4.1× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 8, Yjs 12, ≈ 1 | Loro 8, Yjs 10, ≈ 3 | Loro 8, Yjs 13, ≈ 0 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.6× | ≈ | **Yjs** 1.5× |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 8.8× | **Yjs** 12× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Loro** 1.1× | ≈ | **Loro** 1.3× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.1× | **Yjs** 1.9× | **Yjs** 2.1× |
| Typing, one keystroke per update | Operation p50 | **Loro** 1.5× | **Loro** 1.6× | **Yjs** 1.3× |
| Typing, one keystroke per update | Delivery p50 | **Loro** 1.7× | **Loro** 1.6× | **Loro** 1.5× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 1.8× | **Loro** 2.1× | **Loro** 1.6× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | **Yjs** 1.4× | **Yjs** 1.7× | **Yjs** 1.5× |
| Insert cells | Operation p50 | **Yjs** 1.2× | **Yjs** 1.3× | **Yjs** 1.3× |
| Delete cells | Operation p50 | **Yjs** 2× | **Yjs** 1.9× | **Yjs** 2.3× |
| Move cells | Operation p50 | **Loro** 5.4× | **Loro** 5.4× | **Loro** 4× |
| Streamed output, one update per chunk | Measured time | **Loro** 2× | **Loro** 1.8× | **Loro** 1.6× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 3.9× | **Loro** 3.6× | **Loro** 4.4× |
| Long streamed output, one update per chunk | Measured time | **Loro** 4.7× | **Loro** 4.5× | **Loro** 3.3× |
| Long streamed output, coalesced | Measured time | **Loro** 4.3× | **Loro** 4.7× | **Loro** 4.7× |
| Catch-up after an offline period | Catch-up time | **Yjs** 2.3× | ≈ | **Yjs** 2.1× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 10, Yjs 11, ≈ 0 | Loro 9, Yjs 9, ≈ 3 | Loro 9, Yjs 12, ≈ 0 |

## Stress, many concurrent consumers

N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

### Limits reached

The largest number of clients with which a run ended correct: every replica equal to the server's, on the notebook the operations define (no edit lost, doubled or invented), within the time allowed. A run whose replicas agree on another notebook is a failure of its own, shown as `converged to another value`. The levels above a failed one are not run.

| Platform | Scenario | Levels run | Yjs correct up to | Loro correct up to | What stopped it |
|---|---|---|---|---|---|
| `ubuntu-latest` | Every client types in the same cell | 2, 10, 50, 100 | 100 | 100 | nothing: every level run was correct |
| `ubuntu-latest` | Every client edits across the notebook | 2, 10, 50, 100 | 100 | 100 | nothing: every level run was correct |
| `macos-latest` | Every client types in the same cell | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `macos-latest` | Every client edits across the notebook | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `windows-latest` | Every client types in the same cell | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `windows-latest` | Every client edits across the notebook | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |

### Time for all clients to agree

Measured time of a run (every round of edits and the wait until every replica agrees): Yjs, Loro, then the better side.

| Scenario | Clients | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Every client types in the same cell | 2 | 6.92 ms, 4.56 ms: **Loro** 1.5× | 5.36 ms, 3.51 ms: **Loro** 1.5× | 8.68 ms, 6.21 ms: **Loro** 1.4× |
| Every client types in the same cell | 10 | 88.1 ms, 51.4 ms: **Loro** 1.7× | 50.3 ms, 48.2 ms: ≈ | 120 ms, 55.3 ms: **Loro** 2.2× |
| Every client types in the same cell | 50 | 2.45 s, 1.04 s: **Loro** 2.4× | 1.63 s, 855 ms: **Loro** 1.9× | 2.86 s, 1.03 s: **Loro** 2.8× |
| Every client types in the same cell | 100 | 13 s, 4.92 s: **Loro** 2.6× | – | – |
| Every client edits across the notebook | 2 | 8.75 ms, 6.6 ms: **Loro** 1.3× | 8.12 ms, 4.7 ms: **Loro** 1.7× | 11 ms, 8.75 ms: **Loro** 1.3× |
| Every client edits across the notebook | 10 | 111 ms, 69.5 ms: **Loro** 1.6× | 62.3 ms, 38.8 ms: **Loro** 1.6× | 147 ms, 77.1 ms: **Loro** 1.9× |
| Every client edits across the notebook | 50 | 3.05 s, 1.56 s: **Loro** 2× | 2.04 s, 1.21 s: **Loro** 1.7× | 3.54 s, 1.61 s: **Loro** 2.2× |
| Every client edits across the notebook | 100 | 16.3 s, 7.15 s: **Loro** 2.3× | – | – |
