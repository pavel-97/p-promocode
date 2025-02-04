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
    
    def __init__(
        self,
        paginator: SPaginator | None = None,
        *args,
        **kwargs
        ) -> None:
        """Recreate init to add paginator"""
        
        super().__init__(*args, **kwargs)
        self.paginator = paginator
    
    @log_decorator(logging.DEBUG)
    async def all(self) -> dict[str, int | list[BaseModel]]:
        """Recreate method all to extract data"""
        
        try:
            total_items, result = (
                await self.repository( # type: ignore
                    session=self.session, # type: ignore
                    paginator=self.paginator
                    ).all()
                )
        except SQLAlchemyError as e:
            logger.error(f"{e}")
            raise DatabaseError("Database error")
        return dict(
            total_page=math.ceil(total_items/self.paginator.count), # type: ignore
            total_items=total_items,
            items=result
        )
        
        
class MixinPaginatorRepository:
    """Class mixin"""
    
    def __init__(self, paginator: SPaginator | None = None, *args, **kwargs) -> None:
        """Recreate init to add paginator"""
        
        super().__init__(*args, **kwargs)
        self.paginator = self.set_paginator(paginator)
        
    @log_decorator(logging.DEBUG)
    async def all(self) -> tuple[int, list[BaseModel]]:
        """Recreate method all to limit data set and add elements total count"""
        
        query = (
            select(self.model) # type: ignore
            .offset(self.paginator.offset).limit(self.paginator.count) # type: ignore
            )
        result = (await self.session.execute(query)).scalars().all() # type: ignore
        total_items = await super().count # type: ignore
        return total_items, result
    
    def set_paginator(self, paginator: SPaginator | None) -> Paginator | None:
        if paginator is None:
            return None
        return Paginator(count=paginator.count, page=paginator.page)
    