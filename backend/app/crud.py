from typing import Iterable, List, Sequence

from sqlalchemy.orm import Session

from . import models, schemas


def _fetch_labels(db: Session, label_ids: Iterable[int]) -> List[models.Label]:
    ids = list(dict.fromkeys(label_ids))
    if not ids:
        return []

    labels = db.query(models.Label).filter(models.Label.id.in_(ids)).all()
    found_ids = {label.id for label in labels}
    missing = [label_id for label_id in ids if label_id not in found_ids]
    if missing:
        raise ValueError(f"Unknown label ids: {missing}")
    return labels


def get_board_games(db: Session, skip: int = 0, limit: int = 100) -> Sequence[models.BoardGame]:
    return db.query(models.BoardGame).offset(skip).limit(limit).all()


def get_board_game(db: Session, game_id: int) -> models.BoardGame | None:
    return db.query(models.BoardGame).filter(models.BoardGame.id == game_id).first()


def create_board_game(db: Session, game: schemas.BoardGameCreate) -> models.BoardGame:
    labels = _fetch_labels(db, game.label_ids)
    db_game = models.BoardGame(
        name=game.name,
        editor_name=game.editor_name,
        min_players=game.min_players,
        max_players=game.max_players,
        min_age=game.min_age,
        average_duration_minutes=game.average_duration_minutes,
        labels=labels,
    )
    db.add(db_game)
    db.commit()
    db.refresh(db_game)
    return db_game


def update_board_game(
    db: Session, game_db: models.BoardGame, update: schemas.BoardGameUpdate
) -> models.BoardGame:
    for field in (
        "name",
        "editor_name",
        "min_players",
        "max_players",
        "min_age",
        "average_duration_minutes",
    ):
        value = getattr(update, field)
        if value is not None:
            setattr(game_db, field, value)

    if update.label_ids is not None:
        game_db.labels = _fetch_labels(db, update.label_ids)

    db.add(game_db)
    db.commit()
    db.refresh(game_db)
    return game_db


def delete_board_game(db: Session, game_db: models.BoardGame) -> None:
    db.delete(game_db)
    db.commit()


def get_labels(db: Session, skip: int = 0, limit: int = 100) -> Sequence[models.Label]:
    return db.query(models.Label).offset(skip).limit(limit).all()


def get_label(db: Session, label_id: int) -> models.Label | None:
    return db.query(models.Label).filter(models.Label.id == label_id).first()


def create_label(db: Session, label: schemas.LabelCreate) -> models.Label:
    db_label = models.Label(name=label.name)
    db.add(db_label)
    db.commit()
    db.refresh(db_label)
    return db_label


def update_label(
    db: Session, label_db: models.Label, update: schemas.LabelUpdate
) -> models.Label:
    if update.name is not None:
        label_db.name = update.name

    db.add(label_db)
    db.commit()
    db.refresh(label_db)
    return label_db


def delete_label(db: Session, label_db: models.Label) -> None:
    db.delete(label_db)
    db.commit()
