from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class FieldCreate(BaseModel):
    name: str = Field(min_length=2, max_length=255)
    crop_name: str = Field(min_length=2, max_length=100)
    planting_date: date | None = None
    notes: str | None = Field(default=None, max_length=2000)


class FieldResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    crop_name: str
    planting_date: date | None
    notes: str | None
    created_at: datetime


class FarmCreate(BaseModel):
    name: str = Field(min_length=2, max_length=255)
    location: str | None = Field(default=None, max_length=255)
    notes: str | None = Field(default=None, max_length=2000)


class FarmResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    location: str | None
    notes: str | None
    created_at: datetime
    fields: list[FieldResponse] = []
