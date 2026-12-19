# Référence Ch.4/L5 — solution parfaite
import numpy as np


def matrice_laplacien(J):
    A = np.eye(J) * (-2.0)
    idx = np.arange(J - 1)
    A[idx, idx + 1] += 1.0     # sur-diagonale (couples (i, i+1))
    A[idx + 1, idx] += 1.0     # sous-diagonale (couples (i+1, i))
    return A


def pas_diffusion(u, r):
    u_new = np.array(u, dtype=float, copy=True)
    u_new[1:-1] = u_new[1:-1] + r * (u[2:] - 2.0 * u[1:-1] + u[:-2])
    return u_new


def pas_matrice(u, r):
    J = u.size - 2                     # la matrice agit sur les points intérieurs
    G = np.eye(J) + r * matrice_laplacien(J)
    v = np.array(u, dtype=float, copy=True)
    v[1:-1] = G @ u[1:-1]              # une seule opération C par pas
    return v
