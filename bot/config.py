import os
import logging
#from dotenv import load_dotenv
from settings import Settings

settings = Settings()


class Config:
    BOT_TOKEN = settings.BOT_TOKEN
    DEBUG = True
    LOG_LEVEL = 'INFO'
    
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN не найден в .env файле")
    
    # Настройка логирования
    @staticmethod
    def setup_logging():
        logging.basicConfig(
            level=getattr(logging, Config.LOG_LEVEL),
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.StreamHandler(),
                logging.FileHandler('/app/logs/bot.log', encoding='utf-8')
            ]
        )

config = Config()