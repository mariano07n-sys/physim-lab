# Référence Ch.8/L5 — solution parfaite
import numpy as np


def pauli_x():
    return np.array([[0, 1], [1, 0]], dtype=complex)


def pauli_y():
    return np.array([[0, -1j], [1j, 0]], dtype=complex)


def pauli_z():
    return np.array([[1, 0], [0, -1]], dtype=complex)


def etat_bloch(theta, phi):
    return np.array([np.cos(theta / 2.0) + 0j,
                     np.exp(1j * phi) * np.sin(theta / 2.0)])


def sigma_bloch(ket):
    ket = np.asarray(ket, dtype=complex)
    sx = np.vdot(ket, pauli_x() @ ket).real
    sy = np.vdot(ket, pauli_y() @ ket).real
    sz = np.vdot(ket, pauli_z() @ ket).real
    return np.array([float(sx), float(sy), float(sz)])
