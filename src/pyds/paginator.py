from pydantic import BaseModel, Field


class SPaginator(BaseModel):
    count: int | None = Field(None, gt=0, le=100)
    page: int | None = Field(None, gt=0)


class SPaginatorResponse[T](BaseModel):
    total_page: int = Field(ge=0)
    total_items: int = Field(ge=0)
    items: list[T]
