# Référence Ch.3/L4 — solution parfaite
import numpy as np


def pas_diffusion(u, r):
    u_new = np.array(u, dtype=float, copy=True)
    u_new[1:-1] = u_new[1:-1] + r * (u[2:] - 2.0 * u[1:-1] + u[:-2])
    return u_new
