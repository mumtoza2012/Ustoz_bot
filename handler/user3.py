from aiogram import types, Router, F
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from keyboard.default_keyboard import main_keyboard, back_keyboard
from states.user import PartnereState,WorkState1

router = Router()


@router.message(F.text == "Hodim kerak")
async def send_message(message: types.Message,  state: FSMContext):
    await message.answer("""Xodim topish uchun ariza berish

Hozir sizga birnecha savollar beriladi. 
Har biriga javob bering. 
Oxirida agar hammasi to`g`ri bo`lsa, HA tugmasini bosing va arizangiz Adminga yuboriladi.""",
                         reply_markup=back_keyboard(),
                         parse_mode="HTML")
    await message.answer(text="<b>🎓 Idora nomi?</b>",
                         parse_mode="HTML")
    await state.set_state(WorkState1.fullname)

@router.message(StateFilter(WorkState1.fullname))
async def get_name(message: types.Message,  state: FSMContext):
    await state.update_data(fullname=message.text)
    await message.answer(text="""📚 <b>Texnologiya:</b>

Talab qilinadigan texnologiyalarni kiriting?
Texnologiya nomlarini vergul bilan ajrating. Masalan, 

Java, C++, C#""",
                         parse_mode="HTML")
    await state.set_state(WorkState1.job)

@router.message(StateFilter("*"), F.text == "🔙 back")
async def get_name(message: types.Message,  state: FSMContext):
    await message.answer(text="Backni bosdingiz",
                         reply_markup=main_keyboard())
    await state.clear()



@router.message(StateFilter(WorkState1.job))
async def get_name(message: types.Message,  state: FSMContext):
    await state.update_data(job=message.text)
    await message.answer(text="""📞<b> Aloqa: </b>

Bog`lanish uchun raqamingizni kiriting?
Masalan, +998 90 123 45 67""",
                         parse_mode="HTML")
    await state.set_state(WorkState1.contact)

@router.message(StateFilter(WorkState1.contact))
async def get_name(message: types.Message,  state: FSMContext):
    await state.update_data(contact=message.text)
    await message.answer(text="""🌐 Hudud: 

Qaysi hududdansiz?
Viloyat nomi, Toshkent shahar yoki Respublikani kiriting.""",
                         parse_mode="HTML")
    await state.set_state(WorkState1.address)

@router.message(StateFilter(WorkState1.address))
async def get_name(message: types.Message,  state: FSMContext):
    await state.update_data(address=message.text)
    await message.answer(text="""💰 Maoshni kiriting?""",
                         parse_mode="HTML")
    await state.set_state(WorkState1.price)


@router.message(StateFilter(WorkState1.price))
async def get_name(message: types.Message,  state: FSMContext):
    await state.update_data(price=message.text)
    await message.answer(text="""✍️Mas'ul ism sharifi?""",
                         parse_mode="HTML")
    await state.set_state(WorkState1.study_or_work)


@router.message(StateFilter(WorkState1.study_or_work))
async def get_name(message: types.Message,  state: FSMContext):
    await state.update_data(study=message.text)
    await message.answer(text="""👨🕰 Murojaat qilish vaqti: 

Qaysi vaqtda murojaat qilish mumkin?
Masalan, 9:00 - 18:00""",
                         parse_mode="HTML")
    await state.set_state(WorkState1.time)


@router.message(StateFilter(WorkState1.time))
async def get_name(message: types.Message, state: FSMContext):
    await state.update_data(time=message.text)
    await message.answer(text="""‼️ Qo`shimcha ma`lumotlar?""",
                         parse_mode="HTML")
    await state.set_state(WorkState1.goal)



@router.message(StateFilter(WorkState1.goal))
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

    await message.answer(text=f"""Xodim kerak:

🏢 Idora: {fullname}
📚 Texnologiya: {job}
🇺🇿 Telegram: @{message.from_user.username}  
📞 Aloqa:  {contact}
🌐 Hudud: {address}
✍️ Mas'ul: {study_or_work}
🕰 Murojaat vaqti: {time}
‼️ Qo`shimcha: {goal}

#ishJoyi""",
                         reply_markup=main_keyboard())