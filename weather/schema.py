from pydantic import BaseModel

class WeatherResponseSchema(BaseModel):
    success: bool
    city: str
    temperature: float
    feels_like: float
    description: str
    humidity: int
    pressure: int
    wind_speed: float