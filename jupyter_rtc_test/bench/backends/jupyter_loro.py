"""The full Jupyter stack on Loro: the slot for it.

When the Jupyter server serves notebook rooms over loro-sync, this session
starts that server as `jupyter_yjs` starts jupyter-collaboration (a process on
a free localhost port, a notebook file, its room URL), and inherits the client
side from `LoroProtocolSession`. Nothing else in the harness changes: the
scenarios, the measurements and the comparison are the same.
"""

from __future__ import annotations

from .base import BackendUnavailable


class JupyterLoroSession:
    level = "jupyter"
    backend = "loro"

    def __init__(self) -> None:
        raise BackendUnavailable(
            "The Jupyter server does not serve Loro rooms yet: this backend is a slot"
        )
