import requests
import json

BASE_URL = "http://localhost:8000"

def test_movie_explorer_api():
    print("🎬 Testing Movie Explorer Platform API\n")
    
    # Test 1: Root endpoint
    print("1. Testing root endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    # Test 2: Get all movies
    print("2. Testing movies endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/movies/")
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Found {len(data['movies'])} movies")
        if data['movies']:
            movie = data['movies'][0]
            print(f"   First movie: {movie['title']} ({movie['release_year']})\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    # Test 3: Filter movies by genre
    print("3. Testing movie filtering by genre...")
    try:
        response = requests.get(f"{BASE_URL}/movies/?genre=Action")
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Action movies: {len(data['movies'])}\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    # Test 4: Filter movies by director
    print("4. Testing movie filtering by director...")
    try:
        response = requests.get(f"{BASE_URL}/movies/?director=Nolan")
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Nolan movies: {len(data['movies'])}\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    # Test 5: Filter movies by actor
    print("5. Testing movie filtering by actor...")
    try:
        response = requests.get(f"{BASE_URL}/movies/?actor=DiCaprio")
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   DiCaprio movies: {len(data['movies'])}\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    # Test 6: Filter movies by year
    print("6. Testing movie filtering by year...")
    try:
        response = requests.get(f"{BASE_URL}/movies/?year=2020")
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   2020 movies: {len(data['movies'])}\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    # Test 7: Get specific movie details
    print("7. Testing movie details...")
    try:
        response = requests.get(f"{BASE_URL}/movies/1")
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            movie = response.json()
            print(f"   Movie: {movie['title']}")
            print(f"   Director: {movie['director']['name']}")
            print(f"   Actors: {[actor['name'] for actor in movie['actors']]}")
            print(f"   Genres: {[genre['name'] for genre in movie['genres']]}")
            print(f"   Reviews: {len(movie['reviews'])}\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    # Test 8: Get all actors
    print("8. Testing actors endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/actors/")
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Found {len(data['actors'])} actors\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    # Test 9: Filter actors by genre
    print("9. Testing actor filtering by genre...")
    try:
        response = requests.get(f"{BASE_URL}/actors/?genre=Drama")
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Drama actors: {len(data['actors'])}\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    # Test 10: Get actor profile
    print("10. Testing actor profile...")
    try:
        response = requests.get(f"{BASE_URL}/actors/1")
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            actor = response.json()
            print(f"   Actor: {actor['name']}")
            print(f"   Movies: {len(actor['movies'])}\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    # Test 11: Get all directors
    print("11. Testing directors endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/directors/")
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Found {len(data['directors'])} directors\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    # Test 12: Get director profile
    print("12. Testing director profile...")
    try:
        response = requests.get(f"{BASE_URL}/directors/1")
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            director = response.json()
            print(f"   Director: {director['name']}")
            print(f"   Movies: {len(director['movies'])}\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    # Test 13: Get all genres
    print("13. Testing genres endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/genres/")
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Found {len(data['genres'])} genres\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    # Test 14: Search movies
    print("14. Testing movie search...")
    try:
        response = requests.get(f"{BASE_URL}/movies/search/action")
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Search results: {len(data['movies'])}\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    # Test 15: API Documentation
    print("15. Testing API documentation...")
    try:
        response = requests.get(f"{BASE_URL}/docs")
        print(f"   Swagger docs status: {response.status_code}")
        print("   API documentation available at /docs\n")
    except Exception as e:
        print(f"   Error: {e}\n")

if __name__ == "__main__":
    test_movie_explorer_api()