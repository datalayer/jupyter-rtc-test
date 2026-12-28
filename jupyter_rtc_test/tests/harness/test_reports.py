"""The two suites and their Markdown: what a suite runs, what counts as a
result, the detailed report, the summary across platforms and the README
block. No CRDT library is needed here: the cells are made up."""

import json
import time

import pytest

from jupyter_rtc_test.bench import cli, results
from jupyter_rtc_test.bench.report import (
    load_reports,
    render_plot,
    render_readme_block,
    render_report,
    render_summary,
    verdict,
)
from jupyter_rtc_test.bench.suite import (
    BEGIN_MARKER,
    END_MARKER,
    SuiteError,
    load_suite,
    problems,
    rewrite_readme,
    run_suite,
)

# What the made-up cells cost: Loro half of Yjs on times, twice on bytes.
FACTORS = {"yjs": 1.0, "loro": 0.5}


def _summary(value):
    return results.summarize([value * 0.98, value, value * 1.02])


def _record(spec, status="ok", error=None, anomalies=()):
    from jupyter_rtc_test.bench.metrics import METRICS

    record = results.blank_record(spec, status, error)
    record["anomalies"] = list(anomalies)
    if status == "ok":
        clients = spec["overrides"].get("clients", 2)
        for name, metric in METRICS.items():
            factor = FACTORS[spec["backend"]]
            if metric.unit == "bytes":
                factor = 1 / factor
            record["metrics"][name] = _summary(1000.0 * clients * factor)
    return record


def _play(fail=None):
    """A `run_cell` that makes figures up; `fail` maps (backend, clients) to
    the record of a level that goes wrong."""
    seen = []

    def run_cell(spec, timeout):
        seen.append(spec)
        key = (spec["backend"], spec["overrides"].get("clients"))
        if fail and key in fail:
            return _record(spec, *fail[key])
        return _record(spec)

    run_cell.seen = seen
    return run_cell


def test_the_speed_suite_runs_every_entry_at_every_level_on_both_backends():
    play = _play()
    document = run_suite(play, "speed", platform="somewhere")
    suite = load_suite("speed")
    assert document["suite"] == "speed" and document["mode"] == "full" and document["platform"] == "somewhere"
    assert [entry["id"] for entry in document["entries"]] == [entry["id"] for entry in suite["entries"]]
    for entry in document["entries"]:
        assert [(cell["level"], cell["backend"]) for cell in entry["cells"]] == [
            (level, backend) for level in ("crdt", "notebook", "wire") for backend in ("yjs", "loro")
        ]
    assert all(spec["repetitions"] == 5 and spec["warmups"] == 1 for spec in play.seen)
    assert problems(document) == []


def test_quick_mode_is_smaller_and_leaves_the_long_entries_out():
    play = _play()
    document = run_suite(play, "speed", quick=True)
    ids = [entry["id"] for entry in document["entries"]]
    assert document["mode"] == "quick" and document["repetitions"] == 3
    assert "cold-open-1000" not in ids and "stream-10000" not in ids and "typing" in ids
    typing = next(spec for spec in play.seen if spec["scenario"] == "sequential-typing")
    assert typing["overrides"]["ops"] == 200
    stress = run_suite(_play(), "stress", quick=True, max_clients=50)
    assert stress["clients"] == [2, 10]


def test_the_stress_suite_runs_every_level_up_to_the_platform_limit():
    play = _play()
    document = run_suite(play, "stress", max_clients=50)
    assert document["clients"] == [2, 10, 50] and document["clients_defined"] == [2, 10, 50, 100]
    assert [entry["id"] for entry in document["entries"]] == [
        "same-cell", "whole-notebook", "cell-insert", "cell-delete", "cell-move",
        "structure", "moves", "churn", "skew", "mixed", "history",
    ]
    # The cell operations of the speed suite, by every client at once, under the same names.
    speed = {entry["id"] for entry in load_suite("speed")["entries"]}
    assert {"cell-insert", "cell-delete", "cell-move"} <= speed
    for entry in document["entries"]:
        # The long session stops at its own top level.
        levels = (2, 10) if entry["id"] == "history" else (2, 10, 50)
        assert entry.get("clients") == {"history": [2, 10], "churn": [2, 10, 50], "mixed": [2, 10, 50]}.get(entry["id"])
        assert [(cell["params"]["clients"], cell["backend"]) for cell in entry["cells"]] == [
            (clients, backend) for clients in levels for backend in ("yjs", "loro")
        ]
        assert entry["note"] and "Correct means" in entry["note"]
    assert all(spec["level"] == "wire" and spec["warmup_overrides"] == {"clients": 2} for spec in play.seen)
    assert "A scenario with fewer rows runs up to its own top level." in render_report(document)
    with pytest.raises(SuiteError):
        run_suite(_play(), "stress", max_clients=1)


