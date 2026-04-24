import json
import os
from contextlib import suppress
from pathlib import Path
from posixpath import join as urljoin
from urllib.parse import urlsplit

from w3lib.url import path_to_file_uri
from zope.interface import implementer

from scrapyd.interfaces import IEnvironment
from scrapyd.utils import get_file_path, local_items


@implementer(IEnvironment)
class Environment:
    def __init__(self, config, initenv=os.environ):
        self.dbs_dir = config.get("dbs_dir", "dbs")
        self.logs_dir = config.get("logs_dir", "logs")
        self.items_dir = config.get("items_dir", "")
        self.jobs_dir = config.get("jobs_dir", "")
        self.jobs_to_keep = config.getint("jobs_to_keep", 5)
        self.settings = dict(config.items("settings", default=[]))
        self.initenv = initenv

    def get_settings(self, message):
        pass

    def get_environment(self, message, slot):
        pass

    def _get_feeds(self, message, extension):
        pass

    def _prepare_file(self, message, directory, extension):
        pass
