from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_keyboard():
    button = KeyboardButton(text="Sherik kerak")
    button1 = KeyboardButton(text="Ish joyi kerak")
    button2 = KeyboardButton(text="Hodim kerak")
    button3 = KeyboardButton(text="Ustoz kerak")
    button4 = KeyboardButton(text="Shogird kerak")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button,button1],
            [button2,button3],
            [button4]
        ],
        resize_keyboard=True
    )
    return rkm


def back_keyboard():
    button = KeyboardButton(text="🔙 back")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button],
        ],
        resize_keyboard=True
    )
    return rkm




