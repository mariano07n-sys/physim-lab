# Référence Ch.9/L3 — solution parfaite (mode_sin/pas_diffusion recopiées)
import math
import numpy as np


def mode_sin(k, N):
    i = np.arange(N + 2)
    return np.sin(np.pi * k * i / (N + 1.0))


def pas_diffusion(u, r):
    s = np.array(u, dtype=float).copy()
    s[1:-1] = u[1:-1] + r * (u[:-2] - 2.0 * u[1:-1] + u[2:])
    return s


def facteur_amplification(r, beta):
    return 1.0 - 4.0 * r * math.sin(beta / 2.0) ** 2


def croissance_mode(k, r, n, N):
    u0 = mode_sin(k, N)
    u = np.array(u0, dtype=float)
    for _ in range(int(n)):
        u = pas_diffusion(u, r)
    return float(np.abs(u).max()) / float(np.abs(u0).max())


# AUCUNE branche aléatoire : tout est déterministe
