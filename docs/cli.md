# Command line

`jupyter rtc-test <command>`, or `python -m jupyter_rtc_test <command>` from a checkout.

| Command | What it does |
|---|---|
| `bench` | Run the speed and stress suites and write their Markdown reports and the summary. What CI runs on each platform. |
| `suite` | Run one suite and write its JSON file. |
| `summary` | Write the detailed reports and the summary from the JSON files of one or several platforms. |
| `readme` | Write the at-a-glance table at the top of the README. |
| `run` | Run a matrix of scenarios, levels, backends and numbers of clients into a result set. |
| `report` | Yjs and Loro of one result set, side by side. |
| `compare` | Two result sets: what changed, with regression flags. |
| `list` | Scenarios, levels, which backends are available here, result sets. |
| (none) | Start the server with the dashboard. |

## bench

```bash
jupyter rtc-test bench --quick     # small sizes, 3 and 2 repetitions: under a minute
jupyter rtc-test bench             # the two suites as CI runs them
```

Writes `<output-dir>/<platform>/speed.json`, `speed.md`, `stress.json`, `stress.md` and `<output-dir>/SUMMARY.md`, and prints the paths of the Markdown files.

| Option | Default | |
|---|---|---|
| `--quick` | | Smaller sizes, fewer repetitions, the two longest speed entries left out, stress at 2 and 10 clients. To check that everything runs, not to read performance. |
| `--suite` | `speed,stress` | |
| `--output-dir` | `local-reports` | Git-ignored. CI uses `ci-reports`. |
| `--platform` | `local` | The name of this platform in the reports: CI passes the runner's (`ubuntu-latest`, ...). |
| `--max-clients` | `50` | The top stress level to run, of 2, 10, 50, 100. CI passes 100 on Linux and 50 on macOS and Windows. |
| `--budget` | `780` (`120` with `--quick`) | Seconds the suites may take together. After that no new measurement starts: the remaining ones are recorded as skipped, and the reports say so. |
| `--note` | | A few words on where it ran, shown with the results. |

One measurement may take 300 seconds in the speed suite and 240 in the stress suite; past that it is recorded as timed out.

Exit code 1 when a speed measurement did not run or ended with a wrong notebook, or when a backend could not be measured at all. The reports are written first. A stress level that fails is a result and does not change the exit code.

## suite

`jupyter rtc-test suite --suite speed|stress [--quick] [--output <suite>.json] [--only id,id] [--repetitions N] [--platform local] [--max-clients 50] [--note ...]`: one suite, into one JSON file, without the Markdown.

## summary

`jupyter rtc-test summary <directory> [--output <directory>/SUMMARY.md]`. The directory holds one directory per platform, each with `speed.json` and `stress.json` (one of the two is enough). It writes `speed.md` and `stress.md` beside them and the summary across the platforms. It needs Python alone, no CRDT library: the last job of the workflow runs it on the files of the three platforms.

## readme

`jupyter rtc-test readme <directory> [--readme README.md] [--links reports]`. Writes the at-a-glance table between `<!-- BENCHMARK:BEGIN -->` and `<!-- BENCHMARK:END -->`, from the same directory as `summary`. `--links` is the path from the README to where the reports are published.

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
