from aiogram.fsm.state import StatesGroup, State


class PartnereState(StatesGroup):
    fullname = State()
    job = State()
    contact = State()
    address = State()
    price = State()
    study_or_work = State()
    time = State()
    goal = State()


class WorkState(StatesGroup):
    fullname = State()
    age = State()
    job = State()
    contact = State()
    address = State()
    price = State()
    study_or_work = State()
    time = State()
    goal = State()


class WorkState1(StatesGroup):
    fullname = State()
    job = State()
    contact = State()
    address = State()
    price = State()
    study_or_work = State()
    time = State()
    goal = State()