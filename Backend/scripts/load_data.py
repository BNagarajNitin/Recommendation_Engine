import sys
import os
import random

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

import pandas as pd
from app.database import SessionLocal, engine
from app.models import Base, Movie, Actor, Director, Genre, Review, movie_actor, movie_genre

Base.metadata.create_all(engine)
db = SessionLocal()

# Clear existing data in correct order (child tables first)
db.query(Review).delete()
# Clear junction tables by deleting movies (which will cascade)
db.execute(movie_actor.delete())
db.execute(movie_genre.delete())
db.query(Movie).delete()
db.query(Actor).delete()
db.query(Director).delete()
db.query(Genre).delete()
db.commit()

movies = pd.read_csv("data/movies.csv")

# Create diverse directors and actors
directors = [
    Director(name="Christopher Nolan", bio="Known for complex narratives"),
    Director(name="Steven Spielberg", bio="Master of blockbuster cinema"),
    Director(name="Quentin Tarantino", bio="Distinctive nonlinear storytelling"),
    Director(name="Martin Scorsese", bio="Crime and character studies"),
    Director(name="Unknown Director", bio="Various directors")
]

actors = [
    Actor(name="Leonardo DiCaprio", bio="Academy Award winner"),
    Actor(name="Tom Hanks", bio="Beloved American actor"),
    Actor(name="Meryl Streep", bio="Most nominated actor in Oscar history"),
    Actor(name="Robert De Niro", bio="Method acting legend"),
    Actor(name="Unknown Actor", bio="Various actors")
]

db.add_all(directors + actors)
db.commit()

# Sample movie posters (using reliable image service)
poster_urls = [
    "https://picsum.photos/300/450?random=1",
    "https://picsum.photos/300/450?random=2",
    "https://picsum.photos/300/450?random=3",
    "https://picsum.photos/300/450?random=4",
    "https://picsum.photos/300/450?random=5",
    "https://picsum.photos/300/450?random=6",
    "https://picsum.photos/300/450?random=7",
    "https://picsum.photos/300/450?random=8",
    "https://picsum.photos/300/450?random=9",
    "https://picsum.photos/300/450?random=10"
]

genre_cache = {}
reviewers = ["John Doe", "Jane Smith", "Movie Buff", "Cinema Lover", "Film Critic"]

for i, row in movies.iterrows():
    # Assign random director and actors
    director = random.choice(directors)
    selected_actors = random.sample(actors, random.randint(1, 3))
    
    movie = Movie(
        title=row.title,
        release_year=random.randint(1990, 2023),
        rating=round(random.uniform(3.0, 5.0), 1),
        description=f"A captivating {row.genres.split('|')[0].lower()} film",
        poster_url=random.choice(poster_urls),
        director_id=director.id
    )

    # Add genres
    for g in row.genres.split("|"):
        if g not in genre_cache:
            genre_cache[g] = Genre(name=g)
            db.add(genre_cache[g])
        movie.genres.append(genre_cache[g])

    # Add actors
    for actor in selected_actors:
        movie.actors.append(actor)
    
    db.add(movie)
    db.commit()
    
    # Add sample reviews
    for _ in range(random.randint(1, 3)):
        review = Review(
            movie_id=movie.id,
            reviewer_name=random.choice(reviewers),
            rating=round(random.uniform(3.0, 5.0), 1),
            comment=f"Great {row.genres.split('|')[0].lower()} movie with excellent performances!"
        )
        db.add(review)
    
    if i >= 100:  # Limit for demo
        break

db.commit()
db.close()
print("Enhanced data loaded with reviews and diverse cast")
