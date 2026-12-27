"""Runs one cell of a matrix: a scenario at a level on a backend, warmed up
and repeated. As a script it runs in its own process (so that memory and the
garbage collector start clean) and prints the record as one JSON line."""

from __future__ import annotations

import asyncio
import json
import sys
from typing import Any, Dict, List

from . import results
from .backends import BackendUnavailable, Unsupported, create_session
from .backends.base import NotConverged
from .runner import run_once
from .scenarios import get_scenario


def _allow_many_sockets() -> None:
    """Raise the limit of open files to what the system allows: a stress
    level holds two sockets per client, and macOS starts at 256."""
    try:
        import resource
    except ImportError:  # Windows has no such limit
        return
    try:
        soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
        wanted = 4096 if hard == resource.RLIM_INFINITY else min(4096, hard)
        if soft < wanted:
            resource.setrlimit(resource.RLIMIT_NOFILE, (wanted, hard))
    except (OSError, ValueError):
        pass


async def _repeat(spec: Dict[str, Any]) -> Dict[str, Any]:
    scenario = get_scenario(spec["scenario"]).resolve(spec.get("size", "small"), spec.get("overrides"))
    level, backend, seed = spec["level"], spec["backend"], int(spec["seed"])
    record: Dict[str, Any] = {
        "schema": results.SCHEMA,
        "runtime": "python",
        "scenario": scenario.name,
        "title": scenario.title,
        "trouble": scenario.trouble,
        "level": level,
        "backend": backend,
        "size": spec.get("size", "small"),
        "params": scenario.params,
        "seed": seed,
        "repetitions": int(spec["repetitions"]),
        "warmups": int(spec["warmups"]),
        "started_at": results.now(),
        "status": "ok",
        "converged": None,
        "expected": {},
        "anomalies": [],
        "difference": None,
        "error": None,
        "metrics": {},
    }
    if level not in scenario.levels:
        record["status"] = "unsupported"
        record["error"] = f"Scenario {scenario.name} is not defined at the {level} level"
        return record
    # A warm-up may run a lighter variant (a stress level warms up with few
    # clients): what it excludes is the first use of the code, not the load.
    warmup = scenario
    if spec.get("warmup_overrides"):
        warmup = get_scenario(spec["scenario"]).resolve(
            spec.get("size", "small"), {**(spec.get("overrides") or {}), **spec["warmup_overrides"]}
        )
    try:
        for _ in range(record["warmups"]):
            await run_once(warmup, create_session(level, backend), seed)
        runs: List[Dict[str, Any]] = []
        for _ in range(record["repetitions"]):
            runs.append(await run_once(scenario, create_session(level, backend), seed))
    except BackendUnavailable as error:
        record["status"] = "unavailable"
        record["error"] = str(error)
        return record
    except Unsupported as error:
        record["status"] = "unsupported"
        record["error"] = str(error)
        return record
    except NotConverged as error:
        record["status"] = "diverged"
        record["converged"] = False
        record["anomalies"] = ["replicas differ"]
        record["error"] = str(error)
        return record
    except BaseException as error:  # loro raises bare BaseException
        if isinstance(error, (KeyboardInterrupt, SystemExit, asyncio.CancelledError)):
            raise
        record["status"] = "error"
        record["error"] = f"{type(error).__name__}: {error}"
        return record

    record["converged"] = all(run["converged"] for run in runs)
    record["expected"] = {
        name: all(run["expected"][name] for run in runs) for name in runs[0]["expected"]
    }
    anomalies: List[str] = []
    for run in runs:
        for anomaly in run["anomalies"]:
            if anomaly not in anomalies:
                anomalies.append(anomaly)
    record["anomalies"] = anomalies
    record["cells"] = runs[0]["cells"]
    if not record["converged"]:
        record["status"] = "diverged"
    elif not all(run["ok"] for run in runs):
        record["status"] = "wrong-value"
        record["difference"] = next(run["difference"] for run in runs if run["difference"])
    names = runs[0]["metrics"].keys()
    record["metrics"] = {
        name: results.summarize([run["metrics"][name] for run in runs]) for name in names
    }
    record["metrics"]["rss_peak_bytes"] = results.summarize([results.peak_rss_bytes()])
    return record


def run_cell(spec: Dict[str, Any]) -> Dict[str, Any]:
    return asyncio.run(_repeat(spec))


def main() -> None:
    spec = json.loads(sys.argv[1])
    _allow_many_sockets()
    record = run_cell(spec)
    sys.stdout.write(json.dumps(record, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
