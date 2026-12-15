import os
import logging
import asyncio

from dotenv import load_dotenv
from aiogram.types import Message
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()
IMAGE = "https://img.magnific.com/premium-photo/young-beautiful-blonde-woman-wearing-casual-sweater-red-isolated-background-approving-doing-positive-gesture-with-hand-thumbs-up-smiling-happy-success-winner-gesture_839833-36508.jpg"


@dp.message(CommandStart())
async def command_start(message: Message):
    await message.answer("Assalomu alaykum")


@dp.message(Command("help"))
async def command_help(message: Message):
    await message.reply("Salom sizga nima yordam bera olaman")


@dp.message(F.text)
async def get_text(message: Message):
    text = message.text.lower().strip()
    if text == "salom":
        await message.reply("Salom, qalaysiz")
    elif text == "hi":
        await message.reply("Hi")
    elif text == "axmoq":
        await message.reply(f"sen axmoqsan {message.from_user.first_name}😡")


@dp.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE, caption="Nice")


async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
