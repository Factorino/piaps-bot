from collections.abc import AsyncIterator

import aiohttp
from dishka import BaseScope, Provider, Scope, provide


class HTTPClientProvider(Provider):
    scope: BaseScope | None = Scope.APP

    @provide
    async def client_session(self) -> AsyncIterator[aiohttp.ClientSession]:
        session = aiohttp.ClientSession()
        yield session
        await session.close()
