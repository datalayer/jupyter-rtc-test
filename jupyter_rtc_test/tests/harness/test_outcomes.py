"""What a run ends as: correct, not converged, or converged to another value
than the operations define. The backends here are made up: one applies every
edit, one loses characters on every replica alike, one keeps a replica apart.
For the scenarios that aim the clients at the same cells, take them offline
or slow one down, the made-up backends are the notebook model with one edit
that goes wrong on purpose.
"""

import logging
from contextlib import nullcontext
from typing import Any, List, Optional

import pytest

from jupyter_rtc_test.bench import backends, worker
from jupyter_rtc_test.bench.backends.base import Session
from jupyter_rtc_test.bench.backends.inprocess import HUB_PEER, InProcessSession
from jupyter_rtc_test.bench.backends.notebook import LoroNotebookReplica
from jupyter_rtc_test.bench.model import Cell, Content, Oracle, Replica
from jupyter_rtc_test.bench.report import render_readme_block, render_report, render_summary
from jupyter_rtc_test.bench.runner import Ledger
from jupyter_rtc_test.bench.suite import problems, run_suite


class SharedReplica(Replica):
    """A view on one document that every client edits directly."""

    def __init__(self, document: Oracle):
        self.document = document

    def load(self, cells: List[Cell]) -> None:
        self.document.load(cells)

    def cell_count(self) -> int:
        return self.document.cell_count()

    def cell_id(self, index: int) -> str:
        return self.document.cell_id(index)

    def insert_cell(self, index: int, cell_id: str, source: str) -> None:
        self.document.insert_cell(index, cell_id, source)

    def delete_cell(self, index: int) -> None:
        self.document.delete_cell(index)

    def move_cell(self, from_index: int, to_index: int) -> None:
        self.document.move_cell(from_index, to_index)

    def text_length(self, cell: int) -> int:
        return self.document.text_length(cell)

    def insert_text(self, cell: int, position: int, text: str) -> None:
        self.document.insert_text(cell, position, text)

    def delete_text(self, cell: int, position: int, length: int) -> None:
        self.document.delete_text(cell, position, length)

    def set_source(self, cell: int, text: str) -> None:
        self.document.set_source(cell, text)

    def append_output(self, cell: int, text: str) -> None:
        self.document.append_output(cell, text)

    def set_execution_count(self, cell: int, count: int) -> None:
        self.document.set_execution_count(cell, count)

    def set_metadata(self, cell: int, key: str, value: str) -> None:
        self.document.set_metadata(cell, key, value)

    def to_json(self) -> Content:
        return self.document.to_json()

    def version(self) -> bytes:
        return b""

    def updates_since(self, version: Optional[bytes]) -> bytes:
        return b""

    def apply_update(self, update: bytes) -> None:
        pass

    def take_updates(self) -> List[bytes]:
        return []

    def snapshot(self) -> bytes:
        return b""

    def decode_snapshot(self, data: bytes) -> None:
        pass

    def batch(self) -> Any:
        return nullcontext()

    def has_more_than(self, version: bytes) -> bool:
        return False

    def fingerprint(self) -> Any:
        return None


class Lossy(Oracle):
    """Loses every third character typed: every replica agrees on the loss."""

    def __init__(self) -> None:
        super().__init__()
        self.typed = 0

    def insert_text(self, cell: int, position: int, text: str) -> None:
        self.typed += 1
        if self.typed % 3:
            super().insert_text(cell, position, text)


class SharedSession(Session):
    level = "wire"

    def __init__(self, backend: str, document: Oracle, apart: bool = False):
        super().__init__()
        self.backend = backend
        self.document = document
        self.apart = apart

    async def start(self, clients: int, cells: List[Cell]) -> None:
        self.document.load(cells)
        for index in range(clients):
            document = self.document
            if self.apart and index == clients - 1:
                # The last client never hears of the others, nor they of it.
                document = Oracle()
                document.load(cells)
            self.replicas.append(SharedReplica(document))
            self.connected.add(index)

    async def stop(self) -> None:
        self.replicas = []

    async def settle(self) -> None:
        pass

    async def join(self) -> int:
        raise NotImplementedError

    async def disconnect(self, client: int) -> None:
        raise NotImplementedError

    async def reconnect(self, client: int) -> None:
        raise NotImplementedError

    def hub_content(self) -> Optional[Content]:
        return self.document.to_json()


# The two entries of plain load: the made-up shared document can play them.
PLAIN = ["same-cell", "whole-notebook"]


def _stress(monkeypatch, yjs, loro, only=PLAIN, max_clients=10):
    monkeypatch.setitem(backends.REGISTRY, ("wire", "yjs"), yjs)
    monkeypatch.setitem(backends.REGISTRY, ("wire", "loro"), loro)
    return run_suite(
        lambda spec, timeout: worker.run_cell(spec), "stress", quick=True, only=only, max_clients=max_clients
    )


