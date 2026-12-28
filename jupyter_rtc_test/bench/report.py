"""Markdown from suite results.

- `render_report`: the detailed report of one suite on one platform: the
  environment, then one table per scenario with Loro and Yjs side by side and
  their ratio.
- `render_summary`: one report for both solutions across platforms: which side
  is better per operation and by how much, and the stress limits reached.
- `render_readme_block`: the same at a glance, for the top of the README.

Nothing here imports a CRDT library: a machine with Python alone can write the
summary from the JSON files of other machines.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from .compare import DEFAULT_THRESHOLD, judge
from .metrics import METRICS, _three, format_value
from .suite import LEVEL_TITLES, SUITE_SCHEMA, SUITES, SuiteError, describe, group_of

# Platforms in the order reports show them; any other name comes after.
PLATFORM_ORDER = ("ubuntu-latest", "macos-latest", "windows-latest")
BACKEND_TITLES = {"yjs": "Yjs", "loro": "Loro"}
# The order in which a table, a cell or a sentence names the two stacks.
SHOWN = ("loro", "yjs")
# The level the at-a-glance table shows: the real server, as users meet it.
GLANCE_LEVEL = "wire"

Reports = Dict[str, Dict[str, Dict[str, Any]]]


# -- reading


def check(document: Dict[str, Any]) -> Dict[str, Any]:
    if document.get("kind") != "suite" or document.get("schema") != SUITE_SCHEMA:
        raise SuiteError("Not a suite result of this version")
    if document.get("suite") not in SUITES:
        raise SuiteError(f"Unknown suite {document.get('suite')!r}")
    return document


def load_reports(directory: Path) -> Reports:
    """`<directory>/<platform>/<suite>.json`, as `{platform: {suite: document}}`."""
    found: Reports = {}
    for path in sorted(Path(directory).glob("*/*.json")):
        if path.stem not in SUITES:
            continue
        document = check(json.loads(path.read_text(encoding="utf-8")))
        found.setdefault(path.parent.name, {})[path.stem] = document
    if not found:
        raise SuiteError(f"No suite result under {directory} (expected <platform>/speed.json, <platform>/stress.json)")
    order = {name: index for index, name in enumerate(PLATFORM_ORDER)}
    return {name: found[name] for name in sorted(found, key=lambda name: (order.get(name, len(order)), name))}


def write_text(path: Path, text: str) -> None:
    """UTF-8 with Unix line ends on every platform."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8", newline="\n")


# -- words


def _escape(text: str) -> str:
    return " ".join(str(text).split()).replace("|", "\\|")


def _duration(seconds: float) -> str:
    minutes, rest = divmod(int(round(seconds)), 60)
    return f"{minutes} min {rest} s" if minutes else f"{rest} s"


def _factor(value: float) -> str:
    return f"{value:.0f}×" if value >= 10 else f"{value:.2g}×"


def where(document: Dict[str, Any]) -> str:
    """Where a result was measured: a CI runner, or a local machine."""
    runner = document["runner"]
    if runner.startswith("GitHub Actions"):
        return f"CI ({runner})"
    return "local run" + (f" ({document['note']})" if document.get("note") else "")


def _stamp(document: Dict[str, Any]) -> str:
    return f"{document['generated_at'][:10]}, commit `{document['commit'] or 'unknown'}`"


def _cells(entry: Dict[str, Any], suite: str) -> Dict[Tuple[Any, str], Dict[str, Any]]:
    return {(group_of(cell, suite), cell["backend"]): cell for cell in entry["cells"]}


def _groups(entry: Dict[str, Any], suite: str) -> List[Any]:
    groups: List[Any] = []
    for cell in entry["cells"]:
        group = group_of(cell, suite)
        if group not in groups:
            groups.append(group)
    return groups


def _summary(cell: Optional[Dict[str, Any]], metric: str) -> Optional[Dict[str, Any]]:
    if cell is None or cell["status"] != "ok":
        return None
    return cell["metrics"].get(metric)


def verdict(
    yjs: Optional[Dict[str, Any]],
    loro: Optional[Dict[str, Any]],
    metric: str,
    threshold: float = DEFAULT_THRESHOLD,
) -> Tuple[str, Optional[float]]:
    """Which side is better on a metric, and by which factor (the larger
    median over the smaller). `loro` or `yjs` only when the difference is
    larger than the threshold and the spreads of the repetitions do not
    overlap; else `even`. `missing` when a side has no figure."""
    a, b = _summary(yjs, metric), _summary(loro, metric)
    if a is None or b is None:
        return "missing", None
    _, judged = judge(a, b, METRICS[metric].better, threshold)
    if judged not in ("better", "worse"):
        return "even", None
    low, high = sorted((abs(a["median"]), abs(b["median"])))
    return ("loro" if judged == "better" else "yjs"), (high / low if low else None)


