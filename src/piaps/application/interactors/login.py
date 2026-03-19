from piaps.application.common.dto import dto
from piaps.application.interactors.base import Interactor
from piaps.application.interfaces.auth_client import AuthUser, IAuthClient
from piaps.application.interfaces.user_session_repository import (
    IUserSessionRepository,
    UserSession,
)


@dto
class LoginRequest:
    telegram_id: int
    username: str
    password: str


class LoginInteractor(Interactor[LoginRequest, AuthUser]):
    def __init__(
        self,
        auth_client: IAuthClient,
        session_repository: IUserSessionRepository,
    ) -> None:
        self._auth_client: IAuthClient = auth_client
        self._session_repository: IUserSessionRepository = session_repository

    async def execute(self, request: LoginRequest) -> AuthUser:
        auth_user: AuthUser = await self._auth_client.login(request.username, request.password)
        user_session = UserSession(
            telegram_id=request.telegram_id,
            access_token=auth_user.access_token,
            refresh_token=auth_user.refresh_token,
            role=auth_user.user.role,
            employee_id=auth_user.user.employee_id,
        )

        await self._session_repository.save(user_session)
        return auth_user
