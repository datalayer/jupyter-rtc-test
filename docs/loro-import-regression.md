# Loro's Python binding: importing concurrent edits slowed down with the history (fixed in 1.21.3)

Reported upstream: [loro-dev/loro-py#40](https://github.com/loro-dev/loro-py/issues/40).

## What we see

In `loro` (the Python binding, [loro-dev/loro-py](https://github.com/loro-dev/loro-py)) from 1.13 to 1.19.0, the
time to import a round of concurrent edits grows with the number of rounds already imported.
With 1.10.3 it stays flat. The work per round is the same: every document makes one edit, then imports the
others' edits of that round.

This is what puts Loro behind Yjs in two stress scenarios at 100 clients, where many clients edit in rounds
and each client imports about 100 updates per round:

- Cells are inserted and deleted while others type in them.
- A few clients paste while the others type, one reads late.

## Reproduce it with loro alone

[`loro_import_rounds.py`](./loro_import_rounds.py) uses nothing but `loro`: 100 documents share a text, each
round every document inserts one character and imports the 99 other updates with `import_batch`.

```bash
pip install loro==1.10.3 && python docs/loro_import_rounds.py 100 10
pip install loro==1.19.0 && python docs/loro_import_rounds.py 100 10
```

Milliseconds per `import_batch` of 99 updates, on a developer laptop (Linux, Python 3.12):

| Round | loro 1.10.3 | loro 1.19.0 |
|---|---|---|
| 1 | 1.0 | 1.0 |
| 2 | 6.2 | 11.2 |
| 3 | 33.5 | 85.9 |
| 4 | 34.3 | 109.7 |
| 5 | 34.0 | 137.9 |
| 6 | 34.0 | 168.3 |
| 7 | 33.5 | 194.0 |
| 8 | 33.3 | 222.7 |
| 9 | 33.2 | 250.7 |
| 10 | 34.1 | 280.5 |

On 1.19.0 each round costs about 28 ms more than the one before.

## In the benchmark

The same two scenarios, measured locally with both versions (median of 3 repetitions, time for all to agree).
Yjs is the same stack in both columns.

| Scenario | Clients | Yjs | Loro on loro 1.10.3 | Loro on loro 1.19.0 |
|---|---|---|---|---|
| Cells inserted and deleted while others type | 10 | 48 ms | 52 ms | 75 ms |
| Cells inserted and deleted while others type | 50 | 1.28 s | 1.13 s | 1.87 s |
| Cells inserted and deleted while others type | 100 | 5.61 s | 4.56 s | 9.51 s |
| A few paste while the others type | 10 | 31 ms | 37 ms | 44 ms |
| A few paste while the others type | 50 | 1.01 s | 1.41 s | 1.97 s |
| A few paste while the others type | 100 | 3.47 s | 5.45 s | 9.51 s |

A profile of the Loro side at 100 clients on 1.19.0 puts `LoroDoc.import_batch` at about 8 of the 12 seconds.

## Where it is fixed

The Rust and JavaScript packages fixed it in 1.21.2. Their changelog names two fixes: per-import cost kept at
O(log N) "instead of growing linearly with edits since the last full sync" for consecutive concurrent text
imports, and an O(N) per-round walk of the history removed from concurrent two-way syncs. The Python binding
carries them from 1.21.3.

The same reproduction, the three versions run one after the other on one machine (Linux, Python 3.13),
milliseconds per `import_batch` of 99 updates:

| Round | loro 1.10.3 | loro 1.19.0 | loro 1.21.3 |
|---|---|---|---|
| 1 | 1.1 | 1.1 | 0.8 |
| 2 | 6.4 | 11.7 | 7.2 |
| 3 | 35.9 | 89.7 | 46.5 |
| 5 | 33.9 | 146.8 | 45.1 |
| 10 | 36.5 | 290.0 | 44.7 |

On 1.21.3 the cost per round is flat again, about 25% above 1.10.3 in this reproduction.

## Since

The benchmark and our stack (loro-sync 2.2.2) run on `loro` 1.21.3 or later. The detailed reports print the
versions each run used.
