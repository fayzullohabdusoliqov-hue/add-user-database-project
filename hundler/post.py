from aiogram import Router, F, types
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from state.user import UserState
from database import db
from keyboard.defautkeyboard import main_board

router = Router()
@router.message(F.text == "POST")
async def post(message: types.Message, state: FSMContext):
    await message.answer(text="Ismingizni kiriting:")
    await state.set_state(UserState.first_name)

@router.message(StateFilter(UserState.first_name))
async def first_name(message: types.Message, state: FSMContext):
    await state.update_data(first_name=message.text)
    await message.answer(text="Familiyangizni kiriting:")
    await state.set_state(UserState.sur_name)

@router.message(StateFilter(UserState.sur_name))
async def sur_name(message: types.Message, state: FSMContext):
    await state.update_data(sur_name=message.text)
    await message.answer(text="Yoshingizni kiriting:")
    await state.set_state(UserState.age)

@router.message(StateFilter(UserState.age))
async def age(message: types.Message, state: FSMContext):
    await state.update_data(age=message.text)
    await message.answer(text="Maktabingizni kiriting:")
    await  state.set_state(UserState.school)

@router.message(StateFilter(UserState.school))
async def school(message: types.Message, state: FSMContext):
    await state.update_data(school=message.text)
    data = await state.get_data()

    db.post_user(
        first_name=data.get('first_name'),
        sur_name=data.get('sur_name'),
        age=data.get('age'),
        school=data.get('school')
    )

    await state.clear()
    await message.answer(text="MA'LUMOTLAR MA'LUMOTLAR BAZASIGA SAQLANDI", reply_markup=main_board())