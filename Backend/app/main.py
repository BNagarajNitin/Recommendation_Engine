from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import movies, actors, directors, genres, reviews

app = FastAPI(
    title="Movie Explorer + ML Recommendation",
    description="A comprehensive movie exploration platform with ML-powered recommendations",
    version="1.0.0"
)

# Add CORS middleware - MUST be before other middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "*"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(movies.router)
app.include_router(actors.router)
app.include_router(directors.router)
app.include_router(genres.router)
app.include_router(reviews.router)

@app.get("/")
def root():
    return {
        "message": "Movie Explorer API", 
        "status": "running",
        "docs": "/docs",
        "version": "1.0.0"
    }
