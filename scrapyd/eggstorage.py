import re
import shutil
from glob import escape
from pathlib import Path

from packaging.version import InvalidVersion, Version
from twisted.python import filepath
from zope.interface import implementer

from scrapyd.exceptions import DirectoryTraversalError, EggNotFoundError, ProjectNotFoundError
from scrapyd.interfaces import IEggStorage


def sorted_versions(versions):
    pass


@implementer(IEggStorage)
class FilesystemEggStorage:
    def __init__(self, config):
        self.basedir = config.get("eggs_dir", "eggs")

    def put(self, eggfile, project, version):
        pass

    def get(self, project, version=None):
        pass

    def list(self, project):
        pass

    def list_projects(self):
        pass

    def delete(self, project, version=None):
        pass

    def _egg_path(self, project, version):
        pass

    def _get_path(self, project, *trusted):
        pass
