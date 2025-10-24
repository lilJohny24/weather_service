from fastapi import Depends, HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession

from exception import TokenExpired, TokenNotCorrect
from infastructure.database.database import get_db_session
from settings import Settings
from users.auth.client.google import GoogleClient
from users.auth.client.yandex import YandexClient
from users.auth.service import AuthService
from users.user_profile.repository import UserRepository
from users.user_profile.service import UserService
from weather.repository.weather import WeatherRepository
from weather.service import WeatherService

# Security
security = HTTPBearer()

# Database dependencies
async def get_weather_repository(db_session: AsyncSession = Depends(get_db_session)) -> WeatherRepository:
    return WeatherRepository(db_session)

async def get_weather_service(
    weather_repository: WeatherRepository = Depends(get_weather_repository)
) -> WeatherService:
    return WeatherService(weather_repository=weather_repository)

async def get_user_repository(db: AsyncSession = Depends(get_db_session)) -> UserRepository:
    return UserRepository(db_session=db)

# Client dependencies
async def get_google_client() -> GoogleClient:
    return GoogleClient(settings=Settings())

async def get_yandex_client() -> YandexClient:
    return YandexClient(settings=Settings())

# Service dependencies
async def get_auth_service(
    user_repository: UserRepository = Depends(get_user_repository), 
    google_client: GoogleClient = Depends(get_google_client), 
    yandex_client: YandexClient = Depends(get_yandex_client), 
) -> AuthService:
    return AuthService(
        user_repository=user_repository,
        settings=Settings(), 
        google_client=google_client,  
        yandex_client=yandex_client
    )

async def get_user_service(
    user_repo: UserRepository = Depends(get_user_repository),   
    auth_service: AuthService = Depends(get_auth_service)
) -> UserService:
    return UserService(user_repository=user_repo, auth_service=auth_service)

# JWT Authentication dependency
async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Security(security),
    auth_service: AuthService = Depends(get_auth_service)
) -> dict:
    try:
        user_id = auth_service.get_user_id_from_access_token(credentials.credentials)
        return {"user_id": user_id}
    except TokenExpired:
        raise HTTPException(status_code=401, detail="Token expired")
    except TokenNotCorrect:
        raise HTTPException(status_code=401, detail="Invalid token")
    except Exception:
        raise HTTPException(status_code=401, detail="Could not validate credentials")