from typing import Protocol
from uuid import UUID

from piaps.application.common.dto import dto


@dto
class UserView:
    id: UUID
    username: str
    role: str
    employee_id: UUID | None = None


@dto
class AuthUser:
    access_token: str
    refresh_token: str
    token_type: str
    user: UserView


class IAuthClient(Protocol):
    async def login(self, username: str, password: str) -> AuthUser: ...

    async def refresh(self, refresh_token: str) -> AuthUser: ...
