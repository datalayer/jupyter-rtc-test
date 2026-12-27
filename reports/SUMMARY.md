# Yjs and Loro: summary across platforms

The same scenarios on both stacks, on each platform: which side is better per operation and by how much, and how far each one went under load. Each platform has a detailed report with every figure.

## Where each result was measured

| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | speed | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `2c59516` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 2 min 50 s | [speed](./ubuntu-latest/speed.md) |
| `ubuntu-latest` | stress | CI (GitHub Actions ubuntu26 X64) | 2026-12-27, commit `2c59516` | AMD EPYC 9V45 96-Core Processor, 4 CPUs, Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 | 3.13.18 | full | 10 min 10 s | [stress](./ubuntu-latest/stress.md) |
| `macos-latest` | speed | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `2c59516` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 8 min 39 s | [speed](./macos-latest/speed.md) |
| `macos-latest` | stress | CI (GitHub Actions macos26 ARM64) | 2026-12-27, commit `2c59516` | Apple M1 (Virtual), 3 CPUs, macOS-26.7.3-arm64-arm-64bit-Mach-O | 3.13.17 | full | 4 min 42 s | [stress](./macos-latest/stress.md) |
| `windows-latest` | speed | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `2c59516` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 6 min 6 s | [speed](./windows-latest/speed.md) |
| `windows-latest` | stress | CI (GitHub Actions win25-vs2026 X64) | 2026-12-27, commit `2c59516` | AMD EPYC 7763 64-Core Processor, 4 CPUs, Windows-2025Server-10.0.26100-SP0 | 3.13.17 | full | 6 min 54 s | [stress](./windows-latest/stress.md) |

A cell names the side with the better figure and by how much: the ratio of the two medians (**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). `≈` means the difference is under 10% or within the spread of the repetitions: that run cannot tell them apart. `–` means not measured there.

## Speed, single consumer

One client edits; a second, passive client receives, so that the delivery of each edit can be timed. Nothing is concurrent: this is the cost of each operation.

### CRDT library (`crdt`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.7× | **Yjs** 3.1× | **Yjs** 4.4× |
| Open a notebook of 100 cells | Encode time | **Yjs** 14× | **Yjs** 8.6× | **Yjs** 17× |
| Open a notebook of 100 cells | Document size | **Yjs** 2.1× | **Yjs** 2.1× | **Yjs** 2.1× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | ≈ |
| Open a notebook of 1,000 cells | Join time | **Yjs** 3× | ≈ | **Yjs** 4.7× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.9× | **Loro** 3.1× | ≈ |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.2× | ≈ | **Yjs** 2.1× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 3.5× | **Loro** 3.7× | **Loro** 1.9× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Loro** 1.3× | **Yjs** 1.2× | **Yjs** 1.3× |
| Insert cells | Operation p50 | ≈ | ≈ | **Yjs** 1.9× |
| Delete cells | Operation p50 | **Loro** 2× | **Loro** 1.7× | **Yjs** 2.3× |
| Move cells | Operation p50 | **Loro** 13× | **Loro** 7.9× | **Loro** 2.7× |
| Streamed output, one update per chunk | Measured time | **Loro** 7.4× | **Loro** 7.2× | **Loro** 2× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 6.6× | **Loro** 8.1× | **Loro** 8.4× |
| Long streamed output, one update per chunk | Measured time | **Loro** 53× | **Loro** 73× | **Loro** 13× |
| Long streamed output, coalesced | Measured time | **Loro** 7.9× | **Loro** 10× | **Loro** 9.2× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.5× | **Yjs** 3.9× | **Yjs** 4× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 10, Yjs 9, ≈ 2 | Loro 9, Yjs 8, ≈ 4 | Loro 7, Yjs 12, ≈ 2 |

