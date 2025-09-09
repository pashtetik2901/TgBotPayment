from aiogram import types, Router, F
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext

from bot.utils.keyboards import Keyboards
from bot.utils.messages import Messages

from bot.database.repositories.user_repository import *


router_enter = Router()

def register_handlers(dp: Router):
    dp.include_router(router_enter)


@router_enter.chat_join_request()
async def enter_user(update: types.ChatJoinRequest):
    user_id = update.from_user.id
    async with UserRepository() as repo:
        user = await repo.get_by_telegram_id(user_id)
    if user and user.last_pay:
        await update.approve()