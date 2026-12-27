from typing import Any, Dict, List

try:
    from ._version import __version__
except ImportError:
    # A source checkout that was not installed: the benchmark runs from it.
    __version__ = "0+source"


def _jupyter_labextension_paths() -> List[Dict[str, str]]:
    return [{
        "src": "labextension",
        "dest": "@datalayer/jupyter-rtc-test"
    }]


def _jupyter_server_extension_points() -> List[Dict[str, Any]]:
    # Imported here: the benchmark commands do not need the server.
    from .application import JupyterRtcTestApp

    return [{
        "module": "jupyter_rtc_test",
        "app": JupyterRtcTestApp,
    }]
