import sys
from pathlib import Path

from twisted.scripts import twistd

import scrapyd


class ServerOptions(twistd.ServerOptions):
    synopsis = "Usage: scrapyd [options]"
    longdesc = "Scrapyd is an application for deploying and running Scrapy spiders."

    def __init__(self):
        super().__init__()
        # main() always sets -n (--nodaemon) and -y (--python=). -y can be set only once. -n is okay to leave as a
        # no-op. Scrapyd's *_dir settings don't respect --rundir.
        self.longOpt = [opt for opt in self.longOpt if opt not in ("python=", "rundir=")]

    @property
    def subCommands(self):
        pass

    def getUsage(self, width=None):
        pass


def main():
    pass


if __name__ == "__main__":
    main()
