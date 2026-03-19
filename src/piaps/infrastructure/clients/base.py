from typing import Any

import aiohttp

from piaps.application.common.errors import APIError, UnauthorizedError


class BaseHTTPClient:
    def __init__(self, session: aiohttp.ClientSession) -> None:
        self._session: aiohttp.ClientSession = session

    async def _handle_response(self, response: aiohttp.ClientResponse) -> None:
        if response.status == 401:
            raise UnauthorizedError("Unauthorized")

        if not response.ok:
            try:
                data: dict[str, Any] = await response.json()
                message: str = data.get("message", response.reason)
            except Exception:  # noqa: BLE001
                message = response.reason or "Unknown error"
            raise APIError(status_code=response.status, message=message)
