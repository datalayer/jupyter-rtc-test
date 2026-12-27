"""The comparison suite: a fixed list of measurements, on Yjs and on Loro.

`suite.json` says what is measured: for each entry a scenario, its parameters
and the metrics to show. `run_suite` plays every entry at every level on both
backends and returns one JSON document; `render_block` turns that document
into the results section of the README, and `rewrite_readme` puts it between
the two markers.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

from . import results
from .backends import BACKENDS, LEVELS
from .compare import DEFAULT_THRESHOLD, judge
from .metrics import METRICS, format_value
from .scenarios import get_scenario

SUITE_PATH = Path(__file__).resolve().parent.parent / "suite.json"
SUITE_SCHEMA = 1

BEGIN_MARKER = "<!-- BENCHMARK:BEGIN -->"
END_MARKER = "<!-- BENCHMARK:END -->"

LEVEL_TITLES = {
    "crdt": "CRDT library",
    "notebook": "Notebook model",
    "wire": "Room server, websockets",
    "jupyter": "Jupyter server",
}


class SuiteError(ValueError):
    """The suite definition or a suite result is not usable."""


def load_suite(path: Path = SUITE_PATH) -> Dict[str, Any]:
    suite = json.loads(Path(path).read_text())
    seen = set()
    for entry in suite["entries"]:
        if entry["id"] in seen:
            raise SuiteError(f"Suite entry {entry['id']!r} is there twice")
        seen.add(entry["id"])
        get_scenario(entry["scenario"]).resolve("small", entry.get("params"))
        for metric in entry["metrics"]:
            if metric not in METRICS:
                raise SuiteError(f"Suite entry {entry['id']!r}: no metric {metric!r}")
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


def run_suite(
    run_cell: Callable[[Dict[str, Any]], Dict[str, Any]],
    levels: Optional[List[str]] = None,
    only: Optional[List[str]] = None,
    repetitions: Optional[int] = None,
    note: Optional[str] = None,
    say: Callable[[str], None] = lambda text: None,
) -> Dict[str, Any]:
    """Run the suite. `run_cell` plays one cell of the matrix (a spec) and
    returns its record."""
    suite = load_suite()
    levels = levels or suite["levels"]
    entries = suite["entries"]
    if only:
        known = {entry["id"] for entry in entries}
        for name in only:
            if name not in known:
                raise SuiteError(f"No suite entry {name!r}; there are: {', '.join(sorted(known))}")
        entries = [entry for entry in entries if entry["id"] in only]
    environment = results.environment()
    document: Dict[str, Any] = {
        "schema": SUITE_SCHEMA,
        "kind": "suite",
        "generated_at": results.now(),
        "commit": _commit(environment),
        "runner": _runner(),
        "note": note,
        "seed": suite["seed"],
        "repetitions": repetitions or suite["repetitions"],
        "warmups": suite["warmups"],
        "levels": levels,
        "backends": list(BACKENDS),
        "environment": environment,
        "entries": [],
    }
    for entry in entries:
        cells = []
        for level in levels:
            for backend in BACKENDS:
                spec = {
                    "scenario": entry["scenario"],
                    "size": "small",
                    "overrides": entry.get("params") or {},
                    "level": level,
                    "backend": backend,
                    "seed": document["seed"],
                    "repetitions": document["repetitions"],
                    "warmups": document["warmups"],
                }
                record = run_cell(spec)
                detail = record.get("error") or "; ".join(record.get("anomalies") or [])
                say(
                    f"{entry['id']} · {level} · {backend}: {record['status']}"
                    + (f" ({detail})" if detail else "")
                )
                cells.append(record)
        document["entries"].append({**entry, "cells": cells})
    return document


def problems(document: Dict[str, Any]) -> List[str]:
    """Why a suite result must not be published: a cell that did not run, or
    whose result is wrong. A comparison with a side missing is not one."""
    found = []
    for entry in document["entries"]:
        for cell in entry["cells"]:
            if cell["status"] != "ok":
                detail = cell.get("error") or "; ".join(cell.get("anomalies") or [])
                found.append(
                    f"{entry['id']} · {cell['level']} · {cell['backend']}: {cell['status']}"
                    + (f" ({detail})" if detail else "")
                )
    return found


def _value(cell: Optional[Dict[str, Any]], metric: str) -> Optional[Dict[str, Any]]:
    if cell is None:
        return None
    return cell["metrics"].get(metric)


def _pair(yjs: Optional[Dict[str, Any]], loro: Optional[Dict[str, Any]], metric: str, threshold: float) -> str:
    """`yjs / loro` for one metric at one level; the better one is bold when
    the difference is larger than the noise."""
    definition = METRICS[metric]
    if yjs is None or loro is None:
        return "–"
    left = format_value(yjs["median"], definition.unit)
    right = format_value(loro["median"], definition.unit)
    _, verdict = judge(yjs, loro, definition.better, threshold)
    if verdict == "better":
        right = f"**{right}**"
    elif verdict == "worse":
        left = f"**{left}**"
    return f"{left} / {right}"


def render_block(document: Dict[str, Any], threshold: float = DEFAULT_THRESHOLD) -> str:
    """The results section of the README, as Markdown."""
    if document.get("kind") != "suite" or document.get("schema") != SUITE_SCHEMA:
        raise SuiteError("Not a suite result of this version")
    environment = document["environment"]
    versions = environment["versions"]
    levels = document["levels"]
    lines = [
        f"Measured on {document['generated_at'][:10]}, commit `{document['commit'] or 'unknown'}`, "
        f"{document['runner']}"
        + (f" ({document['note']})" if document.get("note") else "")
        + ".",
        "",
        f"- Machine: {environment['cpu']}, {environment['cpu_count']} CPUs, {environment['platform']}"
        + (
            f", memory cap {environment['memory_limit_bytes'] / 2**30:.1f} GiB"
            if environment.get("memory_limit_bytes")
            else ""
        ),
        f"- Python {environment['python']}; "
        + ", ".join(
            f"{package} {versions[package]}"
            for package in ("pycrdt", "pycrdt-websocket", "jupyter-ydoc", "loro", "loro-sync")
            if versions.get(package)
        ),
        f"- Seed {document['seed']}, {document['warmups']} warm-up, {document['repetitions']} repetitions; "
        "every figure is the median of the repetitions.",
        "",
        "Each cell reads **Yjs / Loro**. The better of the two is in bold when the difference is larger than "
        f"{threshold:.0%} and the two spreads do not overlap; no bold means the run cannot tell them apart.",
    ]
    for entry in document["entries"]:
        lines += ["", f"**{entry['title']}**", ""]
        if entry.get("note"):
            lines += [entry["note"], ""]
        lines.append("| | " + " | ".join(LEVEL_TITLES[level] for level in levels) + " |")
        lines.append("|---|" + "---|" * len(levels))
        cells = {(cell["level"], cell["backend"]): cell for cell in entry["cells"]}
        for metric in entry["metrics"]:
            row = [
                _pair(_value(cells.get((level, "yjs")), metric), _value(cells.get((level, "loro")), metric), metric, threshold)
                for level in levels
            ]
            if all(value == "–" for value in row):
                continue
            lines.append(f"| {METRICS[metric].label} | " + " | ".join(row) + " |")
    return "\n".join(lines)


def rewrite_readme(readme: Path, block: str) -> bool:
    """Put the block between the two markers. Returns whether the file changed."""
    text = readme.read_text()
    if text.count(BEGIN_MARKER) != 1 or text.count(END_MARKER) != 1:
        raise SuiteError(f"{readme} must hold {BEGIN_MARKER} and {END_MARKER} once each")
    head, rest = text.split(BEGIN_MARKER)
    _, tail = rest.split(END_MARKER)
    updated = f"{head}{BEGIN_MARKER}\n{block}\n{END_MARKER}{tail}"
    if updated == text:
        return False
    readme.write_text(updated)
    return True


def numbers_changed(readme: Path, block: str) -> bool:
    """Whether the block's figures differ from the README's, the first line
    (date, commit, runner) left aside."""
    text = readme.read_text()
    if BEGIN_MARKER not in text or END_MARKER not in text:
        return True
    current = text.split(BEGIN_MARKER)[1].split(END_MARKER)[0].strip().splitlines()[1:]
    return current != block.strip().splitlines()[1:]
