"""The backends, by level and name.

A backend is a function that returns a `Session`. Levels:

- ``crdt``: the CRDT library alone (pycrdt, loro), in one process;
- ``notebook``: the notebook model (jupyter_ydoc, loro-sync), in one process;
- ``wire``: a room server and clients over websockets on localhost;
- ``jupyter``: a Jupyter server with its collaboration extension.
"""

from __future__ import annotations

from typing import Callable, Dict, Tuple

from .base import BACKENDS, LEVELS, BackendUnavailable, Session, Unsupported, WireStats


def _crdt_yjs() -> Session:
    from .crdt import YjsCrdtReplica
    from .inprocess import InProcessSession

    return InProcessSession("crdt", "yjs", YjsCrdtReplica)


def _crdt_loro() -> Session:
    from .crdt import LoroCrdtReplica
    from .inprocess import InProcessSession

    return InProcessSession("crdt", "loro", LoroCrdtReplica)


def _notebook_yjs() -> Session:
    from .inprocess import InProcessSession
    from .notebook import YNotebookReplica

    return InProcessSession("notebook", "yjs", YNotebookReplica)


def _notebook_loro() -> Session:
    from .inprocess import InProcessSession
    from .notebook import LoroNotebookReplica

    return InProcessSession("notebook", "loro", LoroNotebookReplica)


def _wire_yjs() -> Session:
    from .wire_yjs import YjsWireSession

    return YjsWireSession()


def _wire_loro() -> Session:
    from .wire_loro import LoroWireSession

    return LoroWireSession()


def _jupyter_yjs() -> Session:
    from .jupyter_yjs import JupyterCollaborationSession

    return JupyterCollaborationSession()


def _jupyter_loro() -> Session:
    from .jupyter_loro import JupyterLoroSession

    return JupyterLoroSession()


REGISTRY: Dict[Tuple[str, str], Callable[[], Session]] = {
    ("crdt", "yjs"): _crdt_yjs,
    ("crdt", "loro"): _crdt_loro,
    ("notebook", "yjs"): _notebook_yjs,
    ("notebook", "loro"): _notebook_loro,
    ("wire", "yjs"): _wire_yjs,
    ("wire", "loro"): _wire_loro,
    ("jupyter", "yjs"): _jupyter_yjs,
    ("jupyter", "loro"): _jupyter_loro,
}


def create_session(level: str, backend: str) -> Session:
    """A new session; `BackendUnavailable` when the backend cannot run here."""
    try:
        factory = REGISTRY[(level, backend)]
    except KeyError:
        raise BackendUnavailable(f"No backend {backend!r} at level {level!r}") from None
    try:
        return factory()
    except ImportError as error:
        raise BackendUnavailable(f"{level}/{backend}: {error}") from error


__all__ = [
    "BACKENDS",
    "LEVELS",
    "REGISTRY",
    "BackendUnavailable",
    "Session",
    "Unsupported",
    "WireStats",
    "create_session",
]
