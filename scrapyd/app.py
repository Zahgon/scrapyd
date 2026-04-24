import os
from pathlib import Path

from twisted.application.internet import TCPServer, TimerService, UNIXServer
from twisted.application.service import Application
from twisted.logger import Logger
from twisted.web import server

from scrapyd.basicauth import wrap_resource
from scrapyd.environ import Environment
from scrapyd.interfaces import IEggStorage, IEnvironment, IJobStorage, IPoller, ISpiderScheduler
from scrapyd.scheduler import SpiderScheduler
from scrapyd.utils import initialize_component

log = Logger()


def application(config):
    pass