def test_a_stress_level_that_fails_is_a_result_and_stops_that_backend_only():
    play = _play({("loro", 10): ("error", "NotConverged: 10 clients did not converge")})
    document = run_suite(play, "stress", max_clients=100)
    entry = document["entries"][0]
    states = {(cell["params"]["clients"], cell["backend"]): cell["status"] for cell in entry["cells"]}
    assert states[(10, "loro")] == "error"
    assert states[(50, "loro")] == states[(100, "loro")] == "skipped"
    assert states[(100, "yjs")] == "ok"
    # The levels above the failed one were not played.
    assert not [spec for spec in play.seen if spec["backend"] == "loro" and spec["overrides"]["clients"] > 10]
    # It is reported, and the suite is still complete.
    assert problems(document) == []
    text = render_report(document)
    assert "| 10 | Result | error: NotConverged: 10 clients did not converge | | correct | | | |" in text
    assert "| 50 | Result | not run: 10 clients did not pass | | correct | | | |" in text
    summary = render_summary({"here": {"stress": document}})
    assert "| 2 | 100 | Loro at 10 clients: error: NotConverged: 10 clients did not converge |" in summary
    assert "**Yjs** only" in summary


def test_a_backend_that_cannot_be_measured_is_a_problem_in_both_suites():
    missing = {("loro", None): ("unavailable", "no loro-sync")}
    speed = run_suite(_play(missing), "speed", only=["typing"])
    assert problems(speed) == [
        f"typing · {level} · loro: unavailable: no loro-sync" for level in ("crdt", "notebook", "wire")
    ]
    stress = run_suite(_play({("loro", 2): ("unavailable", "no loro-sync")}), "stress", max_clients=2)
    assert len(problems(stress)) == len(load_suite("stress")["entries"])
    assert "All" not in render_report(speed).split("## Outcome")[1].split("##")[0]


def test_cells_after_the_time_budget_are_skipped_and_said_so():
    document = run_suite(_play(), "speed", only=["typing"], deadline=time.monotonic() - 1)
    assert {cell["status"] for cell in document["entries"][0]["cells"]} == {"skipped"}
    assert "the time budget of the run was used up" in problems(document)[0]


def test_a_side_is_named_better_only_beyond_the_noise():
    def cell(median, low, high):
        return {"status": "ok", "metrics": {"op_p50_ns": {"median": median, "min": low, "max": high, "values": []}}}

    assert verdict(cell(100, 95, 105), cell(50, 48, 52), "op_p50_ns") == ("loro", 2.0)
    assert verdict(cell(50, 48, 52), cell(100, 95, 105), "op_p50_ns") == ("yjs", 2.0)
    # Overlapping spreads, or a difference under the threshold: not told apart.
    assert verdict(cell(100, 60, 140), cell(80, 70, 130), "op_p50_ns") == ("even", None)
    assert verdict(cell(100, 99, 101), cell(95, 94, 96), "op_p50_ns") == ("even", None)
    assert verdict(cell(100, 99, 101), None, "op_p50_ns") == ("missing", None)


def test_the_detailed_report_has_the_environment_and_one_table_per_scenario():
    document = run_suite(_play(), "speed", platform="ubuntu-latest")
    text = render_report(document)
    assert text.startswith("# Speed, single consumer: ubuntu-latest\n")
    for row in ("| OS |", "| CPU |", "| Python |", "| Node.js |", "| Yjs stack |", "| Loro stack |"):
        assert row in text
    # Loro is named first, Yjs after.
    assert text.index("| Loro stack |") < text.index("| Yjs stack |")
    assert text.count("| Level | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |") == len(
        document["entries"]
    )
    assert "| `crdt` | Operation p50 | 1 µs | 1.02 µs | 2 µs | 2.04 µs | 0.5× | Loro |" in text
    assert "| `crdt` | Update bytes per edit | 3.91 KiB | 3.98 KiB | 1.95 KiB | 1.99 KiB | 2× | Yjs |" in text
    assert f"All {len(document['entries']) * 6} cells ran" in text
    assert "local run" in text


