from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📋 Menu")],
        [KeyboardButton(text="⚙️ Sozlamalar"),KeyboardButton(text="ℹ️ Yordam")]
    ],
    resize_keyboard=True
)