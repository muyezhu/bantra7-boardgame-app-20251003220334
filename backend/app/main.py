from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from typing import List
from . import crud, models, schemas
from .database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/health")
def health_check():
    return {"status": "ok"}


# Labels endpoints
@app.post("/labels/", response_model=schemas.Label)
def create_label(label: schemas.LabelCreate, db: Session = Depends(get_db)):
    db_label = crud.get_label_by_name(db, name=label.name)
    if db_label:
        raise HTTPException(status_code=400, detail="Label already registered")
    return crud.create_label(db=db, label=label)


@app.get("/labels/", response_model=List[schemas.Label])
def read_labels(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    labels = crud.get_labels(db, skip=skip, limit=limit)
    return labels


@app.get("/labels/{label_id}", response_model=schemas.Label)
def read_label(label_id: int, db: Session = Depends(get_db)):
    db_label = crud.get_label(db, label_id=label_id)
    if db_label is None:
        raise HTTPException(status_code=404, detail="Label not found")
    return db_label


@app.put("/labels/{label_id}", response_model=schemas.Label)
def update_label(label_id: int, label: schemas.LabelCreate, db: Session = Depends(get_db)):
    db_label = crud.update_label(db, label_id=label_id, label=label)
    if db_label is None:
        raise HTTPException(status_code=404, detail="Label not found")
    return db_label


@app.delete("/labels/{label_id}", response_model=schemas.Label)
def delete_label(label_id: int, db: Session = Depends(get_db)):
    db_label = crud.delete_label(db, label_id=label_id)
    if db_label is None:
        raise HTTPException(status_code=404, detail="Label not found")
    return db_label


# Games endpoints
@app.post("/games/", response_model=schemas.Game)
def create_game(game: schemas.GameCreate, db: Session = Depends(get_db)):
    return crud.create_game(db=db, game=game)


@app.get("/games/", response_model=List[schemas.Game])
def read_games(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    games = crud.get_games(db, skip=skip, limit=limit)
    return games


@app.get("/games/{game_id}", response_model=schemas.Game)
def read_game(game_id: int, db: Session = Depends(get_db)):
    db_game = crud.get_game(db, game_id=game_id)
    if db_game is None:
        raise HTTPException(status_code=404, detail="Game not found")
    return db_game


@app.put("/games/{game_id}", response_model=schemas.Game)
def update_game(game_id: int, game: schemas.GameCreate, db: Session = Depends(get_db)):
    db_game = crud.update_game(db, game_id=game_id, game=game)
    if db_game is None:
        raise HTTPException(status_code=404, detail="Game not found")
    return db_game


@app.delete("/games/{game_id}", response_model=schemas.Game)
def delete_game(game_id: int, db: Session = Depends(get_db)):
    db_game = crud.delete_game(db, game_id=game_id)
    if db_game is None:
        raise HTTPException(status_code=404, detail="Game not found")
    return db_game