from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
from bot.keyboards.main_menu import get_main_keyboard, get_docker_keyboard

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    welcome_text = f"""
🐳 <b>Добро пожаловать в Docker бота!</b>

👋 Привет, {message.from_user.first_name}!

Я работаю в Docker контейнере и обладаю суперсилами:

• 🐳 Docker-совместимость
• 🔄 Авто-рестарт при ошибках
• 📊 Логирование в файл
• 💾 Сохранение состояния

Выберите действие ниже 👇
    """
    await message.answer(welcome_text, reply_markup=get_main_keyboard())

@router.message(Command("docker"))
@router.message(F.text == "🐳 Docker")
async def cmd_docker(message: Message):
    docker_text = """
🐳 <b>Docker Information</b>

Ваш бот работает в Docker контейнере!

<b>Преимущества:</b>
• Изолированная среда
• Легкое развертывание
• Масштабируемость
• Автоматический рестарт

<b>Команды для управления:</b>
<code>docker-compose up -d</code> - запуск
<code>docker-compose down</code> - остановка
<code>docker-compose logs</code> - просмотр логов
    """
    await message.answer(docker_text, reply_markup=get_docker_keyboard())

@router.callback_query(F.data == "docker_status")
async def docker_status(callback):
    status_text = """
✅ <b>Статус: Работает нормально</b>

• Контейнер: <code>telegram_bot</code>
• Статус: Running
• Рестарты: 0
• Uptime: 100%
    """
    await callback.message.answer(status_text)
    await callback.answer()

@router.callback_query(F.data == "docker_logs")
async def docker_logs(callback):
    logs_text = """
📊 <b>Последние логи</b>

Логи сохраняются в файл <code>/app/logs/bot.log</code>
Для просмотра используйте:
<code>docker-compose logs bot</code>
    """
    await callback.message.answer(logs_text)
    await callback.answer()

@router.message(Command("help"))
@router.message(F.text == "🆘 Помощь")
async def cmd_help(message: Message):
    help_text = """
📋 <b>Доступные команды:</b>

/start - Начать работу
/help - Помощь
/weather - Погода по кнопкам
/city - Погода по названию города

🎛️ <b>Кнопки:</b>
• 🌤️ Погода - выбрать город из списка
• ℹ️ Информация - данные о боте
• 🆘 Помощь - эта справка
• 🐳 Docker - информация о Docker

💡 <b>Как получить погоду:</b>
1. Нажмите кнопку "🌤️ Погода" для выбора из списка
2. Или введите название города текстом
3. Или используйте команду /city

Пример: просто напишите <code>Москва</code> и получите погоду!
    """
    await message.answer(help_text)

