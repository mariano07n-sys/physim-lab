# Référence Ch.9/L2 — solution parfaite (pas_diffusion recopiée du Ch. 3)
import numpy as np


def pas_diffusion(u, r):
    s = np.array(u, dtype=float).copy()
    s[1:-1] = u[1:-1] + r * (u[:-2] - 2.0 * u[1:-1] + u[2:])
    return s


def evolue_diffusion(u0, r, n):
    u = np.array(u0, dtype=float)
    for _ in range(int(n)):
        u = pas_diffusion(u, r)
    return u


def perte_bord(u, r):
    return r * (u[1] + u[-2])


# AUCUNE branche aléatoire : tout est déterministe
