"""The notebook-model level: `jupyter_ydoc.YNotebook` and loro-sync's
`NotebookModel`, edited through the API each model offers."""

from __future__ import annotations

from typing import Any, List

from jupyter_ydoc import YNotebook
from pycrdt import Map, Text

from ..model import Cell, Content, plain_cell, to_nbformat
from .base import BackendUnavailable
from .docs import LoroDocReplica, YDocReplica


def _code_cell(cell_id: str, source: str) -> dict:
    return {
        "id": cell_id,
        "cell_type": "code",
        "source": source,
        "metadata": {},
        "execution_count": None,
        "outputs": [],
    }


def ycells_content(ycells: Any) -> Content:
    """The shared cells of a YNotebook document as they are.

    `YNotebook.get()` is not used: it drops exact duplicates and renames the
    others, which would hide what the replicas hold.
    """
    cells = []
    for cell in ycells:
        outputs = cell.get("outputs")
        metadata = cell.get("metadata")
        cells.append(
            plain_cell(
                cell["id"],
                str(cell["source"]),
                [str(o["text"]) for o in outputs] if outputs is not None else [],
                cell.get("execution_count"),
                metadata.to_py() if metadata is not None and len(metadata) else None,
            )
        )
    return {"cells": cells}


def loro_notebook_content(notebook: Any) -> Content:
    """The cells of a nbmodel `NotebookModel`."""
    if notebook.is_empty:
        return {"cells": []}
    return {
        "cells": [
            plain_cell(
                cell["id"],
                cell["source"],
                [o.get("text", "") for o in cell.get("outputs") or []],
                cell.get("execution_count"),
                cell.get("metadata"),
            )
            for cell in notebook.as_dict()["cells"]
        ]
    }


class YNotebookReplica(YDocReplica):
    """A notebook in a `jupyter_ydoc.YNotebook`.

    YNotebook has no cell move: the cell is read, deleted and created again
    in one transaction, which is what JupyterLab does.
    """

    def __init__(self, peer: int):
        super().__init__(peer)
        self.notebook = YNotebook(self.doc)
        self.cells = self.notebook.ycells

    def load(self, cells: List[Cell]) -> None:
        self.notebook.set(to_nbformat(cells))

    def cell_count(self) -> int:
        return len(self.cells)

    def cell_id(self, index: int) -> str:
        return self.cells[index]["id"]

    def insert_cell(self, index: int, cell_id: str, source: str) -> None:
        self.cells.insert(index, self.notebook.create_ycell(_code_cell(cell_id, source)))

    def delete_cell(self, index: int) -> None:
        del self.cells[index]

    def move_cell(self, from_index: int, to_index: int) -> None:
        with self.doc.transaction():
            cell = self.notebook.get_cell(from_index)
            del self.cells[from_index]
            self.cells.insert(to_index, self.notebook.create_ycell(cell))

    def text_length(self, cell: int) -> int:
        return len(self.cells[cell]["source"])

    def insert_text(self, cell: int, position: int, text: str) -> None:
        self.cells[cell]["source"].insert(position, text)

    def delete_text(self, cell: int, position: int, length: int) -> None:
        del self.cells[cell]["source"][position : position + length]

    def set_source(self, cell: int, text: str) -> None:
        self.notebook.set_cell(cell, source=text)

    def append_output(self, cell: int, text: str) -> None:
        outputs = self.cells[cell]["outputs"]
        count = len(outputs)
        if count == 0:
            outputs.append(Map({"output_type": "stream", "name": "stdout", "text": Text(text)}))
        else:
            stream = outputs[count - 1]["text"]
            stream.insert(len(stream), text)

    def set_execution_count(self, cell: int, count: int) -> None:
        self.cells[cell]["execution_count"] = count

    def set_metadata(self, cell: int, key: str, value: str) -> None:
        self.cells[cell]["metadata"][key] = value

    def to_json(self) -> Content:
        return ycells_content(self.cells)


class LoroNotebookReplica(LoroDocReplica):
    """A notebook in nbmodel's `NotebookModel` (one LoroTree), in a room
    seeded by loro-sync's notebook handler."""

    def __init__(self, peer: int):
        try:
            from loro_sync.kinds.notebook import NotebookHandler
            from nbmodel import NotebookModel
        except ImportError as error:
            raise BackendUnavailable(
                f"loro-sync's notebook kind is not importable: {error}"
            ) from error
        super().__init__(peer)
        self._handler = NotebookHandler()
        self.notebook = NotebookModel(self.doc, origin="rtc-test")

    def load(self, cells: List[Cell]) -> None:
        self._handler.import_canonical(self.doc, to_nbformat(cells))

    def cell_count(self) -> int:
        return len(self.notebook)

    def cell_id(self, index: int) -> str:
        return self.notebook.cell_id(index)

    def insert_cell(self, index: int, cell_id: str, source: str) -> None:
        self.notebook.insert_cell(index, source, "code", cell_id=cell_id)

    def delete_cell(self, index: int) -> None:
        self.notebook.delete_cell(index)

    def move_cell(self, from_index: int, to_index: int) -> None:
        self.notebook.move_cell(from_index, to_index)

    def text_length(self, cell: int) -> int:
        return self.notebook.cell_source_length(cell)

    def insert_text(self, cell: int, position: int, text: str) -> None:
        self.notebook.insert_cell_source(cell, position, text)

    def delete_text(self, cell: int, position: int, length: int) -> None:
        self.notebook.delete_cell_source(cell, position, length)

    def set_source(self, cell: int, text: str) -> None:
        self.notebook.set_cell_source(cell, text)

    def append_output(self, cell: int, text: str) -> None:
        try:
            self.notebook.append_stream_text(cell, -1, text)
        except IndexError:
            self.notebook.append_output(
                cell, {"output_type": "stream", "name": "stdout", "text": text}
            )

    def set_execution_count(self, cell: int, count: int) -> None:
        self.notebook.set_execution_count(cell, count)

    def set_metadata(self, cell: int, key: str, value: str) -> None:
        self.notebook.set_cell_metadata(cell, key, value)

    def cell_ids(self) -> List[str]:
        return self.notebook.cell_ids()

    def batch(self) -> Any:
        return self.notebook.batch()

    def to_json(self) -> Content:
        return loro_notebook_content(self.notebook)