### Notebook model (`notebook`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 2.2× | **Yjs** 3.5× | **Yjs** 3× |
| Open a notebook of 100 cells | Encode time | **Yjs** 12× | **Yjs** 16× | **Yjs** 13× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | **Loro** 1.2× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 2.1× | ≈ | **Yjs** 2.9× |
| Typing, one keystroke per update | Operation p50 | **Loro** 3.2× | **Loro** 2.7× | **Yjs** 1.2× |
| Typing, one keystroke per update | Delivery p50 | **Yjs** 1.1× | ≈ | **Yjs** 1.9× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 7× | **Yjs** 7× | **Yjs** 7× |
| Typing, coalesced | Measured time | **Loro** 2.7× | **Loro** 2.8× | **Loro** 1.7× |
| Typing, coalesced | Update bytes | **Yjs** 3.3× | **Yjs** 3.3× | **Yjs** 3.3× |
| Bulk paste | Operation p50 | **Loro** 1.2× | ≈ | **Yjs** 1.3× |
| Insert cells | Operation p50 | ≈ | ≈ | **Yjs** 1.4× |
| Delete cells | Operation p50 | **Yjs** 2.2× | **Yjs** 2.3× | **Yjs** 3.4× |
| Move cells | Operation p50 | **Loro** 9.7× | **Loro** 6× | **Loro** 4.5× |
| Streamed output, one update per chunk | Measured time | **Loro** 6.7× | **Loro** 7.1× | **Loro** 1.9× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.4× | **Yjs** 2.4× | **Yjs** 2.4× |
| Streamed output, coalesced | Measured time | **Loro** 4.4× | **Loro** 6.8× | **Loro** 4.9× |
| Long streamed output, one update per chunk | Measured time | **Loro** 49× | **Loro** 72× | **Loro** 12× |
| Long streamed output, coalesced | Measured time | **Loro** 4.8× | **Loro** 6.9× | **Loro** 5.3× |
| Catch-up after an offline period | Catch-up time | **Yjs** 3.5× | **Yjs** 4.6× | **Yjs** 4.1× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.1× | **Loro** 2.1× | **Loro** 2.1× |
| **Better in** | | Loro 9, Yjs 10, ≈ 2 | Loro 8, Yjs 8, ≈ 5 | Loro 8, Yjs 13, ≈ 0 |

### Room server, websockets (`wire`)

| Operation | Metric | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Open a notebook of 100 cells | Join time | **Yjs** 1.3× | **Yjs** 1.9× | **Yjs** 1.5× |
| Open a notebook of 100 cells | Encode time | **Yjs** 14× | **Yjs** 22× | **Yjs** 12× |
| Open a notebook of 100 cells | Document size | **Yjs** 1.9× | **Yjs** 1.9× | **Yjs** 1.9× |
| Open a notebook of 1,000 cells | Load time | ≈ | ≈ | **Loro** 1.2× |
| Open a notebook of 1,000 cells | Join time | **Yjs** 1.9× | **Yjs** 2.2× | **Yjs** 2× |
| Typing, one keystroke per update | Operation p50 | **Loro** 2.8× | ≈ | **Yjs** 1.2× |
| Typing, one keystroke per update | Delivery p50 | **Loro** 2.1× | **Loro** 1.2× | **Loro** 1.5× |
| Typing, one keystroke per update | Update bytes per edit | **Yjs** 5.7× | **Yjs** 5.7× | **Yjs** 5.7× |
| Typing, coalesced | Measured time | **Loro** 2.3× | **Loro** 1.7× | **Loro** 1.6× |
| Typing, coalesced | Update bytes | **Yjs** 3× | **Yjs** 3× | **Yjs** 3× |
| Bulk paste | Operation p50 | ≈ | ≈ | **Yjs** 1.3× |
| Insert cells | Operation p50 | **Yjs** 1.1× | ≈ | **Yjs** 1.2× |
| Delete cells | Operation p50 | **Yjs** 1.5× | **Yjs** 1.7× | **Yjs** 2.4× |
| Move cells | Operation p50 | **Loro** 8.3× | **Loro** 5.2× | **Loro** 3.9× |
| Streamed output, one update per chunk | Measured time | **Loro** 2.8× | **Loro** 2.2× | **Loro** 1.7× |
| Streamed output, one update per chunk | Update bytes | **Yjs** 2.3× | **Yjs** 2.3× | **Yjs** 2.3× |
| Streamed output, coalesced | Measured time | **Loro** 4× | **Loro** 6.1× | **Loro** 4.4× |
| Long streamed output, one update per chunk | Measured time | **Loro** 6.7× | **Loro** 5× | **Loro** 3.4× |
| Long streamed output, coalesced | Measured time | **Loro** 4.9× | **Loro** 4.9× | **Loro** 4.8× |
| Catch-up after an offline period | Catch-up time | **Yjs** 2.2× | **Yjs** 2.3× | **Yjs** 2.1× |
| Catch-up after an offline period | Catch-up bytes | **Loro** 2.6× | **Loro** 2.6× | **Loro** 2.6× |
| **Better in** | | Loro 9, Yjs 10, ≈ 2 | Loro 8, Yjs 9, ≈ 4 | Loro 9, Yjs 12, ≈ 0 |