def _cells(document, entry=0):
    return {(cell["params"]["clients"], cell["backend"]): cell for cell in document["entries"][entry]["cells"]}


def test_a_backend_that_converges_to_another_value_is_reported_as_that(monkeypatch, caplog):
    with caplog.at_level(logging.ERROR, logger="jupyter_rtc_test.bench.results"):
        document = _stress(
            monkeypatch,
            lambda: SharedSession("yjs", Oracle()),
            lambda: SharedSession("loro", Lossy()),
        )
    cells = _cells(document)
    assert cells[(2, "yjs")]["status"] == cells[(10, "yjs")]["status"] == "ok"
    wrong = cells[(2, "loro")]
    assert wrong["status"] == "wrong-value" and wrong["converged"] is True
    assert wrong["expected"]["operations"] is False and wrong["expected"]["text-length"] is False
    assert "6 characters missing in cell 0" in wrong["difference"]
    # The level above a failed one is not run.
    assert cells[(10, "loro")]["status"] == "skipped"
    # A stress level that fails is a result, not a problem of the run.
    assert problems(document) == []
    # Logged as a failure when it happened, with what ran and what is wrong.
    logged = [record.getMessage() for record in caplog.records]
    assert any(
        "concurrent-typing · wire · loro · 2 clients: converged to another value" in line
        and "6 characters missing in cell 0" in line
        for line in logged
    )
    assert not any("· yjs" in line for line in logged)

    report = render_report(document)
    assert "| 2 | Result | converged to another value: " in report
    assert "| Every client types in the same cell | 2 | converged to another value: " in report
    assert "**`converged to another value`**" in report
    reports = {"here": {"stress": document}}
    summary = render_summary(reports)
    assert "Loro at 2 clients: converged to another value: " in summary
    readme = render_readme_block(reports)
    assert "2: **Yjs** only (Loro converged to another value)" in readme
    assert "| **Converged to another value than expected** | Loro at 2 clients, every client types in the same cell: " in readme
    assert (
        "Loro: the top level in 0 of 2 scenarios; every client types in the same cell: none of 10; "
        "every client edits across the notebook: none of 10. Yjs: the top level in all 2 scenarios"
    ) in readme
    # The side that is wrong is not the one ahead.
    assert "**Yjs** is the faster one" in readme


def test_a_backend_whose_replicas_differ_is_reported_as_not_converged(monkeypatch, caplog):
    with caplog.at_level(logging.ERROR, logger="jupyter_rtc_test.bench.results"):
        document = _stress(
            monkeypatch,
            lambda: SharedSession("yjs", Oracle(), apart=True),
            lambda: SharedSession("loro", Oracle()),
        )
    cells = _cells(document)
    apart = cells[(2, "yjs")]
    assert apart["status"] == "diverged" and apart["converged"] is False and apart["difference"] is None
    assert cells[(10, "loro")]["status"] == "ok"
    assert any("· yjs · 2 clients: did not converge: replicas differ" in r.getMessage() for r in caplog.records)
    report = render_report(document)
    assert "| 2 | Result | correct | | did not converge: replicas differ | | | |" in report
    readme = render_readme_block({"here": {"stress": document}})
    assert "Converged to another value" not in readme
    assert "**Loro** only" in readme


def test_a_correct_backend_passes(monkeypatch, caplog):
    with caplog.at_level(logging.ERROR, logger="jupyter_rtc_test.bench.results"):
        document = _stress(
            monkeypatch,
            lambda: SharedSession("yjs", Oracle()),
            lambda: SharedSession("loro", Oracle()),
        )
    for entry in range(len(document["entries"])):
        for cell in _cells(document, entry).values():
            assert cell["status"] == "ok" and cell["difference"] is None
            assert cell["expected"]["operations"] is True
    assert caplog.records == []
    assert "converged to another value:" not in render_report(document)


def _content(*cells):
    return {"cells": [{"id": cell_id, "source": source, "outputs": []} for cell_id, source in cells]}


