# Référence Ch.11/L2 — solution parfaite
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


def unitaire(M):
    """M est unitaire si elle préserve la norme des DEUX vecteurs de base."""
    e0 = np.array([1.0, 0.0], dtype=complex)
    e1 = np.array([0.0, 1.0], dtype=complex)
    return bool(abs(norme(M @ e0) - 1.0) <= 1e-12
                and abs(norme(M @ e1) - 1.0) <= 1e-12)


def porte_H():
    """La Hadamard : H = [[s, s], [s, −s]] avec s = np.sqrt(0.5).
    CONVENTION du chapitre : s est calculé par RACINE CARRÉE de 0.5
    (= 0.7071067811865476, exactement arrondi IEEE), PAS par 1/np.sqrt(2)
    (= 0.7071067811865475 — un ULP d'écart : 1/√2 ≠ √(1/2) en float64).
    """
    s = np.sqrt(0.5)
    return np.array([[s, s], [s, -s]], dtype=complex)


# AUCUNE branche aléatoire : tout est déterministe
