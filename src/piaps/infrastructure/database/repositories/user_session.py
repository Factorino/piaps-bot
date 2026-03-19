from collections.abc import Callable

from adaptix.conversion import get_converter
from sqlalchemy import Delete, Result, Select, delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from piaps.application.interfaces.user_session_repository import (
    IUserSessionRepository,
    UserSession,
)
from piaps.infrastructure.database.models.user_session import UserSessionORM


_to_orm: Callable[[UserSession], UserSessionORM] = get_converter(UserSession, UserSessionORM)
_to_dto: Callable[[UserSessionORM], UserSession] = get_converter(UserSessionORM, UserSession)


class UserSessionRepository(IUserSessionRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session: AsyncSession = session

    async def find(self, telegram_id: int) -> UserSession | None:
        query: Select[tuple[UserSessionORM]] = select(UserSessionORM).where(
            UserSessionORM.telegram_id == telegram_id
        )
        result: Result[tuple[UserSessionORM]] = await self._session.execute(query)
        orm_obj: UserSessionORM | None = result.scalar_one_or_none()

        if orm_obj is None:
            return None

        return _to_dto(orm_obj)

    async def save(self, user_session: UserSession) -> None:
        orm_obj: UserSessionORM = _to_orm(user_session)
        await self._session.merge(orm_obj)
        await self._session.commit()

    async def delete(self, telegram_id: int) -> None:
        stmt: Delete = delete(UserSessionORM).where(UserSessionORM.telegram_id == telegram_id)
        await self._session.execute(stmt)
        await self._session.commit()
