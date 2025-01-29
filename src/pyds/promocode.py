from datetime import date

from pydantic import BaseModel, Field

from .laboratory import SLaboratory
from .paginator import SPaginatorResponse


class SPromocode(BaseModel):
    id: int
    code: str
    discount: int
    expiration_date: date
    laboratory: SLaboratory


class SDeletePromocode(BaseModel):
    id: int
    code: str


class SGivePromocode(BaseModel):
    laboratory_id: int = Field(gt=0)


class SUserPromocode(BaseModel):
    id: int
    user_id: int
    promocodes: list[SPromocode]


class SPromocodePaginatorResponse(SPaginatorResponse):
    items: list[SPromocode]
