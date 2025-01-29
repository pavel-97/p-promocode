from pydantic import BaseModel, Field

from .paginator import SPaginatorResponse


class SCountry(BaseModel):
    id: int
    name: str


class SCreateCountry(BaseModel):
    name: str


class SUpdateCountry(BaseModel):
    name: str = Field(min_length=2)
    
    
class SCountryPaginatorResponse(SPaginatorResponse):
    items: list[SCountry]
