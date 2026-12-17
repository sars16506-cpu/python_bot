import os
import logging
import asyncio
from datetime import datetime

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


@dp.message(Command("about"))
async def command_about(message: Message):
    await message.answer("Mening ismim X, yoshim 18da. Python o'rganyapman")


@dp.message(Command("time"))
async def command_time(message: Message):
    now = datetime.now()
    await message.answer(now.strftime("%d.%m.%Y %H:%M"))


@dp.message(F.text)
async def get_text(message: Message):
    text = message.text.lower().strip()
    parts = text.split()

    if text == "salom":
        await message.reply("Va alaykum assalom!")
    elif text == "hi":
        await message.reply("Hi")
    elif text == "axmoq":
        await message.reply(f"sen axmoqsan {message.from_user.first_name}")
    elif len(parts) == 3 and parts[0].isdigit() and parts[2].isdigit():
        a = int(parts[0])
        b = int(parts[2])
        if parts[1] == "+":
            await message.reply(str(a + b))
        elif parts[1] == "-":
            await message.reply(str(a - b))
        elif parts[1] == "*":
            await message.reply(str(a * b))
        elif parts[1] == "/" and b != 0:
            await message.reply(str(a / b))


@dp.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE, caption="Chiroyli rasm!")


@dp.message(F.sticker)
async def get_sticker(message: Message):
    await message.answer_sticker(message.sticker.file_id)


async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())