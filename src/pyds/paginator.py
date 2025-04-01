from typing import Literal

from pydantic import BaseModel, Field


class SPaginator(BaseModel):
    per_page: int = Field(10, gt=0, le=100)
    page: int = Field(1, gt=0)


class SPaginatorResponse[T](BaseModel):
    total_page: int = Field(ge=0)
    total_items: int = Field(ge=0)
    items: list[T]


class SPaginatorOrderByField(SPaginator):
    field: Literal[
        "id",
        "laboratory_id",
        "laboratory_name",
        "country_name",
        "user_id",
        "discount",
    ]
    order: Literal["asc", "desc"]
