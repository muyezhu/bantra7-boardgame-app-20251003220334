from sqlalchemy.orm import Session
from . import models, schemas


# Label CRUD
def get_label(db: Session, label_id: int):
    return db.query(models.Label).filter(models.Label.id == label_id).first()


def get_label_by_name(db: Session, name: str):
    return db.query(models.Label).filter(models.Label.name == name).first()


def get_labels(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Label).offset(skip).limit(limit).all()


def create_label(db: Session, label: schemas.LabelCreate):
    db_label = models.Label(name=label.name)
    db.add(db_label)
    db.commit()
    db.refresh(db_label)
    return db_label


def update_label(db: Session, label_id: int, label: schemas.LabelCreate):
    db_label = get_label(db, label_id)
    if db_label:
        db_label.name = label.name
        db.commit()
        db.refresh(db_label)
    return db_label


def delete_label(db: Session, label_id: int):
    db_label = get_label(db, label_id)
    if db_label:
        db.delete(db_label)
        db.commit()
    return db_label


# Game CRUD
def get_game(db: Session, game_id: int):
    return db.query(models.Game).filter(models.Game.id == game_id).first()


def get_games(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Game).offset(skip).limit(limit).all()


def create_game(db: Session, game: schemas.GameCreate):
    db_game = models.Game(
        name=game.name,
        editor_name=game.editor_name,
        min_players=game.min_players,
        max_players=game.max_players,
        min_age=game.min_age,
        mean_duration=game.mean_duration,
    )
    for label_id in game.labels:
        label = get_label(db, label_id)
        if label:
            db_game.labels.append(label)
    db.add(db_game)
    db.commit()
    db.refresh(db_game)
    return db_game


def update_game(db: Session, game_id: int, game: schemas.GameCreate):
    db_game = get_game(db, game_id)
    if db_game:
        db_game.name = game.name
        db_game.editor_name = game.editor_name
        db_game.min_players = game.min_players
        db_game.max_players = game.max_players
        db_game.min_age = game.min_age
        db_game.mean_duration = game.mean_duration
        
        db_game.labels.clear()
        for label_id in game.labels:
            label = get_label(db, label_id)
            if label:
                db_game.labels.append(label)

        db.commit()
        db.refresh(db_game)
    return db_game


def delete_game(db: Session, game_id: int):
    db_game = get_game(db, game_id)
    if db_game:
        db.delete(db_game)
        db.commit()
    return db_game