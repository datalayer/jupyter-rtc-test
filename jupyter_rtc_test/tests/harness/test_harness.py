"""The harness itself: the seeded generator, the scenario format, the runner's
verdicts, result sets, comparisons and the command line."""

import json

import pytest

from jupyter_rtc_test.bench import cli, compare, results
from jupyter_rtc_test.bench.backends import create_session
from jupyter_rtc_test.bench.metrics import HEADLINE, METRICS, format_value
from jupyter_rtc_test.bench.model import Oracle, generate_cells, make_cell
from jupyter_rtc_test.bench.rng import Rng, stream_seed
from jupyter_rtc_test.bench.backends.base import Unsupported
from jupyter_rtc_test.bench.runner import Run, percentile, run_once
from jupyter_rtc_test.bench.scenarios import (
    ScenarioError,
    get_scenario,
    load_scenarios,
    parse_scenario,
)
from jupyter_rtc_test.bench.worker import run_cell


def test_rng_is_mulberry32():
    # The same vector is asserted in src/__tests__/harness/rng.spec.ts.
    rng = Rng(1)
    assert [rng.u32() for _ in range(4)] == [2693262067, 11749833, 2265367787, 4213581821]
    assert Rng(7).text(12) == Rng(7).text(12)
    assert stream_seed(1, 0) == 2654435762
    assert stream_seed(1, 3) != stream_seed(1, 4)
    assert all(0 <= Rng(seed).below(10) < 10 for seed in range(50))


def test_percentile_is_nearest_rank():
    values = list(range(1, 101))
    assert percentile(values, 0.50) == 50
    assert percentile(values, 0.95) == 95
    assert percentile(values, 0.99) == 99
    assert percentile([7], 0.99) == 7
    assert percentile([], 0.5) == 0


def test_oracle_applies_edits():
    oracle = Oracle()
    oracle.load([make_cell("a", "abc"), make_cell("b", "")])
    oracle.insert_text(0, 1, "X")
    oracle.delete_text(0, 0, 1)
    oracle.move_cell(0, 1)
    oracle.append_output(0, "o1")
    oracle.append_output(0, "o2")
    assert oracle.to_json() == {
        "cells": [make_cell("b", "", ["o1o2"]), make_cell("a", "Xbc")]
    }


def test_generated_cells_are_seeded():
    assert generate_cells(Rng(3), 4, 10, 1, 5) == generate_cells(Rng(3), 4, 10, 1, 5)
    assert generate_cells(Rng(3), 4, 10) != generate_cells(Rng(4), 4, 10)


def test_scenarios_load_and_resolve():
    scenarios = load_scenarios()
    assert {"sequential-typing", "concurrent-typing", "late-joiner", "real-session"} <= set(scenarios)
    for scenario in scenarios.values():
        for size in ["small", *scenario.sizes]:
            resolved = scenario.resolve(size)
            assert "$" not in json.dumps([resolved.setup, resolved.phases])
    resolved = get_scenario("concurrent-typing").resolve("small", {"clients": 7})
    assert resolved.params["clients"] == 7
    assert resolved.phases[0]["ops"] == resolved.params["ops"]


def test_scenario_format_fails_fast():
    base = {
        "name": "x", "title": "X", "description": "", "levels": ["crdt"],
        "params": {"clients": 1}, "setup": {"cells": 1}, "phases": [], "expect": [],
    }
    with pytest.raises(ScenarioError):
        parse_scenario({**base, "phases": [{"do": "dance"}]})
    with pytest.raises(ScenarioError):
        parse_scenario({**base, "expect": ["magic"]})
    with pytest.raises(ScenarioError):
        parse_scenario({**base, "phases": [{"do": "type", "ops": "$nope"}]}).resolve()
    with pytest.raises(ScenarioError):
        parse_scenario(base).resolve("small", {"unknown": 1})
    with pytest.raises(ScenarioError):
        parse_scenario(base).resolve("huge")
    with pytest.raises(ScenarioError):
        get_scenario("no-such-scenario")


