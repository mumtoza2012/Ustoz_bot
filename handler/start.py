from aiogram import types, Router
from aiogram.filters import Command
from keyboard.default_keyboard import main_keyboard

router = Router()


@router.message(Command('start'))
async def send_message(message: types.Message):
    await message.answer(text=f"""Assalom alaykum {message.from_user.full_name}
UstozShogird kanalining rasmiy botiga xush kelibsiz!

/help yordam buyrugi orqali nimalarga qodir ekanligimni bilib oling!""",
                         reply_markup=main_keyboard())


