# Référence Ch.10/L2 — solution parfaite
import numpy as np


def paquet_gaussien(x0, sigma0, p0, dx, N):
    """À RECOPIER depuis la leçon 1 (inchangé)."""
    i = np.arange(N)
    x = i * dx
    g = np.exp(-((x - x0) ** 2) / (2.0 * sigma0 ** 2)) * np.exp(1j * p0 * x)
    psi = g.copy()
    psi[0] = 0.0
    psi[-1] = 0.0
    psi = psi / np.sqrt(np.sum(np.abs(psi) ** 2) * dx)
    return psi


def norme(psi, dx):
    """À RECOPIER depuis la leçon 1 (inchangé)."""
    return float(np.sqrt(np.sum(np.abs(psi) ** 2) * dx))


def hamiltonien(V, dx):
    """L'Hamiltonien discret Ĥ = −(1/2)·d²/dx² + V(x) sur la grille :
    tridiagonale diag(2a + V), ±a hors-diagonales, a = 1/(2·dx²)."""
    N = V.shape[0]
    a = 1.0 / (2.0 * dx * dx)
    H = np.zeros((N, N), dtype=float)
    H += np.diag(2.0 * a + V)
    H += np.diag(np.full(N - 1, -a), 1)
    H += np.diag(np.full(N - 1, -a), -1)
    return H


# AUCUNE branche aléatoire : tout est déterministe
