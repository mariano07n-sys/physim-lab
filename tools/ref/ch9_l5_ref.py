# Référence Ch.9/L5 — solution parfaite (pas_diffusion recopiée du Ch. 3)
import numpy as np


def pas_diffusion(u, r):
    s = np.array(u, dtype=float).copy()
    s[1:-1] = u[1:-1] + r * (u[:-2] - 2.0 * u[1:-1] + u[2:])
    return s


def laplacien_2d(u, dx, dy):
    w = np.array(u, dtype=float).copy()
    w[1:-1, 1:-1] = ((u[:-2, 1:-1] + u[2:, 1:-1]) / dx ** 2
                     + (u[1:-1, :-2] + u[1:-1, 2:]) / dy ** 2
                     - 2.0 * (1.0 / dx ** 2 + 1.0 / dy ** 2) * u[1:-1, 1:-1])
    return w


def pas_chaleur_2d(u, rx, ry):
    s = np.array(u, dtype=float).copy()
    s[1:-1, 1:-1] = (u[1:-1, 1:-1]
                     + rx * (u[:-2, 1:-1] - 2.0 * u[1:-1, 1:-1] + u[2:, 1:-1])
                     + ry * (u[1:-1, :-2] - 2.0 * u[1:-1, 1:-1] + u[1:-1, 2:]))
    return s


# AUCUNE branche aléatoire : tout est déterministe