def _verdict_text(yjs: Optional[Dict[str, Any]], loro: Optional[Dict[str, Any]], metric: str, threshold: float) -> str:
    """A verdict as a table cell: `**Loro** 2.3×`, `**Yjs** 1.4×`, `≈`, or
    what happened when a side has no figure."""
    side, factor = verdict(yjs, loro, metric, threshold)
    if side == "even":
        return "≈"
    if side == "missing":
        if yjs is None and loro is None:
            return "–"
        ran = [BACKEND_TITLES[name] for name, cell in (("loro", loro), ("yjs", yjs)) if cell and cell["status"] == "ok"]
        if len(ran) == 1:
            return f"**{ran[0]}** only"
        return "neither" if not ran else "–"
    return f"**{BACKEND_TITLES[side]}**" + (f" {_factor(factor)}" if factor else "")


# -- the detailed report of one suite on one platform


def _environment(document: Dict[str, Any]) -> List[str]:
    env = document["environment"]
    versions = env["versions"]

    def stack(*packages: str) -> str:
        return ", ".join(f"{name} {versions[name]}" for name in packages if versions.get(name)) or "not installed"

    memory = f"{env['memory_bytes'] / 2**30:.1f} GiB" if env.get("memory_bytes") else "unknown"
    if env.get("memory_limit_bytes"):
        memory += f" (this run was capped at {env['memory_limit_bytes'] / 2**30:.1f} GiB)"
    node = env.get("node")
    rows = [
        ("Platform", f"`{document['platform']}`"),
        ("Ran on", where(document)),
        ("Date, commit", _stamp(document)),
        ("OS", env["platform"]),
        ("CPU", f"{env.get('cpu') or 'unknown'}, {env['cpu_count']} logical CPUs, {env.get('machine') or ''}".rstrip(", ")),
        ("Memory", memory),
        ("Python", f"{env['python']} ({env.get('implementation') or 'CPython'})"),
        ("Node.js", f"{node} (on the machine; these suites run in Python)" if node else "not found (these suites run in Python)"),
        ("Loro stack", stack("loro", "loro-sync")),
        ("Yjs stack", stack("pycrdt", "pycrdt-websocket", "jupyter-ydoc")),
        ("Transport", stack("websockets")),
        (
            "Run",
            f"{document['mode']} mode, seed {document['seed']}, {document['warmups']} warm-up (not counted), "
            f"{document['repetitions']} repetitions per cell, each cell in its own process",
        ),
        ("Duration", _duration(document.get("duration_seconds", 0))),
    ]
    return ["| | |", "|---|---|"] + [f"| {name} | {_escape(value)} |" for name, value in rows]


def _how_to_read(document: Dict[str, Any], threshold: float) -> List[str]:
    repetitions = document["repetitions"]
    lines = [
        f"- **Median** and **p95** are taken over the {repetitions} repetitions of a cell, the warm-up left out. "
        + (
            f"With {repetitions} repetitions the p95 is the slowest one."
            if repetitions < 20
            else "The p95 is the nearest-rank 95th percentile."
        ),
        "- Rows named p50, p95 or p99 are percentiles over the operations (or the rounds) inside one repetition; "
        "the columns then give the median and the p95 of that percentile over the repetitions.",
        "- **Loro / Yjs** is the ratio of the two medians: under 1 means the Loro figure is the lower one.",
        f"- **Better** names a side only when the difference is larger than {threshold:.0%} and the spreads of the "
        "repetitions do not overlap. Empty means this run cannot tell them apart, or the row is a plain fact.",
    ]
    if document["suite"] == "speed":
        lines.append(
            "- **Level**: `crdt` is the CRDT library alone, `notebook` adds the notebook model, `wire` adds a real "
            "room server and websockets on localhost (server and clients in one process)."
        )
    else:
        lines += [
            "- **Result**: `correct` means every client and the server ended with the same notebook, and that "
            "notebook is the expected one. The expected one is computed from the operations the clients issued, "
            "without any CRDT: the cells that were loaded and inserted, each once, without the deleted ones, those "
            "nobody moved in their order; in each cell the characters that were there and those typed into it, each "
            "once, the initial ones in their order; the output text a kernel streamed into it; and for its execution "
            "count and each metadata key, the last value written. Where the libraries are free to choose, either "
            "choice is correct: where concurrent characters land between the others, whether a cell deleted by one "
            "client and moved by another at the same time is kept, which of two values written at once stays.",
            "- **`did not converge`**: the replicas ended different from each other, or never agreed in the time "
            "a round may take. **`converged to another value`**: they all agree, but on a notebook that is not "
            "the expected one; what is missing or in excess follows. A timeout and an error are reported as such. "
            "Any of these is a failure, logged when it happens; the levels above a failed one are not run.",
            "- **Measured time** is all rounds of one repetition: the edits and the wait until every replica "
            "agrees, without the time the harness itself takes to compare the replicas. **Time to convergence** "
            "is that wait for the last round. **Delivery** percentiles are over the rounds.",
            "- **Peak memory** is of the one process that holds the server and all the clients, interpreter included: "
            "the server's share is not measured apart.",
        ]
    if document["mode"] == "quick":
        lines.append(
            "- **Quick mode**: smaller sizes and fewer repetitions, to check that everything runs. "
            "Do not read performance from it."
        )
    return lines


