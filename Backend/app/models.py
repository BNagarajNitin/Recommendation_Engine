from sqlalchemy import Column, Integer, String, ForeignKey, Table, Float, Text
from sqlalchemy.orm import relationship
from .database import Base


movie_actor = Table(
    "movie_actor", Base.metadata,
    Column("movie_id", ForeignKey("movies.id")),
    Column("actor_id", ForeignKey("actors.id"))
)

movie_genre = Table(
    "movie_genre", Base.metadata,
    Column("movie_id", ForeignKey("movies.id")),
    Column("genre_id", ForeignKey("genres.id"))
)

class Director(Base):
    __tablename__ = "directors"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)
    bio = Column(Text, nullable=True)
    movies = relationship("Movie", back_populates="director")

class Actor(Base):
    __tablename__ = "actors"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)
    bio = Column(Text, nullable=True)
    movies = relationship("Movie", secondary=movie_actor, back_populates="actors")

class Genre(Base):
    __tablename__ = "genres"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)
    movies = relationship("Movie", secondary=movie_genre, back_populates="genres")

class Movie(Base):
    __tablename__ = "movies"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    release_year = Column(Integer)
    rating = Column(Float)
    description = Column(Text, nullable=True)
    poster_url = Column(String, nullable=True)

    director_id = Column(Integer, ForeignKey("directors.id"))
    director = relationship("Director", back_populates="movies")

    actors = relationship("Actor", secondary=movie_actor, back_populates="movies")
    genres = relationship("Genre", secondary=movie_genre, back_populates="movies")
    reviews = relationship("Review", back_populates="movie")

class Review(Base):
    __tablename__ = "reviews"
    id = Column(Integer, primary_key=True)
    movie_id = Column(Integer, ForeignKey("movies.id"))
    reviewer_name = Column(String)
    rating = Column(Float)
    comment = Column(Text)
    
    movie = relationship("Movie", back_populates="reviews")
