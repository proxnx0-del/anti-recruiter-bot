import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message

from config import BOT_TOKEN
from modules.text_classifier import classify_text
from modules.url_detector import check_urls
from modules.response_builder import build_response

dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Привет. Пришли сообщение или ссылку — проверю на риск.\n"
        "Умею: детектировать вербовочный/агрессивный текст, "
        "проверять фишинговые ссылки."
    )

@dp.message()
async def handle(message: Message):
    text = message.text or ""
    if not text.strip():
        return

    text_risky, text_score = classify_text(text)
    url_results = check_urls(text)
    answer = build_response(text_risky, text_score, url_results)
    await message.answer(answer)

async def main():
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())