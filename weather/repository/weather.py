from sqlalchemy.ext.asyncio import AsyncSession
from func import get_weather_data

class WeatherRepository:
    def __init__(self, db_session: AsyncSession):
        self.db_session = db_session

    async def get_weather(self, city_name: str):  # Изменяем тип на str
        result = get_weather_data(city_name=city_name)
        return result