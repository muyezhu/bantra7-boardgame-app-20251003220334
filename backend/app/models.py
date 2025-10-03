from sqlalchemy import Column, Integer, String, Table, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

game_labels = Table(
    "game_labels",
    Base.metadata,
    Column("game_id", Integer, ForeignKey("games.id"), primary_key=True),
    Column("label_id", Integer, ForeignKey("labels.id"), primary_key=True),
)


class Game(Base):
    __tablename__ = "games"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    editor_name = Column(String)
    min_players = Column(Integer)
    max_players = Column(Integer)
    min_age = Column(Integer)
    mean_duration = Column(Integer)

    labels = relationship(
        "Label", secondary=game_labels, back_populates="games"
    )


class Label(Base):
    __tablename__ = "labels"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)

    games = relationship(
        "Game", secondary=game_labels, back_populates="labels"
    )