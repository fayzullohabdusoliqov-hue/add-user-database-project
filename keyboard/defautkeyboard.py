from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


def main_board():
    btn1 = KeyboardButton(text="GET")
    btn2 = KeyboardButton(text="POST")
    btn3 = KeyboardButton(text="PATCH")
    btn4 = KeyboardButton(text="DELETE")

    rkm = ReplyKeyboardMarkup(keyboard=[
        [btn1, btn2],
        [btn3, btn4]
    ], resize_keyboard=True)

    return rkm