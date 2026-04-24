import socket
from datetime import datetime, timedelta
from html import escape
from pathlib import Path
from textwrap import dedent, indent
from urllib.parse import quote, urlsplit

from scrapy.utils.misc import load_object
from twisted.application.service import IServiceCollection
from twisted.python import filepath
from twisted.web import resource, static

from scrapyd.interfaces import IEggStorage, IPoller, ISpiderScheduler
from scrapyd.utils import local_items


# Use local DirectoryLister class.
class File(static.File):
    def directoryListing(self):
        pass


# Add "Last modified" column.
class DirectoryLister(static.DirectoryLister):
    template = """<html>
<head>
<title>%(header)s</title>
<style>
.even-dir { background-color: #efe0ef }
.even { background-color: #eee }
.odd-dir {background-color: #f0d0ef }
.odd { background-color: #dedede }
.icon { text-align: center }
.listing {
    margin-left: auto;
    margin-right: auto;
    width: 50%%;
    padding: 0.1em;
    }

body { border: 0; padding: 0; margin: 0; background-color: #efefef; }
h1 {padding: 0.1em; background-color: #777; color: white; border-bottom: thin white dashed;}

</style>
</head>

<body>
<h1>%(header)s</h1>

<table>
    <thead>
        <tr>
            <th>Filename</th>
            <th>Size</th>
            <th>Last modified</th>
            <th>Content type</th>
            <th>Content encoding</th>
        </tr>
    </thead>
    <tbody>
%(tableContent)s
    </tbody>
</table>

</body>
</html>
"""

    linePattern = """<tr class="%(class)s">
    <td><a href="%(href)s">%(text)s</a></td>
    <td>%(size)s</td>
    <td>%(modified)s</td>
    <td>%(type)s</td>
    <td>%(encoding)s</td>
</tr>
"""

    def _getFilesAndDirectories(self, directory):
        pass


def _get_file_url(base, directory, job, extension):
    pass


class Root(resource.Resource):
    def __init__(self, config, app):
        super().__init__()

        self.app = app
        self.logs_dir = config.get("logs_dir", "logs")
        self.items_dir = config.get("items_dir", "")
        self.debug = config.getboolean("debug", False)
        self.runner = config.get("runner", "scrapyd.runner")
        self.prefix_header = config.get("prefix_header", "x-forwarded-prefix")
        self.local_items = local_items(self.items_dir, urlsplit(self.items_dir))
        self.node_name = config.get("node_name", socket.gethostname())

        if self.logs_dir:
            self.putChild(b"logs", File(self.logs_dir, "text/plain"))
        if self.local_items:
            self.putChild(b"items", File(self.items_dir, "text/plain"))

        for service_name, service_path in config.items("services", default=[]):
            if service_path:
                service_cls = load_object(service_path)
                self.putChild(service_name.encode(), service_cls(self))

        # Add web UI last, since its behavior can depend on others' presence.
        self.putChild(b"", Home(self))
        self.putChild(b"jobs", Jobs(self))

    def update_projects(self):
        pass

    def get_log_url(self, job):
        pass

    def get_item_url(self, job):
        pass

    @property
    def launcher(self):
        pass

    @property
    def scheduler(self):
        pass

    @property
    def eggstorage(self):
        pass

    @property
    def poller(self):
        pass


class PrefixHeaderMixin:
    def get_base_path(self, txrequest):
        pass


class Home(PrefixHeaderMixin, resource.Resource):
    def __init__(self, root):
        super().__init__()
        self.root = root

    def prepare_projects(self):
        pass

    def render_GET(self, txrequest):
        pass


def no_microseconds(timelike):
    # microsecond for datetime, microseconds for timedelta.
    pass


class Jobs(PrefixHeaderMixin, resource.Resource):
    def __init__(self, root):
        super().__init__()
        self.root = root

        self.headers = [
            "Project",
            "Spider",
            "Job",
            "PID",
            "Start",
            "Runtime",
            "Finish",
            "Log",
        ]
        # Hide the Items column if items_dir isn't local.
        if self.root.local_items:
            self.headers.append("Items")
        # Hide the Cancel column if no cancel.json webservice.
        if b"cancel.json" in self.root.children:
            self.headers.append("Cancel")

    def cancel_button(self, project, job):
        pass

    def html_log_url(self, job):
        pass

    def html_item_url(self, job):
        pass

    def prepare_headers(self):
        pass

    def prepare_row(self, row):
        pass

    def prepare_pending(self):
        pass

    def prepare_running(self):
        pass

    def prepare_finished(self):
        pass

    def render_GET(self, txrequest):
        pass
