import os
import numpy as np
import pickle
from app.models import Movie

# Use absolute paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARTIFACT_DIR = os.path.join(BASE_DIR, "artifacts")

# Load embeddings and mappings with error handling
try:
    user_emb = np.load(os.path.join(ARTIFACT_DIR, "user_embeddings.npy"))
    movie_emb = np.load(os.path.join(ARTIFACT_DIR, "movie_embeddings.npy"))
    
    with open(os.path.join(ARTIFACT_DIR, "id_mappings.pkl"), "rb") as f:
        user_map, movie_map = pickle.load(f)
    
    reverse_movie_map = {v: k for k, v in movie_map.items()}
except FileNotFoundError as e:
    print(f"Warning: ML artifacts not found. Run training first: {e}")
    user_emb = movie_emb = user_map = movie_map = reverse_movie_map = None

def recommend_movies(user_id, db, top_k=10):
    if not all([user_emb is not None, movie_emb is not None, user_map is not None]):
        raise Exception("ML model not trained. Run training script first.")
    
    if user_id not in user_map:
        return []

    u = user_emb[user_map[user_id]]
    scores = movie_emb @ u
    top = scores.argsort()[-top_k:][::-1]

    movie_ids = [reverse_movie_map[i] for i in top if i in reverse_movie_map]
    return db.query(Movie).filter(Movie.id.in_(movie_ids)).all()
