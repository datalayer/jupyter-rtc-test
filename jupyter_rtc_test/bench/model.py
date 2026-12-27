"""What every backend edits: an ordered list of cells.

A cell is ``{"id", "source", "outputs"}``: its source is text, its outputs are
stream texts. That is the part of a notebook that real-time collaboration
stresses, and it exists at every level: as plain CRDT types, as a notebook
model, in a room over websockets, and behind a Jupyter server.

From the notebook-model level on a cell also has an execution count and
metadata. They are in the plain form only once set (``"execution_count"``,
``"metadata"``): a cell nobody ran or tagged reads the same at every level.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional

from .rng import Rng

Cell = Dict[str, Any]
Content = Dict[str, List[Cell]]


def make_cell(cell_id: str, source: str = "", outputs: Optional[List[str]] = None) -> Cell:
    return {"id": cell_id, "source": source, "outputs": list(outputs or [])}


def plain_cell(
    cell_id: str,
    source: str,
    outputs: List[str],
    execution_count: Optional[int] = None,
    metadata: Optional[Dict[str, Any]] = None,
) -> Cell:
    """A cell in plain form, as `to_json` gives it: the execution count and
    the metadata only once set."""
    cell: Cell = {"id": cell_id, "source": source, "outputs": outputs}
    if execution_count is not None:
        cell["execution_count"] = int(execution_count)
    if metadata:
        cell["metadata"] = dict(metadata)
    return cell


def generate_cells(
    rng: Rng, cells: int, cell_size: int = 0, outputs: int = 0, output_size: int = 0
) -> List[Cell]:
    """The cells a scenario starts from or loads."""
    return [
        make_cell(
            f"cell-{index}",
            rng.text(cell_size),
            [rng.text(output_size) for _ in range(outputs)],
        )
        for index in range(cells)
    ]


def to_nbformat(cells: List[Cell]) -> Dict[str, Any]:
    """The cells as an nbformat notebook."""
    return {
        "cells": [
            {
                "id": cell["id"],
                "cell_type": "code",
                "source": cell["source"],
                "metadata": {},
                "execution_count": None,
                "outputs": [
                    {"output_type": "stream", "name": "stdout", "text": text}
                    for text in cell["outputs"]
                ],
            }
            for cell in cells
        ],
        "metadata": {},
        "nbformat": 4,
        "nbformat_minor": 5,
    }


class Editable(ABC):
    """The edits of a scenario. Positions are character indexes, cells are
    addressed by position, as an editor does."""

    @abstractmethod
    def load(self, cells: List[Cell]) -> None:
        """Replace the whole content."""

    @abstractmethod
    def cell_count(self) -> int: ...

    @abstractmethod
    def cell_id(self, index: int) -> str:
        """The id of the cell at `index`, as this copy orders the cells."""

    @abstractmethod
    def insert_cell(self, index: int, cell_id: str, source: str) -> None: ...

    @abstractmethod
    def delete_cell(self, index: int) -> None: ...

    @abstractmethod
    def move_cell(self, from_index: int, to_index: int) -> None:
        """Move a cell so that it ends at `to_index`."""

    @abstractmethod
    def text_length(self, cell: int) -> int: ...

    @abstractmethod
    def insert_text(self, cell: int, position: int, text: str) -> None: ...

    @abstractmethod
    def delete_text(self, cell: int, position: int, length: int) -> None: ...

    @abstractmethod
    def set_source(self, cell: int, text: str) -> None:
        """Replace a cell's source, the way the level's API does it."""

    @abstractmethod
    def append_output(self, cell: int, text: str) -> None:
        """Append to the cell's stream output, as a kernel printing does."""

    @abstractmethod
    def set_execution_count(self, cell: int, count: int) -> None:
        """Set the cell's execution count, as a kernel that ran it does."""

    @abstractmethod
    def set_metadata(self, cell: int, key: str, value: str) -> None:
        """Set one key of the cell's metadata."""

    def cell_ids(self) -> List[str]:
        """The ids of the cells, as this copy orders them."""
        return [self.cell_id(index) for index in range(self.cell_count())]

    @abstractmethod
    def to_json(self) -> Content:
        """The content in plain form: ``{"cells": [{"id", "source", "outputs"}]}``,
        with ``"execution_count"`` and ``"metadata"`` in the cells that have them."""


