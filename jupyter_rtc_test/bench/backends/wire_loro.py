"""The Loro wire: a `loro_sync.rooms` room server and loro-sync clients.

The room is of the `notebook` kind. The client here is a thin one that speaks
the loro-sync protocol directly (SYNC_REQUEST, SYNC_SNAPSHOT or UPDATE,
SYNC_DONE, then UPDATE frames): `loro_sync.client.RoomClient` takes its place
when it exists.

The server has a memory store and never autosaves during a run: nothing is
persisted on either wire backend.
"""

from __future__ import annotations

from typing import Any, List, Optional

from ..model import Cell, Content, Replica, to_nbformat
from .base import BackendUnavailable
from .notebook import LoroNotebookReplica, loro_notebook_content
from .wire import WireClient, WireSession

try:
    from loro_sync import protocol
    from loro_sync.kinds.notebook import NotebookModel
    from loro_sync.rooms import MemoryStore, RoomServer, serve_websockets
except ImportError as error:  # the package is being rewritten: say what is missing
    raise BackendUnavailable(f"loro-sync's rooms are not importable: {error}") from error

ROOM_ID = "rtc-test"
NEVER = 24 * 3600.0


class LoroProtocolSession(WireSession):
    """The client side of the loro-sync protocol, whatever serves the room."""

    backend = "loro"

    def _new_replica(self, peer: int) -> Replica:
        return LoroNotebookReplica(peer)

    async def _hello(self, client: WireClient) -> None:
        version = client.replica.version()
        payload = b"" if protocol.is_empty_version(version) else version
        frame = protocol.encode(protocol.SYNC_REQUEST, payload)
        self.wire.sync(len(frame))
        await client.socket.send(frame)

    async def _on_frame(self, client: WireClient, frame: bytes) -> None:
        kind = frame[0]
        if kind == protocol.UPDATE:
            if client.synced.is_set():
                self.wire.down(len(frame))
            else:
                self.wire.sync(len(frame))
            client.replica.apply_update(frame[1:])
        elif kind == protocol.SYNC_SNAPSHOT:
            self.wire.sync(len(frame))
            client.replica.apply_update(frame[1:])
        elif kind == protocol.SYNC_DONE:
            self.wire.sync(len(frame))
            server_version = frame[1:]
            if client.replica.has_more_than(server_version):
                push = protocol.encode(
                    protocol.UPDATE, client.replica.updates_since(server_version)
                )
                self.wire.sync(len(push))
                await client.socket.send(push)
            client.synced.set()
        elif kind == protocol.ERROR:
            code, message = protocol.decode_error(frame[1:])
            client.error = f"{code}: {message}"

    def _update_frame(self, update: bytes) -> bytes:
        return protocol.encode(protocol.UPDATE, update)


class LoroWireSession(LoroProtocolSession):
    level = "wire"

    def __init__(self) -> None:
        super().__init__()
        self._store: Optional[MemoryStore] = None
        self._rooms: Optional[RoomServer] = None
        self._listener: Any = None
        self._port = 0

    async def _start_server(self, cells: List[Cell]) -> None:
        session = self

        class _Rooms(RoomServer):
            def receive(self, connection: Any, frame: bytes) -> None:
                super().receive(connection, frame)
                session._poke()

        self._store = MemoryStore()
        self._rooms = _Rooms(
            self._store,
            autosave_delay=NEVER,
            autosave_max_delay=NEVER,
            canonical_interval=NEVER,
            idle_timeout=NEVER,
        )
        self._listener = await serve_websockets(
            self._rooms, "127.0.0.1", 0, ping_interval=None
        )
        self._port = self._listener.sockets[0].getsockname()[1]

    async def _stop_server(self) -> None:
        if self._listener is not None:
            self._listener.close()
            await self._listener.wait_closed()
            self._listener = None
        if self._rooms is not None:
            await self._rooms.shutdown()
            self._rooms = None

    def _url(self) -> str:
        return protocol.room_url(f"ws://127.0.0.1:{self._port}", protocol.KIND_NOTEBOOK, ROOM_ID)

    def _room(self) -> Any:
        return self._rooms.get_room(protocol.KIND_NOTEBOOK, ROOM_ID)

    def _server_fingerprint(self) -> Any:
        room = self._room()
        return room.doc.oplog_vv if room is not None else None

    def hub_content(self) -> Optional[Content]:
        room = self._room()
        return loro_notebook_content(NotebookModel(room.doc)) if room is not None else None

    async def reseed(self) -> None:
        content = self.hub_content()
        online = sorted(self.connected)
        for index in online:
            await self.disconnect(index)
        await self._rooms.evict(protocol.KIND_NOTEBOOK, ROOM_ID, save=False)
        # The next cold load finds the file's content and no CRDT history.
        self._store.snapshots.pop((protocol.KIND_NOTEBOOK, ROOM_ID), None)
        await self._store.save_canonical(
            protocol.KIND_NOTEBOOK, ROOM_ID, to_nbformat(content["cells"])
        )
        for index in online:
            await self.reconnect(index)
