# Command line

`jupyter rtc-test <command>`, or `python -m jupyter_rtc_test <command>` from a checkout.

| Command | What it does |
|---|---|
| `suite` | Run the comparison suite and write one JSON file. Exits 1 if a cell did not run or ended wrong. |
| `readme` | Write a suite result into the results section of the README. |
| `run` | Run a matrix of scenarios, levels, backends and numbers of clients into a result set. |
| `report` | Yjs and Loro of one result set, side by side. |
| `compare` | Two result sets: what changed, with regression flags. |
| `list` | Scenarios, levels, which backends are available here, result sets. |
| (none) | Start the server with the dashboard. |

## suite

| Option | Default | |
|---|---|---|
| `--output` | `benchmark.json` | |
| `--level` | `crdt,notebook,wire` | |
| `--only` | all | Suite entries, by id. |
| `--repetitions` | 5 | |
| `--note` | | A few words on where it ran, shown with the results. |

## readme

`jupyter rtc-test readme benchmark.json [--readme README.md] [--if-numbers-changed]`. The section is what stands between `<!-- BENCHMARK:BEGIN -->` and `<!-- BENCHMARK:END -->`. With `--if-numbers-changed` the README is left alone when only the date, commit or runner would change.

## run

| Option | Default | |
|---|---|---|
| `--scenario` | `all` | Names, `all`, or `trouble` (the trouble spots). |
| `--level` | `crdt` | `crdt`, `notebook`, `wire`, `jupyter`. |
| `--backend` | `yjs,loro` | |
| `--clients` | the scenario's | One cell of the matrix per number. |
| `--size` | `small` | `small`, `medium`, `large`. |
| `--param NAME=VALUE` | | Set a scenario parameter (`--param ops=5000`). |
| `--seed` | `1` | Same seed, same operations. |
| `--repetitions`, `--warmups` | `5`, `1` | |
| `--results-dir`, `--name` | `results`, a timestamp | The result set is `results/<name>.jsonl`. |
| `--no-isolate` | | Run every cell in one process (faster; memory figures mix). |

Exits 1 when a cell failed a check or could not run: the trouble spots do, on purpose.

## report, compare

`jupyter rtc-test report [latest|<name>|<path>] [--metric a,b] [--threshold 0.1]`

`jupyter rtc-test compare <before> <after> [--metric a,b] [--threshold 0.1] [--fail-on-regression]`

## Node

The TypeScript backends (`yjs`, `@jupyter/ydoc`, `loro-crdt`, loro-sync's notebook model) play the same scenarios at the `crdt` and `notebook` levels and write the same result sets:

```bash
npm run bench:node -- --scenario all --level crdt,notebook --name node
jupyter rtc-test report node
```
