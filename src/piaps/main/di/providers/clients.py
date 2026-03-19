import aiohttp
from dishka import BaseScope, Provider, Scope, provide

from piaps.application.interfaces.auth_client import IAuthClient
from piaps.application.interfaces.report_client import IReportClient
from piaps.infrastructure.clients.auth import AuthClient
from piaps.infrastructure.clients.report import ReportClient
from piaps.main.config.api import APIConfig


class ClientsProvider(Provider):
    scope: BaseScope | None = Scope.REQUEST

    @provide
    def auth_client(
        self,
        session: aiohttp.ClientSession,
        config: APIConfig,
    ) -> IAuthClient:
        return AuthClient(session, config.base_url)

    @provide
    def report_client(
        self,
        session: aiohttp.ClientSession,
        config: APIConfig,
    ) -> IReportClient:
        return ReportClient(session, config.base_url)
