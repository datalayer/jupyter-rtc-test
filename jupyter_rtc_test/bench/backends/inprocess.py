"""A session in one process: a hub replica relays updates between client
replicas, as a room server does, without a network.

What it measures is the library (or the notebook model) alone: the cost of
edits, of applying updates, and the bytes a transport would have to carry.
"""

from __future__ import annotations

from typing import Callable, Dict, List, Optional

from ..model import Cell, Content, Replica
from .base import Session

HUB_PEER = 1_000_000


class InProcessSession(Session):
    def __init__(self, level: str, backend: str, factory: Callable[[int], Replica]):
        super().__init__()
        self.level = level
        self.backend = backend
        self._factory = factory
        self._hub_peer = HUB_PEER
        self.hub: Optional[Replica] = None
        # What a slow consumer has not read yet, by client.
        self._held: Dict[int, List[bytes]] = {}

    async def start(self, clients: int, cells: List[Cell]) -> None:
        self.hub = self._factory(self._hub_peer)
        self.replicas = [self._factory(index + 1) for index in range(clients)]
        self.connected = set(range(clients))
        self.replicas[0].load(cells)
        await self.settle()

    async def stop(self) -> None:
        self.replicas = []
        self.connected = set()
        self.hub = None

    def _deliver(self, source: Optional[int], update: bytes) -> None:
        """The fan-out of an update: a slow consumer's share waits."""
        size = len(update)
        for index in self.connected:
            if index != source:
                if index in self.lagging:
                    self._held.setdefault(index, []).append(update)
                else:
                    self.replicas[index].apply_update(update)
                self.wire.down(size)

    def _relay(self, source: Optional[int], update: bytes) -> None:
        if source is not None:
            self.wire.up(len(update))
            self.hub.apply_update(update)
        self._deliver(source, update)

    def slow(self, client: int, seconds: float) -> None:
        super().slow(client, seconds)
        if seconds <= 0:
            for update in self._held.pop(client, []):
                self.replicas[client].apply_update(update)

    async def settle(self) -> None:
        # One pass is enough: applying a remote update creates no local one.
        for index in sorted(self.connected):
            for update in self.replicas[index].take_updates():
                self._relay(index, update)
        for update in self.hub.take_updates():
            self._relay(None, update)

    def _sync(self, client: int) -> None:
        """The two-way catch-up of a (re)connecting client."""
        replica = self.replicas[client]
        replica.take_updates()  # what it queued offline travels in the catch-up
        wire = self.wire
        version = replica.version()
        wire.sync(len(version))
        missing = self.hub.updates_since(version)
        wire.sync(len(missing))
        replica.apply_update(missing)
        hub_version = self.hub.version()
        wire.sync(len(hub_version))
        if not replica.has_more_than(hub_version):
            return
        offline_edits = replica.updates_since(hub_version)
        wire.sync(len(offline_edits))
        self.hub.apply_update(offline_edits)
        self._deliver(client, offline_edits)

    async def join(self) -> int:
        self.replicas.append(self._factory(len(self.replicas) + 1))
        client = len(self.replicas) - 1
        self.connected.add(client)
        self._sync(client)
        return client

    async def disconnect(self, client: int) -> None:
        self.connected.discard(client)

    async def reconnect(self, client: int) -> None:
        self.connected.add(client)
        self._sync(client)

    async def reseed(self) -> None:
        content = self.hub.to_json()
        self._hub_peer += 1
        self.hub = self._factory(self._hub_peer)
        self.hub.load(content["cells"])
        self.hub.take_updates()
        for client in sorted(self.connected):
            self._sync(client)

    def hub_content(self) -> Optional[Content]:
        return self.hub.to_json()
