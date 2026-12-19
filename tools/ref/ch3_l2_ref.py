# Référence Ch.3/L2 — solution parfaite
import numpy as np


def derivee_grille(f, xs):
    xs = np.asarray(xs, dtype=float)
    fs = np.asarray(f(xs), dtype=float)
    h = xs[1] - xs[0]
    d = np.empty_like(fs)
    d[1:-1] = (fs[2:] - fs[:-2]) / (2.0 * h)
    d[0] = (fs[1] - fs[0]) / h
    d[-1] = (fs[-1] - fs[-2]) / h
    return d
