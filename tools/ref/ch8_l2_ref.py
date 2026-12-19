# Référence Ch.8/L2 — solution parfaite
import numpy as np


def pauli_x():
    return np.array([[0, 1], [1, 0]], dtype=complex)


def pauli_y():
    return np.array([[0, -1j], [1j, 0]], dtype=complex)


def pauli_z():
    return np.array([[1, 0], [0, -1]], dtype=complex)


def anticommute(A, B):
    return np.asarray(A, dtype=complex) @ np.asarray(B, dtype=complex) \
        + np.asarray(B, dtype=complex) @ np.asarray(A, dtype=complex)
