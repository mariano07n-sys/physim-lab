# Référence Ch.11/L3 — solution parfaite
import numpy as np


def norme(psi):
    """La norme du vecteur d'état : sqrt(re² + im²) PAR COMPOSANTE."""
    return float(np.sqrt(psi[0].real ** 2 + psi[0].imag ** 2
                         + psi[1].real ** 2 + psi[1].imag ** 2))


def porte_X():
    """La porte de Pauli X : elle renverse le qubit (X|0⟩ = |1⟩)."""
    return np.array([[0, 1], [1, 0]], dtype=complex)


def porte_Z():
    """La porte de Pauli Z : diag(1, −1) — une PHASE de signe."""
    return np.array([[1, 0], [0, -1]], dtype=complex)


def porte_H():
    """La Hadamard : H = [[s, s], [s, −s]], s = np.sqrt(0.5)."""
    s = np.sqrt(0.5)
    return np.array([[s, s], [s, -s]], dtype=complex)


def probs(psi):
    """La règle de Born : P(k) = |amp_k|² = re_k² + im_k² — la partie
    IMAGINAIRE pèse autant que la partie réelle (|i|² = 1, pas 0)."""
    return np.array([psi[0].real ** 2 + psi[0].imag ** 2,
                     psi[1].real ** 2 + psi[1].imag ** 2])


def porte_S():
    """La porte S : diag(1, i) — la PHASE de quart de tour (i = e^{iπ/2})."""
    return np.array([[1, 0], [0, 1j]], dtype=complex)


def porte_Y():
    """La porte de Pauli Y : [[0, −i], [i, 0]] — Y|0⟩ = i|1⟩."""
    return np.array([[0, -1j], [1j, 0]], dtype=complex)


# AUCUNE branche aléatoire : tout est déterministe
