from dishka import BaseScope, Provider, Scope, provide

from piaps.application.interactors.get_report import GetReportInteractor
from piaps.application.interactors.login import LoginInteractor
from piaps.application.interfaces.auth_client import IAuthClient
from piaps.application.interfaces.report_client import IReportClient
from piaps.application.interfaces.user_session_repository import (
    IUserSessionRepository,
)


class InteractorsProvider(Provider):
    scope: BaseScope | None = Scope.REQUEST

    @provide
    def login_interactor(
        self,
        auth_client: IAuthClient,
        session_repository: IUserSessionRepository,
    ) -> LoginInteractor:
        return LoginInteractor(
            auth_client,
            session_repository,
        )

    @provide
    def get_report_interactor(
        self,
        report_client: IReportClient,
        auth_client: IAuthClient,
        session_repository: IUserSessionRepository,
    ) -> GetReportInteractor:
        return GetReportInteractor(
            report_client,
            auth_client,
            session_repository,
        )
