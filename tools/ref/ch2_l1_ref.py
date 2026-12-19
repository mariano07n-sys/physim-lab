# Référence Ch.2/L1 — solution parfaite
import numpy as np


def derivee_num(f, x, h):
    x = float(np.asarray(x))
    h = float(h)
    return (float(f(x + h)) - float(f(x - h))) / (2.0 * h)
