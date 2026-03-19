import asyncio

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from dishka import AsyncContainer
from dishka.integrations.aiogram import setup_dishka

from piaps.main.config.config import Config
from piaps.main.config.loader import load_config
from piaps.main.di.container import create_container
from piaps.presentation.bot.handlers.login import router as login_router
from piaps.presentation.bot.handlers.report import router as report_router


async def _run_bot(container: AsyncContainer, config: Config) -> None:
    bot = Bot(token=config.bot.api_key)
    dispatcher = Dispatcher(storage=MemoryStorage())

    dispatcher.include_router(login_router)
    dispatcher.include_router(report_router)

    setup_dishka(container, router=dispatcher, auto_inject=True)

    dispatcher.shutdown.register(container.close)

    await dispatcher.start_polling(bot)


def main() -> None:
    config: Config = load_config()
    container: AsyncContainer = create_container(config)
    asyncio.run(_run_bot(container, config))


if __name__ == "__main__":
    main()
