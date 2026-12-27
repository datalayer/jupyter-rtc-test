"""Compare results: two backends side by side, or two result sets.

A difference is called one only when it is larger than the threshold and the
two spreads do not overlap (the slowest repetition of one side is still faster
than the fastest of the other). Everything else is reported as within noise.
The words say which side is lower or higher, never which one won.
"""

from __future__ import annotations

from typing import Any, Dict, Iterable, List, Optional, Tuple

from .metrics import HEADLINE, METRICS, format_value
from .results import group_key, params_label

DEFAULT_THRESHOLD = 0.10


def judge(
    base: Dict[str, Any], other: Dict[str, Any], better: Optional[str], threshold: float
) -> Tuple[Optional[float], str]:
    """The ratio other/base of two summarized metrics, and what it means:
    ``better``, ``worse``, ``noise`` (not distinguishable), ``same`` or ``fact``."""
    a, b = base["median"], other["median"]
    if a == b:
        return (1.0 if a else None), "same"
    ratio = b / a if a else None
    if better is None:
        return ratio, "fact"
    separated = other["min"] > base["max"] or other["max"] < base["min"]
    change = abs(b - a) / max(abs(a), abs(b))
    if not separated or change <= threshold:
        return ratio, "noise"
    lower_is_better = better == "lower"
    return ratio, "better" if (b < a) == lower_is_better else "worse"


def _cell(summary: Optional[Dict[str, Any]], unit: str) -> str:
    if summary is None:
        return "-"
    text = format_value(summary["median"], unit)
    if len(summary["values"]) > 1 and summary["min"] != summary["max"]:
        text += f" [{format_value(summary['min'], unit)} .. {format_value(summary['max'], unit)}]"
    return text


def _state(record: Dict[str, Any]) -> str:
    status = record["status"]
    if status == "ok":
        return "ok"
    if status == "failed":
        return "FAILED: " + "; ".join(record["anomalies"])
    return f"{status}: {record.get('error')}"


def pair_backends(
    records: Iterable[Dict[str, Any]], base: str, other: str
) -> List[Tuple[Dict[str, Any], Dict[str, Any]]]:
    """The records of two backends that ran the same thing."""
    by_key: Dict[tuple, Dict[str, Dict[str, Any]]] = {}
    for record in records:
        by_key.setdefault(group_key(record, without=("backend",)), {})[record["backend"]] = record
    return [
        (group[base], group[other]) for group in by_key.values() if base in group and other in group
    ]


def pair_sets(
    before: Iterable[Dict[str, Any]], after: Iterable[Dict[str, Any]]
) -> List[Tuple[Dict[str, Any], Dict[str, Any]]]:
    """The records of two result sets that ran the same thing."""
    index = {group_key(record): record for record in before}
    return [
        (index[group_key(record)], record) for record in after if group_key(record) in index
    ]


def rows(
    base: Dict[str, Any],
    other: Dict[str, Any],
    metrics: Iterable[str],
    threshold: float,
) -> List[Dict[str, Any]]:
    """One row per metric both records have."""
    out = []
    for name in metrics:
        a, b = base["metrics"].get(name), other["metrics"].get(name)
        if a is None and b is None:
            continue
        metric = METRICS[name]
        ratio, verdict = (None, "missing") if a is None or b is None else judge(a, b, metric.better, threshold)
        out.append(
            {
                "metric": name,
                "label": metric.label,
                "unit": metric.unit,
                "better": metric.better,
                "base": a,
                "other": b,
                "ratio": ratio,
                "verdict": verdict,
            }
        )
    return out


def _table(lines: List[List[str]]) -> List[str]:
    widths = [max(len(line[column]) for line in lines) for column in range(len(lines[0]))]
    return ["  " + "  ".join(cell.ljust(width) for cell, width in zip(line, widths)).rstrip() for line in lines]


def _direction(row: Dict[str, Any], other_name: str) -> str:
    """Words for a verdict, naming the side and the direction, not a winner."""
    verdict = row["verdict"]
    if verdict in ("same", "missing", "fact"):
        return "" if verdict != "same" else "same"
    if verdict == "noise":
        return "within noise"
    lower = row["other"]["median"] < row["base"]["median"]
    return f"{other_name} {'lower' if lower else 'higher'}"


def render_pairs(
    pairs: List[Tuple[Dict[str, Any], Dict[str, Any]]],
    base_name: str,
    other_name: str,
    metrics: Optional[Iterable[str]] = None,
    threshold: float = DEFAULT_THRESHOLD,
    regressions: bool = False,
) -> Tuple[str, int]:
    """The comparison as text, and how many regressions it holds.

    With `regressions`, a row where the other side is worse is flagged
    ``REGRESSION`` and counted, and so is a run that was ok and is not anymore.
    """
    metric_names = list(metrics or HEADLINE)
    out: List[str] = []
    flagged = 0
    for base, other in sorted(pairs, key=lambda pair: (pair[0]["scenario"], pair[0]["level"], pair[0]["backend"], params_label(pair[0]["params"]))):
        backend = f" · {base['backend']}" if regressions else ""
        out.append(f"{base['scenario']} · {base['level']}{backend} · {params_label(base['params'])}")
        out.append(f"  {base_name}: {_state(base)}")
        out.append(f"  {other_name}: {_state(other)}")
        if regressions and base["status"] == "ok" and other["status"] != "ok":
            flagged += 1
            out.append("  REGRESSION: the run was ok and is not anymore")
        table = [["metric", base_name, other_name, f"{other_name}/{base_name}", ""]]
        for row in rows(base, other, metric_names, threshold):
            note = _direction(row, other_name)
            if regressions and row["verdict"] == "worse":
                note = "REGRESSION"
                flagged += 1
            elif regressions and row["verdict"] == "better":
                note = "improvement"
            table.append(
                [
                    row["label"],
                    _cell(row["base"], row["unit"]),
                    _cell(row["other"], row["unit"]),
                    f"{row['ratio']:.2f}x" if row["ratio"] is not None else "-",
                    note,
                ]
            )
        if len(table) > 1:
            out.extend(_table(table))
        out.append("")
    if not pairs:
        out.append("Nothing to compare: no two records ran the same thing.")
    return "\n".join(out), flagged
