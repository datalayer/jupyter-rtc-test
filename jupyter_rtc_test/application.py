"""The Jupyter RTC Test server extension: it serves the comparison dashboard
and the result sets the dashboard reads."""

from __future__ import annotations

import os

from jupyter_server.extension.application import ExtensionApp, ExtensionAppJinjaMixin
from jupyter_server.utils import url_path_join
from traitlets import Unicode

from .bench.results import DEFAULT_RESULTS_DIR
from .handlers import IndexHandler, ResultSetHandler, ResultSetsHandler

DEFAULT_STATIC_FILES_PATH = os.path.join(os.path.dirname(__file__), "./static")

DEFAULT_TEMPLATE_FILES_PATH = os.path.join(os.path.dirname(__file__), "./templates")


class JupyterRtcTestApp(ExtensionAppJinjaMixin, ExtensionApp):
    """The Jupyter Server extension."""

    name = "jupyter_rtc_test"

    extension_url = "/jupyter_rtc_test"

    load_other_extensions = True

    static_paths = [DEFAULT_STATIC_FILES_PATH]
    template_paths = [DEFAULT_TEMPLATE_FILES_PATH]

    results_dir = Unicode(
        DEFAULT_RESULTS_DIR,
        config=True,
        help="The directory of the result sets (JSON lines) the dashboard shows.",
    )

    def initialize_settings(self):
        self.settings.update({"rtc_test_results_dir": os.path.abspath(self.results_dir)})

    def initialize_handlers(self):
        self.handlers.extend(
            [
                ("jupyter_rtc_test", IndexHandler),
                (url_path_join("jupyter_rtc_test", "results"), ResultSetsHandler),
                (url_path_join("jupyter_rtc_test", r"results/([A-Za-z0-9._-]+)"), ResultSetHandler),
            ]
        )


# -----------------------------------------------------------------------------
# Main entry point
# -----------------------------------------------------------------------------

main = launch_new_instance = JupyterRtcTestApp.launch_instance
