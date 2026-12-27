"""The harness itself: the seeded generator, the scenario format, the runner's
verdicts, result sets, comparisons and the command line."""

import json

import pytest

from jupyter_rtc_test.bench import cli, compare, results
from jupyter_rtc_test.bench.backends import create_session
from jupyter_rtc_test.bench.metrics import HEADLINE, METRICS, format_value
from jupyter_rtc_test.bench.model import Oracle, generate_cells, make_cell
from jupyter_rtc_test.bench.rng import Rng, stream_seed
from jupyter_rtc_test.bench.runner import percentile, run_once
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
    assert record["expected"] == {"exact": True, "unique-cell-ids": True}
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
        ("trouble-concurrent-move", "yjs", "failed"),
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
            "schema": 1, "runtime": "python", "scenario": "s", "level": "crdt", "backend": "yjs",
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
        compare.pair_sets([record(100)], [record(100, "failed")]), "before", "after", regressions=True
    )
    assert flagged == 1


# -- the comparison suite


def test_the_suite_names_scenarios_parameters_and_metrics_that_exist():
    from jupyter_rtc_test.bench.suite import load_suite

    suite = load_suite()
    assert suite["levels"] == ["crdt", "notebook", "wire"]
    assert len(suite["entries"]) == len({entry["id"] for entry in suite["entries"]})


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


def _suite_document():
    def summary(value):
        return {"median": value, "min": value * 0.95, "max": value * 1.05, "values": [value] * 3}

    def cell(level, backend, value, status="ok"):
        return {
            "level": level,
            "backend": backend,
            "status": status,
            "error": None,
            "anomalies": [],
            "metrics": {"op_p50_ns": summary(value), "update_bytes_per_op": summary(12)},
        }

    return {
        "schema": 1,
        "kind": "suite",
        "generated_at": "2000-01-02T03:04:05Z",
        "commit": "abc1234",
        "runner": "local run",
        "note": None,
        "seed": 1,
        "repetitions": 3,
        "warmups": 1,
        "levels": ["crdt"],
        "environment": {
            "cpu": "a cpu",
            "cpu_count": 4,
            "platform": "a platform",
            "python": "3.13",
            "memory_limit_bytes": None,
            "versions": {"pycrdt": "1", "loro": "2", "loro-sync": "3"},
        },
        "entries": [
            {
                "id": "typing",
                "title": "Typing",
                "scenario": "sequential-typing",
                "metrics": ["op_p50_ns", "update_bytes_per_op", "join_ns"],
                "cells": [cell("crdt", "yjs", 9000), cell("crdt", "loro", 6000)],
            }
        ],
    }


def test_the_readme_block_says_which_side_is_better_only_beyond_the_noise(tmp_path):
    from jupyter_rtc_test.bench.suite import (
        BEGIN_MARKER,
        END_MARKER,
        numbers_changed,
        problems,
        render_block,
        rewrite_readme,
    )

    document = _suite_document()
    assert problems(document) == []
    block = render_block(document)
    assert "Measured on 2000-01-02, commit `abc1234`, local run." in block
    assert "| Operation p50 | 9 µs / **6 µs** |" in block
    # Equal figures: no side is marked. A metric nobody measured has no row.
    assert "| Update bytes per edit | 12 B / 12 B |" in block
    assert "Join time" not in block

    readme = tmp_path / "README.md"
    readme.write_text(f"before\n{BEGIN_MARKER}\nold\n{END_MARKER}\nafter\n")
    assert numbers_changed(readme, block)
    assert rewrite_readme(readme, block)
    assert readme.read_text().startswith("before\n") and readme.read_text().endswith("after\n")
    assert not rewrite_readme(readme, block)
    # Another date or commit alone is not a change of the figures.
    later = dict(document, generated_at="2000-02-03T00:00:00Z", commit="def5678")
    assert not numbers_changed(readme, render_block(later))


def test_a_suite_with_a_side_missing_is_not_published():
    from jupyter_rtc_test.bench.suite import problems

    document = _suite_document()
    document["entries"][0]["cells"][1]["status"] = "unavailable"
    document["entries"][0]["cells"][1]["error"] = "no loro-sync"
    assert problems(document) == ["typing · crdt · loro: unavailable (no loro-sync)"]
