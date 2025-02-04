import logging
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Sequence

from sqlalchemy import exists, func, insert, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.logger import log_decorator
from src.database import Base


class ABCRepository(ABC):

    @abstractmethod
    async def get(self, *args, **kwargs):
        raise NotImplementedError

    @abstractmethod
    async def all(self, *args, **kwrgs):
        raise NotImplementedError

    async def create(self, *args, **kwargs):
        raise NotImplementedError

    @abstractmethod
    async def update(self, *args, **kwargs):
        raise NotImplementedError


class Repository(ABCRepository):
    model: type[Base]

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    @log_decorator(logging.DEBUG)
    async def get(self, id: int) -> Base | None:
        query = select(self.model).where(self.model.id == id)  # type: ignore
        result = (await self.session.execute(query)).scalar_one_or_none()
        return result

    @log_decorator(logging.DEBUG)
    async def all(self) -> Sequence[Base]:
        query = select(self.model)
        result = (await self.session.execute(query)).scalars().all()
        return result

    @log_decorator(logging.DEBUG)
    async def create(self, *args, **data) -> Base | None:
        query = insert(self.model).values(**data).returning(self.model)
        result = (await self.session.execute(query)).scalar()
        await self.session.commit()
        return result

    @log_decorator(logging.DEBUG)
    async def update(self, id: int, data: dict) -> Base | None:
        query = (
            update(self.model)
            .where(self.model.id == id)  # type: ignore
            .values(**data)
            .returning(self.model)
        )
        result = (await self.session.execute(query)).scalar()
        await self.session.commit()
        return result

    @log_decorator(logging.DEBUG)
    async def delete(self, id: int) -> Base | None:
        query = (
            update(self.model)
            .where(self.model.id == id)  # type: ignore
            .values(deleted_at=datetime.now())
            .returning(self.model)
        )
        result = (await self.session.execute(query)).scalar()
        await self.session.commit()
        return result

    @log_decorator(logging.DEBUG)
    async def is_exists(self, id: int) -> bool | None:
        query = select(exists().where(self.model.id == id))  # type: ignore
        result = (await self.session.execute(query)).scalar()
        return result
    
    @property
    async def count(self):
        query = func.count(self.model.id)
        result = (await self.session.execute(query)).scalar()
        return result
