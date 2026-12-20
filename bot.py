import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message, FSInputFile, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart
from aiohttp import web

TOKEN = os.getenv("BOT_TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    video_path = "welcome.MP4"
    text = (
        "👋 Привет! Рад познакомиться!\n\n"
        "Я недавно приехал в Россию и хочу познакомиться с русскими друзьями.\n\n"
        "Если хочешь познакомиться со мной, нажми на кнопку ниже 👇"
    )
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💬 Написать мне", url="https://t.me/sella081400")]
    ])
    try:
        video = FSInputFile(video_path)
        await message.answer_video(video=video, caption=text, reply_markup=keyboard)
    except Exception:
        await message.answer(text, reply_markup=keyboard)

async def handle(request):
    return web.Response(text="Bot is running!")

async def main():
    app = web.Application()
    app.router.add_get("/", handle)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.getenv("PORT", "10000"))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
