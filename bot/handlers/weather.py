from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from bot.keyboards.main_menu import get_weather_keyboard
import datetime
import random

router = Router()

@router.message(Command("weather"))
@router.message(F.text == "🌤️ Погода")
async def cmd_weather(message: Message):
    text = """
🌤️ <b>Прогноз погоды</b>

Выберите город для получения погоды:
    """
    await message.answer(text, reply_markup=get_weather_keyboard())

@router.callback_query(F.data.startswith("weather_"))
async def process_weather_callback(callback: CallbackQuery):
    city = callback.data.split("_")[1]
    
    # Генерируем случайную погоду для демонстрации
    temp = random.randint(10, 25)
    feels_like = temp - random.randint(1, 3)
    humidity = random.randint(50, 90)
    wind = random.randint(1, 8)
    
    if city == "moscow":
        weather_info = f"""
🏙️ <b>Погода в Москве</b>

• Температура: <b>+{temp}°C</b>
• Ощущается как: <b>+{feels_like}°C</b>
• Влажность: <b>{humidity}%</b>
• Ветер: <b>{wind} м/с</b>
• Давление: <b>75{random.randint(0,9)} мм рт.ст.</b>

⏰ Обновлено: {datetime.datetime.now().strftime("%H:%M")}
🐳 Данные от Docker бота
        """
    elif city == "spb":
        weather_info = f"""
🏙️ <b>Погода в Санкт-Петербурге</b>

• Температура: <b>+{temp-2}°C</b>
• Ощущается как: <b>+{feels_like-2}°C</b>
• Влажность: <b>{humidity+5}%</b>
• Ветер: <b>{wind+2} м/с</b>
• Давление: <b>75{random.randint(0,9)} мм рт.ст.</b>

⏰ Обновлено: {datetime.datetime.now().strftime("%H:%M")}
🐳 Данные от Docker бота
        """
    else:
        weather_info = "🌍 Введите название города текстом:"
    
    await callback.message.answer(weather_info)
    await callback.answer()