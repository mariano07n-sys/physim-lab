# Référence Ch.2/L4 — solution parfaite
import numpy as np


def derivee_num(f, x, h):
    x = float(np.asarray(x))
    h = float(h)
    return (float(f(x + h)) - float(f(x - h))) / (2.0 * h)


def erreur_totale(f, f_exact, x, h):
    x = float(np.asarray(x))
    h = float(h)
    return abs(derivee_num(f, x, h) - float(f_exact(x)))
