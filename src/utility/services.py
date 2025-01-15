import logging

from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from src.core.logger import log_decorator, logger
from src.exceptions import AlreadyExistsError, DatabaseError, NotFoundError

from .repositoty import Repository


class Service:
    repository: type[Repository]

    def __init__(self, session) -> None:
        self.session = session
        self.name = self.repository.model.__name__.lower()

    @log_decorator(logging.DEBUG)
    async def all(self):
        try:
            result = await self.repository(session=self.session).all()
        except SQLAlchemyError as e:
            logger.error(f"{e}")
            raise DatabaseError("Database error")
        return result

    @log_decorator(logging.DEBUG)
    async def get(self, id: int):
        try:
            result = await self.repository(session=self.session).get(id=id)
            if result is None:
                raise NotFoundError(
                    f"Not found {self.name} with id = {id}", self.name
                )
        except SQLAlchemyError:
            raise DatabaseError("Database error")
        return result

    @log_decorator(logging.DEBUG)
    async def create(self, **data):
        try:
            result = await self.repository(session=self.session).create(**data)
        except IntegrityError as e:
            raise AlreadyExistsError(e, self.name)
        except SQLAlchemyError:
            raise DatabaseError("Database error")
        return result

    async def update(self, id: int, **data):
        try:
            if not (
                await self.repository(session=self.session).is_exists(id=id)
            ):
                raise NotFoundError(
                    f"Not found {self.name} with id = {id}", self.name
                )
            result = await self.repository(session=self.session).update(
                id=id, **data
            )
        except IntegrityError as e:
            raise AlreadyExistsError(e, self.name)
        except Exception as e:
            logger.error(e)
            raise e
        return result

    async def delete(self, id: int):
        try:
            if not (
                await self.repository(session=self.session).is_exists(id=id)
            ):
                raise NotFoundError(
                    f"Not found {self.name} with id = {id}", self.name
                )
            result = await self.repository(session=self.session).delete(id=id)
        except Exception as e:
            logger.error(e)
            raise e
        return result
