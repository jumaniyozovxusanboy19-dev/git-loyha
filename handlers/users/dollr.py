from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart,Command
import requests
from loader import dp


@dp.message_handler(Command("dollr"))
async def bot_start(message: types.Message):
    API_KEY='e9dea4ed9624bf1b2f453a1f'
    currency = 'USD'
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/pair/{currency}/UZS"
    response = requests.get(url)
    kurs = response.json()['conversion_rate']
    print(f"1 dollr kursi {kurs} so'mga teng")
    await message.answer(f"1 dollar, {kurs} so'mga teng!")
