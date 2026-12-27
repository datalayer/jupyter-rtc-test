"""The transport half of a replica, per CRDT library."""

from __future__ import annotations

from contextlib import contextmanager
from typing import Any, Iterator, List, Optional

from loro import ExportMode, LoroDoc, VersionVector
from pycrdt import Doc, Snapshot, TransactionEvent

from ..model import Replica

# Yjs encodes "nothing" as this update.
Y_EMPTY_UPDATE = b"\x00\x00"


class YDocReplica(Replica):
    """A replica held in a pycrdt (Yjs) document."""

    def __init__(self, peer: int):
        self.doc = Doc(client_id=peer)
        self._pending: List[bytes] = []
        self._remote = False
        self._subscription = self.doc.observe(self._on_transaction)
        self._print = _Fingerprint()

    def _on_transaction(self, event: TransactionEvent) -> None:
        # The document reports every transaction; only the local ones travel.
        if not self._remote:
            self._pending.append(event.update)

    def version(self) -> bytes:
        return self.doc.get_state()

    def updates_since(self, version: Optional[bytes]) -> bytes:
        return self.doc.get_update(version) if version is not None else self.doc.get_update()

    def apply_update(self, update: bytes) -> None:
        if update == Y_EMPTY_UPDATE:
            return
        self._remote = True
        try:
            self.doc.apply_update(update)
        finally:
            self._remote = False

    def take_updates(self) -> List[bytes]:
        pending, self._pending = self._pending, []
        return pending

    def snapshot(self) -> bytes:
        return self.doc.get_update()

    def decode_snapshot(self, data: bytes) -> None:
        Doc().apply_update(data)

    def batch(self) -> Any:
        return self.doc.transaction()

    def has_more_than(self, version: bytes) -> bool:
        # The delete set is not in the state vector: the y-protocol always
        # answers a sync step 1 with a step 2.
        return True

    def fingerprint(self) -> tuple:
        # State vector and delete set: a deletion does not move the state vector.
        # Decoded and sorted: two encodings of one snapshot may order clients differently.
        return self._print.of(self.doc)


class _Fingerprint:
    """The canonical snapshot of a Yjs document, decoded again only when its
    encoding changed: a settle asks for it on every frame, of every replica,
    and most of them did not move in between."""

    __slots__ = ("_data", "_value")

    def __init__(self) -> None:
        self._data: Optional[bytes] = None
        self._value: tuple = ()

    def of(self, doc: Doc) -> tuple:
        data = Snapshot.from_doc(doc).encode()
        if data != self._data:
            self._data = data
            self._value = canonical_snapshot(data)
        return self._value


def canonical_snapshot(data: bytes) -> tuple:
    """A Yjs snapshot (delete set, then state vector) as sorted tuples."""
    position = 0

    def number() -> int:
        nonlocal position
        value = shift = 0
        while True:
            byte = data[position]
            position += 1
            value |= (byte & 0x7F) << shift
            if byte < 0x80:
                return value
            shift += 7

    deleted = []
    for _ in range(number()):
        client = number()
        deleted.append((client, tuple((number(), number()) for _ in range(number()))))
    state = [(number(), number()) for _ in range(number())]
    if position != len(data):
        raise ValueError("Unexpected bytes after a Yjs snapshot")
    return tuple(sorted(deleted)), tuple(sorted(state))


class LoroDocReplica(Replica):
    """A replica held in a Loro document."""

    def __init__(self, peer: int):
        self.doc = LoroDoc()
        self.doc.peer_id = peer
        self._batching = False
        self._pending: List[bytes] = []
        self._subscription = self.doc.subscribe_local_update(self._on_local_update)

    def _on_local_update(self, update: bytes) -> bool:
        self._pending.append(update)
        return True

    def version(self) -> bytes:
        return self.doc.oplog_vv.encode()

    def updates_since(self, version: Optional[bytes]) -> bytes:
        since = VersionVector.decode(version) if version else VersionVector()
        return self.doc.export(ExportMode.Updates(since))

    def apply_update(self, update: bytes) -> None:
        self.doc.import_(update)

    def apply_updates(self, updates: List[bytes]) -> None:
        """Apply what arrived together in one pass, as loro-sync's client does."""
        if len(updates) == 1:
            self.doc.import_(updates[0])
        else:
            self.doc.import_batch(updates)
            self.doc.free_diff_calculator()

    def take_updates(self) -> List[bytes]:
        pending, self._pending = self._pending, []
        return pending

    def snapshot(self) -> bytes:
        return self.doc.export(ExportMode.Snapshot())

    def decode_snapshot(self, data: bytes) -> None:
        LoroDoc().import_(data)

    def commit(self) -> None:
        """Commit the pending edits, unless a batch is open."""
        if not self._batching:
            self.doc.commit()

    @contextmanager
    def batch(self) -> Iterator[None]:
        self._batching = True
        try:
            yield
        finally:
            self._batching = False
            self.doc.commit()

    def has_more_than(self, version: bytes) -> bool:
        # The version vector covers every operation, deletions included.
        return not VersionVector.decode(version).includes_vv(self.doc.oplog_vv)

    def fingerprint(self) -> VersionVector:
        # Compared with ==: two encodings of one vector may order peers differently.
        return self.doc.oplog_vv
