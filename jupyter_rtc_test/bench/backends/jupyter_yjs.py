"""The full Jupyter stack on Yjs: a Jupyter server with jupyter-collaboration
(jupyter-server-ydoc), started as a process on a free localhost port, and
y-protocol clients on a notebook file.

The server loads the notebook from the file, saves it back, and keeps its
updates in its store, as it does for JupyterLab. The harness cannot read the
server's document: convergence is checked between the clients.
"""

from __future__ import annotations

import asyncio
import json
import os
import secrets
import shutil
import socket
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from typing import List, Optional

from ..model import Cell, to_nbformat
from .base import BackendUnavailable
from .wire_yjs import YjsProtocolSession

NOTEBOOK = "rtc-test.ipynb"
START_TIMEOUT_SECONDS = 90.0


def _free_port() -> int:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


class JupyterCollaborationSession(YjsProtocolSession):
    level = "jupyter"
    # The server loads the cells from the notebook file.
    client_loads = False

    def __init__(self) -> None:
        try:
            import jupyter_server_ydoc  # noqa: F401
        except ImportError as error:
            raise BackendUnavailable(f"jupyter-collaboration is not installed: {error}") from error
        super().__init__()
        self._process: Optional[subprocess.Popen] = None
        self._directory: Optional[str] = None
        self._room_url = ""

    def _request(self, url: str, method: str = "GET", body: Optional[dict] = None) -> dict:
        request = urllib.request.Request(
            url,
            method=method,
            data=json.dumps(body).encode() if body is not None else None,
            headers={"Authorization": f"token {self._token}", "Content-Type": "application/json"},
        )
        with urllib.request.urlopen(request, timeout=10) as response:
            return json.loads(response.read() or b"{}")

    async def _start_server(self, cells: List[Cell]) -> None:
        self._directory = tempfile.mkdtemp(prefix="rtc-test-jupyter-")
        with open(os.path.join(self._directory, NOTEBOOK), "w") as notebook:
            json.dump(to_nbformat(cells), notebook)
        port = _free_port()
        self._token = secrets.token_hex(16)
        self._log = open(os.path.join(self._directory, "server.log"), "w")
        self._process = subprocess.Popen(
            [
                sys.executable,
                "-m",
                "jupyter_server",
                "--ServerApp.ip=127.0.0.1",
                f"--ServerApp.port={port}",
                "--ServerApp.port_retries=0",
                "--ServerApp.open_browser=False",
                f"--ServerApp.root_dir={self._directory}",
                f"--IdentityProvider.token={self._token}",
            ],
            cwd=self._directory,
            stdout=self._log,
            stderr=subprocess.STDOUT,
        )
        base = f"http://127.0.0.1:{port}"
        loop = asyncio.get_running_loop()
        deadline = loop.time() + START_TIMEOUT_SECONDS
        while True:
            if self._process.poll() is not None:
                raise BackendUnavailable(f"The Jupyter server exited: see {self._log.name}")
            try:
                await asyncio.to_thread(self._request, f"{base}/api/status")
                break
            except (urllib.error.URLError, ConnectionError, TimeoutError):
                if loop.time() > deadline:
                    raise BackendUnavailable("The Jupyter server did not start in time") from None
                await asyncio.sleep(0.25)
        try:
            session = await asyncio.to_thread(
                self._request,
                f"{base}/api/collaboration/session/{NOTEBOOK}",
                "PUT",
                {"format": "json", "type": "notebook"},
            )
        except urllib.error.HTTPError as error:
            raise BackendUnavailable(
                f"The Jupyter server has no collaboration extension ({error.code})"
            ) from error
        self._room_url = (
            f"ws://127.0.0.1:{port}/api/collaboration/room/json:notebook:{session['fileId']}"
            f"?sessionId={session['sessionId']}&token={self._token}"
        )

    async def _stop_server(self) -> None:
        if self._process is not None:
            self._process.terminate()
            try:
                await asyncio.to_thread(self._process.wait, 15)
            except subprocess.TimeoutExpired:
                self._process.kill()
                await asyncio.to_thread(self._process.wait)
            self._process = None
            self._log.close()
        if self._directory is not None:
            shutil.rmtree(self._directory, ignore_errors=True)
            self._directory = None

    def _url(self) -> str:
        return self._room_url