def test_the_ledger_names_what_differs_from_the_operations():
    ledger = Ledger()
    ledger.load(_content(("a", "hello"), ("b", "world"))["cells"])
    ledger.typed("a", "x")
    ledger.typed("a", "y")
    ledger.inserted("c", "new")
    # Any order of the concurrent characters is the expected value.
    assert ledger.differences(_content(("a", "hyexllo"), ("c", "new"), ("b", "world"))) == []
    assert ledger.differences(_content(("a", "hexllo"), ("c", "new"), ("b", "world"))) == [
        "1 character missing in cell 0"
    ]
    assert ledger.differences(_content(("a", "hexyyllo"), ("c", "new"), ("b", "world"))) == [
        "1 character that nobody typed in cell 0"
    ]
    # Every character is there, the initial text is not in its order.
    assert ledger.differences(_content(("a", "ollehxy"), ("c", "new"), ("b", "world"))) == [
        "the initial text of 1 cell is not in its order in cell 0"
    ]
    assert ledger.differences(_content(("a", "helloxy"), ("b", "world"))) == ["1 cell missing (c)"]
    assert ledger.differences(_content(("a", "helloxy"), ("c", "new"), ("b", "world"), ("d", ""))) == [
        "1 cell that nobody created (d)"
    ]
    assert ledger.differences(_content(("b", "world"), ("c", "new"), ("a", "helloxy"))) == [
        "cells that nobody moved are in another order"
    ]
    # A deleted character ends what is known of the text, not of the cells.
    ledger.text_changed()
    assert ledger.differences(_content(("a", "h"), ("c", "new"), ("b", "world"))) == []
    assert ledger.differences(_content(("a", "h"), ("b", "world"))) == ["1 cell missing (c)"]


def test_the_ledger_knows_which_cells_were_deleted_and_moved():
    ledger = Ledger()
    ledger.load(_content(("a", "one"), ("b", "two"), ("c", "three"), ("d", "four"))["cells"])
    ledger.cell_deleted("b")
    ledger.synced()
    assert ledger.differences(_content(("a", "one"), ("c", "three"), ("d", "four"))) == []
    assert ledger.differences(_content(("a", "one"), ("b", "two"), ("c", "three"), ("d", "four"))) == [
        "1 deleted cell still there (b)"
    ]
    # A moved cell may be anywhere; the others keep their order.
    ledger.cell_moved("d")
    assert ledger.differences(_content(("d", "four"), ("a", "one"), ("c", "three"))) == []
    assert ledger.differences(_content(("d", "four"), ("c", "three"), ("a", "one"))) == [
        "cells that nobody moved are in another order"
    ]
    assert ledger.differences(_content(("a", "one"), ("c", "three"))) == ["1 cell missing (d)"]
    # Deleted by one client while another moved it: there or not, as the library chooses.
    ledger.cell_deleted("d")
    assert ledger.differences(_content(("a", "one"), ("c", "three"))) == []
    assert ledger.differences(_content(("a", "one"), ("d", "four"), ("c", "three"))) == []
    # Deleted once everyone knew of the move: gone.
    ledger.synced()
    ledger.cell_deleted("d")
    assert ledger.differences(_content(("a", "one"), ("d", "four"), ("c", "three"))) == [
        "1 deleted cell still there (d)"
    ]
    # Moved after its deletion was known to all: it had survived, and is there.
    ledger.synced()
    ledger.cell_moved("d")
    assert ledger.differences(_content(("a", "one"), ("c", "three"))) == ["1 cell missing (d)"]


def test_the_ledger_knows_the_outputs_and_the_fields_of_a_cell():
    def cell(outputs, **fields):
        return {"cells": [{"id": "a", "source": "", "outputs": outputs, **fields}]}

    ledger = Ledger()
    ledger.load([{"id": "a", "source": "", "outputs": ["start "]}])
    ledger.streamed("a", 0, "one ")
    ledger.streamed("a", 0, "two")
    assert ledger.differences(cell(["start one two"])) == []
    assert ledger.differences(cell(["start one ", "two"])) == []
    assert ledger.differences(cell(["start one "])) == ["3 output characters missing in cell 0"]
    assert ledger.differences(cell(["start one twotwo"])) == ["3 output characters that nobody wrote in cell 0"]
    assert ledger.differences(cell(["start twoone "])) == ["the output of 1 cell is not in the order written in cell 0"]
    # Two writers at once: their chunks may land in either order.
    ledger.streamed("a", 1, "three")
    assert ledger.differences(cell(["start one threetwo"])) == []
    assert ledger.differences(cell(["start one two"])) == ["5 output characters missing in cell 0"]

    done = ["start one twothree"]
    assert ledger.differences(cell(done, execution_count=3)) == ["1 cell field that nobody wrote in cell 0"]
    ledger.wrote("a", "execution_count", 0, 3)
    ledger.wrote("a", "execution_count", 0, 4)
    ledger.wrote("a", "execution_count", 1, 7)
    ledger.wrote("a", "metadata.tag", 1, "x")
    # One of the last values written at once: each client's last one.
    assert ledger.differences(cell(done, execution_count=4, metadata={"tag": "x"})) == []
    assert ledger.differences(cell(done, execution_count=7, metadata={"tag": "x"})) == []
    assert ledger.differences(cell(done, execution_count=3, metadata={"tag": "x"})) == [
        "1 cell field without the last value written in cell 0"
    ]
    assert ledger.differences(cell(done, execution_count=4)) == [
        "1 cell field without the last value written in cell 0"
    ]
    assert ledger.differences(cell(done, execution_count=4, metadata={"tag": "x", "other": "y"})) == [
        "1 cell field that nobody wrote in cell 0"
    ]
    # Written again once everyone held the others: only that value.
    ledger.synced()
    ledger.wrote("a", "execution_count", 1, 9)
    assert ledger.differences(cell(done, execution_count=9, metadata={"tag": "x"})) == []
    assert ledger.differences(cell(done, execution_count=4, metadata={"tag": "x"})) == [
        "1 cell field without the last value written in cell 0"
    ]


