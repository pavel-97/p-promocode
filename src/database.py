from datetime import datetime

from sqlalchemy.exc import DBAPIError
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.pool import NullPool
from sqlalchemy_easy_softdelete.mixin import generate_soft_delete_mixin_class

from src.core.logger import logger

from .config import settings

if settings.MODE == "TEST":
    DATABASE_URL = settings.database_test_url
    DATABASE_PARAMS = {"poolclass": NullPool, "echo": True}
else:
    DATABASE_URL = settings.database_url
    DATABASE_PARAMS = {"echo": False}


async_engine = create_async_engine(
    DATABASE_URL,
    connect_args={
        "server_settings": {"application_name": settings.APPLICATION_NAME}
    },
    **DATABASE_PARAMS,
)
async_session_maker = async_sessionmaker(async_engine, expire_on_commit=False)


class SoftDeleteMixin(generate_soft_delete_mixin_class()):  # type: ignore
    deleted_at: datetime


class Base(DeclarativeBase):
    pass


async def get_db():
    async with async_session_maker() as session:
        try:
            yield session
        except DBAPIError as e:
            logger.error(e)
            await session.rollback()
            raise
        finally:
            await session.close()
