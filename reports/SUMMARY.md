# Yjs and Loro: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `6710fe9` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 3 min 2 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `6710fe9` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 1 min 38 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `6710fe9` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 7 min 54 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `6710fe9` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 21 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `6710fe9` | INTEL(R) XEON(R) PLATINUM 8573C, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 5 min 33 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `6710fe9` | INTEL(R) XEON(R) PLATINUM 8573C, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 29 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.5× | **Yjs** 1.6× | **Yjs** 4.3× |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 16× | **Yjs** 15× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3.7× | **Yjs** 2.6× | **Yjs** 4.2× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.8× | **Loro** 3.2× | **Loro** 1.3× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.2× | **Yjs** 1.2× | **Yjs** 1.5× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 3.5× | **Loro** 2.1× | **Loro** 2.3× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | ≈ | **Yjs** 2.1× | **Yjs** 1.6× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.4× | **Yjs** 1.5× |
| Delete cells | Operation p50 | **Loro** 2.1× | **Loro** 1.6× | **Yjs** 1.5× |
| Move cells | Operation p50 | **Loro** 13× | **Loro** 5.6× | **Loro** 4× |
| Streamed output, one update per chunk | Measured time | **Loro** 7.2× | **Loro** 10× | **Loro** 3.7× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 6.7× | **Loro** 12× | **Loro** 9.3× |
| Long streamed output, one update per chunk | Measured time | **Loro** 52× | **Loro** 118× | **Loro** 26× |
| Long streamed output, coalesced | Measured time | **Loro** 7.8× | **Loro** 12× | **Loro** 10× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.5× | **Yjs** 5.1× | **Yjs** 4× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 9, ≈ 3 | Loro 9, Yjs 11, ≈ 1 | Loro 8, Yjs 12, ≈ 1 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.2× | ≈ | **Yjs** 2.3× |
| Open a notebook of 100 cells | Encode time | **Yjs** 11× | **Yjs** 14× | **Yjs** 15× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 3.1× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.2× | **Loro** 2.7× | **Loro** 1.3× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.1× | ≈ | **Yjs** 1.3× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.9× | **Loro** 2.7× | **Loro** 2× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | ≈ | **Yjs** 1.8× | **Yjs** 1.6× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.5× | **Yjs** 1.2× |
| Delete cells | Operation p50 | ≈ | ≈ | **Yjs** 1.5× |
| Move cells | Operation p50 | **Loro** 15× | **Loro** 9.2× | **Loro** 7.2× |
| Streamed output, one update per chunk | Measured time | **Loro** 6.7× | **Loro** 11× | **Loro** 3.5× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4.5× | **Loro** 5.7× | **Loro** 5.7× |
| Long streamed output, one update per chunk | Measured time | **Loro** 45× | **Loro** 99× | **Loro** 25× |
| Long streamed output, coalesced | Measured time | **Loro** 5.2× | **Loro** 7.7× | **Loro** 6.3× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.5× | **Yjs** 3.6× | **Yjs** 3.9× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 8, Yjs 9, ≈ 4 | Loro 8, Yjs 9, ≈ 4 | Loro 8, Yjs 12, ≈ 1 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.4× | ≈ | **Yjs** 1.5× |
| Open a notebook of 100 cells | Encode time | **Yjs** 13× | **Yjs** 8.3× | **Yjs** 14× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.1× | ≈ | **Yjs** 2.4× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.6× | ≈ | ≈ |
| Typing, one keystroke per update | Delivery p50 | **Loro** 2× | ≈ | **Loro** 1.8× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 2.2× | ≈ | **Loro** 1.8× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | **Yjs** 1.2× | **Yjs** 1.7× | **Yjs** 1.8× |
| Insert cells | Operation p50 | **Yjs** 1.2× | **Yjs** 1.8× | **Yjs** 1.3× |
| Delete cells | Operation p50 | **Loro** 1.3× | ≈ | ≈ |
| Move cells | Operation p50 | **Loro** 11× | **Loro** 6.8× | **Loro** 6.2× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.6× | **Loro** 1.3× | **Loro** 2× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 3.9× | **Loro** 4.5× | **Loro** 5× |
| Long streamed output, one update per chunk | Measured time | **Loro** 6.1× | **Loro** 6.7× | **Loro** 4.9× |
| Long streamed output, coalesced | Measured time | **Loro** 4.4× | **Loro** 5.7× | **Loro** 4.6× |
| Catch-up after an offline period | Catch-up time | **Yjs** 2.1× | **Yjs** 1.4× | **Yjs** 2.2× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 10, Yjs 10, ≈ 1 | Loro 6, Yjs 8, ≈ 7 | Loro 8, Yjs 10, ≈ 3 |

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
| Every client types in the same cell | 2 | 3.41 ms, 2.39 ms: **Loro** 1.4× | 3.88 ms, 3.15 ms: **Loro** 1.2× | 6.09 ms, 4.88 ms: **Loro** 1.2× |
| Every client types in the same cell | 10 | 41.7 ms, 27.5 ms: **Loro** 1.5× | 52.2 ms, 37.1 ms: **Loro** 1.4× | 89.5 ms, 46.6 ms: **Loro** 1.9× |
| Every client types in the same cell | 50 | 1.15 s, 666 ms: **Loro** 1.7× | 1.4 s, 688 ms: **Loro** 2× | 2.04 s, 955 ms: **Loro** 2.1× |
| Every client types in the same cell | 100 | 8.11 s, 3.19 s: **Loro** 2.5× | – | – |
| Every client edits across the notebook | 2 | 4.1 ms, 3.59 ms: **Loro** 1.1× | 4.72 ms, 8.08 ms: ≈ | 8.05 ms, 6.93 ms: **Loro** 1.2× |
| Every client edits across the notebook | 10 | 53.4 ms, 40.5 ms: **Loro** 1.3× | 52 ms, 50.8 ms: ≈ | 106 ms, 69.1 ms: **Loro** 1.5× |
| Every client edits across the notebook | 50 | 1.34 s, 979 ms: **Loro** 1.4× | 1.92 s, 1.34 s: **Loro** 1.4× | 2.64 s, 1.5 s: **Loro** 1.8× |
| Every client edits across the notebook | 100 | 9.67 s, 4.77 s: **Loro** 2× | – | – |
