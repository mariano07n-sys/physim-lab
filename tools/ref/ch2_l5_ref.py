# Référence Ch.2/L5 — solution parfaite (vectorisée, sans boucle sur les points)
import numpy as np
from math import factorial


def erreurs_par_ordre_exp(xs, n_max):
    xs = np.asarray(xs, dtype=float)
    ks = np.arange(int(n_max) + 1)
    fact = np.array([float(factorial(int(k))) for k in ks])[:, None]
    termes = xs[None, :] ** ks[:, None] / fact
    P = np.cumsum(termes, axis=0)
    return np.abs(P - np.exp(xs)[None, :])
