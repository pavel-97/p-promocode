import logging
import math

from pydantic import BaseModel
from sqlalchemy.exc import SQLAlchemyError

from src.core.logger import log_decorator, logger
from src.exceptions import DatabaseError
from src.pyds.paginator import SPaginator

from ...paginator import Paginator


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
