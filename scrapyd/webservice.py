from __future__ import annotations

import functools
import json
import os
import sys
import traceback
import uuid
import zipfile
from collections import defaultdict
from io import BytesIO
from subprocess import PIPE, Popen
from typing import ClassVar

from twisted.logger import Logger
from twisted.web import error, http, resource

from scrapyd.exceptions import EggNotFoundError, ProjectNotFoundError, RunnerError

log = Logger()


def param(
    decoded: str,
    *,
    dest: str | None = None,
    required: bool = True,
    default=None,
    multiple: bool = False,
    type=str,  # noqa: A002 like Click
):
    pass


class SpiderList:
    cache: ClassVar = defaultdict(dict)

    def get(self, project, version, *, runner):
        """Return the ``scrapy list`` output for the project and version, using a cache if possible."""
        pass

    def set(self, project, version, *, runner):
        """Calculate, cache and return the ``scrapy list`` output for the project and version, bypassing the cache."""
        pass

    def delete(self, project, version=None):
        pass


spider_list = SpiderList()


# WebserviceResource
class WsResource(resource.Resource):
    """
    .. versionchanged:: 1.1.0
       Add ``node_name`` to the response in all subclasses.
    """

    json_encoder = json.JSONEncoder()

    def __init__(self, root):
        super().__init__()
        self.root = root

    def render(self, txrequest):
        pass

    def render_OPTIONS(self, txrequest):
        pass

    @functools.cached_property
    def methods(self):
        pass


class DaemonStatus(WsResource):
    """
    .. versionadded:: 1.2.0
    """

    def render_GET(self, txrequest):
        pass


class Schedule(WsResource):
    """
    .. versionchanged:: 1.2.0
       Add ``_version`` and ``jobid`` parameters.
    .. versionchanged:: 1.3.0
       Add ``priority`` parameter.
    """

    @param("project")
    @param("spider")
    @param("_version", dest="version", required=False, default=None)
    # See https://github.com/scrapy/scrapyd/pull/215
    @param("jobid", required=False, default=lambda: uuid.uuid1().hex)
    @param("priority", required=False, default=0, type=float)
    @param("setting", required=False, default=list, multiple=True)
    def render_POST(self, txrequest, project, spider, version, jobid, priority, setting):
        pass


class Cancel(WsResource):
    @param("project")
    @param("job")
    # Instead of os.name, use sys.platform, which disambiguates Cygwin, which implements SIGINT not SIGBREAK.
    # https://cygwin.com/cygwin-ug-net/kill.html
    # https://github.com/scrapy/scrapy/blob/06f9c28/tests/test_crawler.py#L886
    #
    # Use the number 21 for SIGBREAK, because Twisted doesn't recognize "BREAK".
    # https://docs.twistedmatrix.com/en/stable/api/twisted.internet.process._BaseProcess.html#signalProcess
    # https://github.com/twisted/twisted/blob/b3a4d85/src/twisted/internet/process.py#L340
    @param("signal", required=False, default="INT" if sys.platform != "win32" else "21")
    def render_POST(self, txrequest, project, job, signal):
        pass


class AddVersion(WsResource):
    @param("project")
    @param("version")
    @param("egg", type=bytes)
    def render_POST(self, txrequest, project, version, egg):
        pass


class ListProjects(WsResource):
    def render_GET(self, txrequest):
        pass


class ListVersions(WsResource):
    @param("project")
    def render_GET(self, txrequest, project):
        pass


class ListSpiders(WsResource):
    """
    .. versionchanged:: 1.2.0
       Add ``_version`` parameter.
    """

    @param("project")
    @param("_version", dest="version", required=False, default=None)
    def render_GET(self, txrequest, project, version):
        pass


class Status(WsResource):
    """
    .. versionadded:: 1.5.0
    """

    @param("job")
    @param("project", required=False)
    def render_GET(self, txrequest, job, project):
        pass


class ListJobs(WsResource):
    """
    .. versionchanged:: 1.1.0
       Add ``start_time`` to running jobs in the response.
    .. versionchanged:: 1.2.0
       Add ``pid`` to running jobs in the response.
    .. versionchanged:: 1.3.0
       The ``project`` parameter is optional. Add ``project`` to all jobs in the response.
    .. versionchanged:: 1.4.0
       Add ``log_url`` and ``items_url`` to finished jobs in the response.
    .. versionchanged:: 1.5.0
       Add ``version``, ``settings`` and ``args`` to pending jobs in the response.
    """

    @param("project", required=False)
    def render_GET(self, txrequest, project):
        pass


class DeleteProject(WsResource):
    @param("project")
    def render_POST(self, txrequest, project):
        pass

    def _delete_version(self, project, version=None):
        pass


class DeleteVersion(DeleteProject):
    @param("project")
    @param("version")
    def render_POST(self, txrequest, project, version):
        pass
