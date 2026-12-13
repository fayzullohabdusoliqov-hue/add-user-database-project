import asyncio
from aiogram import Bot, Dispatcher
from hundler.__init__ import hund_messages
import database

TOKEN = "9180468893:AAEz0J7IYDITKN092ANuwua6mpyXj6NLRTA"
bot = Bot(token=TOKEN)
dp = Dispatcher()

db = database.Database()
db.create_table()

async def main():
    hund = hund_messages()
    dp.include_router(hund)
    await dp.start_polling(bot)
asyncio.run(main())