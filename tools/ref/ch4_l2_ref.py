# Référence Ch.4/L2 — solution parfaite
import numpy as np


def centrer_colonnes(g):
    return g - g.mean(axis=0)


def ajouter_profils(g, v):
    v = np.asarray(v, dtype=float)          # (M,) ou (1, M)
    return g + v.reshape(-1)[None, :]       # → (1, M), diffuse sur les N rangées
