from bot.handlers.start import router as start_router
from bot.handlers.weather import router as weather_router
from bot.handlers.echo import router as echo_router
from bot.handlers.weather_city import router as weather_city_router

__all__ = ['start_router', 'weather_router', 'weather_city_router', 'echo_router']