def _directory(tmp_path, platforms=("windows-latest", "ubuntu-latest", "local")):
    for platform in platforms:
        for suite in ("speed", "stress"):
            document = run_suite(_play(), suite, platform=platform, max_clients=50)
            path = tmp_path / platform / f"{suite}.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(document), encoding="utf-8")
    return tmp_path


def test_the_summary_covers_both_suites_on_every_platform(tmp_path):
    reports = load_reports(_directory(tmp_path))
    # The platforms of the CI matrix first, in its order.
    assert list(reports) == ["ubuntu-latest", "windows-latest", "local"]
    text = render_summary(reports)
    assert "| Operation | Metric | `ubuntu-latest` | `windows-latest` | `local` |" in text
    assert "| Typing, one keystroke per update | Operation p50 | **Loro** 2× | **Loro** 2× | **Loro** 2× |" in text
    assert "| Typing, one keystroke per update | Update bytes per edit | **Yjs** 2× | **Yjs** 2× | **Yjs** 2× |" in text
    assert "| **Better in** | | Loro " in text
    assert "| `windows-latest` | Every client types in the same cell | 2, 10, 50 | 50 | 50 | nothing: every level run was correct |" in text
    assert "| `windows-latest` | A long session: 150 rounds on one notebook | 2, 10 | 10 | 10 | nothing: every level run was correct |" in text
    # Every stress scenario is described, in a sentence or two.
    described = text.split("### Scenarios")[1].split("###")[0]
    for entry in load_suite("stress")["entries"]:
        assert f"- **{entry['title']}** (`{entry['scenario']}`): {entry['note'][:60]}" in described
    assert "| Every client types in the same cell | 50 | 25 µs, 50 µs: **Loro** 2× |" in text
    assert "[speed](./ubuntu-latest/speed.md)" in text and "local run" in text
    with pytest.raises(SuiteError):
        load_reports(tmp_path / "nothing")


def test_the_readme_block_is_the_summary_at_a_glance(tmp_path):
    reports = load_reports(_directory(tmp_path, ("ubuntu-latest", "macos-latest")))
    block = render_readme_block(reports)
    assert "| | `ubuntu-latest` | `macos-latest` |" in block
    # The conclusion sits under the legend and counts the table's own verdicts.
    assert block.splitlines()[2].startswith(
        "> **Overall, over 2 platforms:** with many concurrent consumers, at the largest level reached, "
        "**Loro** is the faster one (ahead in 22 of 22 comparisons, Yjs in 0); with a single consumer **Loro** is the faster one"
    )
    assert block.startswith("**Loro versus Yjs at a glance.**")
    # Reliability is said right under the conclusion, from the same run.
    assert block.splitlines()[4].startswith(
        "**Reliability first.** A slow notebook is an annoyance; a wrong one is lost work. In "
    )
    assert "Loro ended every level of 22 of 22 stress scenarios on the right notebook. Yjs ended every level of 22 of 22" in block
    assert "| Measured on | local run, " in block
    assert "| Typing, one keystroke per update: operation p50 | **Loro** 2× | **Loro** 2× |" in block
    assert "| Every client types in the same cell | 2: **Loro** 2× · 10: **Loro** 2× · 50: **Loro** 2× |" in block
    for entry in load_suite("stress")["entries"]:
        assert f"| {entry['title']} | 2: **Loro** 2× · 10: **Loro** 2×" in block
    assert (
        "| Largest level that ended correct | Loro: the top level in all 11 scenarios. "
        "Yjs: the top level in all 11 scenarios |"
    ) in block
    assert "[speed](reports/macos-latest/speed.md) · [stress](reports/macos-latest/stress.md)" in block
    # Many consumers first, then one: what a shared notebook is, then the cost of each operation.
    assert block.index("| **Stress, many concurrent consumers**") < block.index("| **Speed, single consumer**")
    assert block.index("| Largest level that ended correct |") < block.index("| **Speed, single consumer**")
    # The plot in the same order as the table.
    assert block.index("Many consumers, time for all to agree") < block.index("One consumer, over a room server")
    assert block.index("Every client types in the same cell, 50 clients") < block.index("Typing, one keystroke per update")
    # One row per operation: it stays readable at a glance.
    assert len([line for line in block.splitlines() if line.startswith("|")]) < 45
    # The plot of the first platform sits before the table: a bar per measure, from the 1× line.
    lines = block.splitlines()
    start, end = lines.index("```text"), lines.index("```")
    assert end < lines.index("| | `ubuntu-latest` | `macos-latest` |")
    assert lines[start + 1].startswith("How many times faster, measure by measure, on ubuntu-latest.")
    assert lines[start + 3] == "Yjs faster │ Loro faster"
    assert "           │████ 2×         Typing, one keystroke per update" in lines
    assert "           │████ 2×         Every client types in the same cell, 50 clients" in lines

    readme = tmp_path / "README.md"
    readme.write_text(f"# Title\n\n{BEGIN_MARKER}\nold\n{END_MARKER}\n\nafter\n", encoding="utf-8")
    assert rewrite_readme(readme, block)
    text = readme.read_text(encoding="utf-8")
    assert text.startswith("# Title\n") and text.endswith("\nafter\n") and "old" not in text
    assert not rewrite_readme(readme, block)


