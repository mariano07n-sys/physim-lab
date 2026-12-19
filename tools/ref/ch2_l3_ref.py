# Référence Ch.2/L3 — solution parfaite
import numpy as np
from math import factorial


def borne_reste_exp(x, n):
    x = float(np.asarray(x))
    n = int(n)
    return max(1.0, float(np.exp(x))) * abs(x) ** (n + 1) / float(factorial(n + 1))
