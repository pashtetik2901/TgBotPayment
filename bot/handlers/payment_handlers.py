import json
from datetime import datetime

from aiogram.fsm.context import FSMContext
from aiogram.types import LabeledPrice
from aiogram import Router, types, F, Bot
from aiogram.filters import Command

from main import bot
from bot.database.repositories.user_repository import *

from datetime import datetime

from bot.config import Config

router_pay = Router()

def register_handlers(dp: Router):
    dp.include_router(router_pay)


@router_pay.message(Command('subscribe'))
async def pay_message(message: types.Message, state: FSMContext):
    uid = message.from_user.id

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
        pld = f'{message.from_user.id}_{time_data}'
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
   

        await message.answer_invoice(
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

@router_pay.pre_checkout_query()
async def pre_checkout(pre_checkout_q: types.PreCheckoutQuery):
    # Подтверждаем, что готовы принять платеж
    await pre_checkout_q.answer(ok=True)

# Обработчик успешного платежа
@router_pay.message(F.content_type == types.ContentType.SUCCESSFUL_PAYMENT)
async def successful_payment(message: types.Message, state: FSMContext):
    user_id = message.from_user.id

    async with UserRepository() as repo:
        await repo.update_last_pay(user_id, datetime.now()+ timedelta(days=30))

    data = await state.get_data()
    status = data.get('status')
    if status == 'new':
        await message.answer(text=f'Вы успешно оплатили подписку, можете вступить в канал - {Config.LINK_CHANNEL}')
    elif status == 'old':
        await bot.unban_chat_member(chat_id=Config.CHANNEL_ID, user_id=user_id)
        await message.answer(text='Вы успешно продлили подписку')
        await message.answer(text=f'Ваш доступ к каналу разблокирован - {Config.LINK_CHANNEL}')
    








