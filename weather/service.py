from dataclasses import dataclass
from weather.repository.weather import WeatherRepository

@dataclass
class WeatherService:
    weather_repository: WeatherRepository

    async def get_weather(self, city_name: str):  # Изменяем тип на str
        weather = await self.weather_repository.get_weather(city_name)
        return weather