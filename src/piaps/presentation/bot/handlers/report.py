from datetime import date, datetime
from typing import Any

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import FSInputFile, Message
from dishka.integrations.aiogram import FromDishka

from piaps.application.common.errors import AppError
from piaps.application.interactors.get_report import GetReportInteractor, GetReportRequest
from piaps.application.interfaces.report_client import (
    DateBetween,
    PayrollStatus,
    ReportDocument,
    ReportFormat,
    ReportRequest,
)
from piaps.presentation.bot.keyboards.common import cancel_keyboard, handle_cancel
from piaps.presentation.bot.keyboards.report import (
    parse_format,
    parse_status,
    payroll_status_keyboard,
    report_format_keyboard,
)
from piaps.presentation.bot.states.report import ReportStates


router = Router()


@router.message(Command("report"))
async def start_report(message: Message, state: FSMContext) -> None:
    await state.set_state(ReportStates.waiting_for_period_from)
    await message.answer(
        "Введите дату начала периода в формате ДД.ММ.ГГГГ:",
        reply_markup=cancel_keyboard(),
    )


@router.message(ReportStates.waiting_for_period_from, F.text)
async def process_period_from(message: Message, state: FSMContext) -> None:
    if await handle_cancel(message, state, message_text="Запрос отчёта отменён."):
        return

    date_from: date | None = _parse_date(str(message.text).strip())
    await state.update_data(period_from=date_from.isoformat() if date_from is not None else None)
    await state.set_state(ReportStates.waiting_for_period_to)
    await message.answer(
        "Введите дату конца периода в формате ДД.ММ.ГГГГ:",
        reply_markup=cancel_keyboard(),
    )


@router.message(ReportStates.waiting_for_period_to, F.text)
async def process_period_to(message: Message, state: FSMContext) -> None:
    if await handle_cancel(message, state, message_text="Запрос отчёта отменён."):
        return

    data: dict[str, Any] = await state.get_data()
    date_from_raw: str | None = data["period_from"]
    date_from: date | None = (
        date.fromisoformat(date_from_raw) if date_from_raw is not None else None
    )
    date_to: date | None = _parse_date(str(message.text).strip())
    if date_from is not None and date_to is not None and date_to < date_from:
        await message.answer("Дата конца периода не может быть раньше даты начала.")
        return

    await state.update_data(period_to=date_to.isoformat() if date_to is not None else None)
    await state.set_state(ReportStates.waiting_for_status)
    await message.answer(
        "Выберите статус начислений:",
        reply_markup=payroll_status_keyboard(),
    )


@router.message(ReportStates.waiting_for_status, F.text)
async def process_status(message: Message, state: FSMContext) -> None:
    if await handle_cancel(message, state, message_text="Запрос отчёта отменён."):
        return

    text: str = str(message.text).strip()
    status: PayrollStatus | None = parse_status(text)
    if status is None and text != "все":
        await message.answer("Неизвестный статус. Выберите вариант с клавиатуры.")
        return

    await state.update_data(status=status.name if status is not None else None)
    await state.set_state(ReportStates.waiting_for_format)
    await message.answer(
        "Выберите формат отчёта:",
        reply_markup=report_format_keyboard(),
    )


@router.message(ReportStates.waiting_for_format, F.text)
async def process_format(
    message: Message,
    state: FSMContext,
    interactor: FromDishka[GetReportInteractor],
) -> None:
    if await handle_cancel(message, state, message_text="Запрос отчёта отменён."):
        return

    if message.from_user is None:
        return

    text: str = str(message.text).strip()
    report_format: ReportFormat | None = parse_format(text)
    if report_format is None:
        await message.answer("Неизвестный формат. Выберите вариант с клавиатуры.")
        return

    data: dict[str, Any] = await state.get_data()
    date_from_raw: str | None = data["period_from"]
    date_to_raw: str | None = data["period_to"]
    date_from: date | None = (
        date.fromisoformat(date_from_raw) if date_from_raw is not None else None
    )
    date_to: date | None = date.fromisoformat(date_to_raw) if date_to_raw is not None else None
    status_name: str | None = data.get("status")

    period = DateBetween(value_from=date_from, value_to=date_to)
    request = ReportRequest(
        period=period,
        status=None if status_name is None else parse_status(status_name),
        report_format=report_format,
    )

    await message.answer("Формирую отчёт, подождите...")

    try:
        document: ReportDocument = await interactor.execute(
            GetReportRequest(
                telegram_id=message.from_user.id,
                report_request=request,
            )
        )
    except AppError:
        await message.answer("Не удалось получить отчёт.")
        await state.clear()
        return

    file = FSInputFile(path=document.filename)
    await message.answer_document(file, caption="Ваш отчёт:")
    await state.clear()


def _parse_date(text: str) -> date | None:
    try:
        return datetime.strptime(text.strip(), "%d.%m.%Y").date()  # noqa: DTZ007
    except ValueError:
        return None
