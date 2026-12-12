"""Schemas Pydantic (validação e serialização)."""
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator


class TodoCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    completed: bool = False

    @field_validator("title")
    @classmethod
    def title_not_blank(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("O título não pode ser vazio")
        return v


class TodoResponse(TodoCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
