import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from bot.config import config
from bot.handlers import start_router, weather_router, weather_city_router, echo_router

# Настройка логирования
config.setup_logging()
logger = logging.getLogger(__name__)

async def main():
    logger.info("🚀 Запуск Telegram бота в Docker...")
    
    try:
        # Создаем бота
        bot = Bot(
            token=config.BOT_TOKEN,
            default=DefaultBotProperties(parse_mode=ParseMode.HTML)
        )
        
        # Создаем диспетчер
        dp = Dispatcher()
        
        # Регистрируем роутеры (важен порядок!)
        dp.include_router(start_router)
        dp.include_router(weather_router)
        dp.include_router(weather_city_router)  # Добавляем новый роутер
        dp.include_router(echo_router)
        
        logger.info("🤖 Бот запущен и готов к работе...")
        
        # Запускаем поллинг
        await dp.start_polling(bot)
        
    except Exception as e:
        logger.error(f"❌ Ошибка при запуске бота: {e}")
        raise
    finally:
        if 'bot' in locals():
            await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())