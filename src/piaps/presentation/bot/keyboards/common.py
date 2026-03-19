from aiogram.fsm.context import FSMContext
from aiogram.types import KeyboardButton, Message, ReplyKeyboardMarkup


def cancel_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Отмена")]],
        resize_keyboard=True,
        one_time_keyboard=True,
    )


async def handle_cancel(
    message: Message,
    state: FSMContext,
    message_text: str = "Действие отменено.",
) -> bool:
    text = str(message.text).strip().lower()
    if text == "отмена":
        await state.clear()
        await message.answer(message_text)
        return True
    return False
