"""Correctness checks every replica must pass, whatever its library or level.

The test modules of the `crdt` and `notebook` layers run them on both
backends.
"""

from __future__ import annotations

from typing import Callable, List

from jupyter_rtc_test.bench.model import Oracle, Replica, make_cell

Factory = Callable[[int], Replica]

CELLS = [make_cell("a", "alpha"), make_cell("b", "beta", ["out"]), make_cell("c", "")]


def sync(source: Replica, target: Replica) -> None:
    """Deliver the local updates of `source` to `target`."""
    for update in source.take_updates():
        target.apply_update(update)


def pair(factory: Factory) -> List[Replica]:
    """Two replicas that hold the same cells."""
    first, second = factory(1), factory(2)
    first.load(CELLS)
    sync(first, second)
    second.take_updates()
    return [first, second]


def check_edits_match_the_oracle(factory: Factory) -> None:
    replica, oracle = factory(1), Oracle()
    for target in (replica, oracle):
        target.load(CELLS)
        target.insert_text(0, 5, "!")
        target.insert_text(0, 0, ">")
        target.delete_text(1, 1, 2)
        target.insert_cell(1, "d", "delta")
        target.move_cell(0, 2)
        target.delete_cell(3)
        target.set_source(0, "replaced")
        target.append_output(1, "one ")
        target.append_output(1, "two")
    assert replica.to_json() == oracle.to_json()
    assert replica.cell_count() == 3
    assert replica.text_length(0) == len("replaced")


def check_load_replaces_the_content(factory: Factory) -> None:
    replica = factory(1)
    replica.load(CELLS)
    replica.load([make_cell("z", "only")])
    assert replica.to_json() == {"cells": [make_cell("z", "only")]}


def check_updates_reach_a_peer(factory: Factory) -> None:
    first, second = pair(factory)
    assert second.to_json() == first.to_json() == {"cells": CELLS}
    first.insert_text(2, 0, "typed")
    first.append_output(0, "printed")
    sync(first, second)
    assert second.to_json() == first.to_json()
    assert second.to_json()["cells"][2]["source"] == "typed"
    assert second.to_json()["cells"][0]["outputs"] == ["printed"]


def check_one_update_per_edit(factory: Factory) -> None:
    first, _ = pair(factory)
    first.insert_text(0, 0, "x")
    first.insert_text(0, 1, "y")
    updates = first.take_updates()
    assert len(updates) == 2
    assert all(isinstance(update, bytes) and update for update in updates)
    assert first.take_updates() == []


def check_remote_updates_are_not_sent_back(factory: Factory) -> None:
    first, second = pair(factory)
    first.insert_text(0, 0, "x")
    sync(first, second)
    assert second.take_updates() == []


def check_concurrent_typing_converges(factory: Factory) -> None:
    first, second = pair(factory)
    first.insert_text(0, 0, "AAA")
    second.insert_text(0, 5, "BBB")
    sync(first, second)
    sync(second, first)
    assert first.to_json() == second.to_json()
    source = first.to_json()["cells"][0]["source"]
    assert len(source) == len("alpha") + 6
    assert "AAA" in source and "BBB" in source


def check_concurrent_cell_inserts_converge(factory: Factory) -> None:
    first, second = pair(factory)
    first.insert_cell(0, "x", "from first")
    second.insert_cell(3, "y", "from second")
    sync(first, second)
    sync(second, first)
    assert first.to_json() == second.to_json()
    assert sorted(cell["id"] for cell in first.to_json()["cells"]) == ["a", "b", "c", "x", "y"]


def check_delete_reaches_a_peer(factory: Factory) -> None:
    first, second = pair(factory)
    first.delete_text(0, 0, 3)
    first.delete_cell(2)
    sync(first, second)
    assert second.to_json() == first.to_json()
    assert second.fingerprint() == first.fingerprint()
    assert [cell["id"] for cell in second.to_json()["cells"]] == ["a", "b"]


def check_fingerprint_tells_replicas_apart(factory: Factory) -> None:
    first, second = pair(factory)
    assert first.fingerprint() == second.fingerprint()
    first.insert_text(0, 0, "x")
    assert first.fingerprint() != second.fingerprint()
    sync(first, second)
    assert first.fingerprint() == second.fingerprint()


def check_catch_up_both_ways(factory: Factory) -> None:
    """Two replicas edit while apart, then exchange what the other misses."""
    first, second = pair(factory)
    first.insert_text(0, 0, "one")
    second.insert_text(1, 0, "two")
    second.insert_cell(3, "late", "")
    first.take_updates()
    second.take_updates()
    second.apply_update(first.updates_since(second.version()))
    first.apply_update(second.updates_since(first.version()))
    assert first.to_json() == second.to_json()
    assert first.to_json()["cells"][0]["source"] == "onealpha"
    assert first.to_json()["cells"][1]["source"] == "twobeta"
    assert first.cell_count() == 4


def check_snapshot_restores_a_replica(factory: Factory) -> None:
    first, _ = pair(factory)
    first.insert_text(0, 0, "x")
    restored = factory(3)
    restored.apply_update(first.snapshot())
    assert restored.to_json() == first.to_json()
    assert restored.take_updates() == []
    assert first.updates_since(None)


CHECKS = [
    check_edits_match_the_oracle,
    check_load_replaces_the_content,
    check_updates_reach_a_peer,
    check_one_update_per_edit,
    check_remote_updates_are_not_sent_back,
    check_concurrent_typing_converges,
    check_concurrent_cell_inserts_converge,
    check_delete_reaches_a_peer,
    check_fingerprint_tells_replicas_apart,
    check_catch_up_both_ways,
    check_snapshot_restores_a_replica,
]
