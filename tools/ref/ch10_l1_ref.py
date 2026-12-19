# Référence Ch.10/L1 — solution parfaite
import numpy as np


def paquet_gaussien(x0, sigma0, p0, dx, N):
    """Le paquet d'onde gaussien sur une grille de N points : bosse gaussienne
    modulée par la phase exp(i·p₀·x), bords NULS par clipping, puis
    NORMALISATION Σ|ψ|²·dx = 1 (norme physique, pas euclidienne)."""
    i = np.arange(N)
    x = i * dx
    g = np.exp(-((x - x0) ** 2) / (2.0 * sigma0 ** 2)) * np.exp(1j * p0 * x)
    psi = g.copy()
    psi[0] = 0.0
    psi[-1] = 0.0
    psi = psi / np.sqrt(np.sum(np.abs(psi) ** 2) * dx)
    return psi


def norme(psi, dx):
    """La norme PHYSIQUE du vecteur d'onde : sqrt(Σ|ψ|²·dx)."""
    return float(np.sqrt(np.sum(np.abs(psi) ** 2) * dx))


# AUCUNE branche aléatoire : tout est déterministe
