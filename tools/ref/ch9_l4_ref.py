# Référence Ch.9/L4 — solution parfaite (pas_diffusion recopiée du Ch. 3)
import math
import numpy as np


def pas_diffusion(u, r):
    s = np.array(u, dtype=float).copy()
    s[1:-1] = u[1:-1] + r * (u[:-2] - 2.0 * u[1:-1] + u[2:])
    return s


def pas_onde(u_avant, u_actuel, C):
    s = np.array(u_actuel, dtype=float).copy()
    s[1:-1] = (2.0 * u_actuel[1:-1] - u_avant[1:-1]
               + C ** 2 * (u_actuel[:-2] - 2.0 * u_actuel[1:-1] + u_actuel[2:]))
    return s


def rho_onde(C, beta):
    a = 2.0 - 4.0 * C * C * math.sin(beta / 2.0) ** 2
    if abs(a) <= 2.0:
        return 1.0
    return abs(a) / 2.0 + math.sqrt(a * a / 4.0 - 1.0)


def energie_onde(u_avant, u_actuel, dx, dt, C):
    """Forme DÉCALÉE (fournée dans le depart) : l'invariant du sauteur est le
    PRODUIT des différences spatiales des deux niveaux."""
    v = (np.asarray(u_actuel, dtype=float) - np.asarray(u_avant, dtype=float)) / dt
    cin = 0.5 * dx * float(np.sum(v * v))
    pot = (C * C * dx / (2.0 * dt * dt)) * float(
        np.sum(np.diff(u_actuel) * np.diff(u_avant)))
    return cin + pot


# AUCUNE branche aléatoire : tout est déterministe
