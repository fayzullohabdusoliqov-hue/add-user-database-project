from aiogram import Router, F, types
from database import db
from keyboard.defautkeyboard import main_board

router = Router()
@router.message(F.text == "GET")
async def get(message: types.Message):
    users = db.get_users()
    for user in users:
        print(user)
        await message.answer(text=f"""Ism va familiya {user[1]} {user[2]} yosh {user[3]}da o'quv muassasasi {user[4]}""")
    await message.answer(text="Manashu hamma ma'lumotlar", reply_markup=main_board())