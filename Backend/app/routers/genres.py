from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Genre, Movie

router = APIRouter(prefix="/genres", tags=["genres"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_genres(
    limit: int = Query(50, description="Number of genres to return"),
    offset: int = Query(0, description="Number of genres to skip"),
    db: Session = Depends(get_db)
):
    """Get all genres"""
    genres = db.query(Genre).offset(offset).limit(limit).all()
    return {"genres": genres, "total": db.query(Genre).count()}

@router.get("/{genre_id}")
def get_genre(genre_id: int, db: Session = Depends(get_db)):
    """Get genre details"""
    genre = db.query(Genre).filter(Genre.id == genre_id).first()
    if not genre:
        raise HTTPException(status_code=404, detail="Genre not found")
    return genre

@router.get("/{genre_id}/movies")
def get_genre_movies(genre_id: int, db: Session = Depends(get_db)):
    """Get all movies for a specific genre"""
    genre = db.query(Genre).filter(Genre.id == genre_id).first()
    if not genre:
        raise HTTPException(status_code=404, detail="Genre not found")
    return {"genre": genre.name, "movies": genre.movies}