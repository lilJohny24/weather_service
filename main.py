from fastapi import FastAPI, Depends
from typing import Annotated

from dependency import get_current_user
from weather.handlers import router as weather_router
from users.auth.handlers import router as auth_router
from users.user_profile.handlers import router as user_router

app = FastAPI(
    title="Weather Service API",
    description="API for weather information and user authentication",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.include_router(weather_router)
app.include_router(auth_router) 
app.include_router(user_router)

@app.get("/")
async def root():
    return {"message": "Weather Service API"}

# Защищенный route для тестирования авторизации
@app.get("/protected")
async def protected_route(current_user: Annotated[dict, Depends(get_current_user)]):
    return {
        "message": "This is a protected route", 
        "user_id": current_user["user_id"],
        "status": "authorized"
    }

# Еще один публичный route
@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "Weather API"}