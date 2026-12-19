# Référence Ch.9/L1 — solution parfaite
import numpy as np


def mode_sin(k, N):
    i = np.arange(N + 2)
    return np.sin(np.pi * k * i / (N + 1.0))


def d2_centre(u, dx):
    d = np.array(u, dtype=float).copy()
    d[1:-1] = (u[:-2] - 2.0 * u[1:-1] + u[2:]) / dx ** 2
    return d


# AUCUNE branche aléatoire : tout est déterministe
