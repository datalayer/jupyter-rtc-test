"""The CRDT-library layer: pycrdt (Yjs) and loro, through the same checks."""

import pytest
from loro import ExportMode, LoroDoc
from pycrdt import Array, Doc, Text

from jupyter_rtc_test.bench.backends.crdt import LoroCrdtReplica, YjsCrdtReplica
from jupyter_rtc_test.tests.replica_checks import CHECKS, pair, sync

REPLICAS = {"yjs": YjsCrdtReplica, "loro": LoroCrdtReplica}


@pytest.mark.parametrize("check", CHECKS, ids=lambda check: check.__name__[len("check_") :])
@pytest.mark.parametrize("backend", sorted(REPLICAS))
def test_replica(backend, check):
    check(REPLICAS[backend])


def test_pycrdt_update_round_trip():
    """What the Yjs replica relies on: an update per transaction, a state
    vector to ask for a difference."""
    doc = Doc(client_id=1)
    text = doc.get("text", type=Text)
    updates = []
    doc.observe(lambda event: updates.append(event.update))
    text.insert(0, "hello")
    with doc.transaction():
        text.insert(5, " world")
        del text[0:1]
    assert len(updates) == 2
    peer = Doc(client_id=2)
    for update in updates:
        peer.apply_update(update)
    assert str(peer.get("text", type=Text)) == "ello world"
    # A peer that has everything is still sent the delete set: it is not in
    # the state vector. Without a deletion the difference is the empty update.
    assert doc.get_state() == peer.get_state()
    assert doc.get_update(peer.get_state()) != b"\x00\x00"
    plain, same = Doc(client_id=3), Doc(client_id=4)
    plain.get("text", type=Text).insert(0, "hello")
    same.apply_update(plain.get_update())
    assert plain.get_update(same.get_state()) == b"\x00\x00"
    same.get("array", type=Array).append(1)
    assert plain.get_update(same.get_state()) == b"\x00\x00"
    assert same.get_update(plain.get_state()) != b"\x00\x00"


def test_loro_update_round_trip():
    """What the Loro replica relies on: an update per commit, a version
    vector to ask for a difference."""
    doc = LoroDoc()
    doc.peer_id = 1
    updates = []
    subscription = doc.subscribe_local_update(lambda update: updates.append(update) or True)
    text = doc.get_text("text")
    text.insert(0, "hello")
    doc.commit()
    text.insert(5, " world")
    text.delete(0, 1)
    doc.commit()
    assert len(updates) == 2
    peer = LoroDoc()
    for update in updates:
        peer.import_(update)
    assert peer.get_text("text").to_string() == "ello world"
    assert peer.oplog_vv.encode() == doc.oplog_vv.encode()
    assert LoroDoc().oplog_vv.encode() == b"\x00"
    missing = doc.export(ExportMode.Updates(LoroDoc().oplog_vv))
    fresh = LoroDoc()
    fresh.import_(missing)
    assert fresh.get_text("text").to_string() == "ello world"
    subscription.unsubscribe()


def test_concurrent_move_of_one_cell():
    """Yjs has no move: two clients that move the same cell each delete it and
    insert a copy, and both copies stay. Loro's movable list moves it once."""
    first, second = pair(YjsCrdtReplica)
    first.move_cell(0, 2)
    second.move_cell(0, 2)
    sync(first, second)
    sync(second, first)
    assert first.to_json() == second.to_json()
    assert [cell["id"] for cell in first.to_json()["cells"]] == ["b", "c", "a", "a"]

    first, second = pair(LoroCrdtReplica)
    first.move_cell(0, 2)
    second.move_cell(0, 2)
    sync(first, second)
    sync(second, first)
    assert first.to_json() == second.to_json()
    assert [cell["id"] for cell in first.to_json()["cells"]] == ["b", "c", "a"]
