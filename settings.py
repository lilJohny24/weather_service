from pydantic import BaseModel


class Settings(BaseModel):
    DB_HOST: str = 'db'
    DB_PORT: str = 5432
    DB_USER: str = 'postgres'
    DB_PASSWORD: str = 'password'
    DB_DRIVER: str = 'postgresql+asyncpg'
    DB_NAME: str = 'weather_service'
    CACHE_HOST: str = 'cache'
    CACHE_PORT: int = 6379
    CACHE_DB: int = 0
    JWT_SECRET_KEY: str = 'secret_key' 
    JWT_ENCODE_ALGORITHM: str = 'HS256'
    GOOGLE_CLIENT_ID: str = '502239718197-n7c12nkk2vpqskleiqfihlg3n9g9uin2.apps.googleusercontent.com'
    GOOGLE_SECRET_KEY: str = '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'
    GOOGLE_REDIRECT_URI: str = 'http://localhost:8000/auth/google'
    GOOGLE_TOKEN_URL: str = 'https://accounts.google.com/o/oauth2/token'
    YANDEX_CLIENT_ID: str = 'da30003703444a60b5abc10bcf3338a1'
    YANDEX_CLIENT_SECRET: str = '3f3366cf7cb645fb94d8eb874ccd365d'
    YANDEX_REDIRECT_URI: str = 'http://localhost:8000/auth/yandex'
    YANDEX_TOKEN_URL: str = 'https://oauth.yandex.ru/token'

    OPENWEATHER_API_KEY: str = '227e45ea036ecf56ef18ea25202952aa'
    OPENWEATHER_BASE_URL: str = "http://api.openweathermap.org/data/2.5/weather"
    OPENWEATHER_TIMEOUT: int = 30  # Увеличиваем таймаут

    BOT_TOKEN: str = '8258273103:AAHECdO_9YVd6G2r2c_i_GIp4IJ2ObAuQ0k'

    DEBUG: bool = False

    
    @property
    def db_url(self):
        return f'{self.DB_DRIVER}://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}'
    
    @property
    def google_redirect_url(self) -> str:
        return f'https://accounts.google.com/o/oauth2/auth?response_type=code&client_id={self.GOOGLE_CLIENT_ID}&redirect_uri={self.GOOGLE_REDIRECT_URI}&scope=openid%20profile%20email&access_type=offline'
    
    @property
    def yandex_redirect_url(self) -> str:
        return f'https://oauth.yandex.ru/authorize?response_type=code&client_id={self.YANDEX_CLIENT_ID}&redirect_uri={self.YANDEX_REDIRECT_URI}'
    