from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
from app.database import SessionLocal
from app.models import Director, Movie, Genre

router = APIRouter(prefix="/directors", tags=["directors"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_directors(
    limit: int = Query(20, description="Number of directors to return"),
    offset: int = Query(0, description="Number of directors to skip"),
    db: Session = Depends(get_db)
):
    """Get all directors"""
    directors = db.query(Director).offset(offset).limit(limit).all()
    return {"directors": directors, "total": db.query(Director).count()}

@router.get("/{director_id}")
def get_director(director_id: int, db: Session = Depends(get_db)):
    """Get director profile with movies they've directed"""
    director = db.query(Director).filter(Director.id == director_id).first()
    if not director:
        raise HTTPException(status_code=404, detail="Director not found")
    return director

@router.get("/{director_id}/movies")
def get_director_movies(director_id: int, db: Session = Depends(get_db)):
    """Get all movies for a specific director"""
    director = db.query(Director).filter(Director.id == director_id).first()
    if not director:
        raise HTTPException(status_code=404, detail="Director not found")
    return {"director": director.name, "movies": director.movies}