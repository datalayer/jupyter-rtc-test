"""The CRDT-library level: the cells as each library's own shared types.

No notebook model: an array of maps with a text and an array of texts. A move
is what the library offers: Yjs has none, so a cell is deleted and inserted
again (as JupyterLab does); Loro's movable list moves it. Replacing a source
deletes the text and inserts the new one in both.
"""

from __future__ import annotations

from typing import List

from loro import LoroList, LoroMap, LoroText
from pycrdt import Array, Map, Text

from ..model import Cell, Content
from .base import Unsupported
from .docs import LoroDocReplica, YDocReplica

NO_METADATA = "The cells of the crdt level are a source and outputs: they hold no execution count or metadata"


class YjsCrdtReplica(YDocReplica):
    def __init__(self, peer: int):
        super().__init__(peer)
        self.cells = self.doc.get("cells", type=Array)

    @staticmethod
    def _ycell(cell_id: str, source: str, outputs: List[str]) -> Map:
        return Map(
            {"id": cell_id, "source": Text(source), "outputs": Array([Text(o) for o in outputs])}
        )

    def load(self, cells: List[Cell]) -> None:
        with self.doc.transaction():
            self.cells.clear()
            self.cells.extend([self._ycell(c["id"], c["source"], c["outputs"]) for c in cells])

    def cell_count(self) -> int:
        return len(self.cells)

    def cell_id(self, index: int) -> str:
        return self.cells[index]["id"]

    def insert_cell(self, index: int, cell_id: str, source: str) -> None:
        self.cells.insert(index, self._ycell(cell_id, source, []))

    def delete_cell(self, index: int) -> None:
        del self.cells[index]

    def move_cell(self, from_index: int, to_index: int) -> None:
        with self.doc.transaction():
            cell = self.cells[from_index]
            copy = self._ycell(cell["id"], str(cell["source"]), [str(o) for o in cell["outputs"]])
            del self.cells[from_index]
            self.cells.insert(to_index, copy)

    def text_length(self, cell: int) -> int:
        return len(self.cells[cell]["source"])

    def insert_text(self, cell: int, position: int, text: str) -> None:
        self.cells[cell]["source"].insert(position, text)

    def delete_text(self, cell: int, position: int, length: int) -> None:
        del self.cells[cell]["source"][position : position + length]

    def set_source(self, cell: int, text: str) -> None:
        source = self.cells[cell]["source"]
        with self.doc.transaction():
            source.clear()
            source.insert(0, text)

    def append_output(self, cell: int, text: str) -> None:
        outputs = self.cells[cell]["outputs"]
        count = len(outputs)
        if count == 0:
            outputs.append(Text(text))
        else:
            stream = outputs[count - 1]
            stream.insert(len(stream), text)

    def set_execution_count(self, cell: int, count: int) -> None:
        raise Unsupported(NO_METADATA)

    def set_metadata(self, cell: int, key: str, value: str) -> None:
        raise Unsupported(NO_METADATA)

    def to_json(self) -> Content:
        return {
            "cells": [
                {
                    "id": cell["id"],
                    "source": str(cell["source"]),
                    "outputs": [str(o) for o in cell["outputs"]],
                }
                for cell in self.cells
            ]
        }


class LoroCrdtReplica(LoroDocReplica):
    def __init__(self, peer: int):
        super().__init__(peer)
        self.cells = self.doc.get_movable_list("cells")

    def _write(self, index: int, cell_id: str, source: str, outputs: List[str]) -> None:
        cell = self.cells.insert_container(index, LoroMap())
        cell.insert("id", cell_id)
        text = cell.insert_container("source", LoroText())
        if source:
            text.insert(0, source)
        streams = cell.insert_container("outputs", LoroList())
        for output in outputs:
            stream = streams.push_container(LoroText())
            if output:
                stream.insert(0, output)

    def _source(self, cell: int) -> LoroText:
        return self.cells.get(cell).container.get("source").container

    def load(self, cells: List[Cell]) -> None:
        self.cells.clear()
        for index, cell in enumerate(cells):
            self._write(index, cell["id"], cell["source"], cell["outputs"])
        self.commit()

    def cell_count(self) -> int:
        return len(self.cells)

    def cell_id(self, index: int) -> str:
        return self.cells.get(index).container.get("id").value

    def insert_cell(self, index: int, cell_id: str, source: str) -> None:
        self._write(index, cell_id, source, [])
        self.commit()

    def delete_cell(self, index: int) -> None:
        self.cells.delete(index, 1)
        self.commit()

    def move_cell(self, from_index: int, to_index: int) -> None:
        self.cells.mov(from_index, to_index)
        self.commit()

    def text_length(self, cell: int) -> int:
        return self._source(cell).len_unicode

    def insert_text(self, cell: int, position: int, text: str) -> None:
        self._source(cell).insert(position, text)
        self.commit()

    def delete_text(self, cell: int, position: int, length: int) -> None:
        self._source(cell).delete(position, length)
        self.commit()

    def set_source(self, cell: int, text: str) -> None:
        source = self._source(cell)
        length = source.len_unicode
        if length:
            source.delete(0, length)
        if text:
            source.insert(0, text)
        self.commit()

    def append_output(self, cell: int, text: str) -> None:
        outputs = self.cells.get(cell).container.get("outputs").container
        count = len(outputs)
        if count == 0:
            stream = outputs.push_container(LoroText())
        else:
            stream = outputs.get(count - 1).container
        stream.insert(stream.len_unicode, text)
        self.commit()

    def set_execution_count(self, cell: int, count: int) -> None:
        raise Unsupported(NO_METADATA)

    def set_metadata(self, cell: int, key: str, value: str) -> None:
        raise Unsupported(NO_METADATA)

    def to_json(self) -> Content:
        return {
            "cells": [
                {"id": cell["id"], "source": cell["source"], "outputs": list(cell["outputs"])}
                for cell in self.cells.get_deep_value()
            ]
        }
