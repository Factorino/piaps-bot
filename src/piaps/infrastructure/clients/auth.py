from typing import Any

from adaptix import Retort
import aiohttp

from piaps.application.interfaces.auth_client import AuthUser, IAuthClient
from piaps.infrastructure.clients.base import BaseHTTPClient


_retort = Retort()


class AuthClient(IAuthClient, BaseHTTPClient):
    def __init__(self, session: aiohttp.ClientSession, base_url: str) -> None:
        super().__init__(session)
        self._base_url: str = base_url.rstrip("/")

    async def login(self, username: str, password: str) -> AuthUser:
        url: str = f"{self._base_url}/auth/login"
        payload: dict[str, str] = {"username": username, "password": password}

        async with self._session.post(url, data=payload) as response:
            await self._handle_response(response)
            data: dict[str, Any] = await response.json()

        return _retort.load(data, AuthUser)

    async def refresh(self, refresh_token: str) -> AuthUser:
        url: str = f"{self._base_url}/auth/refresh"
        payload: dict[str, str] = {"refresh_token": refresh_token}

        async with self._session.post(url, json=payload) as response:
            await self._handle_response(response)
            data: dict[str, Any] = await response.json()

        return _retort.load(data, AuthUser)
