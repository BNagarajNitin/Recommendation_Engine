# Movie Explorer Platform - Backend

A comprehensive movie exploration platform with ML-powered recommendations built with FastAPI and PostgreSQL.

## Features

- Complete Movie Database: Movies, Actors, Directors, Genres with relationships
- Advanced Filtering: Filter movies by genre, actor, director, release year
- Actor Profiles: View actors and filter by movies/genres they've worked in
- Director Profiles: View directors with their filmography
- Reviews & Ratings: Movie reviews and rating system
- ML Recommendations: Two-tower neural network for personalized recommendations
- RESTful API: Fully documented with OpenAPI/Swagger
- Dockerized: Ready for deployment

## Tech Stack

- Framework: FastAPI
- Database: PostgreSQL
- ORM: SQLAlchemy
- ML: PyTorch (Two-Tower Model)
- Testing: Pytest
- Containerization: Docker & Docker Compose

## Quick Start

### Using Docker (Recommended)

```bash
# Clone and navigate to backend
cd Backend

# Start with Docker Compose
docker-compose up --build

# The API will be available at http://localhost:8000
# API Documentation at http://localhost:8000/docs
```

### Manual Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your database credentials

# Create database tables
python create_tables.py

# Load sample data
python scripts/load_data.py

# Train ML model (optional)
cd training
python train_two_tower.py
cd ..

# Run tests
pytest

# Start server
uvicorn app.main:app --reload --port 8000
```

## API Endpoints

### Movies
- `GET /movies/` - List movies with filtering
  - Query params: `genre`, `actor`, `director`, `year`, `limit`, `offset`
- `GET /movies/{id}` - Get movie details
- `GET /movies/search/{query}` - Search movies by title
- `GET /movies/recommend/{user_id}` - Get recommendations

### Actors
- `GET /actors/` - List actors with filtering
  - Query params: `movie`, `genre`, `limit`, `offset`
- `GET /actors/{id}` - Get actor profile
- `GET /actors/{id}/movies` - Get actor's movies

### Directors
- `GET /directors/` - List directors
- `GET /directors/{id}` - Get director profile
- `GET /directors/{id}/movies` - Get director's movies

### Genres
- `GET /genres/` - List all genres
- `GET /genres/{id}` - Get genre details
- `GET /genres/{id}/movies` - Get movies by genre

### Reviews
- `GET /reviews/movie/{movie_id}` - Get movie reviews
- `POST /reviews/` - Create new review

## Database Schema

```
Movies ←→ Actors (Many-to-Many)
Movies → Director (Many-to-One)
Movies ←→ Genres (Many-to-Many)
Movies ← Reviews (One-to-Many)
```

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest test_main.py::TestMovies
```

## ML Recommendations

The system uses a Two-Tower neural network architecture:
- **User Tower**: Learns user preferences
- **Movie Tower**: Learns movie features
- **Training**: Uses MovieLens rating data
- **Inference**: Computes similarity scores for recommendations

## Environment Variables

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=movielens
DB_USER=postgres
DB_PASSWORD=your_password
```

## Project Structure

```
Backend/
├── app/
│   ├── routers/          # API endpoints
│   ├── models.py         # Database models
│   ├── database.py       # Database connection
│   ├── recommend.py      # ML recommendations
│   └── main.py          # FastAPI app
├── training/            # ML model training
├── scripts/             # Data loading scripts
├── data/               # MovieLens dataset
├── artifacts/          # Trained model artifacts
├── tests/              # Unit tests
├── Dockerfile          # Container configuration
├── docker-compose.yml  # Multi-container setup
└── requirements.txt    # Python dependencies
```

## Development

### Adding New Features

1. **Models**: Add to `app/models.py`
2. **Endpoints**: Create router in `app/routers/`
3. **Tests**: Add tests in `test_main.py`
4. **Documentation**: Update this README

### Code Quality

- **Linting**: Use `flake8` or `black`
- **Type Hints**: Use throughout codebase
- **Documentation**: Docstrings for all functions
- **Testing**: Maintain >80% coverage

## Deployment

### Production Considerations

1. **Environment**: Set `allow_origins` in CORS middleware
2. **Database**: Use managed PostgreSQL service
3. **Secrets**: Use environment variables for credentials
4. **Monitoring**: Add logging and health checks
5. **Scaling**: Use container orchestration (Kubernetes)

## API Documentation

Visit `/docs` for interactive Swagger documentation or `/redoc` for ReDoc format.

## License

MIT License - see LICENSE file for details.