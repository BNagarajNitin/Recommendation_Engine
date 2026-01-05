from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
from app.database import SessionLocal
from app.models import Actor, Movie, Genre

router = APIRouter(prefix="/actors", tags=["actors"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_actors(
    movie: Optional[str] = Query(None, description="Filter by movie title"),
    genre: Optional[str] = Query(None, description="Filter by genre"),
    limit: int = Query(20, description="Number of actors to return"),
    offset: int = Query(0, description="Number of actors to skip"),
    db: Session = Depends(get_db)
):
    """Get actors with optional filtering by movies or genres they acted in"""
    query = db.query(Actor)
    
    if movie:
        query = query.join(Actor.movies).filter(Movie.title.ilike(f"%{movie}%"))
    if genre:
        query = query.join(Actor.movies).join(Movie.genres).filter(Genre.name.ilike(f"%{genre}%"))
    
    actors = query.distinct().offset(offset).limit(limit).all()
    return {"actors": actors, "total": query.distinct().count()}

@router.get("/{actor_id}")
def get_actor(actor_id: int, db: Session = Depends(get_db)):
    """Get actor profile with movies they've worked on"""
    actor = db.query(Actor).filter(Actor.id == actor_id).first()
    if not actor:
        raise HTTPException(status_code=404, detail="Actor not found")
    return actor

@router.get("/{actor_id}/movies")
def get_actor_movies(actor_id: int, db: Session = Depends(get_db)):
    """Get all movies for a specific actor"""
    actor = db.query(Actor).filter(Actor.id == actor_id).first()
    if not actor:
        raise HTTPException(status_code=404, detail="Actor not found")
    return {"actor": actor.name, "movies": actor.movies}