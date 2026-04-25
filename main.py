import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# Tokeningizni mana bu yerga, qo'shtirnoq ichiga yozing:
TOKEN = "8231092597:AAGuiXLJ0jFesEmWolS-FsYKzlBv69YH6qQ"

dp = Dispatcher()

@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    await message.answer("idinaxuy yibanat boshqa joydan qidir hentaingni ✅")

async def main():
    bot = Bot(token=TOKEN)
    print("Bot ishlayapti... To'xtatish uchun Ctrl+C bosing.")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())