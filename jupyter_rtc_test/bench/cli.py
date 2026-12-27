"""`jupyter rtc-test`: run a matrix, report it, compare two result sets."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

from . import results
from .backends import BACKENDS, LEVELS
from .compare import DEFAULT_THRESHOLD, pair_backends, pair_sets, render_pairs
from .metrics import METRICS
from .scenarios import ScenarioError, load_scenarios

COMMANDS = ("run", "suite", "readme", "report", "compare", "list")


def _csv(value: str) -> List[str]:
    return [item for item in value.split(",") if item]


def _param(value: str) -> Any:
    try:
        return json.loads(value)
    except ValueError:
        return value


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="jupyter rtc-test",
        description="Measure Jupyter real-time collaboration: the same scenarios on Yjs and on Loro.",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    run = commands.add_parser("run", help="Run a matrix of scenarios, levels, backends and clients.")
    run.add_argument("--scenario", type=_csv, default=["all"], help="Scenario names, or all, or trouble (the trouble spots).")
    run.add_argument("--level", type=_csv, default=["crdt"], help=f"Levels: {', '.join(LEVELS)}.")
    run.add_argument("--backend", type=_csv, default=list(BACKENDS), help=f"Backends: {', '.join(BACKENDS)}.")
    run.add_argument("--clients", type=_csv, default=[], help="Numbers of clients; the scenario's own by default.")
    run.add_argument("--size", default="small", help="small, medium or large.")
    run.add_argument("--param", action="append", default=[], metavar="NAME=VALUE", help="Set a scenario parameter.")
    run.add_argument("--seed", type=int, default=1)
    run.add_argument("--repetitions", type=int, default=5)
    run.add_argument("--warmups", type=int, default=1)
    run.add_argument("--results-dir", default=results.DEFAULT_RESULTS_DIR)
    run.add_argument("--name", help="Name of the result set; a timestamp by default.")
    run.add_argument("--no-isolate", action="store_true", help="Run every cell in this process (memory figures then mix).")
    run.add_argument("--timeout", type=float, default=900.0, help="Seconds one cell may take.")
    run.add_argument("--quiet", action="store_true")

    report = commands.add_parser("report", help="Two backends of one result set, side by side.")
    suite = commands.add_parser("suite", help="Run the comparison suite and write one JSON file.")
    suite.add_argument("--output", default="benchmark.json", help="The JSON file to write.")
    suite.add_argument("--level", type=_csv, default=None, help="Levels; the suite's own by default.")
    suite.add_argument("--only", type=_csv, default=None, help="Suite entries; all by default.")
    suite.add_argument("--repetitions", type=int, default=None)
    suite.add_argument("--note", help="A few words on where this ran, shown with the results.")
    suite.add_argument("--timeout", type=float, default=900.0, help="Seconds one cell may take.")
    suite.add_argument("--quiet", action="store_true")

    readme = commands.add_parser("readme", help="Write a suite result into the README's results section.")
    readme.add_argument("result", help="The JSON file `suite` wrote.")
    readme.add_argument("--readme", default="README.md")
    readme.add_argument("--threshold", type=float, default=DEFAULT_THRESHOLD)
    readme.add_argument(
        "--if-numbers-changed",
        action="store_true",
        help="Leave the README alone when only the date, commit or runner would change.",
    )

    report.add_argument("result_set", nargs="?", default="latest")
    report.add_argument("--base", default="yjs")
    report.add_argument("--other", default="loro")
    report.add_argument("--metric", type=_csv, default=None)
    report.add_argument("--threshold", type=float, default=DEFAULT_THRESHOLD)
    report.add_argument("--results-dir", default=results.DEFAULT_RESULTS_DIR)

    compare = commands.add_parser("compare", help="Two result sets: what changed, with regression flags.")
    compare.add_argument("before")
    compare.add_argument("after")
    compare.add_argument("--metric", type=_csv, default=None)
    compare.add_argument("--threshold", type=float, default=DEFAULT_THRESHOLD)
    compare.add_argument("--results-dir", default=results.DEFAULT_RESULTS_DIR)
    compare.add_argument("--fail-on-regression", action="store_true")

    listing = commands.add_parser("list", help="Scenarios, levels, backends and result sets.")
    listing.add_argument("--results-dir", default=results.DEFAULT_RESULTS_DIR)
    return parser


def _select_scenarios(names: List[str]) -> List[str]:
    scenarios = load_scenarios()
    if names == ["all"]:
        return list(scenarios)
    if names == ["trouble"]:
        return [name for name, scenario in scenarios.items() if scenario.trouble]
    for name in names:
        if name not in scenarios:
            raise ScenarioError(f"No scenario {name!r}; there are: {', '.join(scenarios)}")
    return names


def _run_cell(spec: Dict[str, Any], isolate: bool, timeout: float) -> Dict[str, Any]:
    if not isolate:
        from .worker import run_cell

        return run_cell(spec)
    try:
        done = subprocess.run(
            [sys.executable, "-m", "jupyter_rtc_test.bench.worker", json.dumps(spec)],
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"timed out after {timeout:.0f} s") from None
    if done.returncode != 0:
        raise RuntimeError(f"worker exited with {done.returncode}: {done.stderr.strip()[-2000:]}")
    return json.loads(done.stdout.strip().splitlines()[-1])


def _failed_record(spec: Dict[str, Any], error: str) -> Dict[str, Any]:
    return {
        "schema": results.SCHEMA,
        "runtime": "python",
        "scenario": spec["scenario"],
        "title": spec["scenario"],
        "trouble": None,
        "level": spec["level"],
        "backend": spec["backend"],
        "size": spec["size"],
        "params": spec["overrides"],
        "seed": spec["seed"],
        "repetitions": spec["repetitions"],
        "warmups": spec["warmups"],
        "started_at": results.now(),
        "status": "error",
        "converged": None,
        "expected": {},
        "anomalies": [],
        "error": error,
        "metrics": {},
    }


def _command_run(args: argparse.Namespace) -> int:
    for level in args.level:
        if level not in LEVELS:
            raise SystemExit(f"Unknown level {level!r}; there are: {', '.join(LEVELS)}")
    for backend in args.backend:
        if backend not in BACKENDS:
            raise SystemExit(f"Unknown backend {backend!r}; there are: {', '.join(BACKENDS)}")
    overrides: Dict[str, Any] = {}
    for item in args.param:
        name, _, value = item.partition("=")
        if not _:
            raise SystemExit(f"--param takes NAME=VALUE, not {item!r}")
        overrides[name] = _param(value)
    scenario_names = _select_scenarios(args.scenario)
    clients: List[Optional[int]] = [int(count) for count in args.clients] or [None]
    name = args.name or results.new_run_name()
    path = results.result_path(args.results_dir, name)
    if path.exists():
        raise SystemExit(f"{path} exists: pick another --name")
    environment = results.environment()
    say = (lambda *_: None) if args.quiet else (lambda text: print(text, file=sys.stderr, flush=True))
    not_ok = 0
    for scenario in scenario_names:
        for level in args.level:
            for count in clients:
                for backend in args.backend:
                    cell_overrides = dict(overrides)
                    if count is not None:
                        cell_overrides["clients"] = count
                    spec = {
                        "scenario": scenario,
                        "size": args.size,
                        "overrides": cell_overrides,
                        "level": level,
                        "backend": backend,
                        "seed": args.seed,
                        "repetitions": args.repetitions,
                        "warmups": args.warmups,
                    }
                    try:
                        record = _run_cell(spec, not args.no_isolate, args.timeout)
                    except (RuntimeError, ScenarioError) as error:
                        record = _failed_record(spec, str(error))
                    record["run"] = name
                    record["environment"] = environment
                    results.append_record(path, record)
                    if record["status"] not in ("ok", "unsupported"):
                        not_ok += 1
                    detail = record["error"] or "; ".join(record["anomalies"])
                    say(
                        f"{scenario} · {level} · {backend}"
                        + (f" · clients={count}" if count is not None else "")
                        + f": {record['status']}"
                        + (f" ({detail})" if detail else "")
                    )
    say(f"Results: {path}")
    print(path)
    return 1 if not_ok else 0


def _command_suite(args: argparse.Namespace) -> int:
    from .suite import problems, run_suite

    say = (lambda *_: None) if args.quiet else (lambda text: print(text, file=sys.stderr, flush=True))

    def run_cell(spec: Dict[str, Any]) -> Dict[str, Any]:
        try:
            return _run_cell(spec, True, args.timeout)
        except (RuntimeError, ScenarioError) as error:
            return _failed_record(spec, str(error))

    document = run_suite(run_cell, args.level, args.only, args.repetitions, args.note, say)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(document, indent=1) + "\n")
    print(output)
    found = problems(document)
    if found:
        # A comparison with a side missing or wrong is not published.
        print("The suite is not complete:\n  " + "\n  ".join(found), file=sys.stderr)
        return 1
    return 0


def _command_readme(args: argparse.Namespace) -> int:
    from .suite import numbers_changed, problems, render_block, rewrite_readme

    document = json.loads(Path(args.result).read_text())
    found = problems(document)
    if found:
        raise SystemExit("This suite result is not complete:\n  " + "\n  ".join(found))
    block = render_block(document, args.threshold)
    readme = Path(args.readme)
    if args.if_numbers_changed and not numbers_changed(readme, block):
        print(f"{readme}: the figures did not change")
        return 0
    changed = rewrite_readme(readme, block)
    print(f"{readme}: {'updated' if changed else 'unchanged'}")
    return 0


def _command_report(args: argparse.Namespace) -> int:
    path = results.resolve_result_set(args.result_set, args.results_dir)
    records = results.read_records(path)
    _check_metrics(args.metric)
    text, _ = render_pairs(
        pair_backends(records, args.base, args.other), args.base, args.other, args.metric, args.threshold
    )
    print(_header(path, records))
    print(text)
    return 0


def _command_compare(args: argparse.Namespace) -> int:
    before_path = results.resolve_result_set(args.before, args.results_dir)
    after_path = results.resolve_result_set(args.after, args.results_dir)
    _check_metrics(args.metric)
    pairs = pair_sets(results.read_records(before_path), results.read_records(after_path))
    text, flagged = render_pairs(
        pairs, "before", "after", args.metric, args.threshold, regressions=True
    )
    print(f"before: {before_path}\nafter:  {after_path}\n")
    print(text)
    print(f"{flagged} regression{'s' if flagged != 1 else ''} flagged")
    return 1 if flagged and args.fail_on_regression else 0


def _check_metrics(names: Optional[List[str]]) -> None:
    for name in names or []:
        if name not in METRICS:
            raise SystemExit(f"Unknown metric {name!r}; there are: {', '.join(METRICS)}")


def _header(path: Path, records: List[Dict[str, Any]]) -> str:
    if not records:
        return f"{path}: empty"
    env = records[0]["environment"]
    versions = ", ".join(f"{name} {version}" for name, version in env["versions"].items() if version)
    limit = env.get("memory_limit_bytes")
    return (
        f"{path}\n"
        f"{env['runtime']} {env['python']} on {env['platform']}, {env['cpu']} x{env['cpu_count']}"
        + (f", memory cap {limit / (1 << 30):.1f} GiB" if limit else "")
        + f"\n{versions}\n"
        f"{records[0]['repetitions']} repetitions after {records[0]['warmups']} warm-up; "
        "median [min .. max]\n"
    )


def _command_list(args: argparse.Namespace) -> int:
    print("Scenarios")
    for name, scenario in load_scenarios().items():
        marker = f" [trouble spot: {scenario.trouble}]" if scenario.trouble else ""
        print(f"  {name}{marker}\n      {scenario.title}. {results.params_label(scenario.params)}")
    print("\nLevels and backends")
    from .backends import BackendUnavailable, create_session

    for level in LEVELS:
        for backend in BACKENDS:
            try:
                create_session(level, backend)
                state = "available"
            except BackendUnavailable as error:
                state = f"unavailable: {error}"
            print(f"  {level}/{backend}: {state}")
    print("\nResult sets")
    for path in results.list_result_sets(args.results_dir):
        print(f"  {path}")
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    args = _parser().parse_args(argv)
    try:
        return {
            "run": _command_run,
            "suite": _command_suite,
            "readme": _command_readme,
            "report": _command_report,
            "compare": _command_compare,
            "list": _command_list,
        }[args.command](args)
    except (ScenarioError, FileNotFoundError, ValueError) as error:
        raise SystemExit(str(error)) from None


if __name__ == "__main__":
    sys.exit(main())
