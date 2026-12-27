"""The Yjs wire: a `pycrdt.websocket` room server and y-protocol clients.

The client speaks the y-protocol as the browser's y-websocket provider does:
sync step 1 and 2 both ways on connect, then one update message per local
transaction. It never sends back what it received (pycrdt's own `Provider`
does, which would count remote updates twice).

The server has no store: nothing is persisted on either wire backend.
"""

from __future__ import annotations

import asyncio
from typing import Any, List, Optional

from pycrdt import (
    Array,
    Doc,
    Snapshot,
    create_sync_message,
    create_update_message,
    read_message,
    write_message,
)
from pycrdt.websocket import WebsocketServer, YRoom
from websockets.asyncio.server import serve
from websockets.exceptions import ConnectionClosed

from ..model import Cell, Content, Replica, to_nbformat
from .docs import canonical_snapshot
from .notebook import YNotebookReplica, ycells_content
from .wire import WireClient, WireSession

# y-protocol: message type, then sync message type.
MESSAGE_SYNC = 0
SYNC_STEP1 = 0
SYNC_STEP2 = 1
SYNC_UPDATE = 2

ROOM_PATH = "/rtc-test"


class _Channel:
    """A `websockets` server connection as the channel pycrdt expects."""

    def __init__(self, websocket: Any):
        self._websocket = websocket
        self.path = websocket.request.path

    def __aiter__(self) -> "_Channel":
        return self

    async def __anext__(self) -> bytes:
        try:
            return await self._websocket.recv()
        except ConnectionClosed:
            raise StopAsyncIteration from None

    async def send(self, message: bytes) -> None:
        try:
            await self._websocket.send(message)
        except ConnectionClosed:
            pass

    async def recv(self) -> bytes:
        return await self._websocket.recv()


class YjsProtocolSession(WireSession):
    """The client side of the y-protocol, whatever serves the room."""

    backend = "yjs"

    def _new_replica(self, peer: int) -> Replica:
        return YNotebookReplica(peer)

    async def _hello(self, client: WireClient) -> None:
        frame = create_sync_message(client.replica.doc)
        self.wire.sync(len(frame))
        await client.socket.send(frame)

    async def _on_frame(self, client: WireClient, frame: bytes) -> None:
        if frame[0] != MESSAGE_SYNC:
            return  # awareness
        kind = frame[1]
        payload = read_message(frame[2:])
        if kind == SYNC_UPDATE:
            self.wire.down(len(frame))
            client.replica.apply_update(payload)
            return
        self.wire.sync(len(frame))
        if kind == SYNC_STEP1:
            reply = bytes((MESSAGE_SYNC, SYNC_STEP2)) + write_message(
                client.replica.updates_since(payload)
            )
            self.wire.sync(len(reply))
            await client.socket.send(reply)
            client.state["answered"] = True
        elif kind == SYNC_STEP2:
            client.replica.apply_update(payload)
            client.state["received"] = True
        if client.state.get("answered") and client.state.get("received"):
            client.synced.set()

    def _update_frame(self, update: bytes) -> bytes:
        return create_update_message(update)


class YjsWireSession(YjsProtocolSession):
    level = "wire"

    def __init__(self) -> None:
        super().__init__()
        self._rooms: Optional[WebsocketServer] = None
        self._rooms_task: Optional[asyncio.Task] = None
        self._listener: Any = None
        self._room: Optional[YRoom] = None
        self._port = 0

    def _on_server_message(self, message: bytes) -> bool:
        # Called before the room handles the message, in the same step: the
        # settle that this wakes runs after the message is applied.
        self._poke()
        return False

    async def _serve(self, websocket: Any) -> None:
        await self._rooms.serve(_Channel(websocket))

    async def _open_room(self, doc: Optional[Doc] = None) -> None:
        if doc is None:
            self._room = await self._rooms.get_room(ROOM_PATH)
        else:
            self._room = YRoom(ready=True, ydoc=doc)
            self._rooms.rooms[ROOM_PATH] = self._room
        self._room.on_message = self._on_server_message

    async def _start_server(self, cells: List[Cell]) -> None:
        self._rooms = WebsocketServer(auto_clean_rooms=False)
        self._rooms_task = asyncio.create_task(self._rooms.start())
        await self._rooms.started.wait()
        await self._open_room()
        self._listener = await serve(
            self._serve, "127.0.0.1", 0, compression=None, max_size=None, ping_interval=None
        )
        self._port = self._listener.sockets[0].getsockname()[1]

    async def _stop_server(self) -> None:
        if self._listener is not None:
            self._listener.close()
            await self._listener.wait_closed()
            self._listener = None
        if self._rooms is not None:
            await self._rooms.stop()
            await self._rooms_task
            self._rooms = None

    def _url(self) -> str:
        return f"ws://127.0.0.1:{self._port}{ROOM_PATH}"

    def _server_fingerprint(self) -> Any:
        return canonical_snapshot(Snapshot.from_doc(self._room.ydoc).encode())

    def hub_content(self) -> Optional[Content]:
        return ycells_content(self._room.ydoc.get("cells", type=Array))

    async def reseed(self) -> None:
        from jupyter_ydoc import YNotebook

        content = self.hub_content()
        online = sorted(self.connected)
        for index in online:
            await self.disconnect(index)
        await self._rooms.delete_room(name=ROOM_PATH)
        doc = Doc()
        YNotebook(doc).set(to_nbformat(content["cells"]))
        await self._open_room(doc)
        for index in online:
            await self.reconnect(index)
