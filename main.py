import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.types import BotCommand
from bot.config import Config
# from bot.handlers import setup_handlers
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage

from bot.jobs import scheduler, start_jobs, stop_jobs

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()          # Логирование в консоль
    ]
)

# Инициализация бота и диспетчера
bot = Bot(
    token=Config.TELEGRAM_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)

command = [
    BotCommand(command='start', description='Запуск/перезапуск бота'),
    BotCommand(command='subscribe', description='Оплата подписки')
]

# Регистрация обработчиков
# setup_handlers(dp)

# Запуск бота
async def main():
    try:
        logging.info("Бот запущен")

        from bot.handlers import routes

        for router in routes:
            dp.include_router(router)
            logging.info(f'Router - {router}, connected')

        if Config.SCHEDULER == True:
            # Запускаем планировщик задач
            await start_jobs(bot=bot)

        await bot.set_my_commands(command)

        # Запускаем бота
        await dp.start_polling(bot, skip_updates=True)

    except Exception as e:
        logging.error(f"Ошибка запуска бота: {e}")

    finally:
        if Config.SCHEDULER == True:
            await stop_jobs()
        logging.info("Бот остановлен")


if __name__ == "__main__":
    asyncio.run(main())