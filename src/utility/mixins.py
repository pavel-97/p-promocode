import logging

from pydantic import BaseModel

from src.core.logger import log_decorator
from src.pyds.paginator import SPaginator

from .paginator import Paginator


class MixinPaginator:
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
        """Method paginates result parent class method"""
        
        result = await super().all() # type: ignore
        paginator = Paginator(
            count=self.paginator.count, # type: ignore
            page=self.paginator.page, # type: ignore
            items=result
            )
        return dict(
            total_page=paginator.total_page,
            total_items=paginator.total_items,
            items=paginator.get_page()
        )
        