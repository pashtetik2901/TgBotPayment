from aiogram import Bot
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from bot.config import Config

from bot.jobs.example_job import EverydayJob

scheduler = AsyncIOScheduler()

async def start_jobs(bot: Bot):
    """
    Запускает все фоновые задачи.
    """
    # Пример постановки задачи в очередь
    scheduler.add_job(EverydayJob.start, "interval", seconds=300, kwargs={"bot": bot})
    # scheduler.add_job(EverydayJob.check, kwargs={'bot': bot, 'chat_id': 962582174})
    scheduler.add_job(EverydayJob.check_pod, "cron", hour=12, minute=0, kwargs={'bot': bot})
    scheduler.add_job(EverydayJob.send_remember, "cron", hour=12, minute=0, kwargs={'bot': bot})

    scheduler.start()


async def stop_jobs():
    if scheduler.running:  # Проверяем, запущен ли планировщик
        scheduler.shutdown(wait=False)  # Останавливаем планировщик без ожидания завершения задач


