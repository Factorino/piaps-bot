from dataclasses import field

from piaps.main.config.api import APIConfig
from piaps.main.config.base import config
from piaps.main.config.bot import BotConfig
from piaps.main.config.database import DatabaseConfig


@config
class Config:
    api: APIConfig = field(default_factory=APIConfig)
    bot: BotConfig = field(default_factory=BotConfig)
    database: DatabaseConfig = field(default_factory=DatabaseConfig)
