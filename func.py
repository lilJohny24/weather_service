import requests
from urllib.parse import quote
import logging

logger = logging.getLogger(__name__)

def get_weather_data(city_name):
    api_key = "227e45ea036ecf56ef18ea25202952aa"
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    try:
        # Кодируем название города для URL
        encoded_city = quote(city_name)
        
        params = {
            'q': city_name,
            'units': 'metric',
            'lang': 'ru',
            'APPID': api_key
        }
        
        logger.info(f"Weather API request params: {params}")
        
        response = requests.get(base_url, params=params, timeout=10)
        
        logger.info(f"Weather API request URL: {response.url}")
        logger.info(f"Weather API status code: {response.status_code}")
        logger.info(f"Weather API response headers: {dict(response.headers)}")
        logger.info(f"Weather API response text: {response.text}")
        
        if response.status_code == 200:
            data = response.json()
            return {
                'success': True,
                'city': data['name'],
                'temperature': data['main']['temp'],
                'feels_like': data['main']['feels_like'],
                'description': data['weather'][0]['description'],
                'humidity': data['main']['humidity'],
                'pressure': data['main']['pressure'],
                'wind_speed': data['wind']['speed']
            }
        else:
            error_data = response.json()
            error_message = error_data.get('message', 'Unknown error')
            logger.error(f"Weather API error: {error_message}")
            return {
                'success': False,
                'error_code': response.status_code,
                'message': error_message
            }
            
    except requests.exceptions.RequestException as e:
        logger.error(f"Weather API request exception: {e}")
        return {
            'success': False,
            'error': str(e)
        }
    except Exception as e:
        logger.error(f"Unexpected error in get_weather_data: {e}")
        return {
            'success': False,
            'error': f"Unexpected error: {str(e)}"
        }