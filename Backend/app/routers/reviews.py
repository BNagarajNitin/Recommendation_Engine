from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import SessionLocal
from app.models import Review, Movie

router = APIRouter(prefix="/reviews", tags=["reviews"])

class ReviewCreate(BaseModel):
    movie_id: int
    reviewer_name: str
    rating: float
    comment: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/movie/{movie_id}")
def get_movie_reviews(movie_id: int, db: Session = Depends(get_db)):
    """Get all reviews for a specific movie"""
    movie = db.query(Movie).filter(Movie.id == movie_id).first()
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return {"movie": movie.title, "reviews": movie.reviews}

@router.post("/")
def create_review(review: ReviewCreate, db: Session = Depends(get_db)):
    """Create a new review"""
    movie = db.query(Movie).filter(Movie.id == review.movie_id).first()
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    
    db_review = Review(**review.dict())
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review