# -- the scenarios that aim at the same cells, churn, skew, mix and last: the
# notebook model, with one edit that goes wrong on every replica alike (they
# agree on another notebook) or a replica that ends with a notebook of its own.


class Flawed(LoroNotebookReplica):
    flaw = ""

    def delete_cell(self, index: int) -> None:
        if self.flaw != "keeps deleted cells":
            super().delete_cell(index)

    def move_cell(self, from_index: int, to_index: int) -> None:
        if self.flaw == "loses moved cells":
            super().delete_cell(from_index)
        else:
            super().move_cell(from_index, to_index)

    def insert_text(self, cell: int, position: int, text: str) -> None:
        if self.flaw == "loses the end of what is typed":
            text = text[:-1]
        if text:
            super().insert_text(cell, position, text)

    def delete_text(self, cell: int, position: int, length: int) -> None:
        if self.flaw != "keeps deleted characters":
            super().delete_text(cell, position, length)

    def append_output(self, cell: int, text: str) -> None:
        super().append_output(cell, text[:-1] if self.flaw == "loses output" else text)

    def set_execution_count(self, cell: int, count: int) -> None:
        super().set_execution_count(cell, count + 1000 if self.flaw == "writes another count" else count)

    def to_json(self) -> Content:
        content = super().to_json()
        # Every other client (not the server) ends with a character of its own.
        if self.flaw == "a replica apart" and self.doc.peer_id % 2 == 0 and self.doc.peer_id < HUB_PEER:
            content["cells"][0]["source"] += "!"
        return content


def _notebook(flaw: str = ""):
    replica = type("Replica", (Flawed,), {"flaw": flaw})
    return lambda: InProcessSession("wire", "loro" if flaw else "yjs", replica)


# entry -> the flaw that makes it agree on another notebook, and what the report must say.
WRONG = {
    "structure": ("keeps deleted cells", "deleted cell"),
    "moves": ("loses moved cells", "missing"),
    "churn": ("loses the end of what is typed", "characters missing"),
    "skew": ("loses the end of what is typed", "characters missing"),
    "mixed": ("writes another count", "without the last value written"),
    "history": ("keeps deleted characters", "that nobody typed"),
}


@pytest.mark.parametrize("entry", sorted(WRONG))
def test_every_stress_scenario_reports_a_wrong_notebook_and_a_replica_apart(monkeypatch, entry):
    flaw, said = WRONG[entry]
    document = _stress(monkeypatch, _notebook(), _notebook(flaw), only=[entry])
    cells = _cells(document)
    title = document["entries"][0]["title"]
    assert cells[(2, "yjs")]["status"] == cells[(10, "yjs")]["status"] == "ok", cells[(2, "yjs")]
    wrong = cells[(2, "loro")]
    assert wrong["status"] == "wrong-value" and wrong["converged"] is True, wrong
    assert wrong["expected"]["operations"] is False and said in wrong["difference"]
    assert cells[(10, "loro")]["status"] == "skipped"
    report = render_report(document)
    assert f"| {title} | 2 | converged to another value: " in report
    reports = {"here": {"stress": document}}
    assert f"Loro at 2 clients: converged to another value: {wrong['difference']}".replace("|", "\\|") in render_summary(reports)
    readme = render_readme_block(reports)
    assert f"| {title} | 2: **Yjs** only (Loro converged to another value)" in readme
    assert f"| **Converged to another value than expected** | Loro at 2 clients, {title.lower()}: " in readme
    assert f"Loro: the top level in 0 of 1 scenario; {title.lower()}: none of 10. Yjs: the top level in the one scenario run" in readme
    assert "with many concurrent consumers, at the largest level reached, **Yjs** is the faster one" in readme

    document = _stress(monkeypatch, _notebook(), _notebook("a replica apart"), only=[entry])
    cells = _cells(document)
    apart = cells[(2, "loro")]
    assert apart["status"] == "diverged" and apart["converged"] is False and apart["difference"] is None
    assert cells[(10, "loro")]["status"] == "skipped" and cells[(10, "yjs")]["status"] == "ok"
    assert f"| {title} | 2 | did not converge: replicas differ | correct |" in render_report(document)
    readme = render_readme_block({"here": {"stress": document}})
    assert f"| {title} | 2: **Yjs** only" in readme and "Converged to another value" not in readme
