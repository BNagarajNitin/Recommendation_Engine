import torch
import torch.nn as nn

class TwoTower(nn.Module):
    def __init__(self, num_users, num_movies, emb_dim=64):
        super().__init__()
        self.user_emb = nn.Embedding(num_users, emb_dim)
        self.movie_emb = nn.Embedding(num_movies, emb_dim)

    def forward(self, user, movie):
        u = self.user_emb(user)
        m = self.movie_emb(movie)
        return (u * m).sum(dim=1)
