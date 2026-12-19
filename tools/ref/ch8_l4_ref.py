# Référence Ch.8/L4 — solution parfaite
import numpy as np


def hadamard():
    return np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2.0)


def double_h(psi):
    H = hadamard()
    return H @ (H @ np.asarray(psi, dtype=complex))
