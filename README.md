# Movie Explorer Platform

A full-stack movie exploration platform that allows film enthusiasts to browse, search, and discover movies, actors, directors, and genres. Built with FastAPI backend and React frontend, featuring ML-powered recommendations.

## Features

- Movie Browsing: Browse movies with advanced filtering (genre, director, actor, year)
- Detailed Views: Complete movie information with cast, crew, and reviews
- Actor/Director Profiles: Explore filmographies and biographies
- Search & Filter: Real-time search with backend filtering
- Favorites System: Personal movie favorites with localStorage
- ML Recommendations: AI-powered movie suggestions
- Responsive Design: Mobile-friendly interface
- RESTful API: Fully documented with OpenAPI/Swagger

## Tech Stack

### Backend
- FastAPI - Modern Python web framework
- PostgreSQL - Relational database
- SQLAlchemy - ORM for database operations
- PyTorch - ML recommendations (Two-Tower model)
- Docker - Containerization

### Frontend
- React 19 - Modern frontend framework
- Redux Toolkit - State management
- Tailwind CSS - Utility-first styling
- Axios - HTTP client
- React Router - Client-side routing

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 18+ (for local development)
- Python 3.11+ (for local development)

### Using Docker (Recommended)

1. Clone the repository
```bash
git clone <repository-url>
cd Recommendation_Engine
```

2. Start the entire application
```bash
docker-compose up --build
```

3. Access the application
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

### Manual Setup

#### Backend Setup
```bash
cd Backend

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env with your database credentials

# Load sample data
python scripts/load_data.py

# Start server
uvicorn app.main:app --reload --port 8000
```

#### Frontend Setup
```bash
cd Frontend/Movie

# Install dependencies
npm install

# Start development server
npm start
```

## Project Structure

```
Recommendation_Engine/
├── Backend/                 # FastAPI backend
│   ├── app/                # Core application
│   │   ├── routers/        # API endpoints
│   │   ├── models.py       # Database models
│   │   ├── database.py     # Database connection
│   │   └── main.py         # FastAPI app
│   ├── training/           # ML model training
│   ├── scripts/            # Data loading scripts
│   ├── data/               # MovieLens dataset
│   ├── Dockerfile          # Backend container
│   └── requirements.txt    # Python dependencies
├── Frontend/Movie/         # React frontend
│   ├── src/
│   │   ├── components/     # Reusable components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API integration
│   │   └── store/          # Redux store
│   ├── Dockerfile          # Frontend container
│   └── package.json        # Node dependencies
├── docker-compose.yml      # Multi-container setup
└── README.md              # This file
```

## API Endpoints

### Movies
- `GET /movies/` - List movies with filtering
- `GET /movies/{id}` - Get movie details
- `GET /movies/search/{query}` - Search movies
- `GET /movies/recommend/{user_id}` - Get recommendations

### Actors & Directors
- `GET /actors/` - List actors with filtering
- `GET /actors/{id}` - Get actor profile
- `GET /directors/` - List directors
- `GET /directors/{id}` - Get director profile

### Genres & Reviews
- `GET /genres/` - List all genres
- `GET /reviews/movie/{movie_id}` - Get movie reviews
- `POST /reviews/` - Create review

## Testing

### Backend Tests
```bash
cd Backend
python test_movie_explorer.py
```

### Frontend Tests
```bash
cd Frontend/Movie
npm test
```

## Docker Commands

```bash
# Build and start all services
docker-compose up --build

# Start in background
docker-compose up -d

# Stop all services
docker-compose down

# View logs
docker-compose logs -f

# Rebuild specific service
docker-compose build backend
docker-compose build frontend
```

## Key Features

### Backend Features
- RESTful API with OpenAPI documentation
- Advanced Filtering on all endpoints
- ML Recommendations using Two-Tower neural network
- Database Relationships with proper foreign keys
- Error Handling with meaningful HTTP status codes
- CORS Support for frontend integration

### Frontend Features
- Modern React with hooks and functional components
- State Management with Redux Toolkit
- Responsive Design with Tailwind CSS
- Image Handling with fallback placeholders
- Loading States and error boundaries
- Local Storage for favorites persistence

## Database Schema

```
Movies ←→ Actors (Many-to-Many)
Movies → Director (Many-to-One)  
Movies ←→ Genres (Many-to-Many)
Movies ← Reviews (One-to-Many)
```

## Deployment

### Production Considerations
1. Environment Variables: Set production database credentials
2. CORS Origins: Configure allowed origins for production
3. SSL/HTTPS: Enable secure connections
4. Database: Use managed PostgreSQL service
5. Container Registry: Push images to registry for deployment

### Environment Variables
```env
# Backend (.env)
DB_HOST=localhost
DB_PORT=5432
DB_NAME=movielens
DB_USER=postgres
DB_PASSWORD=your_password

# Frontend (.env)
REACT_APP_API_URL=http://localhost:8000
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- MovieLens dataset for sample movie data
- FastAPI for the excellent Python web framework
- React team for the frontend framework
- Tailwind CSS for the utility-first CSS framework