def test_the_plot_draws_each_side_from_the_same_line_on_one_scale():
    lines = render_plot(
        "here",
        [
            ("One", [("Open", "yjs", 1.5), ("Move", "loro", 9.0), ("Type", "even", None), ("Gone", "missing", None)]),
            ("Many", [("Moves, 100 clients", "loro-only", None)]),
        ],
    )
    assert lines[0] == "```text" and lines[-1] == "```"
    assert lines[3] == "Yjs faster │ Loro faster"
    # Both sides share one scale: 4 cells per unit of factor, from 1×.
    assert lines[5] == "    1.5× ██│" + " " * 40 + "  Open"
    assert lines[6] == " " * 11 + "│" + "█" * 32 + " 9×" + " " * 5 + "  Move"
    assert lines[7].startswith(" " * 11 + "≈") and lines[7].endswith("  Type")
    assert lines[9].startswith(" " * 11 + "│ only Loro ended right") and lines[9].endswith("  Moves, 100 clients")
    assert not any("Gone" in line for line in lines)
    assert render_plot("here", [("One", [("Gone", "missing", None)])]) == []


def test_the_commands_write_the_reports_the_summary_and_the_readme(tmp_path, capsys):
    directory = _directory(tmp_path / "reports", ("ubuntu-latest",))
    assert cli.main(["summary", str(directory)]) == 0
    assert (directory / "SUMMARY.md").read_text(encoding="utf-8").startswith("# Loro and Yjs")
    assert (directory / "ubuntu-latest" / "speed.md").is_file()
    assert (directory / "ubuntu-latest" / "stress.md").is_file()
    readme = tmp_path / "README.md"
    readme.write_text(f"{BEGIN_MARKER}\n{END_MARKER}\n", encoding="utf-8")
    assert cli.main(["readme", str(directory), "--readme", str(readme)]) == 0
    assert "(reports/ubuntu-latest/speed.md)" in readme.read_text(encoding="utf-8")
    assert "updated" in capsys.readouterr().out


def test_a_side_that_did_not_converge_is_said_to_have_failed(monkeypatch):
    from jupyter_rtc_test.bench import report

    monkeypatch.setattr(report, "group_of", lambda cell, suite: cell["clients"])

    def entry(yjs_status):
        return {"cells": [
            {"backend": "loro", "status": "ok", "clients": 2},
            {"backend": "yjs", "status": yjs_status, "clients": 2},
        ]}

    said = report._reliability([{"commit": "abc1234", "entries": [entry("ok"), entry("wrong-value"), entry("wrong-value")]}])
    assert said.endswith(
        "on this platform: Loro ended every level of 3 of 3 stress scenarios on the right notebook. "
        "Yjs failed 2 stress scenarios to converge and ended every level of 1 of 3 stress scenarios on the right notebook."
    )


def test_a_scenario_only_one_side_ended_is_not_counted_as_a_comparison():
    from jupyter_rtc_test.bench import report

    said = report._overall([], ["loro", "yjs", "yjs", "even", "loro-only", "loro-only"], 3)
    assert said == (
        "> **Overall, over 3 platforms:** with many concurrent consumers, at the largest level reached, "
        "**Yjs** is the faster one (ahead in 2 of 4 comparisons, Loro in 1, 1 too close to call) "
        "(2 more are not compared: only Loro ended them on the right notebook, Yjs diverged)."
    )
