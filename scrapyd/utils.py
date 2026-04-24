from pathlib import Path

from scrapy.utils.misc import load_object
from twisted.python import filepath

from scrapyd.exceptions import DirectoryTraversalError


def initialize_component(config, setting, default, *args):
    pass


def local_items(items_dir, parsed):
    pass


def get_file_path(directory, project, spider, job):
    # https://docs.twisted.org/en/stable/api/twisted.python.filepath.FilePath.html
    pass


def get_spider_queues(config):
    """Return a dict of Spider Queues keyed by project name"""
    pass


def get_project_list(config):
    """Get list of projects by inspecting the eggs storage and the ones defined in
    the scrapy.cfg [settings] section
    """
    pass
