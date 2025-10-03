from typing import List, Optional

from pydantic import BaseModel, Field


class LabelBase(BaseModel):
    name: str = Field(..., min_length=1)


class LabelCreate(LabelBase):
    pass


class LabelUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1)


class Label(LabelBase):
    id: int

    class Config:
        orm_mode = True


class BoardGameBase(BaseModel):
    name: str = Field(..., min_length=1)
    editor_name: Optional[str] = None
    min_players: int = Field(..., ge=1)
    max_players: int = Field(..., ge=1)
    min_age: int = Field(..., ge=0)
    average_duration_minutes: int = Field(..., ge=1)


class BoardGameCreate(BoardGameBase):
    label_ids: List[int] = Field(default_factory=list)


class BoardGameUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1)
    editor_name: Optional[str] = None
    min_players: Optional[int] = Field(None, ge=1)
    max_players: Optional[int] = Field(None, ge=1)
    min_age: Optional[int] = Field(None, ge=0)
    average_duration_minutes: Optional[int] = Field(None, ge=1)
    label_ids: Optional[List[int]] = None


class BoardGame(BoardGameBase):
    id: int
    labels: List[Label] = Field(default_factory=list)

    class Config:
        orm_mode = True
