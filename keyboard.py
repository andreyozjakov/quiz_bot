from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder
from aiogram.types import KeyboardButton, InlineKeyboardButton

# Генерируем клавиатуру с вариантами ответов
def generate_options_keyboard(options, correct_option):
    builder = InlineKeyboardBuilder()
    for idx, option in enumerate(options):
        # Колбэк содержит индекс варианта
        builder.add(InlineKeyboardButton(text=option, callback_data=f"answer_{idx}"))
    builder.adjust(1)
    return builder.as_markup()