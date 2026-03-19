from dishka import BaseScope, Provider, Scope, provide
from sqlalchemy.ext.asyncio import AsyncSession

from piaps.application.interfaces.user_session_repository import (
    IUserSessionRepository,
)
from piaps.infrastructure.database.repositories.user_session import (
    UserSessionRepository,
)


class RepositoriesProvider(Provider):
    scope: BaseScope | None = Scope.REQUEST

    @provide
    def session_repository(self, session: AsyncSession) -> IUserSessionRepository:
        return UserSessionRepository(session)
