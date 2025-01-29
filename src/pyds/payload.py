from typing import Literal

from pydantic import BaseModel, Field


class SPayload(BaseModel):
    exp: int = Field(gt=0)
    iat: int = Field(gt=0)
    sub: str
    user_id: int = Field(gt=0)
    name: str
    type: Literal["user", "admin"]
    device_id: str
