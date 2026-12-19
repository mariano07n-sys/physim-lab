# Référence Ch.2/L2 — solution parfaite
import numpy as np
from math import factorial


def taylor_exp(x, n):
    xr = np.asarray(x, dtype=float)
    s = np.ones_like(xr)
    for k in range(1, int(n) + 1):
        s = s + xr ** k / float(factorial(k))
    if np.ndim(x) == 0:
        return float(s)
    return s


def taylor_sin(x, n):
    xr = np.asarray(x, dtype=float)
    s = np.zeros_like(xr)
    for j in range(0, (int(n) + 1) // 2):
        k = 2 * j + 1
        signe = -1.0 if j % 2 else 1.0
        s = s + signe * xr ** k / float(factorial(k))
    if np.ndim(x) == 0:
        return float(s)
    return s