@pytest.mark.parametrize("backend", ["yjs", "loro"])
async def test_a_run_is_reproducible(backend):
    scenario = get_scenario("concurrent-typing").resolve("small", {"ops": 20})
    first = await run_once(scenario, create_session("crdt", backend), seed=5)
    second = await run_once(scenario, create_session("crdt", backend), seed=5)
    assert first["ok"] and second["ok"]
    assert first["metrics"]["ops"] == 80
    for name in ("update_bytes", "fanout_bytes", "snapshot_bytes", "content_bytes"):
        assert first["metrics"][name] == second["metrics"][name], name
    other = await run_once(scenario, create_session("crdt", backend), seed=6)
    assert other["metrics"]["update_bytes"] > 0


def test_judge_needs_a_gap_and_a_threshold():
    def summary(*values):
        return results.summarize(list(values))

    assert compare.judge(summary(10, 11, 12), summary(20, 21, 22), "lower", 0.1)[1] == "worse"
    assert compare.judge(summary(20, 21, 22), summary(10, 11, 12), "lower", 0.1)[1] == "better"
    assert compare.judge(summary(10, 11, 12), summary(20, 21, 22), "higher", 0.1)[1] == "better"
    # Overlapping spreads: not a difference, whatever the medians say.
    assert compare.judge(summary(10, 11, 30), summary(20, 21, 22), "lower", 0.1)[1] == "noise"
    # Apart but under the threshold.
    assert compare.judge(summary(100, 100, 100), summary(105, 105, 105), "lower", 0.1)[1] == "noise"
    assert compare.judge(summary(5, 5), summary(5, 5), "lower", 0.1)[1] == "same"
    assert compare.judge(summary(1), summary(2), None, 0.1)[1] == "fact"


def test_metric_tables_agree():
    assert set(HEADLINE) <= set(METRICS)
    assert format_value(1500, "ns") == "1.5 µs"
    assert format_value(2048, "bytes") == "2 KiB"


def test_run_cell_records_a_matrix_cell():
    record = run_cell(
        {
            "scenario": "sequential-typing", "size": "small", "overrides": {"ops": 20},
            "level": "crdt", "backend": "loro", "seed": 1, "repetitions": 2, "warmups": 0,
        }
    )
    assert record["status"] == "ok" and record["converged"] is True
    assert record["expected"] == {"exact": True, "unique-cell-ids": True, "operations": True}
    assert len(record["metrics"]["op_p50_ns"]["values"]) == 2
    assert set(record["metrics"]) <= set(METRICS)
    assert record["metrics"]["rss_peak_bytes"]["median"] > 0


def test_run_cell_reports_what_cannot_run():
    spec = {
        "scenario": "trouble-reseed", "size": "small", "overrides": {},
        "level": "jupyter", "backend": "yjs", "seed": 1, "repetitions": 1, "warmups": 0,
    }
    assert run_cell(spec)["status"] == "unsupported"
    assert run_cell({**spec, "scenario": "sequential-typing", "backend": "loro"})["status"] == "unavailable"


def test_cli_run_report_compare(tmp_path, capsys):
    common = [
        "--scenario", "sequential-typing,trouble-concurrent-move", "--level", "crdt",
        "--param", "cells=8", "--repetitions", "2", "--warmups", "0", "--no-isolate",
        "--results-dir", str(tmp_path), "--quiet",
    ]
    # The trouble spot fails on Yjs, so the run exits 1.
    assert cli.main(["run", *common, "--name", "one"]) == 1
    assert cli.main(["run", *common, "--name", "two"]) == 1
    with pytest.raises(SystemExit):
        cli.main(["run", *common, "--name", "two"])
    capsys.readouterr()

    records = results.read_records(tmp_path / "one.jsonl")
    assert [(r["scenario"], r["backend"], r["status"]) for r in records] == [
        ("sequential-typing", "yjs", "ok"),
        ("sequential-typing", "loro", "ok"),
        ("trouble-concurrent-move", "yjs", "wrong-value"),
        ("trouble-concurrent-move", "loro", "ok"),
    ]
    assert records[0]["environment"]["versions"]["pycrdt"]
    assert records[0]["run"] == "one"

    assert cli.main(["report", "one", "--results-dir", str(tmp_path)]) == 0
    report = capsys.readouterr().out
    assert "sequential-typing · crdt" in report and "loro/yjs" in report
    assert "FAILED: " in report and "duplicated cell ids" in report

    assert cli.main(["compare", "one", "two", "--results-dir", str(tmp_path)]) == 0
    assert "regression" in capsys.readouterr().out
    assert cli.main(["list", "--results-dir", str(tmp_path)]) == 0
    assert "trouble-reseed" in capsys.readouterr().out


