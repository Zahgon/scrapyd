from configparser import ConfigParser, NoOptionError, NoSectionError
from pathlib import Path
from pkgutil import get_data

from scrapy.utils.conf import closest_scrapy_cfg


class Config:
    """A ConfigParser wrapper to support defaults when calling instance
    methods, and also tied to a single section"""

    SECTION = "scrapyd"

    def __init__(self, values=None, extra_sources=()):
        if values is None:
            self.cp = ConfigParser()
            self.cp.read_string(get_data(__package__, "default_scrapyd.conf").decode())
            self.cp.read(
                [
                    "/etc/scrapyd/scrapyd.conf",
                    "c:\\scrapyd\\scrapyd.conf",
                    *sorted(Path("/etc/scrapyd/conf.d").glob("*")),
                    "scrapyd.conf",
                    Path.home() / ".scrapyd.conf",
                    closest_scrapy_cfg(),
                    *extra_sources,
                ]
            )
        else:
            self.cp = ConfigParser(values)
            self.cp.add_section(self.SECTION)

    def get(self, option, default=None):
        pass

    def getint(self, option, default=None):
        pass

    def getfloat(self, option, default=None):
        pass

    def getboolean(self, option, default=None):
        pass

    def _get(self, method, option, default):
        pass

    def items(self, section, default=None):
        pass