## Stress, many concurrent consumers

N clients are connected to one room server over websockets on localhost and all edit the same notebook at once. After every round of edits the run waits until every client and the server hold the same operations.

### Limits reached

The largest number of clients with which a run ended correct: every replica equal to the server's, no edit lost or doubled, within the time allowed. The levels above a failed one are not run.

| Platform | Scenario | Levels run | Yjs correct up to | Loro correct up to | What stopped it |
|---|---|---|---|---|---|
| `ubuntu-latest` | Every client types in the same cell | 2, 10, 50, 100 | 100 | 50 | Loro at 100 clients: error: timed out after 240 s |
| `ubuntu-latest` | Every client edits across the notebook | 2, 10, 50, 100 | 50 | 10 | Loro at 50 clients: error: timed out after 126 s |
| `macos-latest` | Every client types in the same cell | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |
| `macos-latest` | Every client edits across the notebook | 2, 10, 50 | 50 | 10 | Loro at 50 clients: error: timed out after 30 s |
| `windows-latest` | Every client types in the same cell | 2, 10, 50 | 50 | 10 | Loro at 50 clients: error: timed out after 240 s |
| `windows-latest` | Every client edits across the notebook | 2, 10, 50 | 50 | 10 | Loro at 50 clients: error: timed out after 148 s |

### Time for all clients to agree

Measured time of a run (every round of edits and the wait until every replica agrees): Yjs, Loro, then the better side.

| Scenario | Clients | `ubuntu-latest` | `macos-latest` | `windows-latest` |
|---|---|---|---|---|
| Every client types in the same cell | 2 | 3.08 ms, 2.21 ms: **Loro** 1.4× | 4.55 ms, 3.13 ms: **Loro** 1.5× | 8.75 ms, 7.24 ms: **Loro** 1.2× |
| Every client types in the same cell | 10 | 38.8 ms, 88.9 ms: **Yjs** 2.3× | 44.5 ms, 114 ms: **Yjs** 2.6× | 122 ms, 187 ms: **Yjs** 1.5× |
| Every client types in the same cell | 50 | 900 ms, 72.1 s: **Yjs** 80× | 1.54 s, 76.4 s: **Yjs** 50× | 2.76 s, no figure: **Yjs** only |
| Every client types in the same cell | 100 | 5.72 s, no figure: **Yjs** only | – | – |
| Every client edits across the notebook | 2 | 4.03 ms, 3.11 ms: **Loro** 1.3× | 5.82 ms, 4.88 ms: ≈ | 11 ms, 9.13 ms: **Loro** 1.2× |
| Every client edits across the notebook | 10 | 51.8 ms, 82.8 ms: **Yjs** 1.6× | 89.1 ms, 94 ms: ≈ | 151 ms, 170 ms: **Yjs** 1.1× |
| Every client edits across the notebook | 50 | 1.29 s, no figure: **Yjs** only | 2.31 s, no figure: **Yjs** only | 3.43 s, no figure: **Yjs** only |
| Every client edits across the notebook | 100 | no figure, no figure: neither | – | – |