def test_compare_flags_a_regression():
    def record(median, status="ok"):
        return {
            "schema": 2, "runtime": "python", "scenario": "s", "level": "crdt", "backend": "yjs",
            "params": {"clients": 2}, "seed": 1, "status": status, "anomalies": ["x"], "error": None,
            "metrics": {"op_p50_ns": results.summarize([median, median + 1, median + 2])},
        }

    pairs = compare.pair_sets([record(100)], [record(200)])
    text, flagged = compare.render_pairs(pairs, "before", "after", regressions=True)
    assert flagged == 1 and "REGRESSION" in text
    text, flagged = compare.render_pairs(
        compare.pair_sets([record(200)], [record(100)]), "before", "after", regressions=True
    )
    assert flagged == 0 and "improvement" in text
    _, flagged = compare.render_pairs(
        compare.pair_sets([record(100)], [record(100, "wrong-value")]), "before", "after", regressions=True
    )
    assert flagged == 1


# -- the comparison suite


@pytest.mark.parametrize("name", ["speed", "stress"])
def test_the_suites_name_scenarios_parameters_and_metrics_that_exist(name):
    from jupyter_rtc_test.bench.suite import load_suite

    suite = load_suite(name)
    assert suite["levels"] == (["crdt", "notebook", "wire"] if name == "speed" else ["wire"])
    assert len(suite["entries"]) == len({entry["id"] for entry in suite["entries"]})
    assert all(entry["headline"] for entry in suite["entries"])


def test_summarize_keeps_the_median_the_p95_and_the_spread():
    assert results.summarize([5, 1, 3]) == {"median": 3, "p95": 5, "min": 1, "max": 5, "values": [5, 1, 3]}
    assert results.summarize(list(range(1, 101)))["p95"] == 95


@pytest.mark.parametrize("level", ["crdt", "notebook"])
@pytest.mark.parametrize("backend", ["yjs", "loro"])
async def test_coalesced_typing_travels_as_one_update_per_batch(level, backend):
    scenario = get_scenario("sequential-typing").resolve("small", {"ops": 60, "batch": 20, "round": 20})
    verdict = await run_once(scenario, create_session(level, backend), seed=1)
    assert verdict["ok"], verdict["anomalies"]
    assert verdict["metrics"]["ops"] == 60
    assert verdict["metrics"]["update_messages"] == 3


@pytest.mark.parametrize("weights,cells", [
    ({"insert": 1, "delete": 0, "move": 0}, 90),
    ({"insert": 0, "delete": 1, "move": 0}, 10),
    ({"insert": 0, "delete": 0, "move": 1}, 50),
])
async def test_cell_operations_can_be_one_operation_alone(weights, cells):
    scenario = get_scenario("cell-operations").resolve("small", {"ops": 40, "cells": 50, **weights})
    verdict = await run_once(scenario, create_session("notebook", "loro"), seed=1)
    assert verdict["ok"], verdict["anomalies"]
    assert verdict["cells"] == cells


@pytest.mark.parametrize("level", ["crdt", "notebook"])
@pytest.mark.parametrize("backend", ["yjs", "loro"])
async def test_a_batch_travels_as_one_update(level, backend):
    session = create_session(level, backend)
    await session.start(2, [make_cell("a", "alpha")])
    try:
        writer = session.replicas[0]
        session.wire.reset()
        with writer.batch():
            for chunk in ("one ", "two ", "three"):
                writer.append_output(0, chunk)
        await session.settle()
        assert session.wire.up_messages == 1
        assert session.replicas[1].to_json()["cells"][0]["outputs"] == ["one two three"]
    finally:
        await session.stop()


# -- the stress scenarios: who plays, the steps, what a session can do


def test_one_client_in_so_many_is_a_selector():
    session = create_session("notebook", "loro")
    session.replicas = [None] * 7
    run = Run(get_scenario("offline-churn").resolve("small", {"clients": 7}), session, seed=1)
    assert run.who({"every": 3, "from": 1}) == [1, 4]
    assert run.who({"every": 10, "from": 0}) == [0]
    run.left.add(0)
    assert run.who({"every": 3, "from": 2}) == [3, 6]
    with pytest.raises(ValueError):
        run.who({"each": 3})


