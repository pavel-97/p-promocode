import logging
import math

from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from src.core.logger import log_decorator, logger
from src.exceptions import DatabaseError
from src.pyds.paginator import SPaginator

from .paginator import Paginator


class MixinPaginatorService:
    """class mixin"""

    @log_decorator(logging.DEBUG)
    async def all(
        self, paginator: SPaginator
    ) -> dict[str, int | list[BaseModel]]:
        """Recreate method all to extract data"""

        try:
            total_items, result = await self.repository(  # type: ignore
                session=self.session,  # type: ignore
            ).all(paginator=Paginator(paginator.count, page=paginator.page))
        except SQLAlchemyError as e:
            logger.error(f"{e}")
            raise DatabaseError("Database error")
        return dict(
            total_page=math.ceil(total_items / paginator.count),  # type: ignore
            total_items=total_items,
            items=result,
        )


class MixinPaginatorRepository:
    """Class mixin"""

    @log_decorator(logging.DEBUG)
    async def all(
        self, paginator: Paginator | None = None
    ) -> tuple[int, list[BaseModel]]:
        """Recreate method all to limit data set and add elements total count"""

        query = (
            select(self.model)  # type: ignore
            .offset(paginator.offset)  # type: ignore
            .limit(paginator.count)  # type: ignore
        )
        result = (await self.session.execute(query)).scalars().all()  # type: ignore
        total_items = await super().count  # type: ignore
        return total_items, result