class Replica(Editable):
    """One participant's copy of the document, and what a transport needs
    from it."""

    @abstractmethod
    def version(self) -> bytes:
        """What this replica has, as the library encodes it (state or version vector)."""

    @abstractmethod
    def updates_since(self, version: Optional[bytes]) -> bytes:
        """What a peer at `version` misses; everything for None."""

    @abstractmethod
    def apply_update(self, update: bytes) -> None:
        """Apply bytes that came from a peer."""

    @abstractmethod
    def take_updates(self) -> List[bytes]:
        """The updates of the local edits made since the last call, in order."""

    @abstractmethod
    def snapshot(self) -> bytes:
        """The whole document as the library persists it."""

    @abstractmethod
    def decode_snapshot(self, data: bytes) -> None:
        """Read a snapshot into a new, empty document of the library (timed as the decode)."""

    @abstractmethod
    def batch(self) -> Any:
        """A context manager: the edits made inside travel as one update."""

    @abstractmethod
    def has_more_than(self, version: bytes) -> bool:
        """Whether a peer at `version` must be sent something."""

    @abstractmethod
    def fingerprint(self) -> Any:
        """Equal (==) on two replicas exactly when they hold the same operations."""


class Oracle(Editable):
    """A plain list of cells that receives the same edits, in the order they
    were issued. It is the expected result wherever a scenario defines one."""

    def __init__(self) -> None:
        self.cells: List[Cell] = []

    def load(self, cells: List[Cell]) -> None:
        self.cells = [make_cell(c["id"], c["source"], c["outputs"]) for c in cells]

    def cell_count(self) -> int:
        return len(self.cells)

    def cell_id(self, index: int) -> str:
        return self.cells[index]["id"]

    def insert_cell(self, index: int, cell_id: str, source: str) -> None:
        self.cells.insert(index, make_cell(cell_id, source))

    def delete_cell(self, index: int) -> None:
        if 0 <= index < len(self.cells):
            del self.cells[index]

    def move_cell(self, from_index: int, to_index: int) -> None:
        if 0 <= from_index < len(self.cells):
            self.cells.insert(to_index, self.cells.pop(from_index))

    def text_length(self, cell: int) -> int:
        return len(self.cells[cell]["source"])

    def insert_text(self, cell: int, position: int, text: str) -> None:
        if 0 <= cell < len(self.cells):
            source = self.cells[cell]["source"]
            self.cells[cell]["source"] = source[:position] + text + source[position:]

    def delete_text(self, cell: int, position: int, length: int) -> None:
        if 0 <= cell < len(self.cells):
            source = self.cells[cell]["source"]
            self.cells[cell]["source"] = source[:position] + source[position + length :]

    def set_source(self, cell: int, text: str) -> None:
        self.cells[cell]["source"] = text

    def append_output(self, cell: int, text: str) -> None:
        outputs = self.cells[cell]["outputs"]
        if outputs:
            outputs[-1] += text
        else:
            outputs.append(text)

    def set_execution_count(self, cell: int, count: int) -> None:
        if 0 <= cell < len(self.cells):
            self.cells[cell]["execution_count"] = count

    def set_metadata(self, cell: int, key: str, value: str) -> None:
        if 0 <= cell < len(self.cells):
            self.cells[cell].setdefault("metadata", {})[key] = value

    def to_json(self) -> Content:
        return {
            "cells": [
                plain_cell(
                    c["id"], c["source"], list(c["outputs"]), c.get("execution_count"), c.get("metadata")
                )
                for c in self.cells
            ]
        }
