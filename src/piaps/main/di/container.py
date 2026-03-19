from dishka import AsyncContainer, Provider, make_async_container

from piaps.main.config.api import APIConfig
from piaps.main.config.bot import BotConfig
from piaps.main.config.config import Config
from piaps.main.config.database import DatabaseConfig
from piaps.main.di.providers.clients import ClientsProvider
from piaps.main.di.providers.config import ConfigProvider
from piaps.main.di.providers.database import DatabaseProvider
from piaps.main.di.providers.http import HTTPClientProvider
from piaps.main.di.providers.interactors import InteractorsProvider
from piaps.main.di.providers.repositories import RepositoriesProvider


def create_container(config: Config) -> AsyncContainer:
    providers: list[Provider] = [
        ConfigProvider(),
        ClientsProvider(),
        DatabaseProvider(),
        HTTPClientProvider(),
        InteractorsProvider(),
        RepositoriesProvider(),
    ]

    context: dict[type, object] = {
        Config: config,
        APIConfig: config.api,
        BotConfig: config.bot,
        DatabaseConfig: config.database,
    }

    return make_async_container(*providers, context=context)
