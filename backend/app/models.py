from sqlalchemy import Column, ForeignKey, Integer, String, Table
from sqlalchemy.orm import relationship

from .database import Base


game_labels = Table(
    "game_labels",
    Base.metadata,
    Column("game_id", ForeignKey("board_games.id"), primary_key=True),
    Column("label_id", ForeignKey("labels.id"), primary_key=True),
)


class BoardGame(Base):
    __tablename__ = "board_games"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    editor_name = Column(String, nullable=True)
    min_players = Column(Integer, nullable=False)
    max_players = Column(Integer, nullable=False)
    min_age = Column(Integer, nullable=False)
    average_duration_minutes = Column(Integer, nullable=False)

    labels = relationship(
        "Label",
        secondary=game_labels,
        back_populates="games",
        lazy="joined",
    )


class Label(Base):
    __tablename__ = "labels"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True, index=True)

    games = relationship(
        "BoardGame",
        secondary=game_labels,
        back_populates="labels",
    )
