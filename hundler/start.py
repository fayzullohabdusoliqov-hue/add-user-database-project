from aiogram import Router, types
from aiogram.filters import Command
from keyboard.defautkeyboard import main_board

router = Router()
@router.message(Command("start"))
async def start(message: types.Message):
    await message.answer(text="DASTUR ISHGA YUSHDI", reply_markup=main_board())