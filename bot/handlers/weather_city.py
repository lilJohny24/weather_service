from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
import sys
import os

# Добавляем путь к корневой папке для импорта func.py
sys.path.append('/app')

from func import get_weather_data

router = Router()

@router.message(Command("city"))
async def cmd_city(message: Message):
    """Команда для запроса погоды по городу"""
    await message.answer(
        "🏙️ <b>Получение погоды по городу</b>\n\n"
        "Введите название города, например:\n"
        "<code>Москва</code>\n"
        "<code>Лондон</code>\n"
        "<code>Нью-Йорк</code>\n\n"
        "И я покажу вам актуальную погоду! 🌤️",
        parse_mode="HTML"
    )

@router.message(F.text & ~F.text.startswith('/'))
async def handle_city_input(message: Message):
    """Обработка ввода названия города"""
    city_name = message.text.strip()
    
    # Игнорируем команды и системные сообщения
    if city_name in ["🌤️ Погода", "ℹ️ Информация", "🆘 Помощь", "🐳 Docker"]:
        return
    
    if len(city_name) < 2:
        await message.answer("❌ Название города слишком короткое. Введите корректное название.")
        return
    
    if len(city_name) > 50:
        await message.answer("❌ Название города слишком длинное. Введите корректное название.")
        return
    
    # Показываем что бот думает
    await message.answer("typing")
    
    # Получаем данные о погоде
    weather_data = get_weather_data(city_name)
    
    if weather_data['success']:
        # Форматируем ответ с погодой
        weather_text = format_weather_response(weather_data)
        await message.answer(weather_text, parse_mode="HTML")
    else:
        # Обрабатываем ошибки
        error_text = format_error_response(weather_data, city_name)
        await message.answer(error_text, parse_mode="HTML")

def format_weather_response(weather_data):
    """Форматирует ответ с данными о погоде"""
    return f"""
🌤️ <b>Погода в {weather_data['city']}</b>

📊 <b>Основные данные:</b>
• Температура: <b>{weather_data['temperature']}°C</b>
• Ощущается как: <b>{weather_data['feels_like']}°C</b>
• Описание: <b>{weather_data['description'].capitalize()}</b>

💧 <b>Дополнительно:</b>
• Влажность: <b>{weather_data['humidity']}%</b>
• Давление: <b>{weather_data['pressure']} hPa</b>
• Ветер: <b>{weather_data['wind_speed']} м/с</b>

💡 <i>Обновлено в реальном времени</i>
    """

def format_error_response(weather_data, city_name):
    """Форматирует ответ с ошибкой"""
    error_code = weather_data.get('error_code')
    error_message = weather_data.get('message', '')
    error_details = weather_data.get('error', '')
    
    if error_code == 404:
        return f"❌ Город <b>'{city_name}'</b> не найден.\n\nПроверьте правильность написания или попробуйте другой город."
    elif error_code == 401:
        return "❌ Ошибка доступа к сервису погоды. Пожалуйста, сообщите администратору."
    elif "connection" in error_details.lower() or "timeout" in error_details.lower():
        return "❌ Не удалось подключиться к сервису погоды. Пожалуйста, попробуйте позже."
    else:
        return f"❌ Не удалось получить погоду для города <b>'{city_name}'</b>.\n\nОшибка: {error_message or error_details}\nПопробуйте другой город или повторите позже."