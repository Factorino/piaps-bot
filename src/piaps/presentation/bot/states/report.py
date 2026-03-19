from aiogram.fsm.state import State, StatesGroup


class ReportStates(StatesGroup):
    waiting_for_period_from = State()
    waiting_for_period_to = State()
    waiting_for_status = State()
    waiting_for_format = State()

