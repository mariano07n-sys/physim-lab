# Référence Ch.10/L5 — solution parfaite
import math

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
    """À RECOPIER depuis la leçon 3 (inchangé)."""
    vals, vecs = np.linalg.eigh(H)
    c = vecs.conj().T @ psi0
    return vecs @ (np.exp(-1j * vals * t) * c)


def transmission(E, V0, a):
    """Le coefficient de transmission de la barrière rectangulaire — DEUX
    branches : E < V₀ (tunnel, sinh) et E > V₀ (au-dessus, sin) ; E ≤ 0 → 0.
    (E = V₀ exclu : la limite existe mais aucune branche ne la couvre.)"""
    if E <= 0.0:
        return 0.0
    if E < V0:
        kap = math.sqrt(2.0 * (V0 - E))
        return 1.0 / (1.0 + (V0 * V0) * math.sinh(kap * a) ** 2
                      / (4.0 * E * (V0 - E)))
    kap = math.sqrt(2.0 * (E - V0))
    return 1.0 / (1.0 + (V0 * V0) * math.sin(kap * a) ** 2
                  / (4.0 * E * (E - V0)))


def masse_droite(psi, dx, i_seuil):
    """La masse à droite du seuil : Σ_{j ≥ i_seuil} |ψ[j]|²·dx (seuil INCLUS)."""
    return float(np.sum(np.abs(psi[i_seuil:]) ** 2) * dx)


# AUCUNE branche aléatoire : tout est déterministe
