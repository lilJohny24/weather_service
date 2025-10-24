from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
import logging

from dependency import get_weather_service
from weather.schema import WeatherResponseSchema
from weather.service import WeatherService

router = APIRouter(prefix='/weather', tags=['weather'])
logger = logging.getLogger(__name__)

@router.get(
    '/{city_name}',
    response_model=WeatherResponseSchema,
    summary='Get weather by city name',
    description='Get current weather for specified city'
)
async def get_weather(
    city_name: str,
    weather_service: Annotated[WeatherService, Depends(get_weather_service)],
):
    logger.info(f"Getting weather for city: {city_name}")
    
    try:
        weather = await weather_service.get_weather(city_name)
        logger.info(f"Weather service response: {weather}")
        
        if not weather['success']:
            raise HTTPException(
                status_code=400,
                detail=weather.get('message', 'Failed to get weather data')
            )
        return weather
    except Exception as e:
        logger.error(f"Error getting weather for {city_name}: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )
    

@router.get(
    '/test/{city_name}',
    summary='Test weather API',
    description='Test endpoint to check weather API directly'
)
async def test_weather_api(city_name: str):
    from func import get_weather_data
    import logging
    logger = logging.getLogger(__name__)
    
    logger.info(f"Testing weather API for city: {city_name}")
    result = get_weather_data(city_name)
    logger.info(f"Test result: {result}")
    return result