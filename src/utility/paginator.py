import math

from pydantic import BaseModel


class Paginator:
    """class Paginator"""
    
    def __init__(self, count: int, page: int, items: list[BaseModel]) -> None:
        self.count = count
        self.page = page
        self.items = items
        
    def get_page(self) -> list[BaseModel]:
        offset = self.count * (self.page - 1)
        margin = offset + self.count
        return self.items[offset:margin]
        
    @property
    def total_items(self) -> int:
        return len(self.items)
    
    @property
    def total_page(self) -> int:
        return math.ceil(self.total_items/self.count)
    