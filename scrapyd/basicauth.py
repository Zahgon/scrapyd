import os

from twisted.cred import credentials, error
from twisted.cred.checkers import ICredentialsChecker
from twisted.cred.portal import IRealm, Portal
from twisted.internet import defer
from twisted.logger import Logger
from twisted.web.guard import BasicCredentialFactory, HTTPAuthSessionWrapper
from twisted.web.resource import IResource
from zope.interface import implementer

from scrapyd.exceptions import InvalidUsernameError

log = Logger()


# https://docs.twisted.org/en/stable/web/howto/web-in-60/http-auth.html
@implementer(IRealm)
class PublicHTMLRealm:
    def __init__(self, resource):
        self.resource = resource

    def requestAvatar(self, avatarId, mind, *interfaces):
        pass


@implementer(ICredentialsChecker)
class StringCredentialsChecker:
    credentialInterfaces = (credentials.IUsernamePassword,)

    def __init__(self, username, password):
        self.username = username.encode()
        self.password = password.encode()

    def requestAvatarId(self, credentials):
        pass


def wrap_resource(resource, config):
    pass
