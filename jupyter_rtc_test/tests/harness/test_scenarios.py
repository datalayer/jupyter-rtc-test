"""Every scenario plays on every in-process backend, and the trouble spots
give the verdicts we know.

The verdicts of the trouble spots are facts about the libraries and models as
they are today. When one changes, this test says so: update the table and the
documentation with it.
"""

import pytest

from jupyter_rtc_test.bench.backends import create_session
from jupyter_rtc_test.bench.runner import run_once
from jupyter_rtc_test.bench.scenarios import load_scenarios

SCENARIOS = load_scenarios()
CELLS = [(level, backend) for level in ("crdt", "notebook") for backend in ("yjs", "loro")]
PLAYS = [
    (name, level, backend)
    for name in sorted(SCENARIOS)
    for level, backend in CELLS
    if level in SCENARIOS[name].levels
]

# (scenario, level, backend) -> the expectations that do not hold.
KNOWN = {
    # Yjs has no move: two moves of one cell leave two copies.
    ("trouble-concurrent-move", "crdt", "yjs"): {"exact", "unique-cell-ids", "cell-count"},
    ("trouble-concurrent-move", "notebook", "yjs"): {"exact", "unique-cell-ids", "cell-count"},
    # The moved cell is a copy: what was typed in the original is lost.
    # `operations` is the check against what the clients issued: it finds the loss too.
    ("trouble-offline-move", "crdt", "yjs"): {"text-length", "operations"},
    ("trouble-offline-move", "notebook", "yjs"): {"text-length", "operations"},
    # Two documents built from the same file are two histories: merged, the
    # content is there twice. The Loro notebook reads one root of its tree,
    # so the notebook stays the file's (the other root stays in the document).
    ("trouble-reseed", "crdt", "yjs"): {"exact", "unique-cell-ids", "cell-count"},
    ("trouble-reseed", "crdt", "loro"): {"exact", "unique-cell-ids", "cell-count"},
    ("trouble-reseed", "notebook", "yjs"): {"exact", "unique-cell-ids", "cell-count"},
    # The same text set twice at the same time is inserted twice, in every backend.
    ("trouble-set-source", "crdt", "yjs"): {"exact"},
    ("trouble-set-source", "crdt", "loro"): {"exact"},
    ("trouble-set-source", "notebook", "yjs"): {"exact"},
    ("trouble-set-source", "notebook", "loro"): {"exact"},
    # The stress scenario that moves cells under the edits: on Yjs two moves
    # of one cell leave two copies, and what was typed or streamed into the
    # original while it was moved is lost.
    ("move-conflict", "notebook", "yjs"): {"unique-cell-ids", "operations"},
}
# Random concurrent moves on Yjs may or may not hit the same cell twice.
MAY_DUPLICATE = {("concurrent-cells", "crdt", "yjs"), ("concurrent-cells", "notebook", "yjs")}


def test_the_stress_scenarios_need_a_notebook_model():
    # Execution counts and metadata do not exist at the crdt level.
    assert {name for name in SCENARIOS if "crdt" not in SCENARIOS[name].levels} == {
        "structure-conflict", "move-conflict", "offline-churn", "burst-skew", "mixed-content", "long-history",
    }


@pytest.mark.parametrize("name,level,backend", PLAYS)
async def test_scenario(name, level, backend):
    scenario = SCENARIOS[name].resolve("small")
    verdict = await run_once(scenario, create_session(level, backend), seed=1)
    assert verdict["converged"], verdict["anomalies"]
    assert verdict["metrics"]["ops"] >= 0
    failed = {expectation for expectation, ok in verdict["expected"].items() if not ok}
    if (name, level, backend) in MAY_DUPLICATE:
        assert failed <= {"unique-cell-ids"}
    else:
        assert failed == KNOWN.get((name, level, backend), set()), verdict["anomalies"]
