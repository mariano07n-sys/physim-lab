# Référence Ch.3/L1 — solution parfaite
import numpy as np


def integrale_trapezes(f, a, b, N):
    px = np.linspace(a, b, N + 1)
    pf = np.asarray(f(px), dtype=float)
    return float((b - a) / N * (0.5 * pf[0] + pf[1:-1].sum() + 0.5 * pf[-1]))
