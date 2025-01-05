from pydantic import BaseModel, Field


class SCountry(BaseModel):
    id: int
    name: str


class SCreateCountry(BaseModel):
    name: str


class SUpdateCountry(BaseModel):
    name: str = Field(min_length=2)
