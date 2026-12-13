from aiogram.fsm.state import StatesGroup, State


class UserState(StatesGroup):
    first_name = State()
    sur_name = State()
    age = State()
    school = State()