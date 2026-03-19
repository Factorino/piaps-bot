from typing import Protocol
from uuid import UUID

from piaps.application.common.dto import dto


@dto
class UserSession:
    telegram_id: int
    access_token: str
    refresh_token: str
    role: str
    employee_id: UUID | None = None


class IUserSessionRepository(Protocol):
    async def find(self, telegram_id: int) -> UserSession | None: ...

    async def save(self, user_session: UserSession) -> None: ...

    async def delete(self, telegram_id: int) -> None: ...
