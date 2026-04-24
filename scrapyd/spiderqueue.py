from zope.interface import implementer

from scrapyd import sqlite
from scrapyd.interfaces import ISpiderQueue


@implementer(ISpiderQueue)
class SqliteSpiderQueue:
    def __init__(self, config, project, table="spider_queue"):
        self.q = sqlite.initialize(sqlite.JsonSqlitePriorityQueue, config, project, table)

    def add(self, name, priority=0.0, **spider_args):
        pass

    def pop(self):
        pass

    def count(self):
        pass

    def list(self):
        pass

    def remove(self, func):
        pass

    def clear(self):
        pass
