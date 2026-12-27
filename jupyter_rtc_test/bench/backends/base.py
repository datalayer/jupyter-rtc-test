"""The backend interface: a session of replicas that edit one document."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List, Optional

from ..model import Cell, Content, Replica

LEVELS = ("crdt", "notebook", "wire", "jupyter")
BACKENDS = ("yjs", "loro")


class BackendUnavailable(Exception):
    """The backend does not exist at this level, or what it needs is missing."""


class Unsupported(Exception):
    """The backend cannot play this step of a scenario."""


class NotConverged(Exception):
    """The replicas did not reach the same state in time."""


class WireStats:
    """Bytes and messages a session put on the wire.

    `up` is client to server, `down` is server to clients (the fan-out),
    `sync` is what an initial sync or a catch-up exchanges in both directions.
    """

    __slots__ = ("up_bytes", "up_messages", "down_bytes", "down_messages", "sync_bytes", "sync_messages")

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self.up_bytes = 0
        self.up_messages = 0
        self.down_bytes = 0
        self.down_messages = 0
        self.sync_bytes = 0
        self.sync_messages = 0

    def up(self, size: int) -> None:
        self.up_bytes += size
        self.up_messages += 1

    def down(self, size: int) -> None:
        self.down_bytes += size
        self.down_messages += 1

    def sync(self, size: int) -> None:
        self.sync_bytes += size
        self.sync_messages += 1

    @property
    def total_bytes(self) -> int:
        return self.up_bytes + self.down_bytes + self.sync_bytes


class Session(ABC):
    """A server (the hub) and the clients connected to it.

    Edits are made on `replicas[i]`, synchronously. Nothing travels until
    `settle()`, which delivers everything and returns when every connected
    replica holds the same operations: what clients do between two settles is
    concurrent. A client in `lagging` is a slow consumer: it sends as the
    others do and receives late, and a settle does not wait for it.
    """

    level: str = ""
    backend: str = ""

    def __init__(self) -> None:
        self.wire = WireStats()
        self.replicas: List[Replica] = []
        self.connected: set = set()
        self.lagging: set = set()
        # Nanoseconds a settle spent comparing the replicas: the harness's
        # own work, which a run takes out of what it measures.
        self.check_ns = 0

    @abstractmethod
    async def start(self, clients: int, cells: List[Cell]) -> None:
        """Open the session with `clients` replicas that all hold `cells`."""

    @abstractmethod
    async def stop(self) -> None: ...

    @abstractmethod
    async def settle(self) -> None: ...

    @abstractmethod
    async def join(self) -> int:
        """A new client joins and syncs. Returns its index in `replicas`."""

    @abstractmethod
    async def disconnect(self, client: int) -> None:
        """The client goes offline; it keeps its replica and may edit it."""

    @abstractmethod
    async def reconnect(self, client: int) -> None:
        """The client comes back and catches up, both ways."""

    def slow(self, client: int, seconds: float) -> None:
        """The client reads what the server sends `seconds` late and the
        settles stop waiting for it; with 0 it reads at once again and the
        next settle waits for it."""
        if seconds > 0:
            self.lagging.add(client)
        else:
            self.lagging.discard(client)

    async def leave(self, client: int) -> None:
        """The client is gone for good."""
        await self.disconnect(client)

    async def reseed(self) -> None:
        """The server drops its document and builds a new one from the content
        (what happens when the file changes out of band or the room is
        recreated), then every client catches up with its old replica."""
        raise Unsupported(f"{self.level}/{self.backend} has no reseed")

    def hub_content(self) -> Optional[Content]:
        """The server's content, when the session can read it."""
        return None
