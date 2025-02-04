from pydantic import BaseModel, Field


class SPaginator(BaseModel):
    count: int = Field(10, gt=0, le=100)
    page: int = Field(1, gt=0)
    
    
class SPaginatorResponse[T](BaseModel):
    total_page: int = Field(10, ge=0)
    total_items: int = Field(1, ge=0)
    items: list[T]
    