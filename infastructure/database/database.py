from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import create_engine
from settings import Settings

class Base(DeclarativeBase):
    pass

# Асинхронный движок для приложения
engine = create_async_engine(url=Settings().db_url, future=True, echo=True)

AsyncSessionFactory = async_sessionmaker(
    engine,
    autocommit=False,
    expire_on_commit=False,
)

async def get_db_session() -> AsyncSession:
    async with AsyncSessionFactory() as session:
        yield session

# Синхронный движок для миграций Alembic
def get_sync_engine():
    sync_url = Settings().db_url.replace('+asyncpg', '')  # Убираем asyncpg
    return create_engine(sync_url)