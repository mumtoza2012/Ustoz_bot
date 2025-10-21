from aiogram import types, Router, F
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from keyboard.default_keyboard import main_keyboard, back_keyboard
from states.user import PartnereState

router = Router()


@router.message(F.text == "Sherik kerak")
async def send_message(message: types.Message,  state: FSMContext):
    await message.answer("""<b>Sherik topish uchun ariza berish</b>

Hozir sizga birnecha savollar beriladi. 
Har biriga javob bering. 
Oxirida agar hammasi to`g`ri bo`lsa, HA tugmasini bosing va arizangiz Adminga yuboriladi.""",
                         reply_markup=back_keyboard(),
                         parse_mode="HTML")
    await message.answer(text="<b>Ism, familiyangizni kiriting?</b>",
                         parse_mode="HTML")
    await state.set_state(PartnereState.fullname)


@router.message(StateFilter("*"), F.text == "🔙 back")
async def get_name(message: types.Message,  state: FSMContext):
    await message.answer(text="Backni bosdingiz",
                         reply_markup=main_keyboard())
    await state.clear()


@router.message(StateFilter(PartnereState.fullname))
async def get_name(message: types.Message,  state: FSMContext):
    await state.update_data(fullname=message.text)
    await message.answer(text="""📚 <b>Texnologiya:</b>

Talab qilinadigan texnologiyalarni kiriting?
Texnologiya nomlarini vergul bilan ajrating. Masalan, 

Java, C++, C#""",
                         parse_mode="HTML")
    await state.set_state(PartnereState.job)

@router.message(StateFilter(PartnereState.job))
async def get_name(message: types.Message,  state: FSMContext):
    await state.update_data(job=message.text)
    await message.answer(text="""📞<b> Aloqa: </b>

Bog`lanish uchun raqamingizni kiriting?
Masalan, +998 90 123 45 67""",
                         parse_mode="HTML")
    await state.set_state(PartnereState.contact)

@router.message(StateFilter(PartnereState.contact))
async def get_name(message: types.Message,  state: FSMContext):
    await state.update_data(contact=message.text)
    await message.answer(text="""🌐 Hudud: 

Qaysi hududdansiz?
Viloyat nomi, Toshkent shahar yoki Respublikani kiriting.""",
                         parse_mode="HTML")
    await state.set_state(PartnereState.address)

@router.message(StateFilter(PartnereState.address))
async def get_name(message: types.Message,  state: FSMContext):
    await state.update_data(address=message.text)
    await message.answer(text="""💰 Narxi:

Tolov qilasizmi yoki Tekinmi?
Kerak bo`lsa, Summani kiriting?""",
                         parse_mode="HTML")
    await state.set_state(PartnereState.price)


@router.message(StateFilter(PartnereState.price))
async def get_name(message: types.Message,  state: FSMContext):
    await state.update_data(price=message.text)
    await message.answer(text="""👨🏻‍💻 Kasbi: 

Ishlaysizmi yoki o`qiysizmi?
Masalan, Talaba""",
                         parse_mode="HTML")
    await state.set_state(PartnereState.study_or_work)


@router.message(StateFilter(PartnereState.study_or_work))
async def get_name(message: types.Message,  state: FSMContext):
    await state.update_data(study=message.text)
    await message.answer(text="""👨🕰 Murojaat qilish vaqti: 

Qaysi vaqtda murojaat qilish mumkin?
Masalan, 9:00 - 18:00""",
                         parse_mode="HTML")
    await state.set_state(PartnereState.time)


@router.message(StateFilter(PartnereState.time))
async def get_name(message: types.Message, state: FSMContext):
    await state.update_data(time=message.text)
    await message.answer(text="""🔎 Maqsad: 

Maqsadingizni qisqacha yozib bering.""",
                         parse_mode="HTML")
    await state.set_state(PartnereState.goal)



@router.message(StateFilter(PartnereState.goal))
async def get_address(message: types.Message,  state: FSMContext):
    data = await state.get_data()
    fullname = data.get("fullname")
    job = data.get("job")
    contact = data.get("contact")
    address = data.get("address")
    price = data.get("price")
    study_or_work = data.get("study_or_work")
    time = data.get("time")
    goal = message.text

    await state.clear()

    await message.answer(text=f"""Sherik kerak:

🏅 Sherik: {fullname} 
📚 Texnologiya: {job} 
🇺🇿 Telegram: @{message.from_user.username} 
📞 Aloqa: {contact}
🌐 Hudud: {address}
💰 Narxi: {price}
👨🏻‍💻 Kasbi: {study_or_work}
🕰 Murojaat qilish vaqti: {time} 
🔎 Maqsad: {goal}

#sherik""",
                         reply_markup=main_keyboard())