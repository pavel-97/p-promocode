from pydantic import BaseModel, Field

from .country import SCountry
from .paginator import SPaginatorResponse


class SLaboratory(BaseModel):
    id: int
    name: str
    country: SCountry


class SCreateLaboratory(BaseModel):
    name: str = Field(..., min_length=4)
    country_id: int = Field(..., gt=0)


class SUpdateLaboratory(BaseModel):
    name: str | None = Field(default=None, min_length=4)
    country: str | None = None


class SLaboratoryPaginatorResponse(SPaginatorResponse):
    items: list[SLaboratory]