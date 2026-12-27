"""Result sets: JSON lines under a results directory.

One line is one cell of a matrix: a scenario at a level, on a backend, with
its parameters, the verdicts, every metric as the median and spread of its
repetitions, and the environment it ran in.
"""

from __future__ import annotations

import gc
import json
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path
from statistics import median
from typing import Any, Dict, Iterable, List, Optional

SCHEMA = 1
DEFAULT_RESULTS_DIR = "results"

# The packages whose versions decide what a result means.
PACKAGES = (
    "pycrdt",
    "pycrdt-websocket",
    "pycrdt-store",
    "jupyter-ydoc",
    "jupyter-server-ydoc",
    "jupyter-collaboration",
    "jupyter-server",
    "jupyterlab",
    "loro",
    "loro-sync",
    "websockets",
    "jupyter-rtc-test",
)


def summarize(values: List[float]) -> Dict[str, Any]:
    """The median and spread of a metric over the repetitions."""
    return {"median": median(values), "min": min(values), "max": max(values), "values": values}


def _version(package: str) -> Optional[str]:
    try:
        return metadata.version(package)
    except metadata.PackageNotFoundError:
        return None


def _cpu_model() -> Optional[str]:
    try:
        with open("/proc/cpuinfo") as cpuinfo:
            for line in cpuinfo:
                if line.startswith("model name"):
                    return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or None


def _memory_limit() -> Optional[int]:
    """The memory limit of the control group this process runs in, if any."""
    try:
        with open("/proc/self/cgroup") as cgroup:
            path = cgroup.readline().strip().split("::", 1)[1]
        limit = Path("/sys/fs/cgroup" + path + "/memory.max").read_text().strip()
        return None if limit == "max" else int(limit)
    except (OSError, IndexError, ValueError):
        return None


def _git_revision() -> Optional[str]:
    root = Path(__file__).resolve().parent.parent.parent
    try:
        revision = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"], cwd=root, capture_output=True, text=True, timeout=5
        )
        dirty = subprocess.run(
            ["git", "status", "--porcelain"], cwd=root, capture_output=True, text=True, timeout=5
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if revision.returncode != 0:
        return None
    return revision.stdout.strip() + ("+dirty" if dirty.stdout.strip() else "")


def environment() -> Dict[str, Any]:
    """Where a result set was measured."""
    import psutil

    return {
        "runtime": "python",
        "python": platform.python_version(),
        "implementation": platform.python_implementation(),
        "platform": platform.platform(),
        "machine": platform.machine(),
        "cpu": _cpu_model(),
        "cpu_count": os.cpu_count(),
        "memory_bytes": psutil.virtual_memory().total,
        "memory_limit_bytes": _memory_limit(),
        "gc": {"enabled": gc.isenabled(), "threshold": list(gc.get_threshold())},
        "versions": {package: _version(package) for package in PACKAGES},
        "revision": _git_revision(),
    }


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def new_run_name() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def result_path(results_dir: str, name: str) -> Path:
    return Path(results_dir) / f"{name}.jsonl"


def append_record(path: Path, record: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a") as lines:
        lines.write(json.dumps(record, separators=(",", ":")) + "\n")


def read_records(path: Path) -> List[Dict[str, Any]]:
    records = []
    with open(path) as lines:
        for number, line in enumerate(lines, 1):
            if not line.strip():
                continue
            record = json.loads(line)
            if record.get("schema") != SCHEMA:
                raise ValueError(f"{path}:{number}: schema {record.get('schema')!r}, expected {SCHEMA}")
            records.append(record)
    return records


def list_result_sets(results_dir: str) -> List[Path]:
    """The result sets of a directory, newest first."""
    directory = Path(results_dir)
    if not directory.is_dir():
        return []
    return sorted(directory.glob("*.jsonl"), key=lambda path: path.stat().st_mtime, reverse=True)


def resolve_result_set(reference: str, results_dir: str) -> Path:
    """A result set from a path, a name in the results directory, or `latest`."""
    if reference == "latest":
        sets = list_result_sets(results_dir)
        if not sets:
            raise FileNotFoundError(f"No result set in {results_dir}")
        return sets[0]
    path = Path(reference)
    if path.is_file():
        return path
    named = result_path(results_dir, reference)
    if named.is_file():
        return named
    raise FileNotFoundError(f"No result set {reference!r} (looked in {results_dir})")


def params_label(params: Dict[str, Any]) -> str:
    return " ".join(f"{key}={value}" for key, value in sorted(params.items()))


def group_key(record: Dict[str, Any], without: Iterable[str] = ()) -> tuple:
    """What two records must share to be compared."""
    fields = {
        "runtime": record.get("runtime"),
        "scenario": record["scenario"],
        "level": record["level"],
        "backend": record["backend"],
        "params": params_label(record["params"]),
        "seed": record.get("seed"),
    }
    for name in without:
        fields.pop(name, None)
    return tuple(fields.items())


if __name__ == "__main__":
    json.dump(environment(), sys.stdout, indent=2)
