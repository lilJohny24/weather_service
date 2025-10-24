from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

def get_main_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🌤️ Погода"), KeyboardButton(text="ℹ️ Информация")],
            [KeyboardButton(text="🆘 Помощь"), KeyboardButton(text="🐳 Docker")]
        ],
        resize_keyboard=True,
        input_field_placeholder="Выберите действие..."
    )

def get_weather_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Москва", callback_data="weather_moscow")],
            [InlineKeyboardButton(text="Санкт-Петербург", callback_data="weather_spb")],
            [InlineKeyboardButton(text="Другой город", callback_data="weather_other")]
        ]
    )

def get_docker_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔄 Статус", callback_data="docker_status")],
            [InlineKeyboardButton(text="📊 Логи", callback_data="docker_logs")],
            [InlineKeyboardButton(text="⚙️ Команды", callback_data="docker_commands")]
        ]
    )