def _table(entry: Dict[str, Any], suite: str, threshold: float) -> List[str]:
    cells = _cells(entry, suite)
    first = "Clients" if suite == "stress" else "Level"
    lines = [
        f"| {first} | Metric | Loro median | Loro p95 | Yjs median | Yjs p95 | Loro / Yjs | Better |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for group in _groups(entry, suite):
        yjs, loro = cells.get((group, "yjs")), cells.get((group, "loro"))
        label = str(group) if suite == "stress" else f"`{group}`"
        states = [describe(cell) if cell else "not run" for cell in (loro, yjs)]
        if suite == "stress" or states != ["correct", "correct"]:
            lines.append(f"| {label} | Result | {_escape(states[0])} | | {_escape(states[1])} | | | |")
        for metric in entry["metrics"]:
            a, b = _summary(yjs, metric), _summary(loro, metric)
            if a is None and b is None:
                continue
            unit = METRICS[metric].unit

            def shown(summary: Optional[Dict[str, Any]], key: str) -> str:
                return format_value(summary.get(key, summary["max"]), unit) if summary else "–"

            ratio = f"{_three(b['median'] / a['median'])}×" if a and b and a["median"] else "–"
            side, _ = verdict(yjs, loro, metric, threshold)
            better = BACKEND_TITLES.get(side, "")
            lines.append(
                f"| {label} | {METRICS[metric].label} | {shown(b, 'median')} | {shown(b, 'p95')} | "
                f"{shown(a, 'median')} | {shown(a, 'p95')} | {ratio} | {better} |"
            )
    return lines


def _levels_sentence(document: Dict[str, Any]) -> str:
    run, defined = document["clients"], document["clients_defined"]
    text = f"Levels run here: {', '.join(str(count) for count in run)} clients."
    if any(len(_groups(entry, "stress")) < len(run) for entry in document["entries"]):
        text += " A scenario with fewer rows runs up to its own top level."
    left = [count for count in defined if count not in run]
    if left and document["mode"] == "full":
        text += f" Not run on this platform: {', '.join(str(count) for count in left)} clients (the top level is set per platform)."
    return text


def render_report(document: Dict[str, Any], threshold: float = DEFAULT_THRESHOLD) -> str:
    """The detailed report of one suite on one platform."""
    check(document)
    suite = document["suite"]
    lines = [
        f"# {document['title']}: {document['platform']}",
        "",
        f"Loro and Yjs through the same scenarios. {document['about']}",
        "",
        f"Measured on {_stamp(document)}, {where(document)}.",
        "",
        "## Environment",
        "",
        *_environment(document),
        "",
        "## How to read",
        "",
        *_how_to_read(document, threshold),
        "",
        "## Outcome",
        "",
    ]
    total = sum(len(entry["cells"]) for entry in document["entries"])
    if suite == "speed":
        wrong = [
            f"{entry['title']}, `{cell['level']}`, {BACKEND_TITLES[cell['backend']]}: {describe(cell)}"
            for entry in document["entries"]
            for cell in entry["cells"]
            if cell["status"] != "ok"
        ]
        if wrong:
            lines.append(f"{total - len(wrong)} of {total} cells ran and ended with the right notebook. The others:")
            lines += [""] + [f"- {_escape(item)}" for item in wrong]
        else:
            lines.append(f"All {total} cells ran and ended with the right notebook on every replica.")
    else:
        lines += [_levels_sentence(document), "", "| Scenario | Clients | Loro | Yjs |", "|---|---|---|---|"]
        for entry in document["entries"]:
            cells = _cells(entry, suite)
            for group in _groups(entry, suite):
                states = [
                    _escape(describe(cells[(group, backend)])) if (group, backend) in cells else "not run"
                    for backend in SHOWN
                ]
                lines.append(f"| {_escape(entry['title'])} | {group} | {states[0]} | {states[1]} |")
    for entry in document["entries"]:
        lines += ["", f"## {entry['title']}", ""]
        if entry.get("note") and document["mode"] == "full":
            lines += [entry["note"], ""]
        parameters = ", ".join(f"{key}={value}" for key, value in sorted(entry["params"].items()))
        lines += [f"Scenario `{entry['scenario']}`" + (f" with {parameters}" if parameters else "") + ".", ""]
        lines += _table(entry, suite, threshold)
    return "\n".join(lines) + "\n"


# -- across platforms


def _first(reports: Reports, suite: str) -> Optional[Dict[str, Any]]:
    for documents in reports.values():
        if suite in documents:
            return documents[suite]
    return None


def _entry(document: Optional[Dict[str, Any]], entry_id: str) -> Optional[Dict[str, Any]]:
    for entry in (document or {}).get("entries", []):
        if entry["id"] == entry_id:
            return entry
    return None


def _entries(reports: Reports, suite: str) -> List[Dict[str, Any]]:
    """The entries of a suite over every platform, in the order first met."""
    seen: List[Dict[str, Any]] = []
    for documents in reports.values():
        for entry in documents.get(suite, {}).get("entries", []):
            if all(entry["id"] != known["id"] for known in seen):
                seen.append(entry)
    return seen


def _speed_cell(document: Optional[Dict[str, Any]], entry_id: str, level: str, metric: str, threshold: float) -> Tuple[str, str]:
    """The verdict text of one operation on one platform, and its side."""
    entry = _entry(document, entry_id)
    if entry is None:
        return "–", "missing"
    cells = _cells(entry, "speed")
    yjs, loro = cells.get((level, "yjs")), cells.get((level, "loro"))
    return _verdict_text(yjs, loro, metric, threshold), verdict(yjs, loro, metric, threshold)[0]


def _tally(sides: List[str]) -> str:
    return f"Loro {sides.count('loro')}, Yjs {sides.count('yjs')}, ≈ {sides.count('even')}"


def _largest_correct(entry: Dict[str, Any], backend: str) -> Optional[int]:
    passed = [group_of(cell, "stress") for cell in entry["cells"] if cell["backend"] == backend and cell["status"] == "ok"]
    return max(passed) if passed else None


def _first_failure(entry: Dict[str, Any], backend: str) -> Optional[str]:
    for cell in entry["cells"]:
        if cell["backend"] == backend and cell["status"] not in ("ok", "skipped"):
            return f"{BACKEND_TITLES[backend]} at {group_of(cell, 'stress')} clients: {describe(cell)}"
    return None


def _stress_line(entry: Optional[Dict[str, Any]], metric: str, threshold: float) -> str:
    """One scenario on one platform, every level: `2: ≈ · 10: **Yjs** 2×`."""
    if entry is None:
        return "–"
    cells = _cells(entry, "stress")
    return " · ".join(
        f"{group}: {_verdict_text(cells.get((group, 'yjs')), cells.get((group, 'loro')), metric, threshold)}"
        + _wrong_note(cells.get((group, "yjs")), cells.get((group, "loro")))
        for group in _groups(entry, "stress")
    )


def _wrong_note(yjs: Optional[Dict[str, Any]], loro: Optional[Dict[str, Any]]) -> str:
    """Said beside a verdict: a side whose replicas agreed on another
    notebook than the expected one. It is not a slower run, it is a wrong one."""
    wrong = [BACKEND_TITLES[name] for name, cell in (("loro", loro), ("yjs", yjs)) if cell and cell["status"] == "wrong-value"]
    return f" ({' and '.join(wrong)} converged to another value)" if wrong else ""


def _wrong_values(document: Optional[Dict[str, Any]]) -> str:
    """Every stress cell that converged to another value than expected."""
    if document is None:
        return "–"
    found = [
        f"{BACKEND_TITLES[cell['backend']]} at {group_of(cell, 'stress')} clients, {entry['title'].lower()}: {cell.get('difference')}"
        for entry in document["entries"]
        for backend in SHOWN
        for cell in entry["cells"]
        if cell["backend"] == backend and cell["status"] == "wrong-value"
    ]
    return _escape("; ".join(found)) if found else "none"


def _limits(document: Optional[Dict[str, Any]]) -> str:
    """How far each side went: in how many scenarios it ended correct at the
    top level run, and the largest level it passed in each of the others."""
    if document is None:
        return "–"
    total = len(document["entries"])
    sides = []
    for backend in SHOWN:
        short = []
        for entry in document["entries"]:
            top = max(_groups(entry, "stress"))
            reached = _largest_correct(entry, backend)
            if reached != top:
                short.append(f"{entry['title'].lower()}: {reached or 'none'} of {top}")
        if short:
            sides.append(
                f"{BACKEND_TITLES[backend]}: the top level in {total - len(short)} of {total} "
                f"scenario{'' if total == 1 else 's'}; "
                + "; ".join(short)
            )
        else:
            sides.append(
                f"{BACKEND_TITLES[backend]}: the top level in "
                + ("the one scenario run" if total == 1 else f"all {total} scenarios")
            )
    return _escape(". ".join(sides))


def _ahead(sides: List[str]) -> str:
    """Who is ahead over a list of verdicts, as a clause: the side with more
    of them, with the counts that say how firmly."""
    loro, yjs = sides.count("loro"), sides.count("yjs")
    close = sides.count("even")
    counts = f"ahead in {max(loro, yjs)} of {len(sides)} comparisons, {'Yjs' if loro > yjs else 'Loro'} in {min(loro, yjs)}"
    if close:
        counts += f", {close} too close to call"
    if loro == yjs:
        return f"neither is ahead (Loro in {loro} of {len(sides)} comparisons, Yjs in {yjs})"
    return f"**{'Loro' if loro > yjs else 'Yjs'}** is the faster one ({counts})"


def _top_level(entry: Dict[str, Any], metric: str, threshold: float) -> Tuple[Any, str, Optional[float]]:
    """The largest level a stress scenario ran, the side ahead there and by
    which factor. The side is `loro-only` or `yjs-only` when one side alone
    ended correct there: that is not a comparison of speed, and is not
    counted as one."""
    cells = _cells(entry, "stress")
    for group in reversed(_groups(entry, "stress")):
        yjs, loro = cells.get((group, "yjs")), cells.get((group, "loro"))
        side, factor = verdict(yjs, loro, metric, threshold)
        if side != "missing":
            return group, side, factor
        ran = [name for name, cell in (("yjs", yjs), ("loro", loro)) if cell and cell["status"] == "ok"]
        if len(ran) == 1:
            return group, f"{ran[0]}-only", None
    return None, "missing", None


def _top_level_side(entry: Dict[str, Any], metric: str, threshold: float) -> str:
    """The side ahead at the largest level a stress scenario ran."""
    return _top_level(entry, metric, threshold)[1]


# One row of the plot: its label, the side ahead, and by which factor.
PlotRow = Tuple[str, str, Optional[float]]
PLOT_LORO_WIDTH = 32
PLOT_CELLS_PER_UNIT = 4.0


def render_plot(platform: str, groups: List[Tuple[str, List[PlotRow]]]) -> List[str]:
    """The verdicts of one platform as a plot in text, in a code block: a bar
    per measure, from the 1× line where both take the same time, to the left
    when Yjs is faster and to the right when Loro is. Both sides share one
    scale. A measure only one side ended on the right notebook has no bar:
    there is no time to compare."""
    rows = [row for _, group in groups for row in group if row[1] != "missing"]
    if not rows:
        return []
    excess = {side: max([(factor or 1.0) - 1.0 for _, s, factor in rows if s == side] or [0.0]) for side in ("loro", "yjs")}
    scale = min(PLOT_CELLS_PER_UNIT, PLOT_LORO_WIDTH / max(excess.values())) if max(excess.values()) else PLOT_CELLS_PER_UNIT

    def bar(factor: Optional[float]) -> str:
        return "█" * max(1, round(((factor or 1.0) - 1.0) * scale))

    # The left side holds the longest Yjs bar and its figure; never less than its heading.
    left = max(len(bar(1.0 + excess["yjs"])) + 6, len("Yjs faster "))
    right = max(len(bar(1.0 + excess["loro"])) + 6, len(" Loro faster")) + 2
    lines = [
        "```text",
        f"How many times faster, measure by measure, on {platform}. Bars start at 1×, where both take the same time.",
        "",
        "Yjs faster ".rjust(left) + "│" + " Loro faster",
    ]
    for title, group in groups:
        shown = [row for row in group if row[1] != "missing"]
        if not shown:
            continue
        lines.append(" " * left + "│" + " " * right + title)
        for label, side, factor in shown:
            if side == "yjs":
                drawn = f"{_factor(factor or 1.0)} {bar(factor)}".rjust(left) + "│" + " " * right
            elif side == "loro":
                drawn = " " * left + "│" + f"{bar(factor)} {_factor(factor or 1.0)}".ljust(right)
            elif side == "even":
                drawn = " " * left + "≈" + " " * right
            else:
                only = BACKEND_TITLES[side.split("-")[0]]
                drawn = " " * left + "│" + f" only {only} ended right".ljust(right)
            lines.append(f"{drawn}  {label}")
    lines.append("```")
    return lines


def _reliability(documents: List[Dict[str, Any]]) -> Optional[str]:
    """The paragraph under the conclusion: how often each side ended correct
    at every level run, over every stress scenario on every platform, and
    how often it agreed on a wrong notebook."""
    total = sum(len(document["entries"]) for document in documents)
    if not total:
        return None
    counts: Dict[str, Tuple[int, int]] = {}
    for backend in SHOWN:
        correct = wrong = 0
        for document in documents:
            for entry in document["entries"]:
                if _largest_correct(entry, backend) == max(_groups(entry, "stress")):
                    correct += 1
                if any(cell["backend"] == backend and cell["status"] == "wrong-value" for cell in entry["cells"]):
                    wrong += 1
        counts[backend] = (correct, wrong)
    commits = sorted({document["commit"] for document in documents if document.get("commit")})
    run = f"the run of commit `{commits[0]}`" if len(commits) == 1 else "the last complete run"
    where = f"on the {len(documents)} platforms" if len(documents) > 1 else "on this platform"
    said = []
    for backend in SHOWN:
        correct, wrong = counts[backend]
        ended = f"ended every level of {correct} of {total} stress scenarios on the right notebook"
        failed = f"failed {wrong} stress scenario{'s' if wrong > 1 else ''} to converge and " if wrong else ""
        text = f"{BACKEND_TITLES[backend]} {failed}{ended}"
        said.append(text)
    return (
        "**Reliability first.** A slow notebook is an annoyance; a wrong one is lost work. "
        f"In {run}, {where}: " + ". ".join(said) + "."
    )


def _overall(speed_sides: List[str], stress_sides: List[str], platforms: int) -> Optional[str]:
    """The conclusion under the legend, as a quote, from the same verdicts as
    the table: every operation on every platform counts once."""
    parts = []
    # Stress first, as in the table.
    measured = [side for side in stress_sides if side in ("loro", "yjs", "even")]
    alone = [
        f"{count} more {'is' if count == 1 else 'are'} not compared: only {BACKEND_TITLES[backend]} ended "
        f"{'it' if count == 1 else 'them'} on the right notebook, {BACKEND_TITLES[other]} diverged"
        for backend, other in (("loro", "yjs"), ("yjs", "loro"))
        if (count := stress_sides.count(f"{backend}-only"))
    ]
    if measured:
        parts.append(
            f"with many concurrent consumers, at the largest level reached, {_ahead(measured)}"
            + "".join(f" ({one})" for one in alone)
        )
    elif alone:
        parts.append("with many concurrent consumers, " + "; ".join(alone))
    measured = [side for side in speed_sides if side != "missing"]
    if measured:
        parts.append(f"with a single consumer {_ahead(measured)}")
    if not parts:
        return None
    over = f"over {platforms} platforms" if platforms > 1 else "on this platform"
    return f"> **Overall, {over}:** " + "; ".join(parts) + "."


def _legend(threshold: float) -> str:
    return (
        "A cell names the side with the better figure and by how much: the ratio of the two medians "
        "(**Loro** 2× on a time means Loro took half the time; on a size, half the bytes). "
        f"`≈` means the difference is under {threshold:.0%} or within the spread of the repetitions: "
        "that run cannot tell them apart. `–` means not measured there."
    )


def render_summary(reports: Reports, threshold: float = DEFAULT_THRESHOLD, links: str = ".") -> str:
    """One report for both solutions across platforms. `links` is the path
    from the summary to the directory that holds the platform reports."""
    platforms = list(reports)
    lines = [
        "# Loro and Yjs: summary across platforms",
        "",
        "The same scenarios on both stacks, on each platform: which side is better per operation and by how much, "
        "and how far each one went under load. Each platform has a detailed report with every figure.",
        "",
        "## Where each result was measured",
        "",
        "| Platform | Suite | Ran on | Date, commit | Machine | Python | Mode | Duration | Report |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for platform, documents in reports.items():
        for suite in SUITES:
            document = documents.get(suite)
            if document is None:
                lines.append(f"| `{platform}` | {suite} | no result | | | | | | |")
                continue
            env = document["environment"]
            lines.append(
                f"| `{platform}` | {suite} | {_escape(where(document))} | {_stamp(document)} | "
                f"{_escape(env.get('cpu') or 'unknown')}, {env['cpu_count']} CPUs, {_escape(env['platform'])} | "
                f"{env['python']} | {document['mode']} | {_duration(document.get('duration_seconds', 0))} | "
                f"[{suite}]({links}/{platform}/{suite}.md) |"
            )
    lines += ["", _legend(threshold)]
    if any(document["mode"] == "quick" for documents in reports.values() for document in documents.values()):
        lines += ["", "Results in quick mode use small sizes and few repetitions: they show that everything runs, not how fast."]

    speed = _first(reports, "speed")
    if speed is not None:
        lines += ["", "## Speed, single consumer", "", speed["about"]]
        for level in speed["levels"]:
            lines += [
                "",
                f"### {LEVEL_TITLES[level]} (`{level}`)",
                "",
                "| Operation | Metric | " + " | ".join(f"`{platform}`" for platform in platforms) + " |",
                "|---|---|" + "---|" * len(platforms),
            ]
            sides: Dict[str, List[str]] = {platform: [] for platform in platforms}
            for entry in _entries(reports, "speed"):
                for metric in entry["headline"]:
                    row = []
                    for platform in platforms:
                        text, side = _speed_cell(reports[platform].get("speed"), entry["id"], level, metric, threshold)
                        sides[platform].append(side)
                        row.append(text)
                    lines.append(f"| {_escape(entry['title'])} | {METRICS[metric].label} | " + " | ".join(row) + " |")
            lines.append("| **Better in** | | " + " | ".join(_tally(sides[platform]) for platform in platforms) + " |")

    stress = _first(reports, "stress")
    if stress is not None:
        lines += [
            "",
            "## Stress, many concurrent consumers",
            "",
            stress["about"],
            "",
            "### Scenarios",
            "",
            *[
                f"- **{_escape(entry['title'])}** (`{entry['scenario']}`)"
                + (f": {_escape(entry['note'])}" if entry.get("note") and stress["mode"] == "full" else "")
                for entry in _entries(reports, "stress")
            ],
            "",
            "### Limits reached",
            "",
            "The largest number of clients with which a run ended correct: every replica equal to the server's, "
            "on the notebook the operations define (no edit lost, doubled or invented), within the time allowed. "
            "A run whose replicas agree on another notebook is a failure of its own, shown as "
            "`converged to another value`. The levels above a failed one are not run.",
            "",
            "| Platform | Scenario | Levels run | Loro correct up to | Yjs correct up to | What stopped it |",
            "|---|---|---|---|---|---|",
        ]
        for platform in platforms:
            document = reports[platform].get("stress")
            if document is None:
                continue
            for entry in document["entries"]:
                failures = [text for text in (_first_failure(entry, backend) for backend in SHOWN) if text]
                reached = [_largest_correct(entry, backend) for backend in SHOWN]
                lines.append(
                    f"| `{platform}` | {_escape(entry['title'])} | {', '.join(str(count) for count in _groups(entry, 'stress'))} | "
                    f"{reached[0] or 'none'} | {reached[1] or 'none'} | {_escape('; '.join(failures)) or 'nothing: every level run was correct'} |"
                )
        lines += [
            "",
            "### Time for all clients to agree",
            "",
            "Measured time of a run (every round of edits and the wait until every replica agrees): "
            "Loro, Yjs, then the better side.",
            "",
            "| Scenario | Clients | " + " | ".join(f"`{platform}`" for platform in platforms) + " |",
            "|---|---|" + "---|" * len(platforms),
        ]
        for entry in _entries(reports, "stress"):
            metric = entry["headline"][0]
            groups: List[Any] = []
            for platform in platforms:
                found = _entry(reports[platform].get("stress"), entry["id"])
                for group in _groups(found, "stress") if found else []:
                    if group not in groups:
                        groups.append(group)
            for group in sorted(groups):
                row = []
                for platform in platforms:
                    found = _entry(reports[platform].get("stress"), entry["id"])
                    cells = _cells(found, "stress") if found else {}
                    yjs, loro = cells.get((group, "yjs")), cells.get((group, "loro"))
                    if yjs is None and loro is None:
                        row.append("–")
                        continue
                    figures = [
                        format_value(summary["median"], METRICS[metric].unit) if summary else "no figure"
                        for summary in (_summary(loro, metric), _summary(yjs, metric))
                    ]
                    row.append(f"{figures[0]}, {figures[1]}: {_verdict_text(yjs, loro, metric, threshold)}")
                lines.append(f"| {_escape(entry['title'])} | {group} | " + " | ".join(row) + " |")
    return "\n".join(lines) + "\n"


def render_readme_block(reports: Reports, threshold: float = DEFAULT_THRESHOLD, links: str = "reports") -> str:
    """Both solutions at a glance, per platform: the block at the top of the
    README. `links` is the path from the README to the reports directory."""
    platforms = list(reports)
    lines = [
        "**Loro versus Yjs at a glance.** " + _legend(threshold),
        "",
        "| | " + " | ".join(f"`{platform}`" for platform in platforms) + " |",
        "|---|" + "---|" * len(platforms),
    ]

    def row(label: str, values: List[str]) -> None:
        lines.append(f"| {label} | " + " | ".join(values) + " |")

    def any_document(platform: str) -> Optional[Dict[str, Any]]:
        return reports[platform].get("speed") or reports[platform].get("stress")

    row(
        "Measured on",
        [
            _escape(f"{where(document)}, {_stamp(document)}, {document['environment'].get('cpu') or 'unknown CPU'}"
                    + (", quick mode" if document["mode"] == "quick" else ""))
            if document
            else "–"
            for document in (any_document(platform) for platform in platforms)
        ],
    )
    speed_sides: List[str] = []
    stress_sides: List[str] = []
    # The plot shows the first platform: one picture, the table has the others.
    plotted = platforms[0] if platforms else None
    plot: List[Tuple[str, List[PlotRow]]] = []
    # The stress rows first: many concurrent consumers is what a shared notebook is.
    stress = _first(reports, "stress")
    if stress is not None:
        row("**Stress, many concurrent consumers** (time for all to agree, by number of clients)", [""] * len(platforms))
        plot.append(("Many consumers, time for all to agree, at the largest level reached", []))
        for entry in _entries(reports, "stress"):
            for platform in platforms:
                measured = _entry(reports[platform].get("stress"), entry["id"])
                if measured is not None:
                    group, side, factor = _top_level(measured, entry["headline"][0], threshold)
                    stress_sides.append(side)
                    if platform == plotted:
                        plot[-1][1].append((f"{entry['title']}, {group} clients", side, factor))
            row(
                _escape(entry["title"]),
                [
                    _stress_line(_entry(reports[platform].get("stress"), entry["id"]), entry["headline"][0], threshold)
                    for platform in platforms
                ],
            )
        row("Largest level that ended correct", [_limits(reports[platform].get("stress")) for platform in platforms])
        wrong = [_wrong_values(reports[platform].get("stress")) for platform in platforms]
        if any(text not in ("none", "–") for text in wrong):
            # Only when it happened: agreeing on a wrong notebook is the worst outcome.
            row("**Converged to another value than expected**", wrong)
    # Then the speed rows: one consumer is the cost of each operation.
    speed = _first(reports, "speed")
    if speed is not None:
        level = GLANCE_LEVEL if GLANCE_LEVEL in speed["levels"] else speed["levels"][-1]
        row(f"**Speed, single consumer** ({LEVEL_TITLES[level].lower()})", [""] * len(platforms))
        sides: Dict[str, List[str]] = {platform: [] for platform in platforms}
        plot.append(("One consumer, over a room server", []))
        for entry in _entries(reports, "speed"):
            metric = entry["headline"][0]
            values = []
            for platform in platforms:
                text, side = _speed_cell(reports[platform].get("speed"), entry["id"], level, metric, threshold)
                sides[platform].append(side)
                values.append(text)
            row(f"{_escape(entry['title'])}: {METRICS[metric].label.lower()}", values)
            plotted_entry = _entry(reports[plotted].get("speed"), entry["id"])
            if plotted_entry is not None:
                cells = _cells(plotted_entry, "speed")
                side, factor = verdict(cells.get((level, "yjs")), cells.get((level, "loro")), metric, threshold)
                plot[-1][1].append((entry["title"], side, factor))
        row("Better in", [_tally(sides[platform]) for platform in platforms])
        speed_sides = [side for platform in platforms for side in sides[platform]]
    row(
        "Detailed reports",
        [
            " · ".join(f"[{suite}]({links}/{platform}/{suite}.md)" for suite in SUITES if suite in reports[platform])
            for platform in platforms
        ],
    )
    lines += [
        "",
        f"Every figure, with medians and p95, is in the detailed reports; [the summary]({links}/SUMMARY.md) has "
        "the three levels of the speed suite and the stress limits. "
        "A column named `local` was measured on a developer machine, not in CI.",
    ]
    drawn = render_plot(plotted, plot) if plotted else []
    if drawn:
        # Before the table: the picture, then the figures.
        lines[2:2] = drawn + [""]
    stress_documents = [document for document in (reports[platform].get("stress") for platform in platforms) if document]
    overall = _overall(speed_sides, stress_sides, len(platforms))
    if overall:
        # Right under the legend, before the table it sums up.
        lines[1:1] = ["", overall]
        reliability = _reliability(stress_documents)
        if reliability:
            lines[3:3] = ["", reliability]
    return "\n".join(lines)
