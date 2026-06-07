import os
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

from typing import AsyncGenerator

from dotenv import load_dotenv
load_dotenv()

# DATABASE_URL = os.environ["DATABASE_URL"]
DATABASE_URL = (
    f"postgresql+asyncpg://{os.environ['POSTGRES_USER']}:"
    f"{os.environ['POSTGRES_PASSWORD']}@"
    f"{os.environ['POSTGRES_HOST']}:{os.environ['POSTGRES_PORT']}/"
    f"{os.environ['POSTGRES_DB']}"
)

DATABASE_URL_SYNC = (
    f"postgresql://{os.environ['POSTGRES_USER']}:"
    f"{os.environ['POSTGRES_PASSWORD']}@"
    f"{os.environ['POSTGRES_HOST']}:{os.environ['POSTGRES_PORT']}/"
    f"{os.environ['POSTGRES_DB']}"
)

print(f"Using DATABASE_URL: {DATABASE_URL}")

engine = create_async_engine(
    DATABASE_URL,
    echo=True,  # logs SQL queries
    # connect_args={"check_same_thread": False},
    pool_size=5,
    max_overflow=10,
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
    class_=AsyncSession
)

# sync engine and session for Celery tasks
sync_engine = create_engine(DATABASE_URL_SYNC)
SessionLocal = sessionmaker(bind=sync_engine)

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session
    