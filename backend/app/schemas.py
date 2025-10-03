from pydantic import BaseModel
from typing import List, Optional


class LabelBase(BaseModel):
    name: str


class LabelCreate(LabelBase):
    pass


class Label(LabelBase):
    id: int

    class Config:
        orm_mode = True


class GameBase(BaseModel):
    name: str
    editor_name: str
    min_players: int
    max_players: int
    min_age: int
    mean_duration: int


class GameCreate(GameBase):
    labels: list[int] = []


class Game(GameBase):
    id: int
    labels: List[Label] = []

    class Config:
        orm_mode = True