# Référence Ch.4/L1 — solution parfaite
import numpy as np


def carres_boucle(xs):
    s = 0.0
    for x in xs:
        s += x * x
    return s


def carres_vect(xs):
    a = np.asarray(xs, dtype=float)
    return float(np.sum(a * a))
