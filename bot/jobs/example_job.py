from aiogram import Bot
from bot.helpers.date_time import DateAndTimeHelper
from datetime import datetime
from bot.database.repositories.user_repository import *
from bot.config import Config

import asyncio


class EverydayJob:
    @staticmethod
    async def start(bot: Bot):
        """
        Просто пример фоновой задачи
        """
        now = DateAndTimeHelper.get_current_utc_time()

    # @staticmethod
    # async def check(bot: Bot, chat_id: int):
    #     while True:
    #         try:
    #             await bot.send_message(chat_id, text='Проверка связи')
    #         except Exception as err:
    #             print(err)
    #         await asyncio.sleep(2 * 60)

    @staticmethod
    async def check_pod(bot: Bot):
        async with UserRepository() as repo:
            result = await repo.get_user_without_pay(datetime.now())
        if result and len(result) > 0:
            for user in result:
                await bot.ban_chat_member(chat_id=Config.CHANNEL_ID, user_id=user.user_id)
                await bot.send_message(chat_id=user.user_id, text='У вас кончилась подписка на канал, доступ заблокирован. Оплатите подписку по команде /subscribe')


    @staticmethod
    async def send_remember(bot: Bot):
        async with UserRepository() as repo:
            result = await repo.get_user_who_with_pay(datetime.now())
        if result and len(result) > 0:
            for user in result:
                #await bot.ban_chat_member(chat_id=Config.CHANNEL_ID, user_id=user.user_id)      
                await bot.send_message(chat_id=user.user_id, text=f'Ваша подписка продлиться {user.last_pay}. Суммы: 990 руб. Для отмены введите /cancel')
                  

