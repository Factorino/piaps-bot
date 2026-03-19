from typing import Any

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from dishka.integrations.aiogram import FromDishka

from piaps.application.common.errors import AppError, UnauthorizedError
from piaps.application.interactors.login import LoginInteractor, LoginRequest
from piaps.presentation.bot.keyboards.common import cancel_keyboard, handle_cancel
from piaps.presentation.bot.states.login import LoginStates


router = Router()


@router.message(Command("start", "login"))
async def start_login(message: Message, state: FSMContext) -> None:
    await state.set_state(LoginStates.waiting_for_username)
    await message.answer(
        "Введите имя пользователя:",
        reply_markup=cancel_keyboard(),
    )


@router.message(LoginStates.waiting_for_username, F.text)
async def process_username(message: Message, state: FSMContext) -> None:
    if await handle_cancel(message, state, message_text="Вход отменён."):
        return

    await state.update_data(username=str(message.text).strip())
    await state.set_state(LoginStates.waiting_for_password)
    await message.answer("Введите пароль:", reply_markup=cancel_keyboard())


@router.message(LoginStates.waiting_for_password, F.text)
async def process_password(
    message: Message,
    state: FSMContext,
    interactor: FromDishka[LoginInteractor],
) -> None:
    if await handle_cancel(message, state, message_text="Вход отменён."):
        return

    data: dict[str, Any] = await state.get_data()
    username = str(data["username"])
    password: str = str(message.text).strip()

    await message.answer("Выполняю вход, подождите...")

    try:
        await interactor.execute(
            LoginRequest(
                telegram_id=message.from_user.id,
                username=username,
                password=password,
            )
        )
    except UnauthorizedError:
        await message.answer("Неверное имя пользователя или пароль.")
        return
    except AppError:
        await message.answer("Не удалось выполнить вход.")
        return
    finally:
        await state.clear()

    await message.answer("Вы успешно вошли в систему.")
