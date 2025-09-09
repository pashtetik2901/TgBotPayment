from aiogram.fsm.state import StatesGroup, State

class RequestState(StatesGroup):
    email = State()
    number = State()

class SignUp(StatesGroup):
    get_name = State()
    get_surname = State()
    get_email = State()
    get_number = State()