"""The notebook-model layer: `jupyter_ydoc.YNotebook` and loro-sync's
`NotebookModel`, through the same checks."""

import pytest

from jupyter_rtc_test.bench.backends.notebook import LoroNotebookReplica, YNotebookReplica
from jupyter_rtc_test.bench.model import to_nbformat
from jupyter_rtc_test.tests.replica_checks import CELLS, CHECKS, pair, sync

REPLICAS = {"yjs": YNotebookReplica, "loro": LoroNotebookReplica}


@pytest.mark.parametrize("check", CHECKS, ids=lambda check: check.__name__[len("check_") :])
@pytest.mark.parametrize("backend", sorted(REPLICAS))
def test_replica(backend, check):
    check(REPLICAS[backend])


def _plain(notebook):
    """The fields of an nbformat dict that both models write the same way."""
    return [
        (cell["id"], cell["cell_type"], cell["source"], [o["text"] for o in cell["outputs"]])
        for cell in notebook["cells"]
    ]


def test_ynotebook_holds_nbformat():
    replica = YNotebookReplica(1)
    replica.load(CELLS)
    notebook = replica.notebook.get()
    assert notebook["nbformat"] == 4
    assert _plain(notebook) == _plain(to_nbformat(CELLS))


def test_loro_notebook_holds_nbformat():
    replica = LoroNotebookReplica(1)
    replica.load(CELLS)
    notebook = replica.notebook.as_dict()
    assert notebook["nbformat"] == 4
    assert _plain(notebook) == _plain(to_nbformat(CELLS))
    assert replica.notebook.cell_ids() == ["a", "b", "c"]


def test_loro_notebook_schema():
    """The schema the Loro side agreed on: a `notebook` tree with one root
    whose children are the cells, and a `meta` map naming the kind."""
    replica = LoroNotebookReplica(1)
    replica.load(CELLS)
    value = replica.doc.get_deep_value()
    assert value["meta"] == {"kind": "notebook", "schema": 1}
    tree = replica.doc.get_tree("notebook")
    assert len(tree.roots) == 1
    assert tree.children_num(tree.roots[0]) == 3


def test_concurrent_move_of_one_cell():
    """YNotebook has no move: both copies stay. The Loro tree moves the cell once."""
    first, second = pair(YNotebookReplica)
    first.move_cell(0, 2)
    second.move_cell(0, 2)
    sync(first, second)
    sync(second, first)
    assert first.to_json() == second.to_json()
    assert [cell["id"] for cell in first.to_json()["cells"]] == ["b", "c", "a", "a"]
    # Saving hides it: `YNotebook.get()` drops a cell that is an exact duplicate.
    assert [cell["id"] for cell in first.notebook.get()["cells"]] == ["b", "c", "a"]

    first, second = pair(LoroNotebookReplica)
    first.move_cell(0, 2)
    second.move_cell(0, 2)
    sync(first, second)
    sync(second, first)
    assert first.to_json() == second.to_json()
    assert [cell["id"] for cell in first.to_json()["cells"]] == ["b", "c", "a"]


def test_typing_in_a_cell_another_client_moved():
    """With YNotebook the moved cell is a copy made before the typing arrived:
    what was typed is lost. The Loro tree keeps the cell, so the text stays."""
    first, second = pair(YNotebookReplica)
    first.move_cell(0, 2)
    second.insert_text(0, 5, " typed")
    sync(first, second)
    sync(second, first)
    assert first.to_json() == second.to_json()
    assert first.to_json()["cells"][2] == {"id": "a", "source": "alpha", "outputs": []}

    first, second = pair(LoroNotebookReplica)
    first.move_cell(0, 2)
    second.insert_text(0, 5, " typed")
    sync(first, second)
    sync(second, first)
    assert first.to_json() == second.to_json()
    assert first.to_json()["cells"][2] == {"id": "a", "source": "alpha typed", "outputs": []}


def test_deleting_a_cell_while_another_client_inserts_next_to_it():
    """Two cells inserted at the same place at the same time; then one client
    deletes the second of them while the other inserts a cell between the two.
    The deleted cell is gone, with YNotebook and with the Loro notebook.

    The Loro tree gave both cells the same fractional index. Loro, asked to
    put a cell between them, re-indexes the second one, which is a move, and
    that move wins over the deletion: the deleted cell would be back, on
    every replica. nbmodel does not ask for that: it puts the new cell beside
    the two, so that only the place of the new cell is written."""
    for factory in (YNotebookReplica, LoroNotebookReplica):
        first, second = pair(factory)
        first.insert_cell(1, "x", "from the first")
        second.insert_cell(1, "y", "from the second")
        sync(first, second)
        sync(second, first)
        assert first.to_json() == second.to_json()
        ids = first.cell_ids()
        assert sorted(ids[1:3]) == ["x", "y"] and len(ids) == 5
        doomed, kept = ids[2], ids[1]
        first.delete_cell(2)
        assert doomed not in first.cell_ids()
        second.insert_cell(2, "z", "between the two")
        sync(first, second)
        sync(second, first)
        assert first.to_json() == second.to_json()
        after = first.cell_ids()
        assert doomed not in after and len(after) == 5
        # The new cell is where it was asked for: after the one that is left.
        assert after[1:3] == [kept, "z"]
