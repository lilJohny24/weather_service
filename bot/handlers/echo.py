from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from click import Command

router = Router()

@router.message(F.text)
async def echo_message(message: Message):
    user_text = message.text.lower()
    
    responses = {
        'привет': 'Привет! 👋 Я бот в Docker контейнере!',
        'как дела': 'Отлично! Работаю в изолированной среде! 🐳',
        'докер': 'Docker - это круто! 🐳',
        'контейнер': 'Я работаю в Docker контейнере!',
        'спасибо': 'Всегда рад помочь! 😊',
        'пока': 'До свидания! Контейнер будет ждать! 👋'
    }
    
    response = responses.get(user_text, 
        "🤔 Не совсем понимаю...\nПопробуйте команду /help")
    
    await message.answer(response)

@router.message(Command("help"))
@router.message(F.text == "🆘 Помощь")
async def cmd_help(message: Message):
    help_text = """
📋 <b>Доступные команды:</b>

/start - Начать работу
/help - Помощь
/weather - Погода
/docker - Информация о Docker

🎛️ <b>Кнопки:</b>
• 🌤️ Погода - получить информацию о погоде
• ℹ️ Информация - данные о боте
• 🆘 Помощь - эта справка
• 🐳 Docker - информация о Docker

<b>Особенности:</b>
• 🐳 Работает в Docker
• 🔄 Авто-рестарт
• 📊 Логирование
• 💾 Сохранение состояния
    """
    await message.answer(help_text)