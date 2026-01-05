from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional, List
from app.database import SessionLocal
from app.models import Movie, Actor, Director, Genre, Review
from app.recommend import recommend_movies

router = APIRouter(prefix="/movies", tags=["movies"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_movies(
    genre: Optional[str] = Query(None, description="Filter by genre name"),
    actor: Optional[str] = Query(None, description="Filter by actor name"),
    director: Optional[str] = Query(None, description="Filter by director name"),
    year: Optional[int] = Query(None, description="Filter by release year"),
    limit: int = Query(20, description="Number of movies to return"),
    offset: int = Query(0, description="Number of movies to skip"),
    db: Session = Depends(get_db)
):
    """Get movies with optional filtering by genre, actor, director, or year"""
    query = db.query(Movie)
    
    if genre:
        query = query.join(Movie.genres).filter(Genre.name.ilike(f"%{genre}%"))
    if actor:
        query = query.join(Movie.actors).filter(Actor.name.ilike(f"%{actor}%"))
    if director:
        query = query.join(Movie.director).filter(Director.name.ilike(f"%{director}%"))
    if year:
        query = query.filter(Movie.release_year == year)
    
    movies = query.offset(offset).limit(limit).all()
    return {"movies": movies, "total": query.count()}

@router.get("/{movie_id}")
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    """Get detailed movie information including cast, director, genres, and reviews"""
    movie = db.query(Movie).filter(Movie.id == movie_id).first()
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie

@router.get("/recommend/{user_id}")
def get_recommendations(user_id: int, top_k: int = 10, db: Session = Depends(get_db)):
    """Get movie recommendations for a user"""
    try:
        recommendations = recommend_movies(user_id, db, top_k)
        return {"user_id": user_id, "recommendations": recommendations}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Recommendation error: {str(e)}")

@router.get("/search/{query}")
def search_movies(query: str, db: Session = Depends(get_db)):
    """Search movies by title"""
    movies = db.query(Movie).filter(Movie.title.ilike(f"%{query}%")).limit(20).all()
    return {"query": query, "movies": movies}