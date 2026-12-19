# Référence Ch.10/L3 — solution parfaite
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
    """À RECOPIER depuis la leçon 2 (inchangé)."""
    N = V.shape[0]
    a = 1.0 / (2.0 * dx * dx)
    H = np.zeros((N, N), dtype=float)
    H += np.diag(2.0 * a + V)
    H += np.diag(np.full(N - 1, -a), 1)
    H += np.diag(np.full(N - 1, -a), -1)
    return H


def evolution_spectrale(H, psi0, t):
    """L'évolution SANS pas : décomposer ψ₀ sur les états propres de H
    (un seul np.linalg.eigh), faire tourner chaque composante de SA phase
    e^(−iE_n·t), puis remonter : ψ(t) = vecs @ (e^(−iE·t)·(vecs†·ψ₀))."""
    vals, vecs = np.linalg.eigh(H)
    c = vecs.conj().T @ psi0
    return vecs @ (np.exp(-1j * vals * t) * c)


# AUCUNE branche aléatoire : tout est déterministe
