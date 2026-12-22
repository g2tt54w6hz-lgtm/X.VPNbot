
import os
import asyncio
import logging
from datetime import datetime

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")

dp = Dispatcher()

# Временная база пользователей
users = {}


def main_menu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Подключить VPN",
                    callback_data="connect"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Мой профиль",
                    callback_data="profile"
                ),
                InlineKeyboardButton(
                    text="Мой трафик",
                    callback_data="traffic"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Серверы",
                    callback_data="servers"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Поддержка",
                    callback_data="support"
                )
            ]
        ]
    )


@dp.message(CommandStart())
async def start(message: Message):
    user_id = message.from_user.id

    if user_id not in users:
        users[user_id] = {
            "registered": datetime.now()
        }

    await message.answer(
        "Добро пожаловать в X.VPN!\n\n"
        "Твой персональный VPN-ассистент.\n"
        "Выбери нужный раздел:",
        reply_markup=main_menu()
    )


@dp.callback_query(F.data == "connect")
async def connect(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(
        "Подключение VPN\n\n"
        "Серверы пока находятся в разработке.\n"
        "Мы сообщим, когда подключение станет доступно."
    )


@dp.callback_query(F.data == "profile")
async def profile(callback: CallbackQuery):
    user_id = callback.from_user.id

    if user_id not in users:
        users[user_id] = {
            "registered": datetime.now()
        }

    registered = users[user_id]["registered"].strftime("%d.%m.%Y")

    await callback.answer()
    await callback.message.answer(
        "ТВОЙ ПРОФИЛЬ\n\n"
        f"Telegram ID: {user_id}\n"
        f"Дата регистрации: {registered}\n"
        "Статус: Зарегистрирован"
    )


@dp.callback_query(F.data == "traffic")
async def traffic(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(
        "ТВОЙ ТРАФИК\n\n"
        "Использовано: 0 МБ\n"
        "Доступно: пока не подключено\n\n"
        "Статистика появится после подключения VPN-серверов."
    )


@dp.callback_query(F.data == "servers")
async def servers(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(
        "ДОСТУПНЫЕ СЕРВЕРЫ\n\n"
        "Пока нет активных серверов.\n"
        "Список появится после запуска инфраструктуры X.VPN."
    )


@dp.callback_query(F.data == "support")
async def support(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(
        "ПОДДЕРЖКА X.VPN\n\n"
        "Служба поддержки пока готовится к запуску."
    )


@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer(
        "X.VPN — управление VPN-сервисом.\n"
        "Используй /start, чтобы открыть главное меню."
    )


async def main():
    if not TOKEN:
        raise RuntimeError(
            "Не задан BOT_TOKEN в переменных окружения"
        )

    bot = Bot(token=TOKEN)

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())