@pytest.mark.parametrize("backend", ["yjs", "loro"])
async def test_a_slow_consumer_is_behind_until_it_reads_again(backend):
    session = create_session("notebook", backend)
    await session.start(3, [make_cell("a", "alpha")])
    try:
        session.slow(2, 0.03)
        assert session.lagging == {2}
        session.replicas[0].insert_text(0, 5, "!")
        session.replicas[2].insert_text(0, 0, "?")
        await session.settle()
        # It sends as the others do, and has not read what they sent.
        assert session.replicas[1].to_json()["cells"][0]["source"] == "?alpha!"
        assert session.replicas[2].to_json()["cells"][0]["source"] == "?alpha"
        session.slow(2, 0)
        await session.settle()
        assert session.lagging == set()
        assert session.replicas[2].to_json() == session.replicas[1].to_json() == session.hub_content()
    finally:
        await session.stop()


@pytest.mark.parametrize("backend", ["yjs", "loro"])
async def test_execution_counts_and_metadata_travel_and_show_only_once_set(backend):
    session = create_session("notebook", backend)
    await session.start(2, [make_cell("a", "alpha"), make_cell("b", "beta")])
    try:
        assert session.replicas[1].to_json() == {"cells": [make_cell("a", "alpha"), make_cell("b", "beta")]}
        session.replicas[0].set_execution_count(1, 7)
        session.replicas[0].set_metadata(1, "tag", "x")
        await session.settle()
        assert session.replicas[1].to_json()["cells"] == [
            make_cell("a", "alpha"),
            {**make_cell("b", "beta"), "execution_count": 7, "metadata": {"tag": "x"}},
        ]
        assert session.replicas[1].cell_ids() == ["a", "b"]
    finally:
        await session.stop()
    with pytest.raises(Unsupported):
        crdt = create_session("crdt", backend)
        await crdt.start(1, [make_cell("a", "alpha")])
        crdt.replicas[0].set_metadata(0, "tag", "x")


async def test_a_correction_deletes_what_the_client_has_just_typed_and_the_ledger_knows():
    scenario = get_scenario("long-history").resolve("small", {"ops": 40, "clients": 3})
    verdict = await run_once(scenario, create_session("notebook", "yjs"), seed=1)
    assert verdict["ok"], verdict["anomalies"]
    # 20 rounds; the two delivery figures are the first and the last tenth of them.
    assert verdict["metrics"]["rounds"] == 20
    assert verdict["metrics"]["round_first_ns"] > 0 and verdict["metrics"]["round_last_ns"] > 0
    # Half of what was typed lost a character: the notebook is smaller than without corrections.
    plain = get_scenario("long-history").resolve("small", {"ops": 40, "clients": 3})
    plain.phases[0]["correct"] = 0
    whole = await run_once(plain, create_session("notebook", "yjs"), seed=1)
    assert whole["ok"], whole["anomalies"]
    assert 0 < whole["metrics"]["content_bytes"] - verdict["metrics"]["content_bytes"] < 3 * 40


async def test_the_clients_that_went_offline_come_back_together():
    scenario = get_scenario("offline-churn").resolve("small", {"clients": 7})
    verdict = await run_once(scenario, create_session("notebook", "loro"), seed=1)
    assert verdict["ok"], verdict["anomalies"]
    # One catch-up per cycle, of all the offline clients at once.
    assert verdict["metrics"]["reconnect_ns"] >= 0 and verdict["metrics"]["join_ns"] >= 0


def test_a_conflict_names_roles_that_exist_and_an_entry_levels_of_its_suite(monkeypatch, tmp_path):
    import asyncio

    from jupyter_rtc_test.bench import suite

    scenario = get_scenario("structure-conflict").resolve("small")
    scenario.phases[0]["roles"] = ["type", "dance"]
    with pytest.raises(ValueError, match="Unknown role 'dance'"):
        asyncio.run(run_once(scenario, create_session("notebook", "loro"), seed=1))

    real = json.loads((suite.SUITES_DIR / "stress.json").read_text(encoding="utf-8"))
    real["entries"][0]["clients"] = [2, 7]
    (tmp_path / "stress.json").write_text(json.dumps(real), encoding="utf-8")
    monkeypatch.setattr(suite, "SUITES_DIR", tmp_path)
    with pytest.raises(suite.SuiteError, match="7 clients is not a level of the suite"):
        suite.load_suite("stress")
