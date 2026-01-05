import os
import pandas as pd
import torch
import numpy as np
import pickle
from torch.utils.data import DataLoader
from model import TwoTower
from dataset import MovieLensDataset

# ---------------- PATH SETUP ----------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
ARTIFACT_DIR = os.path.join(BASE_DIR, "artifacts")

os.makedirs(ARTIFACT_DIR, exist_ok=True)

# ---------------- LOAD DATA ----------------
ratings = pd.read_csv(os.path.join(DATA_DIR, "ratings.csv"))

# Map user & movie IDs
user_ids = ratings["userId"].unique()
movie_ids = ratings["movieId"].unique()

user_map = {u: i for i, u in enumerate(user_ids)}
movie_map = {m: i for i, m in enumerate(movie_ids)}

users = ratings["userId"].map(user_map).values
movies = ratings["movieId"].map(movie_map).values
ratings_values = ratings["rating"].values

# ---------------- DATASET ----------------
dataset = MovieLensDataset(users, movies, ratings_values)
loader = DataLoader(dataset, batch_size=256, shuffle=True)

# ---------------- MODEL ----------------
model = TwoTower(
    num_users=len(user_map),
    num_movies=len(movie_map),
    emb_dim=64
)

optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
loss_fn = torch.nn.MSELoss()

# ---------------- TRAIN ----------------
EPOCHS = 5
for epoch in range(EPOCHS):
    total_loss = 0
    for u, m, r in loader:
        optimizer.zero_grad()
        preds = model(u, m)
        loss = loss_fn(preds, r)
        loss.backward()
        optimizer.step()
        total_loss += loss.item()

    print(f"Epoch {epoch+1}/{EPOCHS} - Loss: {total_loss:.4f}")

# ---------------- SAVE EMBEDDINGS ----------------
np.save(os.path.join(ARTIFACT_DIR, "user_embeddings.npy"),
        model.user_emb.weight.detach().numpy())

np.save(os.path.join(ARTIFACT_DIR, "movie_embeddings.npy"),
        model.movie_emb.weight.detach().numpy())

with open(os.path.join(ARTIFACT_DIR, "id_mappings.pkl"), "wb") as f:
    pickle.dump((user_map, movie_map), f)

print("Training complete. Artifacts saved.")
