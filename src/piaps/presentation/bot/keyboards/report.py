from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

from piaps.application.interfaces.report_client import PayrollStatus, ReportFormat


def payroll_status_keyboard() -> ReplyKeyboardMarkup:
    buttons = [
        [KeyboardButton(text="Все")],
        [KeyboardButton(text="Черновики"), KeyboardButton(text="Подтверждено")],
        [KeyboardButton(text="Отменено")],
    ]
    return ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True,
        one_time_keyboard=True,
    )


def report_format_keyboard() -> ReplyKeyboardMarkup:
    buttons = [
        [KeyboardButton(text="PDF"), KeyboardButton(text="Excel")],
    ]
    return ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True,
        one_time_keyboard=True,
    )


def parse_status(label: str) -> PayrollStatus | None:
    normalized = label.strip().lower()
    if normalized == "черновики":
        return PayrollStatus.DRAFT
    if normalized == "подтверждено":
        return PayrollStatus.CONFIRMED
    if normalized == "отменено":
        return PayrollStatus.CANCELLED
    if normalized == "все":
        return None
    return None


def parse_format(label: str) -> ReportFormat | None:
    normalized = label.strip().lower()
    if normalized == "pdf":
        return ReportFormat.PDF
    if normalized == "excel":
        return ReportFormat.EXCEL
    return None

