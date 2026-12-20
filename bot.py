import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import asyncio

TOKEN = os.getenv("BOT_TOKEN")
MY_USERNAME = "sella081400"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💬 Написать мне в личку", url=f"https://t.me/{MY_USERNAME}")]
    ])
    caption = (
        "Приятно познакомиться! ✨\n\n"
        "Я только что приехала в Россию.\n"
        "Хочу познакомиться с друзьями из России.\n"
        "Если хочешь познакомиться со мной, напиши мне в личные сообщения. 💬\n"
        "Я обязательно отвечу."
    )
    video = types.FSInputFile("welcome.mp4")
    await message.answer_video(video=video, caption=caption, reply_markup=keyboard)

async def main():
    print("机器人已启动...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
