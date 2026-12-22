
import os
import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Временное хранилище пользователей
users = set()


@dp.message(CommandStart())
async def start(message: Message):
    user_id = message.from_user.id
    users.add(user_id)

    await message.answer(
        "Добро пожаловать в X.VPN!\n\n"
        "Твой персональный VPN-ассистент.\n\n"
        "Команды:\n"
        "/profile — твой профиль\n"
        "/traffic — использование трафика\n"
        "/help — помощь"
    )


@dp.message(Command("profile"))
async def profile(message: Message):
    await message.answer(
        f"Твой Telegram ID: {message.from_user.id}\n"
        "Статус: зарегистрирован"
    )


@dp.message(Command("traffic"))
async def traffic(message: Message):
    await message.answer(
        "Использовано: 0 МБ\n"
        "Доступно: пока не подключено"
    )


@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer(
        "X.VPN — управление VPN-сервисом.\n"
        "Поддержка: скоро будет доступна."
    )


async def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN в переменных окружения")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
