"""Plays one scenario against one session and measures it.

The harness stays out of what it measures: an operation is timed with two
`perf_counter_ns` calls around the one call into the backend, its arguments
are drawn before the timer starts, nothing is logged while a run is on, and
durations go into typed arrays.
"""

from __future__ import annotations

import asyncio
import gc
import json
import math
import time
from array import array
from collections import Counter
from typing import Any, Dict, List, Optional, Tuple

from .backends.base import Session, Unsupported
from .model import Oracle, generate_cells
from .rng import Rng, stream_seed
from .scenarios import Scenario

perf_counter_ns = time.perf_counter_ns

# What a client may do to the cell its group shares in a `conflict` step.
CONFLICT_ROLES = ("type", "stream", "count", "meta", "move", "delete", "insert")

# Streams of the seeded generator that are not a client's.
SETUP_STREAM = 1_000_001
SHARED_STREAM = 1_000_002


class Ledger:
    """What the notebook must hold at the end, from the operations the
    clients issued and nothing else: no CRDT, no order of delivery.

    The oracle replays the operations one after the other, which is the
    expected notebook only when nothing is concurrent. The ledger keeps what
    is true in any order:

    - the cells: the loaded ones and every inserted one, each once, without
      the deleted ones. A cell that one client deleted while another moved it
      may be there or not (which of the two wins is the library's choice);
    - the cells nobody moved, in the order they had;
    - in each cell, the characters of its source (the initial ones and every
      one typed into it, as a multiset), the initial ones in their order;
    - in each cell, the text of its outputs: every chunk streamed into it,
      in the order written when one client wrote them all;
    - the execution count and each metadata key of a cell: the last value a
      client wrote, one of them when several clients wrote it at once.

    "At once" is counted in epochs: an epoch ends when a round was delivered
    with every client online and none lagging, so that whatever is issued
    next comes after it on every replica. Two operations of one epoch may be
    concurrent; the ledger then accepts either outcome.

    A deleted character or a replaced source ends what is known of the text
    (two clients may delete the same character). What is left is still
    checked. Every check is one pass over the cells.
    """

    def __init__(self) -> None:
        self.cells: Dict[str, Counter] = {}
        self.initial: Dict[str, str] = {}
        self.order: List[str] = []
        # Output chunks of a cell in the order issued, and who wrote them.
        self.outputs: Dict[str, List[str]] = {}
        self.streamers: Dict[str, set] = {}
        # cell id -> field -> (epoch of the last write, {client: its last value}).
        self.fields: Dict[str, Dict[str, Tuple[int, Dict[int, Any]]]] = {}
        # The epoch of the last deletion and of the last move of a cell.
        self.deleted: Dict[str, int] = {}
        self.moved: Dict[str, int] = {}
        self.epoch = 0
        self.text_known = True

    def load(self, cells: List[Dict[str, Any]]) -> None:
        self.cells = {cell["id"]: Counter(cell["source"]) for cell in cells}
        self.initial = {cell["id"]: cell["source"] for cell in cells}
        self.order = [cell["id"] for cell in cells]
        self.outputs = {cell["id"]: list(cell["outputs"]) for cell in cells if cell["outputs"]}
        self.streamers = {}
        self.fields = {}
        self.deleted = {}
        self.moved = {}
        self.text_known = True

    def synced(self) -> None:
        """Every client holds everything issued so far."""
        self.epoch += 1

    def typed(self, cell_id: str, text: str) -> None:
        self.cells.setdefault(cell_id, Counter()).update(text)

    def inserted(self, cell_id: str, source: str) -> None:
        self.cells.setdefault(cell_id, Counter()).update(source)
        self.initial.setdefault(cell_id, source)

    def text_changed(self) -> None:
        """A character was deleted or a source replaced."""
        self.text_known = False

    def cell_deleted(self, cell_id: str) -> None:
        self.deleted[cell_id] = self.epoch

    def cell_moved(self, cell_id: str) -> None:
        self.moved[cell_id] = self.epoch

    def streamed(self, cell_id: str, client: int, text: str) -> None:
        self.outputs.setdefault(cell_id, []).append(text)
        self.streamers.setdefault(cell_id, set()).add(client)

    def wrote(self, cell_id: str, field: str, client: int, value: Any) -> None:
        """A client set a field of a cell: `execution_count`, or `metadata.<key>`."""
        fields = self.fields.setdefault(cell_id, {})
        entry = fields.get(field)
        if entry is None or entry[0] != self.epoch:
            entry = fields[field] = (self.epoch, {})
        entry[1][client] = value

    def _must_be_there(self, cell_id: str) -> Optional[bool]:
        """True, False, or None when a move and a deletion may have crossed."""
        deleted = self.deleted.get(cell_id)
        if deleted is None:
            return True
        moved = self.moved.get(cell_id)
        if moved is None or moved < deleted:
            return False
        # Moved after its deletion was known: it survived. In the same epoch: either.
        return True if moved > deleted else None

    def differences(self, content: Dict[str, Any]) -> List[str]:
        """How `content` differs from what the operations define; empty when
        it is what they define. Duplicated cell ids are left to the
        scenario's own `unique-cell-ids`."""
        found: List[str] = []
        cells = content["cells"]
        seen = Counter(cell["id"] for cell in cells)
        missing = [cell_id for cell_id in self.cells if cell_id not in seen and self._must_be_there(cell_id)]
        extra = [cell_id for cell_id in seen if cell_id not in self.cells]
        back = [cell_id for cell_id in seen if cell_id in self.deleted and self._must_be_there(cell_id) is False]
        if missing:
            found.append(f"{_count(len(missing), 'cell')} missing ({_some(missing)})")
        if extra:
            found.append(f"{_count(len(extra), 'cell')} that nobody created ({_some(extra)})")
        if back:
            found.append(f"{_count(len(back), 'deleted cell')} still there ({_some(back)})")
        still = set(self.order)
        kept = [cell["id"] for cell in cells if cell["id"] in still and cell["id"] not in self.moved]
        if kept != [cell_id for cell_id in self.order if cell_id in seen and cell_id not in self.moved]:
            if len(kept) == len(set(kept)):
                found.append("cells that nobody moved are in another order")
        short = long = shuffled = 0
        out_short = out_long = out_shuffled = 0
        stale = invented = 0
        where: Dict[str, List[str]] = {}
        for index, cell in enumerate(cells):
            cell_id = cell["id"]
            if cell_id not in self.cells or seen[cell_id] != 1:
                continue
            if self.text_known:
                got, wanted = Counter(cell["source"]), self.cells[cell_id]
                lacks = sum((wanted - got).values())
                added = sum((got - wanted).values())
                short += lacks
                long += added
                if lacks:
                    where.setdefault("short", []).append(str(index))
                if added:
                    where.setdefault("long", []).append(str(index))
                if not lacks and not added and not _is_subsequence(self.initial.get(cell_id, ""), cell["source"]):
                    shuffled += 1
                    where.setdefault("shuffled", []).append(str(index))
            chunks = self.outputs.get(cell_id)
            if chunks or cell["outputs"]:
                written, text = "".join(chunks or ()), "".join(cell["outputs"])
                if written != text:
                    got, wanted = Counter(text), Counter(written)
                    lacks = sum((wanted - got).values())
                    added = sum((got - wanted).values())
                    out_short += lacks
                    out_long += added
                    if lacks:
                        where.setdefault("out_short", []).append(str(index))
                    if added:
                        where.setdefault("out_long", []).append(str(index))
                    # Chunks of two writers at once may interleave; one writer's may not.
                    if not lacks and not added and len(self.streamers.get(cell_id, ())) <= 1:
                        out_shuffled += 1
                        where.setdefault("out_shuffled", []).append(str(index))
            fields = self.fields.get(cell_id, {})
            metadata = cell.get("metadata") or {}
            for field, (_, values) in fields.items():
                value = cell.get(field) if field == "execution_count" else metadata.get(field[len("metadata."):])
                if value not in values.values():
                    stale += 1
                    where.setdefault("stale", []).append(str(index))
            unwritten = sum(1 for key in metadata if f"metadata.{key}" not in fields)
            if cell.get("execution_count") is not None and "execution_count" not in fields:
                unwritten += 1
            if unwritten:
                invented += unwritten
                where.setdefault("invented", []).append(str(index))

        def say(kind: str, text: str) -> None:
            places = list(dict.fromkeys(where[kind]))
            found.append(f"{text} in {'cell' if len(places) == 1 else 'cells'} {_some(places)}")

        if short:
            say("short", f"{_count(short, 'character')} missing")
        if long:
            say("long", f"{_count(long, 'character')} that nobody typed")
        if shuffled:
            say("shuffled", f"the initial text of {_count(shuffled, 'cell')} is not in its order")
        if out_short:
            say("out_short", f"{_count(out_short, 'output character')} missing")
        if out_long:
            say("out_long", f"{_count(out_long, 'output character')} that nobody wrote")
        if out_shuffled:
            say("out_shuffled", f"the output of {_count(out_shuffled, 'cell')} is not in the order written")
        if stale:
            say("stale", f"{_count(stale, 'cell field')} without the last value written")
        if invented:
            say("invented", f"{_count(invented, 'cell field')} that nobody wrote")
        return found


