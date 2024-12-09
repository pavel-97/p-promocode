from pydantic import BaseModel, Field

from src.laboratory.pyd import SLaboratory


class SPromocode(BaseModel):
    id: int
    code: str
    discount: int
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
