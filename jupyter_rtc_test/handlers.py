"""Jupyter RTC Test handlers."""

import json

import tornado
from jupyter_server.base.handlers import APIHandler, JupyterHandler
from jupyter_server.extension.handler import ExtensionHandlerJinjaMixin, ExtensionHandlerMixin

from .bench import results


# pylint: disable=W0223
class BaseTemplateHandler(ExtensionHandlerJinjaMixin, ExtensionHandlerMixin, JupyterHandler):
    """The Base handler for the templates."""


class IndexHandler(BaseTemplateHandler):
    """The dashboard page."""

    @tornado.web.authenticated
    def get(self):
        self.write(self.render_template("index.html"))


class ResultSetsHandler(ExtensionHandlerMixin, APIHandler):
    """The result sets of the results directory, newest first."""

    @tornado.web.authenticated
    def get(self):
        sets = [
            {"name": path.stem, "modified": path.stat().st_mtime, "bytes": path.stat().st_size}
            for path in results.list_result_sets(self.settings["rtc_test_results_dir"])
        ]
        self.finish(json.dumps({"result_sets": sets}))


class ResultSetHandler(ExtensionHandlerMixin, APIHandler):
    """The records of one result set."""

    @tornado.web.authenticated
    def get(self, name):
        path = results.result_path(self.settings["rtc_test_results_dir"], name)
        if not path.is_file():
            raise tornado.web.HTTPError(404, f"No result set {name}")
        self.finish(json.dumps({"name": name, "records": results.read_records(path)}))
