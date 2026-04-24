import os
import shutil
import tempfile
from contextlib import contextmanager
from pathlib import Path

import pkg_resources

from scrapyd import Config
from scrapyd.exceptions import BadEggError
from scrapyd.utils import initialize_component


def activate_egg(eggpath):
    """Activate a Scrapy egg file. This is meant to be used from egg runners
    to activate a Scrapy egg file. Don't use it from other code as it may
    leave unwanted side effects.
    """
    pass


@contextmanager
def project_environment(project):
    pass


def main():
    pass


if __name__ == "__main__":
    main()
