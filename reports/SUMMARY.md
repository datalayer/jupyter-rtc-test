# Yjs and Loro: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `eaede86` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 5 min 44 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `eaede86` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 2 min 27 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `eaede86` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 8 min 37 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `eaede86` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 29 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `eaede86` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 3 min 1 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `eaede86` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 16 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.8× | ≈ | **Yjs** 4.5× |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 7.6× | **Yjs** 14× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3.5× | **Yjs** 3.3× | **Yjs** 4.2× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.5× | **Loro** 3.4× | **Loro** 1.2× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.3× | **Yjs** 1.2× | **Yjs** 1.6× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 3× | ≈ | **Loro** 2.4× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.2× | **Yjs** 2× | **Yjs** 1.4× |
| Insert cells | Operation p50 | **Yjs** 1.5× | ≈ | **Yjs** 1.6× |
| Delete cells | Operation p50 | ≈ | **Loro** 1.5× | **Yjs** 1.6× |
| Move cells | Operation p50 | **Loro** 6.2× | **Loro** 10× | **Loro** 3.7× |
| Streamed output, one update per chunk | Measured time | **Loro** 5.1× | **Loro** 12× | **Loro** 3.3× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 7.6× | **Loro** 11× | **Loro** 8.9× |
| Long streamed output, one update per chunk | Measured time | **Loro** 35× | **Loro** 85× | **Loro** 23× |
| Long streamed output, coalesced | Measured time | **Loro** 8.5× | **Loro** 10× | **Loro** 9.7× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.7× | **Yjs** 4× | **Yjs** 3.5× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 8, Yjs 11, ≈ 2 | Loro 8, Yjs 9, ≈ 4 | Loro 8, Yjs 12, ≈ 1 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.2× | ≈ | **Yjs** 2.3× |
| Open a notebook of 100 cells | Encode time | **Yjs** 13× | **Yjs** 14× | **Yjs** 16× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.5× | **Yjs** 2.6× | **Yjs** 2.6× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.2× | **Loro** 2.5× | **Loro** 1.3× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.1× | ≈ | **Yjs** 1.4× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.6× | **Loro** 3.5× | **Loro** 2.1× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Yjs** 1.5× | **Yjs** 1.7× | **Yjs** 1.4× |
| Insert cells | Operation p50 | **Yjs** 1.3× | **Yjs** 1.3× | **Yjs** 1.2× |
| Delete cells | Operation p50 | **Yjs** 1.4× | ≈ | **Yjs** 1.5× |
| Move cells | Operation p50 | **Loro** 8.7× | **Loro** 8.8× | **Loro** 6.8× |
| Streamed output, one update per chunk | Measured time | **Loro** 4.4× | **Loro** 8.8× | **Loro** 3.3× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4.9× | **Loro** 4.8× | **Loro** 5.5× |
| Long streamed output, one update per chunk | Measured time | **Loro** 28× | **Loro** 84× | **Loro** 21× |
| Long streamed output, coalesced | Measured time | **Loro** 5.4× | **Loro** 6.5× | **Loro** 6× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.8× | **Yjs** 3.8× | **Yjs** 3.6× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 8, Yjs 12, ≈ 1 | Loro 8, Yjs 9, ≈ 4 | Loro 8, Yjs 12, ≈ 1 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.5× | ≈ | ≈ |
| Open a notebook of 100 cells | Encode time | **Yjs** 13× | **Yjs** 9.1× | **Yjs** 16× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Loro** 1.2× | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2× | **Yjs** 1.9× | **Yjs** 2.2× |
| Typing, one keystroke per update | Operation p50 | **Loro** 1.5× | **Yjs** 1.5× | ≈ |
| Typing, one keystroke per update | Delivery p50 | **Loro** 1.7× | ≈ | **Loro** 1.8× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 1.9× | **Loro** 1.4× | **Loro** 1.9× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | ≈ | **Yjs** 1.7× | **Yjs** 1.6× |
| Insert cells | Operation p50 | **Yjs** 1.2× | ≈ | **Yjs** 1.2× |
| Delete cells | Operation p50 | **Yjs** 1.3× | **Yjs** 1.6× | **Yjs** 1.2× |
| Move cells | Operation p50 | **Loro** 6.5× | **Loro** 5× | **Loro** 6× |
| Streamed output, one update per chunk | Measured time | **Loro** 2× | **Loro** 1.7× | **Loro** 2× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 4.3× | **Loro** 3.4× | **Loro** 5× |
| Long streamed output, one update per chunk | Measured time | **Loro** 4.6× | **Loro** 4× | **Loro** 4.9× |
| Long streamed output, coalesced | Measured time | **Loro** 4.8× | **Loro** 5.2× | **Loro** 5.6× |
| Catch-up after an offline period | Catch-up time | **Yjs** 2.2× | **Yjs** 1.9× | **Yjs** 2.1× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 10, Yjs 10, ≈ 1 | Loro 7, Yjs 10, ≈ 4 | Loro 8, Yjs 10, ≈ 3 |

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
| Every client types in the same cell | 2 | 6.79 ms, 4.46 ms: **Loro** 1.5× | 5.98 ms, 4.14 ms: **Loro** 1.4× | 3.42 ms, 2.59 ms: **Loro** 1.3× |
| Every client types in the same cell | 10 | 85.5 ms, 48.2 ms: **Loro** 1.8× | 50.4 ms, 45.2 ms: **Loro** 1.1× | 47.1 ms, 26.4 ms: **Loro** 1.8× |
| Every client types in the same cell | 50 | 1.99 s, 1.03 s: **Loro** 1.9× | 2.18 s, 925 ms: **Loro** 2.4× | 1.06 s, 556 ms: **Loro** 1.9× |
| Every client types in the same cell | 100 | 11.2 s, 4.89 s: **Loro** 2.3× | – | – |
| Every client edits across the notebook | 2 | 8.67 ms, 6.47 ms: **Loro** 1.3× | 11.3 ms, 7.72 ms: ≈ | 4.33 ms, 3.69 ms: **Loro** 1.2× |
| Every client edits across the notebook | 10 | 106 ms, 67.4 ms: **Loro** 1.6× | 98.1 ms, 60.9 ms: **Loro** 1.6× | 57.4 ms, 37.6 ms: **Loro** 1.5× |
| Every client edits across the notebook | 50 | 2.57 s, 1.51 s: **Loro** 1.7× | 2.77 s, 1.32 s: **Loro** 2.1× | 1.33 s, 833 ms: **Loro** 1.6× |
| Every client edits across the notebook | 100 | 14.1 s, 6.99 s: **Loro** 2× | – | – |
