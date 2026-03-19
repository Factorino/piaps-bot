from typing import Any
from uuid import UUID

from sqlalchemy import UUID as SAUUID, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from piaps.infrastructure.database.models.base import BaseORM


class UserSessionORM(BaseORM):
    __tablename__: Any = "user_sessions"

    telegram_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    access_token: Mapped[str] = mapped_column(
        String,
        unique=True,
    )

    refresh_token: Mapped[str] = mapped_column(
        String,
        unique=True,
    )

    role: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    employee_id: Mapped[UUID | None] = mapped_column(
        SAUUID(as_uuid=True),
        nullable=True,
    )
