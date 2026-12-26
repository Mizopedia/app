import asyncio
import json
import logging
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandObject, CommandStart
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, WebAppInfo

# 1. Вставьте токен от @BotFather
BOT_TOKEN = "9147022513:AAG0eYL-gLkwQLeZMWeGrMrhKMO0LnUiqko"
# 2. Вставьте ваш цифровой ID из @userinfobot
ADMIN_ID = 8819121725
# 3. Вставьте вашу ссылку с GitHub Pages
WEBAPP_URL = "https://mizopedia.github.io/app/"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: types.Message, command: CommandObject):
    ref_id = command.args
    if ref_id and ref_id.isdigit() and int(ref_id) != message.from_user.id:
        try:
            await bot.send_message(
                int(ref_id),
                f"🎉 По вашей ссылке зашёл новый друг: {message.from_user.first_name}!",
            )
        except Exception:
            pass

    kb = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="💸 Открыть приложение и заработать",
                    web_app=WebAppInfo(url=WEBAPP_URL),
                )
            ]
        ],
        resize_keyboard=True,
    )
    await message.answer(
        "👋 Добро пожаловать!\n\n"
        "Нажмите кнопку ниже, чтобы открыть мини-приложение, выполнять задания и получать бонусы.",
        reply_markup=kb,
    )


@dp.message(F.web_app_data)
async def handle_webapp_data(message: types.Message):
    data = json.loads(message.web_app_data.data)
    if data.get("action") == "withdraw":
        amount = data.get("amount")
        user = message.from_user
        await message.answer(
            f"✅ Заявка на вывод **{amount} ₽** принята! Ожидайте проверки модератором.",
            parse_mode="Markdown",
        )
        await bot.send_message(
            ADMIN_ID,
            f"🔔 **Новая заявка на вывод!**\n"
            f"Пользователь: {user.first_name} (@{user.username or 'нет'})\n"
            f"ID: `{user.id}`\n"
            f"Сумма: **{amount} ₽**",
            parse_mode="Markdown",
        )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
