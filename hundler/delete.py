from aiogram import Router, F, types
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from state.user import UserDeleteState
from database import db
from keyboard.defautkeyboard import main_board

router = Router()
@router.message(F.text == "DELETE")
async def delete(message: types.Message, state: FSMContext):
    await message.answer(text="O'chiriladigan key kiriting:")
    await state.set_state(UserDeleteState.key)

@router.message(StateFilter(UserDeleteState.key))
async def key(message: types.Message, state: FSMContext):
    await state.update_data(key=message.text)
    data = await state.get_data()

    db.delete_user(key=data.get('key'))

    await state.clear()
    await message.answer(text="Ma'lumot o'chirildi", reply_markup=main_board())