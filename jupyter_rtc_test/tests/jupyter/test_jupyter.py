"""The Jupyter layer: a Jupyter server with jupyter-collaboration, started on
a free localhost port, and clients on a notebook file.

The Loro server path is a slot: its session says it is unavailable."""

import pytest

from jupyter_rtc_test.bench.backends import create_session
from jupyter_rtc_test.bench.backends.base import BackendUnavailable
from jupyter_rtc_test.bench.model import make_cell

CELLS = [make_cell("a", "alpha"), make_cell("b", "beta")]


async def test_clients_edit_a_notebook_through_jupyter_collaboration():
    session = create_session("jupyter", "yjs")
    await session.start(2, CELLS)
    try:
        first, second = (session.replicas[index].to_json() for index in (0, 1))
        assert first == second
        assert [cell["source"] for cell in first["cells"]] == ["alpha", "beta"]
        session.replicas[0].insert_text(0, 5, " typed")
        session.replicas[1].insert_cell(2, "c", "gamma")
        await session.settle()
        first, second = (session.replicas[index].to_json() for index in (0, 1))
        assert first == second
        assert [cell["source"] for cell in first["cells"]] == ["alpha typed", "beta", "gamma"]
    finally:
        await session.stop()


async def test_the_loro_server_is_a_slot():
    with pytest.raises(BackendUnavailable):
        session = create_session("jupyter", "loro")
        await session.start(2, CELLS)
