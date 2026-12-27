"""Result sets: JSON lines under a results directory.

One line is one cell of a matrix: a scenario at a level, on a backend, with
its parameters, the verdicts, every metric as the median and spread of its
repetitions, and the environment it ran in.
"""

from __future__ import annotations

import gc
import json
import logging
import math
import os
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path
from statistics import median
from typing import Any, Dict, Iterable, List, Optional

SCHEMA = 2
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
    "nbmodel",
    "websockets",
    "jupyter-rtc-test",
)


def summarize(values: List[float]) -> Dict[str, Any]:
    """The median, the 95th percentile (nearest rank: the slowest repetition
    when there are fewer than 20) and the spread of a metric over the
    repetitions."""
    ordered = sorted(values)
    rank = max(1, math.ceil(0.95 * len(ordered) - 1e-9))
    return {
        "median": median(values),
        "p95": ordered[rank - 1],
        "min": ordered[0],
        "max": ordered[-1],
        "values": values,
    }


def _version(package: str) -> Optional[str]:
    try:
        return metadata.version(package)
    except metadata.PackageNotFoundError:
        return None


def _output(command: List[str]) -> Optional[str]:
    """The first line a command prints, or None when it cannot run."""
    try:
        done = subprocess.run(
            command, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=10
        )
    except (OSError, subprocess.SubprocessError):
        return None
    lines = done.stdout.strip().splitlines()
    return lines[0].strip() if done.returncode == 0 and lines else None


def _cpu_model() -> Optional[str]:
    if sys.platform.startswith("linux"):
        try:
            with open("/proc/cpuinfo", encoding="utf-8") as cpuinfo:
                for line in cpuinfo:
                    if line.startswith("model name"):
                        return line.split(":", 1)[1].strip()
        except OSError:
            pass
    elif sys.platform == "darwin":
        name = _output(["sysctl", "-n", "machdep.cpu.brand_string"])
        if name:
            return name
    elif sys.platform == "win32":
        try:
            import winreg

            with winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\CentralProcessor\0"
            ) as key:
                return str(winreg.QueryValueEx(key, "ProcessorNameString")[0]).strip()
        except OSError:
            pass
    return platform.processor() or platform.machine() or None


def _node_version() -> Optional[str]:
    """The Node.js on the path, if any. The suites run in Python; `npm run
    bench:node` is what runs in Node."""
    node = shutil.which("node")
    version = _output([node, "--version"]) if node else None
    return version.lstrip("v") if version else None


def peak_rss_bytes() -> int:
    """Peak resident memory of this process."""
    if sys.platform == "win32":
        import psutil

        return int(psutil.Process().memory_info().peak_wset)
    import resource

    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return peak if sys.platform == "darwin" else peak * 1024


def _memory_limit() -> Optional[int]:
    """The memory limit of the control group this process runs in, if any."""
    try:
        with open("/proc/self/cgroup", encoding="utf-8") as cgroup:
            path = cgroup.readline().strip().split("::", 1)[1]
        limit = Path("/sys/fs/cgroup" + path + "/memory.max").read_text(encoding="utf-8").strip()
        return None if limit == "max" else int(limit)
    except (OSError, IndexError, ValueError):
        return None


def _git_revision() -> Optional[str]:
    root = Path(__file__).resolve().parent.parent.parent
    try:
        revision = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"], cwd=root, capture_output=True, text=True, timeout=10
        )
        dirty = subprocess.run(
            ["git", "status", "--porcelain"], cwd=root, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=10,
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
        "system": platform.system(),
        "machine": platform.machine(),
        "node": _node_version(),
        "cpu": _cpu_model(),
        "cpu_count": os.cpu_count(),
        "memory_bytes": psutil.virtual_memory().total,
        "memory_limit_bytes": _memory_limit(),
        "gc": {"enabled": gc.isenabled(), "threshold": list(gc.get_threshold())},
        "versions": {package: _version(package) for package in PACKAGES},
        "revision": _git_revision(),
    }


def blank_record(spec: Dict[str, Any], status: str, error: str) -> Dict[str, Any]:
    """The record of a cell that gave no measurement: it could not run, ran
    out of time, or was skipped."""
    return {
        "schema": SCHEMA,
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
        "started_at": now(),
        "status": status,
        "converged": None,
        "expected": {},
        "anomalies": [],
        "difference": None,
        "error": error,
        "metrics": {},
    }


# The statuses of a record:
# - ok: every replica and the server ended equal, on the expected value;
# - diverged: the replicas did not end equal (or never agreed in time);
# - wrong-value: they ended equal, on another value than the operations
#   define; `difference` says how;
# - timeout: the cell took longer than it may;
# - error: it raised; unavailable, unsupported, skipped: it did not run.
FAILURES = ("diverged", "wrong-value", "timeout", "error")

logger = logging.getLogger(__name__)


def state(record: Dict[str, Any]) -> str:
    """The outcome of a record in a few words."""
    status = record["status"]
    if status == "ok":
        return "correct"
    if status == "wrong-value":
        return f"converged to another value: {record.get('difference')}"
    if status == "diverged":
        # Measured against one replica, the value means nothing: only that they differ.
        return "did not converge: " + (record.get("error") or "replicas differ")
    if status in ("timeout", "skipped"):
        return str(record.get("error"))
    return f"{status}: {record.get('error')}"


def log_failure(record: Dict[str, Any]) -> None:
    """One error line for a cell that did not end correct."""
    if record["status"] in FAILURES:
        clients = (record.get("params") or {}).get("clients")
        logger.error(
            "%s · %s · %s%s: %s",
            record["scenario"],
            record["level"],
            record["backend"],
            f" · {clients} clients" if clients is not None else "",
            state(record),
        )


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def new_run_name() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def result_path(results_dir: str, name: str) -> Path:
    return Path(results_dir) / f"{name}.jsonl"


def append_record(path: Path, record: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as lines:
        lines.write(json.dumps(record, separators=(",", ":")) + "\n")


def read_records(path: Path) -> List[Dict[str, Any]]:
    records = []
    with open(path, encoding="utf-8") as lines:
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
