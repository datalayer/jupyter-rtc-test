"""Scenarios: declarative, seeded, the same for every backend and runtime.

A scenario is a JSON file in `jupyter_rtc_test/scenarios`:

- ``params``: its parameters and their default (small) values; ``sizes`` has
  named overrides (``medium``, ``large``);
- ``setup``: the cells every replica holds before anything is measured;
- ``phases``: the steps, each ``{"do": <step>, ...}``; a string value
  ``"$name"`` is replaced by the parameter of that name;
- ``expect``: what must hold at the end besides convergence.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

SCENARIOS_DIR = Path(__file__).parent.parent / "scenarios"

STEPS = (
    "type",
    "cells",
    "stream",
    "load",
    "offline",
    "online",
    "join",
    "leave",
    "churn",
    "set-source",
    "move-same",
    "reseed",
    "conflict",
    "slow",
)

# What a scenario may expect at the end, besides convergence:
# - exact: the content equals the oracle's (edits were issued one after the other);
# - text-length: every cell's source has the length the oracle's has (nothing typed was lost or doubled);
# - unique-cell-ids: no cell id appears twice;
# - cell-count: as many cells as the oracle has.
EXPECTATIONS = ("exact", "text-length", "unique-cell-ids", "cell-count")


class ScenarioError(ValueError):
    """A scenario file that does not follow the format."""


@dataclass
class Scenario:
    name: str
    title: str
    description: str
    levels: List[str]
    params: Dict[str, Any]
    sizes: Dict[str, Dict[str, Any]]
    setup: Dict[str, Any]
    phases: List[Dict[str, Any]]
    expect: List[str]
    trouble: Optional[str] = None
    overrides: Dict[str, Any] = field(default_factory=dict)

    def resolve(self, size: str = "small", overrides: Optional[Dict[str, Any]] = None) -> "Scenario":
        """The scenario with its parameters fixed and substituted."""
        params = dict(self.params)
        if size != "small":
            if size not in self.sizes:
                raise ScenarioError(f"Scenario {self.name!r} has no size {size!r}")
            params.update(self.sizes[size])
        for key, value in (overrides or {}).items():
            if key not in params:
                raise ScenarioError(f"Scenario {self.name!r} has no parameter {key!r}")
            params[key] = value
        if int(params.get("clients", 1)) < 1:
            raise ScenarioError("A scenario needs at least one client")
        return Scenario(
            name=self.name,
            title=self.title,
            description=self.description,
            levels=list(self.levels),
            params=params,
            sizes={},
            setup=_substitute(self.setup, params, self.name),
            phases=_substitute(self.phases, params, self.name),
            expect=list(self.expect),
            trouble=self.trouble,
        )


def _substitute(value: Any, params: Dict[str, Any], name: str) -> Any:
    if isinstance(value, str) and value.startswith("$"):
        key = value[1:]
        if key not in params:
            raise ScenarioError(f"Scenario {name!r} refers to unknown parameter {value!r}")
        return params[key]
    if isinstance(value, dict):
        return {k: _substitute(v, params, name) for k, v in value.items()}
    if isinstance(value, list):
        return [_substitute(v, params, name) for v in value]
    return value


def parse_scenario(data: Dict[str, Any]) -> Scenario:
    try:
        scenario = Scenario(
            name=data["name"],
            title=data["title"],
            description=data["description"],
            levels=list(data["levels"]),
            params=dict(data["params"]),
            sizes=dict(data.get("sizes") or {}),
            setup=dict(data["setup"]),
            phases=list(data["phases"]),
            expect=list(data["expect"]),
            trouble=data.get("trouble"),
        )
    except KeyError as error:
        raise ScenarioError(f"Scenario without {error}") from None
    for phase in scenario.phases:
        if phase.get("do") not in STEPS:
            raise ScenarioError(f"Scenario {scenario.name!r}: unknown step {phase.get('do')!r}")
    for expectation in scenario.expect:
        if expectation not in EXPECTATIONS:
            raise ScenarioError(f"Scenario {scenario.name!r}: unknown expectation {expectation!r}")
    return scenario


def load_scenarios(directory: Path = SCENARIOS_DIR) -> Dict[str, Scenario]:
    scenarios = {}
    for path in sorted(directory.glob("*.json")):
        scenario = parse_scenario(json.loads(path.read_text(encoding="utf-8")))
        if scenario.name != path.stem:
            raise ScenarioError(f"{path.name} holds scenario {scenario.name!r}")
        scenarios[scenario.name] = scenario
    return scenarios


def get_scenario(name: str) -> Scenario:
    scenarios = load_scenarios()
    if name not in scenarios:
        raise ScenarioError(f"No scenario {name!r}; there are: {', '.join(scenarios)}")
    return scenarios[name]
