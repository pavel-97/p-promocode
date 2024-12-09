from abc import ABC, abstractmethod
from datetime import datetime

from sqlalchemy import exists, insert, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import Base


class ABCRepository(ABC):

    @abstractmethod
    async def get(self):
        raise NotImplementedError

    @abstractmethod
    async def all():
        raise NotImplementedError

    async def create(self):
        raise NotImplementedError

    @abstractmethod
    async def update(self):
        raise NotImplementedError


class Repository(ABCRepository):
    model: type[Base]

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get(self, id: int):
        query = select(self.model).where(self.model.id == id)
        result = (await self.session.execute(query)).scalar_one_or_none()
        return result

    async def all(self):
        query = select(self.model)
        result = (await self.session.execute(query)).scalars().all()
        return result

    async def create(self, **data):
        query = insert(self.model).values(**data).returning(self.model)
        result = (await self.session.execute(query)).scalar()
        await self.session.commit()
        return result

    async def update(self, id: int, data: dict):
        query = (
            update(self.model)
            .where(self.model.id == id)
            .values(**data)
            .returning(self.model)
        )
        result = (await self.session.execute(query)).scalar()
        await self.session.commit()
        return result

    async def delete(self, id: int):
        query = (
            update(self.model)
            .where(self.model.id == id)
            .values(deleted_at=datetime.now())
            .returning(self.model)
        )
        result = (await self.session.execute(query)).scalar()
        await self.session.commit()
        return result

    async def is_exists(self, id: int):
        query = select(exists().where(self.model.id == id))
        result = (await self.session.execute(query)).scalar()
        return result
