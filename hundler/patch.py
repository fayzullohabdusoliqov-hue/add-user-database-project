from aiogram import Router, F, types
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from state.user import UserPatchState
from database import db
from keyboard.defautkeyboard import main_board

router = Router()
@router.message(F.text == "PATCH")
async def patch(message: types.Message, state: FSMContext):
    await message.answer(text="Keyingizni kiriting:")
    await state.set_state(UserPatchState.key)

@router.message(StateFilter(UserPatchState.key))
async def key(message: types.Message, state: FSMContext):
    await state.update_data(key=message.text)
    await message.answer("Ismingizni kiriting:")
    await state.set_state(UserPatchState.first_name)

@router.message(StateFilter(UserPatchState.first_name))
async def first_name(message: types.Message, state: FSMContext):
    await state.update_data(first_name=message.text)
    await message.answer("Familiyangizni kiriting:")
    await state.set_state(UserPatchState.sur_name)

@router.message(StateFilter(UserPatchState.sur_name))
async def sur_name(message: types.Message, state: FSMContext):
    await state.update_data(sur_name=message.text)
    await message.answer("Yoshingizni kiriting:")
    await state.set_state(UserPatchState.age)

@router.message(StateFilter(UserPatchState.age))
async def sur_name(message: types.Message, state: FSMContext):
    await state.update_data(age=message.text)
    await message.answer("Maktabingizni kiriting:")
    await state.set_state(UserPatchState.school)

@router.message(StateFilter(UserPatchState.school))
async def sur_name(message: types.Message, state: FSMContext):
    await state.update_data(school=message.text)
    data = await state.get_data()

    db.patch_user(
        key=data.get('key'),
        first_name=data.get('first_name'),
        sur_name=data.get('sur_name'),
        age=data.get('age'),
        school=data.get('school')
    )

    await state.clear()
    await message.answer(text="Ma'lumotingiz o'zgardi!", reply_markup=main_board())