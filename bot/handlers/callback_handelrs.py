from aiogram import types, Router, F
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, LabeledPrice

from bot.utils.keyboards import Keyboards
from bot.utils.messages import Messages

from bot.database.repositories.user_repository import *

from bot.config import Config
import json
from main import bot

router_callback = Router()

def register_handlers(dp: Router):
    dp.include_router(router_callback)

@router_callback.callback_query(F.data.startswith('argee_rule'))
async def agree_rule(callback: CallbackQuery):
    await callback.message.answer(text='✅ Вы успешно приняли правила', reply_markup=Keyboards.inline_subscribe())
    #await callback.message.answer(text='Чтобы оплатить подписку введите команду /subscribe')

@router_callback.callback_query(F.data.startswith('subscribe_callback'))
async def pay_message_callback(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    uid = callback.from_user.id

    async with UserRepository() as repo:
        user: User = await repo.get_by_telegram_id(uid)

    if user:

        # if message.data == 'pay':
        # await message.answer()
        if user.last_pay is None:
            SERVICE_PRICE = 99
            name, price = 'Подписка на канал', SERVICE_PRICE * 100
            description = f'Оплата подписки на телеграмм канал.\n99 руб. для новых пользователей(первый месяц)\n 990 руб. для продления (стандартная подписка)'
            await state.update_data(status = 'new')
        else:
            SERVICE_PRICE = 990
            name, price = 'Подписка на канал', SERVICE_PRICE * 100
            description = f'Продление подписки на телеграмм канал.'
            await state.update_data(status = 'old')


        pr = [LabeledPrice(label=name, amount=int(price))]
        time_data = datetime.now().strftime('%Y-%m-%d %H-%M-%S')
        pld = f'{callback.from_user.id}_{time_data}'
        provider_data = {
            'receipt': {
                "need_email": True,
                "send_email_to_provider": True,
                # 'customer': {
                #     'full_name': message.from_user.full_name,
                #     'phone': 
                #     'email': 
                # },
                'items': [
                    {
                        'description': description,
                        'quantity': 1,
                        'amount': {
                            'value': SERVICE_PRICE,
                            'currency': 'RUB'
                        },
                        "vat_code": 1,
                        "payment_mode": "full_payment",
                        "payment_subject": "service"
                    }
                ],
                "tax_system_code": 1
            }
        }

        print(f"Price: {price}, Provider Data Amount: {SERVICE_PRICE}")
   
        await callback.message.answer_invoice(
            title=name,
            description=description,
            payload=pld,
            provider_token=Config.PROVIDER_TOKEN,
            currency='RUB',
            prices=pr,
            provider_data=json.dumps(provider_data),
            need_email=True,
            need_phone_number=True,
            send_email_to_provider=True,
            send_phone_number_to_provider=True
        )

        await callback.answer(text='test')
    
