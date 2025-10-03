from typing import List

from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

from . import crud, schemas
from .database import Base, SessionLocal, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Ludostock API")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/games", response_model=List[schemas.BoardGame])
def list_board_games(
    skip: int = 0, limit: int = 100, db: Session = Depends(get_db)
):
    return crud.get_board_games(db, skip=skip, limit=limit)


@app.get("/games/{game_id}", response_model=schemas.BoardGame)
def get_board_game(game_id: int, db: Session = Depends(get_db)):
    game = crud.get_board_game(db, game_id=game_id)
    if game is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Game not found")
    return game


@app.post(
    "/games",
    response_model=schemas.BoardGame,
    status_code=status.HTTP_201_CREATED,
)
def create_board_game(game: schemas.BoardGameCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_board_game(db=db, game=game)
    except ValueError as exc:  # unknown label ids
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@app.put("/games/{game_id}", response_model=schemas.BoardGame)
def update_board_game(
    game_id: int, update: schemas.BoardGameUpdate, db: Session = Depends(get_db)
):
    game_db = crud.get_board_game(db, game_id=game_id)
    if game_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Game not found")

    try:
        return crud.update_board_game(db=db, game_db=game_db, update=update)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@app.delete("/games/{game_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_board_game(game_id: int, db: Session = Depends(get_db)):
    game_db = crud.get_board_game(db, game_id=game_id)
    if game_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Game not found")
    crud.delete_board_game(db=db, game_db=game_db)


@app.get("/labels", response_model=List[schemas.Label])
def list_labels(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_labels(db, skip=skip, limit=limit)


@app.get("/labels/{label_id}", response_model=schemas.Label)
def get_label(label_id: int, db: Session = Depends(get_db)):
    label = crud.get_label(db, label_id=label_id)
    if label is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Label not found")
    return label


@app.post("/labels", response_model=schemas.Label, status_code=status.HTTP_201_CREATED)
def create_label(label: schemas.LabelCreate, db: Session = Depends(get_db)):
    return crud.create_label(db=db, label=label)


@app.put("/labels/{label_id}", response_model=schemas.Label)
def update_label(
    label_id: int, update: schemas.LabelUpdate, db: Session = Depends(get_db)
):
    label_db = crud.get_label(db, label_id=label_id)
    if label_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Label not found")
    return crud.update_label(db=db, label_db=label_db, update=update)


@app.delete("/labels/{label_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_label(label_id: int, db: Session = Depends(get_db)):
    label_db = crud.get_label(db, label_id=label_id)
    if label_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Label not found")
    crud.delete_label(db=db, label_db=label_db)
