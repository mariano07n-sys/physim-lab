# Référence Ch.11/L1 — solution parfaite
import numpy as np


def norme(psi):
    """La norme du vecteur d'état : sqrt(re² + im²) PAR COMPOSANTE,
    sommée : un qubit est un vecteur COMPLEXE de norme 1."""
    return float(np.sqrt(psi[0].real ** 2 + psi[0].imag ** 2
                         + psi[1].real ** 2 + psi[1].imag ** 2))


def porte_X():
    """La porte de Pauli X : elle renverse le qubit (X|0⟩ = |1⟩)."""
    return np.array([[0, 1], [1, 0]], dtype=complex)


def porte_Z():
    """La porte de Pauli Z : diag(1, −1) — une PHASE de signe."""
    return np.array([[1, 0], [0, -1]], dtype=complex)


def unitaire(M):
    """M est unitaire si elle préserve la norme des DEUX vecteurs de
    base — une seule colonne suffit à tricher (linéarité : les deux
    colonnes de norme 1 ⟹ préserve TOUT vecteur de norme 1)."""
    e0 = np.array([1.0, 0.0], dtype=complex)
    e1 = np.array([0.0, 1.0], dtype=complex)
    return bool(abs(norme(M @ e0) - 1.0) <= 1e-12
                and abs(norme(M @ e1) - 1.0) <= 1e-12)


# AUCUNE branche aléatoire : tout est déterministe
