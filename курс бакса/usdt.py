import requests
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import asyncio

# Твой токен от @BotFather
BOT_TOKEN = 8023614566:AAHDioVaE93ye4AZhpIoegHKu-liWlHjN-k

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Получение курса доллара через API Центробанка РФ
def get_usd_rub()
    url = httpswww.cbr-xml-daily.rudaily_json.js
    data = requests.get(url).json()
    usd_rate = data[Valute][USD][Value]
    return usd_rate

@dp.message(Command(start))
async def start(message types.Message)
    await message.answer(💰 Привет! Я покажу актуальный курс доллара к рублю.nНапиши usd чтобы узнать курс.)

@dp.message(Command(usd))
async def usd(message types.Message)
    try
        rate = get_usd_rub()
        await message.answer(f💵 1 доллар = {rate.2f} ₽ по данным ЦБ РФ)
    except Exception as e
        await message.answer(⚠️ Не удалось получить курс. Попробуй позже.)

@dp.message(Command(help))
async def help_cmd(message types.Message)
    await message.answer(Доступные командыnstart — приветствиеnusd — курс доллараnhelp — помощь)

async def main()
    await dp.start_polling(bot)

if __name__ == __main__
    asyncio.run(main())
