from aiogram import types, Router, F
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext

from bot.utils.keyboards import Keyboards
from bot.utils.messages import Messages
from bot.utils.state import SignUp

from bot.helpers.validation_helper import ValidationHelper

from bot.database.repositories.user_repository import *

from bot.config import Config
from bot.services.programm_google import add_row, get_data


router_start = Router()

def register_handlers(dp: Router):
    dp.include_router(router_start)

@router_start.message(Command('start'))
async def start_command(message: types.Message, state: FSMContext):
    await state.clear()
    user_id = message.from_user.id
    username = message.from_user.username

    async with UserRepository() as repo:
        await repo.add_new_user(user_id, username)

    await message.answer(Messages.hello_message(Config.LINK_CHANNEL))
    await message.answer(text='Мне нужно вас зарегестрировать😉')
    await message.answer(text='Ваше имя⬇️')
    await state.set_state(SignUp.get_name)

@router_start.message(F.text, SignUp.get_name)
async def get_name(message: types.Message, state: FSMContext):
    await state.update_data(name = message.text)
    await message.answer(text='Ваша фамилия⬇️')
    await state.set_state(SignUp.get_surname)


@router_start.message(F.text, SignUp.get_surname)
async def get_surname(message: types.Message, state: FSMContext):
    await state.update_data(surname = message.text)
    await message.answer(text=f'Чтобы не потеряться в случае блокировки Телеграм, оставьте свои запасные контактные данные.\n\nВаш e-mail⬇️')
    await state.set_state(SignUp.get_email)


@router_start.message(F.text, SignUp.get_email)
async def get_email(message: types.Message, state: FSMContext):
    email = message.text
    if ValidationHelper.is_valid_email(email):
        await state.update_data(email=email)
        await message.answer(text='Ваш номер телефона⬇️')
        await state.set_state(SignUp.get_number)
    else:
        await message.answer(text=f'Неверный формат почты.\nПроверьте на ошибки и отправьте еще раз.')
        await state.set_state(SignUp.get_email)

@router_start.message(F.text, SignUp.get_number)
async def get_number(message: types.Message, state: FSMContext):
    await state.update_data(number=message.text)
    user_id = message.from_user.id
    data = await state.get_data()

    try:
        add_row(
            user_id,
            data.get('name'),
            data.get('surname'),
            data.get('email'),
            data.get('number')
        )
        await message.answer(text='✅Регистрация прошла успешно')
        await message.answer(text=Messages.rule_oferta(), reply_markup=Keyboards.inline_rule())
        await state.clear()

    except Exception as err:
        await message.answer(text='Произошла какая то ошибка')
        print(f'Error - {err}')




@router_start.message(Command('cancel'))
async def cancel_pay(message: types.Message):
    user_id = message.from_user.id

    await message.answer(text='Вы уверены что хотите отменить продление подписки?', reply_markup=Keyboards.inline_cancel(user_id))

@router_start.callback_query(F.data.startswith('agree_cancel_'))
async def agree_cancel(callback: types.CallbackQuery):
    user_id = callback.data.removeprefix('agree_cancel_')
    user_id = int(user_id)
    async with UserRepository() as repo:
        await repo.cancel(user_id)
    await callback.message.answer(text='Вы отменили продление подписки. Она сохранится у вас до конца оплаченного периода')

@router_start.callback_query(F.data.startswith('disargee_cansel_'))
async def disagree_cancel(callback: types.CallbackQuery):
    user_id = callback.data.removeprefix('disargee_cansel_')
    user_id = int(user_id)
    await callback.message.answer(text='Вы отменили действие')


@router_start.message(Command('add'))
async def add(message: types.Message):
    try:
        add_row()
        await message.answer(text='Complete')
    except:
        await message.answer(text='Error')

@router_start.message(Command('get'))
async def get(message: types.Message):
    try:
        get_data()
        await message.answer(text='Complete')
    except:
        await message.answer(text='Error')
