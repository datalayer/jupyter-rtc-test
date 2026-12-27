"""The two suites: fixed lists of measurements, each on Yjs and on Loro.

`suites/speed.json` and `suites/stress.json` say what is measured: for each
entry a scenario, its parameters and the metrics to show.

- **speed**, single consumer: one client edits and a passive one receives;
  every entry runs at every level (the library, the notebook model, a room
  server over websockets).
- **stress**, many concurrent consumers: every entry runs with 2, 10, 50, 100
  clients on a room server over websockets. A level that does not converge,
  ends with a wrong notebook or runs out of time is a result; the levels above
  it are not run for that backend.

`run_suite` plays a suite and returns one JSON document; `report.py` turns
such documents into Markdown.
"""

from __future__ import annotations

import json
import os
import time
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

from . import results
from .backends import BACKENDS, LEVELS
from .metrics import METRICS
from .scenarios import get_scenario

SUITES_DIR = Path(__file__).resolve().parent.parent / "suites"
SUITES = ("speed", "stress")
SUITE_SCHEMA = 2

BEGIN_MARKER = "<!-- BENCHMARK:BEGIN -->"
END_MARKER = "<!-- BENCHMARK:END -->"

LEVEL_TITLES = {
    "crdt": "CRDT library",
    "notebook": "Notebook model",
    "wire": "Room server, websockets",
    "jupyter": "Jupyter server",
}

# A cell that could not be measured at all, as opposed to one that ran and
# gave a result (a stress level that fails is a result).
NOT_MEASURED = ("unavailable", "unsupported")


class SuiteError(ValueError):
    """The suite definition or a suite result is not usable."""


def load_suite(name: str = "speed") -> Dict[str, Any]:
    if name not in SUITES:
        raise SuiteError(f"No suite {name!r}; there are: {', '.join(SUITES)}")
    suite = json.loads((SUITES_DIR / f"{name}.json").read_text(encoding="utf-8"))
    seen = set()
    for entry in suite["entries"]:
        if entry["id"] in seen:
            raise SuiteError(f"Suite entry {entry['id']!r} is there twice")
        seen.add(entry["id"])
        scenario = get_scenario(entry["scenario"])
        scenario.resolve("small", entry.get("params"))
        if entry.get("quick"):
            scenario.resolve("small", entry["quick"])
        for metric in entry["metrics"] + entry["headline"]:
            if metric not in METRICS:
                raise SuiteError(f"Suite entry {entry['id']!r}: no metric {metric!r}")
        for metric in entry["headline"]:
            if metric not in entry["metrics"]:
                raise SuiteError(f"Suite entry {entry['id']!r}: headline {metric!r} is not one of its metrics")
    for level in suite["levels"]:
        if level not in LEVELS:
            raise SuiteError(f"Suite: no level {level!r}")
    return suite


def _runner() -> str:
    """Where the suite ran, in words."""
    if os.environ.get("GITHUB_ACTIONS") == "true":
        parts = [
            "GitHub Actions",
            os.environ.get("ImageOS") or os.environ.get("RUNNER_OS", ""),
            os.environ.get("RUNNER_ARCH", ""),
        ]
        return " ".join(part for part in parts if part)
    return "local run"


def _commit(environment: Dict[str, Any]) -> Optional[str]:
    return os.environ.get("GITHUB_SHA", "")[:7] or environment.get("revision")


def group_of(cell: Dict[str, Any], suite: str) -> Any:
    """What a cell is a row of: its level (speed) or its number of clients (stress)."""
    return cell["params"].get("clients") if suite == "stress" else cell["level"]


