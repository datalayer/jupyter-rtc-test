# Yjs and Loro: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `74da74a` | INTEL(R) XEON(R) PLATINUM 8573C, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 4 min 54 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `74da74a` | INTEL(R) XEON(R) PLATINUM 8573C, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 8 min 6 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `74da74a` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 6 min 12 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `74da74a` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 6 min 48 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `74da74a` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 6 min 3 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `74da74a` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 6 min 56 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.8× | **Yjs** 2.2× | **Yjs** 4.1× |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 9.1× | **Yjs** 16× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.2× | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3.1× | **Yjs** 4× | **Yjs** 4.2× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.6× | **Loro** 3.2× | ≈ |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.2× | **Yjs** 1.2× | **Yjs** 2.1× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 3.6× | **Loro** 3× | **Loro** 1.9× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Loro** 1.2× | ≈ | **Yjs** 1.3× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.4× | **Yjs** 1.9× |
| Delete cells | Operation p50 | **Loro** 1.8× | **Loro** 1.6× | **Yjs** 2.2× |
| Move cells | Operation p50 | **Loro** 12× | **Loro** 7.7× | **Loro** 2.6× |
| Streamed output, one update per chunk | Measured time | **Loro** 8.2× | **Loro** 12× | **Loro** 2.8× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 7.9× | **Loro** 8× | **Loro** 8.1× |
| Long streamed output, one update per chunk | Measured time | **Loro** 63× | **Loro** 105× | **Loro** 13× |
| Long streamed output, coalesced | Measured time | **Loro** 9.6× | **Loro** 7.9× | **Loro** 9.2× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.8× | **Yjs** 4.4× | **Yjs** 4.1× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 10, Yjs 10, ≈ 1 | Loro 9, Yjs 10, ≈ 2 | Loro 7, Yjs 12, ≈ 2 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.2× | **Yjs** 1.8× | **Yjs** 2.6× |
| Open a notebook of 100 cells | Encode time | **Yjs** 10× | **Yjs** 9.5× | **Yjs** 16× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.2× | ≈ | **Loro** 1.3× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.3× | **Yjs** 2.5× | **Yjs** 2.8× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.9× | **Loro** 2.3× | **Yjs** 1.2× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.2× | **Yjs** 1.3× | **Yjs** 1.9× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.7× | **Loro** 2.5× | **Loro** 1.7× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Loro** 1.1× | ≈ | **Yjs** 1.3× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.2× | **Yjs** 1.5× |
| Delete cells | Operation p50 | **Yjs** 2.4× | **Yjs** 2.1× | **Yjs** 3.3× |
| Move cells | Operation p50 | **Loro** 9× | **Loro** 6.7× | **Loro** 4.4× |
| Streamed output, one update per chunk | Measured time | **Loro** 7.3× | **Loro** 11× | **Loro** 1.9× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4.7× | **Loro** 4.6× | **Loro** 5× |
| Long streamed output, one update per chunk | Measured time | **Loro** 53× | **Loro** 97× | **Loro** 12× |
| Long streamed output, coalesced | Measured time | **Loro** 5.1× | **Loro** 6.6× | **Loro** 5.3× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.8× | **Yjs** 3.7× | **Yjs** 4× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 11, ≈ 1 | Loro 8, Yjs 11, ≈ 2 | Loro 8, Yjs 13, ≈ 0 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.6× | **Yjs** 1.6× | **Yjs** 1.5× |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 9.7× | **Yjs** 11× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.2× | ≈ | **Loro** 1.2× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.1× | ≈ | **Yjs** 2× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.5× | **Loro** 1.6× | **Yjs** 1.3× |
| Typing, one keystroke per update | Delivery p50 | **Loro** 2.2× | **Loro** 1.7× | **Loro** 1.5× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 2.3× | **Loro** 1.5× | **Loro** 1.6× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | ≈ | ≈ | **Yjs** 1.2× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.2× | **Yjs** 1.3× |
| Delete cells | Operation p50 | **Yjs** 1.3× | **Yjs** 1.8× | **Yjs** 2.4× |
| Move cells | Operation p50 | **Loro** 8.7× | **Loro** 5.4× | **Loro** 4× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.8× | **Loro** 2.1× | **Loro** 1.7× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 4.3× | **Loro** 4.7× | **Loro** 4.4× |
| Long streamed output, one update per chunk | Measured time | **Loro** 8.2× | **Loro** 6.7× | **Loro** 3.4× |
| Long streamed output, coalesced | Measured time | **Loro** 4.8× | **Loro** 5.4× | **Loro** 4.8× |
| Catch-up after an offline period | Catch-up time | **Yjs** 2.2× | **Yjs** 2.1× | **Yjs** 2.1× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 9, Yjs 10, ≈ 2 | Loro 9, Yjs 9, ≈ 3 | Loro 9, Yjs 12, ≈ 0 |

## Stress, many concurrent consumers

N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

### Limits reached

The largest number of clients with which a run ended correct: every replica equal to the server's, no edit lost or doubled, within the time allowed. The levels above a failed one are not run.

| Platform | Scenario | Levels run | Yjs correct up to | Loro correct up to | What stopped it |
|---|---|---|---|---|---|
| `ubuntu-latest` | Every client types in the same cell | 2, 10, 50, 100 | 100 | 10 | Loro at 50 clients: error: timed out after 240 s |
| `ubuntu-latest` | Every client edits across the notebook | 2, 10, 50, 100 | 50 | 10 | Loro at 50 clients: error: timed out after 210 s |
| `macos-latest` | Every client types in the same cell | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `macos-latest` | Every client edits across the notebook | 2, 10, 50 | 50 | 10 | Loro at 50 clients: error: timed out after 170 s |
| `windows-latest` | Every client types in the same cell | 2, 10, 50 | 50 | 10 | Loro at 50 clients: error: timed out after 240 s |
| `windows-latest` | Every client edits across the notebook | 2, 10, 50 | 50 | 10 | Loro at 50 clients: error: timed out after 149 s |

### Time for all clients to agree

Measured time of a run (every round of edits and the wait until every replica agrees): Yjs, Loro, then the better side.

| Scenario | Clients | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Every client types in the same cell | 2 | 4.35 ms, 3.22 ms: **Loro** 1.4× | 4.2 ms, 2.93 ms: **Loro** 1.4× | 8.81 ms, 7.32 ms: **Loro** 1.2× |
| Every client types in the same cell | 10 | 54.3 ms, 135 ms: **Yjs** 2.5× | 40.3 ms, 93.2 ms: **Yjs** 2.3× | 121 ms, 189 ms: **Yjs** 1.6× |
| Every client types in the same cell | 50 | 1.3 s, no figure: **Yjs** only | 1.22 s, 76 s: **Yjs** 62× | 2.74 s, no figure: **Yjs** only |
| Every client types in the same cell | 100 | 6.97 s, no figure: **Yjs** only | – | – |
| Every client edits across the notebook | 2 | 5.4 ms, 4.51 ms: **Loro** 1.2× | 13.9 ms, 5.45 ms: **Loro** 2.5× | 11 ms, 9.17 ms: **Loro** 1.2× |
| Every client edits across the notebook | 10 | 65.6 ms, 117 ms: **Yjs** 1.8× | 94 ms, 112 ms: **Yjs** 1.2× | 150 ms, 174 ms: **Yjs** 1.2× |
| Every client edits across the notebook | 50 | 1.67 s, no figure: **Yjs** only | 2.16 s, no figure: **Yjs** only | 3.78 s, no figure: **Yjs** only |
| Every client edits across the notebook | 100 | no figure, no figure: neither | – | – |
