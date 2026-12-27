"""The wire layer: a room server and clients over websockets on localhost,
for the y-protocol (pycrdt.websocket) and for loro-sync."""

import pytest

from jupyter_rtc_test.bench.backends import create_session
from jupyter_rtc_test.bench.model import make_cell

CELLS = [make_cell("a", "alpha"), make_cell("b", "beta"), make_cell("c", "")]

pytestmark = pytest.mark.parametrize("backend", ["yjs", "loro"])


async def _session(backend, clients=3):
    session = create_session("wire", backend)
    await session.start(clients, CELLS)
    return session


def _contents(session):
    return [session.replicas[index].to_json() for index in sorted(session.connected)]


async def test_clients_start_with_the_same_cells(backend):
    session = await _session(backend)
    try:
        assert _contents(session) == [{"cells": CELLS}] * 3
        assert session.hub_content() == {"cells": CELLS}
        assert session.wire.sync_bytes > 0
    finally:
        await session.stop()


async def test_an_edit_reaches_every_client(backend):
    session = await _session(backend)
    try:
        session.wire.reset()
        session.replicas[0].insert_text(0, 5, " typed")
        session.replicas[1].insert_cell(3, "d", "delta")
        session.replicas[2].append_output(1, "printed")
        await session.settle()
        contents = _contents(session)
        assert contents[0] == contents[1] == contents[2] == session.hub_content()
        assert contents[0]["cells"][0]["source"] == "alpha typed"
        assert [cell["id"] for cell in contents[0]["cells"]] == ["a", "b", "c", "d"]
        assert contents[0]["cells"][1]["outputs"] == ["printed"]
        assert session.wire.up_messages == 3
        assert session.wire.up_bytes > 0 and session.wire.down_bytes > 0
    finally:
        await session.stop()


async def test_concurrent_typing_converges(backend):
    session = await _session(backend)
    try:
        for _ in range(5):
            for index, replica in enumerate(session.replicas):
                replica.insert_text(0, index, "xyz")
            await session.settle()
        contents = _contents(session)
        assert contents[0] == contents[1] == contents[2] == session.hub_content()
        assert len(contents[0]["cells"][0]["source"]) == len("alpha") + 45
    finally:
        await session.stop()


async def test_a_late_joiner_receives_the_document(backend):
    session = await _session(backend, clients=1)
    try:
        session.replicas[0].insert_text(2, 0, "history")
        await session.settle()
        session.wire.reset()
        joined = await session.join()
        await session.settle()
        assert session.replicas[joined].to_json() == session.replicas[0].to_json()
        assert session.wire.sync_bytes > 0 and session.wire.up_bytes == 0
    finally:
        await session.stop()


async def test_offline_edits_are_exchanged_on_reconnect(backend):
    session = await _session(backend, clients=2)
    try:
        await session.disconnect(1)
        session.replicas[1].insert_text(1, 0, "offline ")
        session.replicas[0].insert_text(0, 0, "online ")
        await session.settle()
        assert session.replicas[1].to_json()["cells"][0]["source"] == "alpha"
        await session.reconnect(1)
        await session.settle()
        contents = _contents(session)
        assert contents[0] == contents[1] == session.hub_content()
        assert contents[0]["cells"][0]["source"] == "online alpha"
        assert contents[0]["cells"][1]["source"] == "offline beta"
    finally:
        await session.stop()


async def test_reseed_rebuilds_the_room_from_its_content(backend):
    session = await _session(backend, clients=2)
    try:
        await session.reseed()
        await session.settle()
        contents = _contents(session)
        assert contents[0] == contents[1] == session.hub_content()
        ids = [cell["id"] for cell in contents[0]["cells"]]
        if backend == "yjs":
            # Two histories of the same file: the cells are there twice.
            assert sorted(ids) == ["a", "a", "b", "b", "c", "c"]
        else:
            assert ids == ["a", "b", "c"]
    finally:
        await session.stop()
