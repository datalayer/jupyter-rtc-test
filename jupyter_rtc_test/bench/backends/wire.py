"""A session over real websockets on localhost: one room server, N clients.

The clients live in the harness process, each with its own socket and its
own replica. The room server runs in the same event loop (the `wire` level)
or in another process (the `jupyter` level). A subclass says how its protocol
frames a sync and an update; the session counts every frame it sends or
receives on the client side.
"""

from __future__ import annotations

import asyncio
import time
from abc import abstractmethod
from typing import Any, List, Optional

from websockets.asyncio.client import connect
from websockets.exceptions import ConnectionClosed

from ..model import Cell, Replica
from .base import NotConverged, Session

# How long a sync or a settle may take before the run is declared stuck.
TIMEOUT_SECONDS = 60.0
# A settle wakes on every frame; this is only the poll for what no frame tells.
POLL_SECONDS = 0.002


class WireClient:
    __slots__ = ("index", "replica", "socket", "reader", "synced", "state", "error", "delay", "reads_until")

    def __init__(self, index: int, replica: Replica):
        self.index = index
        self.replica = replica
        self.socket: Any = None
        self.reader: Optional[asyncio.Task] = None
        self.synced = asyncio.Event()
        self.state: dict = {}
        self.error: Optional[str] = None
        # A slow consumer: it leaves what arrives unread for `delay` seconds,
        # then reads for as long, and so on.
        self.delay = 0.0
        self.reads_until = 0.0


class WireSession(Session):
    def __init__(self) -> None:
        super().__init__()
        self._clients: List[WireClient] = []
        self._waiter: Optional[asyncio.Future] = None

    # -- what a protocol provides

    @abstractmethod
    async def _start_server(self, cells: List[Cell]) -> None: ...

    @abstractmethod
    async def _stop_server(self) -> None: ...

    @abstractmethod
    def _url(self) -> str: ...

    @abstractmethod
    def _new_replica(self, peer: int) -> Replica: ...

    @abstractmethod
    async def _hello(self, client: WireClient) -> None:
        """The first frames of a connection."""

    @abstractmethod
    async def _on_frame(self, client: WireClient, frame: bytes) -> None: ...

    @abstractmethod
    def _update_frame(self, update: bytes) -> bytes: ...

    def _server_fingerprint(self) -> Any:
        """The server document's fingerprint, when it is in this process."""
        return None

    # Whether the first client writes the initial cells (else the server has them).
    client_loads = True

    # -- waking the settle

    def _poke(self) -> None:
        waiter = self._waiter
        if waiter is not None and not waiter.done():
            waiter.set_result(None)

    async def _wait_activity(self) -> None:
        loop = asyncio.get_running_loop()
        self._waiter = loop.create_future()
        handle = loop.call_later(POLL_SECONDS, self._poke)
        try:
            await self._waiter
        finally:
            handle.cancel()
            self._waiter = None

    # -- connections

    async def _read(self, client: WireClient) -> None:
        loop = asyncio.get_running_loop()
        try:
            async for frame in client.socket:
                if client.delay and loop.time() >= client.reads_until:
                    await asyncio.sleep(client.delay)
                    client.reads_until = loop.time() + client.delay
                await self._on_frame(client, frame)
                self._poke()
        except ConnectionClosed:
            pass

    async def _connect(self, client: WireClient) -> None:
        client.synced = asyncio.Event()
        client.state = {}
        client.socket = await connect(
            self._url(), compression=None, max_size=None, ping_interval=None
        )
        client.reader = asyncio.create_task(self._read(client))
        await self._hello(client)
        try:
            await asyncio.wait_for(client.synced.wait(), TIMEOUT_SECONDS)
        except asyncio.TimeoutError:
            raise NotConverged(f"Client {client.index} did not finish its sync") from None
        self.connected.add(client.index)

    async def _close(self, client: WireClient) -> None:
        self.connected.discard(client.index)
        if client.socket is not None:
            await client.socket.close()
            client.socket = None
        if client.reader is not None:
            try:
                await client.reader
            except asyncio.CancelledError:
                pass
            client.reader = None

    def _add_client(self) -> WireClient:
        client = WireClient(len(self._clients), self._new_replica(len(self._clients) + 1))
        self._clients.append(client)
        self.replicas.append(client.replica)
        return client

    # -- Session

    async def start(self, clients: int, cells: List[Cell]) -> None:
        await self._start_server(cells)
        first = self._add_client()
        await self._connect(first)
        if self.client_loads:
            first.replica.load(cells)
        await self.settle()
        for _ in range(clients - 1):
            await self._connect(self._add_client())
        await self.settle()

    async def stop(self) -> None:
        for client in self._clients:
            await self._close(client)
        await self._stop_server()
        self._clients = []
        self.replicas = []

    def slow(self, client: int, seconds: float) -> None:
        super().slow(client, seconds)
        self._clients[client].delay = max(0.0, seconds)
        self._clients[client].reads_until = 0.0

    async def settle(self) -> None:
        clients = [self._clients[index] for index in sorted(self.connected)]
        for client in clients:
            for update in client.replica.take_updates():
                frame = self._update_frame(update)
                self.wire.up(len(frame))
                await client.socket.send(frame)
        # A slow consumer sends as the others do; nobody waits for it.
        clients = [client for client in clients if client.index not in self.lagging]
        if not clients:
            return
        loop = asyncio.get_running_loop()
        deadline = loop.time() + TIMEOUT_SECONDS
        while True:
            started = time.perf_counter_ns()
            prints = [client.replica.fingerprint() for client in clients]
            reference = self._server_fingerprint()
            if reference is None:
                reference = prints[0]
            agreed = all(value == reference for value in prints)
            self.check_ns += time.perf_counter_ns() - started
            if agreed:
                return
            for client in clients:
                if client.error:
                    raise NotConverged(f"Client {client.index}: {client.error}")
            if loop.time() > deadline:
                raise NotConverged(f"{len(clients)} clients did not converge")
            await self._wait_activity()

    async def join(self) -> int:
        client = self._add_client()
        await self._connect(client)
        return client.index

    async def disconnect(self, client: int) -> None:
        await self._close(self._clients[client])

    async def reconnect(self, client: int) -> None:
        target = self._clients[client]
        target.replica.take_updates()  # offline edits travel in the catch-up
        await self._connect(target)