def _count(number: int, noun: str) -> str:
    return f"{number} {noun}" + ("" if number == 1 else "s")


def _some(names: List[str], limit: int = 3) -> str:
    return ", ".join(names[:limit]) + (f" and {len(names) - limit} more" if len(names) > limit else "")


def _is_subsequence(part: str, whole: str) -> bool:
    letters = iter(whole)
    return all(letter in letters for letter in part)


class Run:
    """The state of one run of a scenario."""

    def __init__(self, scenario: Scenario, session: Session, seed: int):
        self.scenario = scenario
        self.session = session
        self.seed = seed
        self.oracle = Oracle()
        self.ledger = Ledger()
        self.clients = int(scenario.params["clients"])
        self.left: set = set()
        self.offline: set = set()
        self._rngs: Dict[int, Rng] = {}
        self.shared = Rng(stream_seed(seed, SHARED_STREAM))
        self.ops = 0
        self.op_ns = array("q")
        self.round_ns = array("q")
        self.join_ns = array("q")
        self.reconnect_ns = array("q")
        self.join_bytes = 0
        self.reconnect_bytes = 0
        self.load_ns = 0
        self.sequence = 0

    def loaded(self, cells: List[Dict[str, Any]]) -> None:
        """Every replica holds `cells`: what is expected starts from them."""
        self.oracle.load(cells)
        self.ledger.load(cells)

    def rng(self, client: int) -> Rng:
        rng = self._rngs.get(client)
        if rng is None:
            rng = self._rngs[client] = Rng(stream_seed(self.seed, client))
        return rng

    def who(self, selector: Any) -> List[int]:
        present = [i for i in range(len(self.session.replicas)) if i not in self.left]
        if selector == "all":
            return present
        if selector == "online":
            return [i for i in present if i not in self.offline]
        if selector == "offline":
            return [i for i in present if i in self.offline]
        if selector == "writer":
            return [present[0]]
        if selector == "last":
            return [present[-1]]
        if selector == "others":
            return present[:-1]
        if isinstance(selector, list):
            return [int(i) for i in selector]
        if isinstance(selector, dict) and set(selector) == {"every", "from"}:
            # One client in `every`, starting with the one at `from`.
            return present[int(selector["from"]) % int(selector["every"]) :: int(selector["every"])]
        raise ValueError(f"Unknown client selector {selector!r}")

    async def _delivered(self, start: int) -> int:
        """Deliver everything; the nanoseconds since `start`, without what
        the session spent comparing the replicas (the harness's own work)."""
        session = self.session
        checked = session.check_ns
        await session.settle()
        return perf_counter_ns() - start - (session.check_ns - checked)

    async def settle(self) -> None:
        self.round_ns.append(await self._delivered(perf_counter_ns()))
        if not self.offline and not self.session.lagging:
            self.ledger.synced()

    # -- steps

    async def step_type(self, phase: Dict[str, Any]) -> None:
        who = self.who(phase.get("who", "all"))
        total = int(phase["ops"])
        per_round = int(phase.get("round", 1))
        chunk = int(phase.get("chunk", 1))
        delete = float(phase.get("delete", 0))
        at = phase.get("at", "random")
        where = phase.get("cell", 0)
        replicas = self.session.replicas
        oracle = self.oracle
        ledger = self.ledger
        op_ns = self.op_ns
        # With a batch, that many keystrokes are written as one update, the
        # way a burst is coalesced; an operation is then one batch.
        coalesce = int(phase.get("batch", 1))
        if coalesce < 1 or (coalesce > 1 and (per_round % coalesce or delete)):
            raise ValueError("A typing round must be a multiple of its batch, without deletions")
        # A burst: some clients write a paste where the others write a keystroke.
        burst = phase.get("burst")
        pasting = set(self.who(burst["who"])) if burst else set()
        # A correction: with this chance a client deletes one character of
        # what it has just typed. Nobody else has seen it, so no one else
        # can have deleted it: the ledger still knows every character.
        correct = float(phase.get("correct", 0))
        if (burst or correct) and (coalesce > 1 or delete):
            raise ValueError("A burst or a correction goes with plain typing, without a batch or deletions")
        done = 0
        while done < total:
            batch = min(per_round, total - done)
            for client in who:
                replica = replicas[client]
                rng = self.rng(client)
                written = 0
                while coalesce > 1 and written < batch:
                    size = min(coalesce, batch - written)
                    count = replica.cell_count()
                    if where == "own":
                        cell = client % count
                    elif where == "random":
                        cell = rng.below(count)
                    else:
                        cell = min(int(where), count - 1)
                    length = replica.text_length(cell)
                    edits = []
                    for _ in range(size):
                        if at == "end":
                            position = length
                        elif at == "start":
                            position = 0
                        else:
                            position = rng.below(length + 1)
                        edits.append((position, rng.text(chunk)))
                        length += chunk
                    cell_id = replica.cell_id(cell)
                    start = perf_counter_ns()
                    with replica.batch():
                        for position, text in edits:
                            replica.insert_text(cell, position, text)
                    op_ns.append(perf_counter_ns() - start)
                    for position, text in edits:
                        oracle.insert_text(cell, position, text)
                        ledger.typed(cell_id, text)
                    written += size
                for _ in range(batch if coalesce == 1 else 0):
                    count = replica.cell_count()
                    if where == "own":
                        cell = client % count
                    elif where == "random":
                        cell = rng.below(count)
                    else:
                        cell = min(int(where), count - 1)
                    length = replica.text_length(cell)
                    if delete and length > 0 and rng.chance(delete):
                        position = rng.below(length)
                        start = perf_counter_ns()
                        replica.delete_text(cell, position, 1)
                        op_ns.append(perf_counter_ns() - start)
                        oracle.delete_text(cell, position, 1)
                        ledger.text_changed()
                    else:
                        if at == "end":
                            position = length
                        elif at == "start":
                            position = 0
                        else:
                            position = rng.below(length + 1)
                        text = rng.text(int(burst["chunk"]) if client in pasting else chunk)
                        cell_id = replica.cell_id(cell)
                        start = perf_counter_ns()
                        replica.insert_text(cell, position, text)
                        op_ns.append(perf_counter_ns() - start)
                        oracle.insert_text(cell, position, text)
                        if correct and rng.chance(correct):
                            typo = rng.below(len(text))
                            start = perf_counter_ns()
                            replica.delete_text(cell, position + typo, 1)
                            op_ns.append(perf_counter_ns() - start)
                            oracle.delete_text(cell, position + typo, 1)
                            text = text[:typo] + text[typo + 1 :]
                        ledger.typed(cell_id, text)
            done += batch
            self.ops += batch * len(who)
            await self.settle()

    async def step_cells(self, phase: Dict[str, Any]) -> None:
        who = self.who(phase.get("who", "all"))
        total = int(phase["ops"])
        per_round = int(phase.get("round", 1))
        cell_size = int(phase.get("cell_size", 20))
        mix = phase.get("mix") or {"insert": 1, "delete": 1, "move": 1}
        kinds = [kind for kind in ("insert", "delete", "move") if mix.get(kind)]
        weights = [int(mix[kind]) for kind in kinds]
        weight_sum = sum(weights)
        replicas = self.session.replicas
        oracle = self.oracle
        op_ns = self.op_ns
        done = 0
        while done < total:
            batch = min(per_round, total - done)
            for client in who:
                replica = replicas[client]
                rng = self.rng(client)
                for _ in range(batch):
                    count = replica.cell_count()
                    pick = rng.below(weight_sum)
                    kind = kinds[-1]
                    for candidate, weight in zip(kinds, weights):
                        if pick < weight:
                            kind = candidate
                            break
                        pick -= weight
                    if count <= 1 and kind != "insert" and "insert" in kinds:
                        kind = "insert"
                    if kind == "insert":
                        index = rng.below(count + 1)
                        self.sequence += 1
                        cell_id = f"new-{client}-{self.sequence}"
                        source = rng.text(cell_size)
                        start = perf_counter_ns()
                        replica.insert_cell(index, cell_id, source)
                        op_ns.append(perf_counter_ns() - start)
                        oracle.insert_cell(index, cell_id, source)
                        self.ledger.inserted(cell_id, source)
                    elif kind == "delete":
                        index = rng.below(count)
                        cell_id = replica.cell_id(index)
                        start = perf_counter_ns()
                        replica.delete_cell(index)
                        op_ns.append(perf_counter_ns() - start)
                        oracle.delete_cell(index)
                        self.ledger.cell_deleted(cell_id)
                    else:
                        source_index = rng.below(count)
                        target_index = rng.below(count)
                        cell_id = replica.cell_id(source_index)
                        start = perf_counter_ns()
                        replica.move_cell(source_index, target_index)
                        op_ns.append(perf_counter_ns() - start)
                        oracle.move_cell(source_index, target_index)
                        self.ledger.cell_moved(cell_id)
            done += batch
            self.ops += batch * len(who)
            await self.settle()

    async def step_stream(self, phase: Dict[str, Any]) -> None:
        client = self.who(phase.get("who", "writer"))[0]
        total = int(phase["ops"])
        per_round = int(phase.get("round", 1))
        chunk = int(phase.get("chunk", 40))
        replica = self.session.replicas[client]
        cell = min(int(phase.get("cell", 0)), replica.cell_count() - 1)
        cell_id = replica.cell_id(cell)
        rng = self.rng(client)
        oracle = self.oracle
        op_ns = self.op_ns
        # With a batch, that many chunks are written as one update, the way a
        # server coalesces a burst of output; an operation is then one batch.
        batch = int(phase.get("batch", 1))
        if batch < 1 or per_round % batch:
            raise ValueError("A stream's round must be a multiple of its batch")
        index = 0
        while index < total:
            texts = [rng.text(chunk) for _ in range(min(batch, total - index))]
            if batch == 1:
                start = perf_counter_ns()
                replica.append_output(cell, texts[0])
                op_ns.append(perf_counter_ns() - start)
            else:
                start = perf_counter_ns()
                with replica.batch():
                    for text in texts:
                        replica.append_output(cell, text)
                op_ns.append(perf_counter_ns() - start)
            for text in texts:
                oracle.append_output(cell, text)
                self.ledger.streamed(cell_id, client, text)
            index += len(texts)
            if index % per_round == 0:
                await self.settle()
        self.ops += total
        if total % per_round:
            await self.settle()

    async def step_load(self, phase: Dict[str, Any]) -> None:
        client = self.who(phase.get("who", "writer"))[0]
        cells = generate_cells(
            self.shared,
            int(phase["cells"]),
            int(phase.get("cell_size", 0)),
            int(phase.get("outputs", 0)),
            int(phase.get("output_size", 0)),
        )
        replica = self.session.replicas[client]
        start = perf_counter_ns()
        replica.load(cells)
        elapsed = perf_counter_ns() - start
        self.op_ns.append(elapsed)
        self.load_ns += elapsed
        self.loaded(cells)
        self.ops += 1
        await self.settle()

    async def step_offline(self, phase: Dict[str, Any]) -> None:
        for client in self.who(phase.get("who", "last")):
            await self.session.disconnect(client)
            self.offline.add(client)

    async def step_online(self, phase: Dict[str, Any]) -> None:
        wire = self.session.wire
        who = self.who(phase.get("who", "offline"))
        if phase.get("together"):
            # Every one of them comes back at once: one catch-up of all.
            before = wire.total_bytes
            start = perf_counter_ns()
            await asyncio.gather(*(self.session.reconnect(client) for client in who))
            self.reconnect_ns.append(await self._delivered(start))
            self.reconnect_bytes += wire.total_bytes - before
            self.offline.difference_update(who)
            return
        for client in who:
            before = wire.total_bytes
            start = perf_counter_ns()
            await self.session.reconnect(client)
            self.reconnect_ns.append(await self._delivered(start))
            self.reconnect_bytes += wire.total_bytes - before
            self.offline.discard(client)

    async def _join(self) -> int:
        wire = self.session.wire
        before = wire.total_bytes
        start = perf_counter_ns()
        client = await self.session.join()
        self.join_ns.append(await self._delivered(start))
        self.join_bytes += wire.total_bytes - before
        return client

    async def step_join(self, phase: Dict[str, Any]) -> None:
        for _ in range(int(phase.get("count", 1))):
            await self._join()

    async def step_leave(self, phase: Dict[str, Any]) -> None:
        for client in self.who(phase.get("who", "last")):
            await self.session.leave(client)
            self.left.add(client)

    async def step_churn(self, phase: Dict[str, Any]) -> None:
        ops = int(phase.get("ops", 20))
        for _ in range(int(phase["cycles"])):
            online = self.who("online")
            if len(online) > 1:
                await self.session.leave(online[-1])
                self.left.add(online[-1])
            await self.step_type(
                {"who": "writer", "ops": ops, "cell": "random", "at": "random", "round": ops}
            )
            await self._join()

    async def step_set_source(self, phase: Dict[str, Any]) -> None:
        who = self.who(phase.get("who", "all"))
        cell = int(phase.get("cell", 0))
        text = self.shared.text(int(phase.get("length", 80)))
        for client in who:
            replica = self.session.replicas[client]
            start = perf_counter_ns()
            replica.set_source(cell, text)
            self.op_ns.append(perf_counter_ns() - start)
        self.oracle.set_source(cell, text)
        self.ledger.text_changed()
        self.ops += len(who)
        await self.settle()

    async def step_move_same(self, phase: Dict[str, Any]) -> None:
        who = self.who(phase.get("who", "all"))
        source_index = int(phase["from"])
        target_index = int(phase["to"])
        for client in who:
            replica = self.session.replicas[client]
            cell_id = replica.cell_id(source_index)
            start = perf_counter_ns()
            replica.move_cell(source_index, target_index)
            self.op_ns.append(perf_counter_ns() - start)
            self.ledger.cell_moved(cell_id)
        self.oracle.move_cell(source_index, target_index)
        self.ops += len(who)
        await self.settle()

    async def step_slow(self, phase: Dict[str, Any]) -> None:
        """Some clients become slow consumers: they read `delay_ms` late and
        the rounds stop waiting for them, so that they edit a notebook that
        is behind the others'. With a delay of 0 they read at once again."""
        seconds = float(phase.get("delay_ms", 0)) / 1000.0
        for client in self.who(phase.get("who", "last")):
            self.session.slow(client, seconds)

    async def step_conflict(self, phase: Dict[str, Any]) -> None:
        """Rounds of edits aimed at the same cells. The clients are taken in
        groups of as many as there are roles; in a round a group shares one
        target cell and each of its clients plays one role on it, the roles
        turning from round to round:

        - ``type``: types in its source; ``stream``: appends to its output;
        - ``count``: sets its execution count; ``meta``: sets its ``tag``;
        - ``move``: moves it; ``delete``: deletes it;
        - ``insert``: inserts a cell after it.

        With more groups than half the cells, several groups share a target.
        The oracle is not fed: nothing here is one after the other.
        """
        who = self.who(phase.get("who", "all"))
        roles = list(phase["roles"])
        for role in roles:
            if role not in CONFLICT_ROLES:
                raise ValueError(f"Unknown role {role!r}; there are: {', '.join(CONFLICT_ROLES)}")
        chunk = int(phase.get("chunk", 1))
        stream_chunk = int(phase.get("stream_chunk", 40))
        cell_size = int(phase.get("cell_size", 20))
        replicas = self.session.replicas
        ledger = self.ledger
        op_ns = self.op_ns
        shared = self.shared
        groups = -(-len(who) // len(roles))
        for turn in range(int(phase["rounds"])):
            # Whoever is online and not lagging holds the same cells in the
            # same order after a round: one listing serves them all.
            apart = self.offline | self.session.lagging
            reference = next((client for client in who if client not in apart), who[0])
            ids = replicas[reference].cell_ids()
            together = {cell_id: index for index, cell_id in enumerate(ids)}
            wanted = max(1, min(groups, len(ids) // 2))
            targets = list(ids)
            for index in range(min(wanted, len(targets))):
                other = index + shared.below(len(targets) - index)
                targets[index], targets[other] = targets[other], targets[index]
            targets = targets[:wanted]
            played = 0
            for place, client in enumerate(who):
                replica = replicas[client]
                rng = self.rng(client)
                role = roles[(place + turn) % len(roles)]
                if client in apart:
                    view = {cell_id: index for index, cell_id in enumerate(replica.cell_ids())}
                else:
                    view = together
                target = targets[(place // len(roles)) % len(targets)] if targets else None
                index = view.get(target)
                if index is None:
                    if role != "insert":
                        continue  # this client's copy does not hold the cell
                    index = -1
                played += 1
                if role == "type":
                    position = rng.below(replica.text_length(index) + 1)
                    text = rng.text(chunk)
                    start = perf_counter_ns()
                    replica.insert_text(index, position, text)
                    op_ns.append(perf_counter_ns() - start)
                    ledger.typed(target, text)
                elif role == "stream":
                    text = rng.text(stream_chunk)
                    start = perf_counter_ns()
                    replica.append_output(index, text)
                    op_ns.append(perf_counter_ns() - start)
                    ledger.streamed(target, client, text)
                elif role == "count":
                    self.sequence += 1
                    value = self.sequence
                    start = perf_counter_ns()
                    replica.set_execution_count(index, value)
                    op_ns.append(perf_counter_ns() - start)
                    ledger.wrote(target, "execution_count", client, value)
                elif role == "meta":
                    self.sequence += 1
                    tag = f"{client}-{self.sequence}"
                    start = perf_counter_ns()
                    replica.set_metadata(index, "tag", tag)
                    op_ns.append(perf_counter_ns() - start)
                    ledger.wrote(target, "metadata.tag", client, tag)
                elif role == "move":
                    to_index = rng.below(len(view))
                    start = perf_counter_ns()
                    replica.move_cell(index, to_index)
                    op_ns.append(perf_counter_ns() - start)
                    ledger.cell_moved(target)
                elif role == "delete":
                    start = perf_counter_ns()
                    replica.delete_cell(index)
                    op_ns.append(perf_counter_ns() - start)
                    ledger.cell_deleted(target)
                else:  # insert
                    self.sequence += 1
                    cell_id = f"new-{client}-{self.sequence}"
                    source = rng.text(cell_size)
                    start = perf_counter_ns()
                    replica.insert_cell(index + 1, cell_id, source)
                    op_ns.append(perf_counter_ns() - start)
                    ledger.inserted(cell_id, source)
            self.ops += played
            await self.settle()

    async def step_reseed(self, phase: Dict[str, Any]) -> None:
        wire = self.session.wire
        before = wire.total_bytes
        start = perf_counter_ns()
        await self.session.reseed()
        self.reconnect_ns.append(await self._delivered(start))
        self.reconnect_bytes += wire.total_bytes - before

    async def play(self) -> None:
        for phase in self.scenario.phases:
            await getattr(self, "step_" + phase["do"].replace("-", "_"))(phase)

    # -- verdicts

    def check(self) -> Dict[str, Any]:
        """Convergence, then the value converged to: against what the
        operations define in any order (the ledger, for every scenario) and
        against the scenario's own expectations (the oracle).

        `difference` is None when the run is correct or the replicas differ;
        when they agree on another value than expected it says how.
        """
        session = self.session
        online = sorted(session.connected)
        contents = [session.replicas[index].to_json() for index in online]
        hub = session.hub_content()
        if hub is not None:
            contents.append(hub)
        reference = contents[0]
        converged = all(content == reference for content in contents[1:])
        anomalies: List[str] = []
        if not converged:
            anomalies.append("replicas differ")
        expected = self.oracle.to_json()
        cells = reference["cells"]
        ids = [cell["id"] for cell in cells]
        verdicts: Dict[str, bool] = {}
        for expectation in self.scenario.expect:
            if expectation == "exact":
                ok = reference == expected
                if not ok:
                    anomalies.append(_describe_difference(reference, expected))
            elif expectation == "unique-cell-ids":
                duplicates = len(ids) - len(set(ids))
                ok = duplicates == 0
                if not ok:
                    anomalies.append(f"{duplicates} duplicated cell ids")
            elif expectation == "cell-count":
                ok = len(cells) == len(expected["cells"])
                if not ok:
                    anomalies.append(f"{len(cells)} cells, expected {len(expected['cells'])}")
            else:  # text-length
                lengths: Dict[str, int] = {}
                for cell in cells:
                    lengths[cell["id"]] = lengths.get(cell["id"], 0) + len(cell["source"])
                wanted = {cell["id"]: len(cell["source"]) for cell in expected["cells"]}
                wrong = [key for key, value in wanted.items() if lengths.get(key) != value]
                ok = not wrong
                if not ok:
                    got = sum(lengths.get(key, 0) for key in wanted)
                    anomalies.append(
                        f"{len(wrong)} cells with a source of the wrong length "
                        f"({got} characters, expected {sum(wanted.values())})"
                    )
            verdicts[expectation] = ok
        differences = self.ledger.differences(reference)
        verdicts["operations"] = not differences
        anomalies.extend(differences)
        wrong = [anomaly for anomaly in anomalies if anomaly != "replicas differ"]
        return {
            "converged": converged,
            "expected": verdicts,
            "anomalies": anomalies,
            "difference": "; ".join(wrong) if converged and wrong else None,
            "ok": converged and all(verdicts.values()),
            "cells": len(cells),
            "content_bytes": len(json.dumps(reference, separators=(",", ":"))),
        }


def _describe_difference(content: Dict[str, Any], expected: Dict[str, Any]) -> str:
    cells, wanted = content["cells"], expected["cells"]
    if len(cells) != len(wanted):
        return f"content differs from the expected one: {len(cells)} cells, expected {len(wanted)}"
    if [c["id"] for c in cells] != [c["id"] for c in wanted]:
        return "content differs from the expected one: cells in another order"
    wrong = sum(1 for a, b in zip(cells, wanted) if a["source"] != b["source"])
    if wrong:
        return f"content differs from the expected one: {wrong} cell sources"
    return "content differs from the expected one: outputs"


def percentile(sorted_values: Any, fraction: float) -> int:
    """Nearest-rank percentile of a sorted sequence."""
    if not sorted_values:
        return 0
    rank = max(1, math.ceil(fraction * len(sorted_values) - 1e-9))
    return sorted_values[min(rank, len(sorted_values)) - 1]


def _distribution(prefix: str, values: array, metrics: Dict[str, float]) -> None:
    ordered = sorted(values)
    metrics[f"{prefix}_p50_ns"] = percentile(ordered, 0.50)
    metrics[f"{prefix}_p95_ns"] = percentile(ordered, 0.95)
    metrics[f"{prefix}_p99_ns"] = percentile(ordered, 0.99)
    metrics[f"{prefix}_max_ns"] = ordered[-1] if ordered else 0


def _rss_bytes() -> int:
    import psutil

    return psutil.Process().memory_info().rss


def _gc_collections() -> int:
    return sum(generation["collections"] for generation in gc.get_stats())


async def run_once(
    scenario: Scenario, session: Session, seed: int
) -> Dict[str, Any]:
    """Play a resolved scenario once on a new session. Returns the verdicts and
    the raw metrics of this repetition; the session is stopped."""
    run = Run(scenario, session, seed)
    setup = scenario.setup
    cells = generate_cells(
        Rng(stream_seed(seed, SETUP_STREAM)),
        int(setup.get("cells", 0)),
        int(setup.get("cell_size", 0)),
        int(setup.get("outputs", 0)),
        int(setup.get("output_size", 0)),
    )
    gc.collect()
    rss_start = _rss_bytes()
    try:
        await session.start(run.clients, cells)
        run.loaded(cells)
        wire = session.wire
        wire.reset()
        snapshot_start = len(session.replicas[0].snapshot())
        collections = _gc_collections()
        cpu_start = time.process_time_ns()
        wall_start = perf_counter_ns()
        await run.play()
        elapsed = perf_counter_ns() - wall_start
        cpu = time.process_time_ns() - cpu_start
        collections = _gc_collections() - collections
        rss_end = _rss_bytes()
        verdict = run.check()
        replica = session.replicas[0]
        encode_start = perf_counter_ns()
        snapshot = replica.snapshot()
        encode_ns = perf_counter_ns() - encode_start
        decode_start = perf_counter_ns()
        replica.decode_snapshot(snapshot)
        decode_ns = perf_counter_ns() - decode_start
        snapshot_end = len(snapshot)
    finally:
        await session.stop()

    measured = sum(run.op_ns) + sum(run.round_ns) + sum(run.join_ns) + sum(run.reconnect_ns)
    metrics: Dict[str, float] = {
        "ops": run.ops,
        "rounds": len(run.round_ns),
        "measured_ns": measured,
        "elapsed_ns": elapsed,
        "cpu_ns": cpu,
        "throughput_ops_s": run.ops / (measured / 1e9) if measured else 0.0,
        "convergence_ns": run.round_ns[-1] if run.round_ns else 0,
        "update_bytes": wire.up_bytes,
        "update_messages": wire.up_messages,
        "fanout_bytes": wire.down_bytes,
        "sync_bytes": wire.sync_bytes,
        "wire_bytes": wire.total_bytes,
        "update_bytes_per_op": wire.up_bytes / run.ops if run.ops else 0.0,
        "snapshot_bytes": snapshot_end,
        "snapshot_growth_bytes": snapshot_end - snapshot_start,
        "snapshot_encode_ns": encode_ns,
        "snapshot_decode_ns": decode_ns,
        "content_bytes": verdict.pop("content_bytes"),
        "rss_retained_bytes": max(0, rss_end - rss_start),
        "gc_collections": collections,
    }
    _distribution("op", run.op_ns, metrics)
    _distribution("round", run.round_ns, metrics)
    # Whether a round takes longer as the history grows: the first tenth of
    # the rounds beside the last tenth.
    tenth = max(1, len(run.round_ns) // 10)
    metrics["round_first_ns"] = percentile(sorted(run.round_ns[:tenth]), 0.50)
    metrics["round_last_ns"] = percentile(sorted(run.round_ns[-tenth:]), 0.50)
    if run.join_ns:
        metrics["join_ns"] = sorted(run.join_ns)[len(run.join_ns) // 2]
        metrics["join_bytes"] = run.join_bytes / len(run.join_ns)
    if run.reconnect_ns:
        metrics["reconnect_ns"] = sorted(run.reconnect_ns)[len(run.reconnect_ns) // 2]
        metrics["reconnect_bytes"] = run.reconnect_bytes / len(run.reconnect_ns)
    if run.load_ns:
        metrics["load_ns"] = run.load_ns
    verdict["metrics"] = metrics
    return verdict


__all__ = ["Run", "Unsupported", "percentile", "run_once"]
