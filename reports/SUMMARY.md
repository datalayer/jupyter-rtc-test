# Yjs and Loro: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `6d9b86d` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 3 min 46 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `6d9b86d` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 9 min 12 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `6d9b86d` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 8 min 2 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `6d9b86d` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 4 min 57 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `6d9b86d` | AMD EPYC 9V74 80-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 4 min 54 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `6d9b86d` | AMD EPYC 9V74 80-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 7 min 43 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.7× | **Yjs** 2.4× | **Yjs** 3.4× |
| Open a notebook of 100 cells | Encode time | **Yjs** 13× | **Yjs** 9.1× | **Yjs** 9.4× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3.4× | **Yjs** 3.9× | **Yjs** 4.2× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.8× | **Loro** 3.2× | **Loro** 1.2× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.2× | **Yjs** 1.3× | **Yjs** 1.6× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 3.4× | ≈ | **Loro** 2.3× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Loro** 1.2× | ≈ | **Yjs** 1.4× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.6× | **Yjs** 2.2× |
| Delete cells | Operation p50 | **Loro** 2× | ≈ | **Yjs** 1.7× |
| Move cells | Operation p50 | **Loro** 13× | **Loro** 7.3× | **Loro** 2.9× |
| Streamed output, one update per chunk | Measured time | **Loro** 7.3× | **Loro** 8.2× | **Loro** 3.8× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 6.5× | **Loro** 12× | **Loro** 8.3× |
| Long streamed output, one update per chunk | Measured time | **Loro** 50× | **Loro** 119× | **Loro** 25× |
| Long streamed output, coalesced | Measured time | **Loro** 7.9× | **Loro** 9.9× | **Loro** 8.5× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.7× | **Yjs** 3.2× | **Yjs** 4× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 10, Yjs 9, ≈ 2 | Loro 7, Yjs 10, ≈ 4 | Loro 8, Yjs 12, ≈ 1 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.1× | ≈ | **Yjs** 2.5× |
| Open a notebook of 100 cells | Encode time | **Yjs** 11× | **Yjs** 9.7× | **Yjs** 8.2× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.1× | **Loro** 1.4× | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.3× | **Yjs** 2.1× | **Yjs** 2.4× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.2× | **Loro** 2.4× | **Loro** 1.2× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.1× | ≈ | **Yjs** 1.5× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.6× | **Loro** 2.5× | **Loro** 1.9× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Loro** 1.1× | ≈ | **Yjs** 1.5× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.3× | **Yjs** 1.7× |
| Delete cells | Operation p50 | **Yjs** 2.2× | ≈ | **Yjs** 2.8× |
| Move cells | Operation p50 | **Loro** 9.9× | **Loro** 6.7× | **Loro** 5.2× |
| Streamed output, one update per chunk | Measured time | **Loro** 6.6× | **Loro** 7.7× | **Loro** 3.5× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4.4× | **Loro** 6.4× | **Loro** 5× |
| Long streamed output, one update per chunk | Measured time | **Loro** 44× | **Loro** 87× | **Loro** 22× |
| Long streamed output, coalesced | Measured time | **Loro** 4.9× | **Loro** 5.1× | **Loro** 5.5× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.6× | **Yjs** 4× | **Yjs** 3.8× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 11, ≈ 1 | Loro 9, Yjs 8, ≈ 4 | Loro 8, Yjs 12, ≈ 1 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.5× | ≈ | ≈ |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 9.7× | **Yjs** 6.3× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | **Yjs** 1.1× | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.1× | **Yjs** 2.5× | **Yjs** 1.8× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.7× | ≈ | **Yjs** 1.4× |
| Typing, one keystroke per update | Delivery p50 | **Loro** 2.1× | ≈ | **Loro** 1.5× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 2.4× | **Loro** 2× | **Loro** 1.6× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | ≈ | ≈ | **Yjs** 1.4× |
| Insert cells | Operation p50 | ≈ | **Yjs** 1.4× | **Yjs** 1.4× |
| Delete cells | Operation p50 | **Yjs** 1.5× | **Yjs** 2.3× | **Yjs** 2.3× |
| Move cells | Operation p50 | **Loro** 8.2× | **Loro** 5.5× | **Loro** 4.1× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.7× | **Loro** 2× | **Loro** 1.8× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 3.8× | **Loro** 4.7× | **Loro** 4.3× |
| Long streamed output, one update per chunk | Measured time | **Loro** 6.7× | **Loro** 6.7× | **Loro** 4.4× |
| Long streamed output, coalesced | Measured time | **Loro** 4.9× | **Loro** 3.9× | **Loro** 5× |
| Catch-up after an offline period | Catch-up time | **Yjs** 2.2× | **Yjs** 2.2× | **Yjs** 2× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 9, Yjs 10, ≈ 2 | Loro 7, Yjs 9, ≈ 5 | Loro 8, Yjs 11, ≈ 2 |

## Stress, many concurrent consumers

N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

### Limits reached

The largest number of clients with which a run ended correct: every replica equal to the server's, no edit lost or doubled, within the time allowed. The levels above a failed one are not run.

| Platform | Scenario | Levels run | Yjs correct up to | Loro correct up to | What stopped it |
|---|---|---|---|---|---|
| `ubuntu-latest` | Every client types in the same cell | 2, 10, 50, 100 | 100 | 10 | Loro at 50 clients: error: timed out after 240 s |
| `ubuntu-latest` | Every client edits across the notebook | 2, 10, 50, 100 | 100 | 10 | Loro at 50 clients: error: timed out after 240 s |
| `macos-latest` | Every client types in the same cell | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `macos-latest` | Every client edits across the notebook | 2, 10, 50 | 50 | 10 | Loro at 50 clients: error: timed out after 69 s |
| `windows-latest` | Every client types in the same cell | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `windows-latest` | Every client edits across the notebook | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |

### Time for all clients to agree

Measured time of a run (every round of edits and the wait until every replica agrees): Yjs, Loro, then the better side.

| Scenario | Clients | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Every client types in the same cell | 2 | 4.14 ms, 3.22 ms: **Loro** 1.3× | 9.34 ms, 5.82 ms: **Loro** 1.6× | 5.15 ms, 4.68 ms: ≈ |
| Every client types in the same cell | 10 | 54.8 ms, 128 ms: **Yjs** 2.3× | 94.1 ms, 135 ms: **Yjs** 1.4× | 73 ms, 138 ms: **Yjs** 1.9× |
| Every client types in the same cell | 50 | 1.34 s, no figure: **Yjs** only | 1.92 s, 68.6 s: **Yjs** 36× | 1.88 s, 68.6 s: **Yjs** 37× |
| Every client types in the same cell | 100 | 8.12 s, no figure: **Yjs** only | – | – |
| Every client edits across the notebook | 2 | 5.13 ms, 4.07 ms: **Loro** 1.3× | 5.29 ms, 7.77 ms: **Yjs** 1.5× | 6.49 ms, 5.87 ms: ≈ |
| Every client edits across the notebook | 10 | 66.3 ms, 108 ms: **Yjs** 1.6× | 48.6 ms, 90.2 ms: **Yjs** 1.9× | 86.4 ms, 121 ms: **Yjs** 1.4× |
| Every client edits across the notebook | 50 | 1.67 s, no figure: **Yjs** only | 1.83 s, no figure: **Yjs** only | 2.36 s, 78.5 s: **Yjs** 33× |
| Every client edits across the notebook | 100 | 10 s, no figure: **Yjs** only | – | – |
