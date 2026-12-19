# Référence Ch.4/L3 — solution parfaite
import numpy as np


def ajoute(a, b, out=None):
    if out is None:
        out = np.empty_like(a)
    np.add(a, b, out=out)
    return out