def run_suite(
    run_cell: Callable[[Dict[str, Any], float], Dict[str, Any]],
    name: str = "speed",
    quick: bool = False,
    only: Optional[List[str]] = None,
    repetitions: Optional[int] = None,
    note: Optional[str] = None,
    platform: Optional[str] = None,
    max_clients: Optional[int] = None,
    deadline: Optional[float] = None,
    say: Callable[[str], None] = lambda text: None,
) -> Dict[str, Any]:
    """Run a suite. `run_cell(spec, timeout)` plays one cell of the matrix and
    returns its record; it must not raise. `deadline` is a `time.monotonic()`
    value after which the remaining cells are recorded as skipped."""
    suite = load_suite(name)
    mode = dict(suite.get("quick") or {}) if quick else {}
    entries = [entry for entry in suite["entries"] if not (quick and entry.get("quick") is False)]
    if only:
        known = {entry["id"] for entry in entries}
        for wanted in only:
            if wanted not in known:
                raise SuiteError(f"No suite entry {wanted!r}; there are: {', '.join(sorted(known))}")
        entries = [entry for entry in entries if entry["id"] in only]
    defined = list(mode.get("clients") or suite.get("clients") or [])
    clients = [count for count in defined if max_clients is None or count <= max_clients]
    if name == "stress" and not clients:
        raise SuiteError(f"No stress level at or under {max_clients} clients")
    environment = results.environment()
    started = time.monotonic()
    document: Dict[str, Any] = {
        "schema": SUITE_SCHEMA,
        "kind": "suite",
        "suite": name,
        "title": suite["title"],
        "about": suite["about"],
        "mode": "quick" if quick else "full",
        "platform": platform or "local",
        "generated_at": results.now(),
        "commit": _commit(environment),
        "runner": _runner(),
        "note": note,
        "seed": suite["seed"],
        "repetitions": repetitions or mode.get("repetitions") or suite["repetitions"],
        "warmups": mode.get("warmups", suite["warmups"]),
        "levels": suite["levels"],
        "clients": clients if name == "stress" else None,
        "clients_defined": list(suite.get("clients") or []) if name == "stress" else None,
        "backends": list(BACKENDS),
        "environment": environment,
        "entries": [],
    }
    timeout = float(suite.get("timeout_seconds", 300))
    for entry in entries:
        params = dict((entry["quick"] if quick else entry.get("params")) or {})
        cells = []
        stopped: Dict[str, str] = {}
        rows = [(level, None) for level in suite["levels"]] if name == "speed" else [
            (suite["levels"][0], count) for count in clients
        ]
        for level, count in rows:
            for backend in BACKENDS:
                spec = {
                    "scenario": entry["scenario"],
                    "size": "small",
                    "overrides": dict(params, clients=count) if count is not None else params,
                    "level": level,
                    "backend": backend,
                    "seed": document["seed"],
                    "repetitions": document["repetitions"],
                    "warmups": document["warmups"],
                }
                if suite.get("warmup_overrides"):
                    spec["warmup_overrides"] = suite["warmup_overrides"]
                remaining = None if deadline is None else deadline - time.monotonic()
                if backend in stopped:
                    record = results.blank_record(spec, "skipped", stopped[backend])
                elif remaining is not None and remaining <= 0:
                    record = results.blank_record(spec, "skipped", "the time budget of the run was used up")
                else:
                    record = run_cell(spec, timeout if remaining is None else min(timeout, max(30.0, remaining)))
                    if name == "stress" and record["status"] != "ok":
                        stopped[backend] = f"not run: {count} clients did not pass"
                detail = record.get("error") or "; ".join(record.get("anomalies") or [])
                say(
                    f"{name} · {entry['id']} · {level if count is None else f'{count} clients'} · {backend}: "
                    f"{record['status']}" + (f" ({detail})" if detail else "")
                )
                cells.append(record)
        document["entries"].append({**entry, "params": params, "cells": cells})
    document["duration_seconds"] = round(time.monotonic() - started, 1)
    return document


def describe(cell: Dict[str, Any]) -> str:
    """The state of a cell in a few words."""
    status = cell["status"]
    if status == "ok":
        return "correct"
    detail = cell.get("error") or "; ".join(cell.get("anomalies") or []) or status
    if status == "failed":
        return f"wrong result: {detail}"
    if status == "skipped":
        return detail
    return f"{status}: {detail}"


def problems(document: Dict[str, Any]) -> List[str]:
    """Why a suite result is not complete. In the speed suite every cell must
    have run and ended right: a comparison with a side missing is not one. In
    the stress suite a level that fails is a result; only a backend that
    could not be measured at all is a problem."""
    name = document["suite"]
    found = []
    for entry in document["entries"]:
        for cell in entry["cells"]:
            bad = cell["status"] in NOT_MEASURED if name == "stress" else cell["status"] != "ok"
            if bad:
                group = group_of(cell, name)
                found.append(
                    f"{entry['id']} · {group if name == 'speed' else f'{group} clients'} · "
                    f"{cell['backend']}: {describe(cell)}"
                )
    return found


def rewrite_readme(readme: Path, block: str) -> bool:
    """Put the block between the two markers. Returns whether the file changed."""
    text = readme.read_text(encoding="utf-8")
    if text.count(BEGIN_MARKER) != 1 or text.count(END_MARKER) != 1:
        raise SuiteError(f"{readme} must hold {BEGIN_MARKER} and {END_MARKER} once each")
    head, rest = text.split(BEGIN_MARKER)
    _, tail = rest.split(END_MARKER)
    updated = f"{head}{BEGIN_MARKER}\n{block}\n{END_MARKER}{tail}"
    if updated == text:
        return False
    readme.write_text(updated, encoding="utf-8", newline="\n")
    return True
