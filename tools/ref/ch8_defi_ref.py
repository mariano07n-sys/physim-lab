# Référence Ch.8/défi — solution parfaite (aucune graine : la mesure
# CONSULTE Born et CONSTRUIT les vecteurs de base)
import math
import numpy as np

THETA_DEFI = math.pi / 3   # ≈ 1.0471975511965979 — IMPOSÉ
PHI_DEFI = math.pi / 4     # ≈ 0.7853981633974483 — IMPOSÉ


def pauli_x():
    return np.array([[0, 1], [1, 0]], dtype=complex)


def pauli_y():
    return np.array([[0, -1j], [1j, 0]], dtype=complex)


def pauli_z():
    return np.array([[1, 0], [0, -1]], dtype=complex)


def etat_bloch(theta, phi):
    return np.array([np.cos(theta / 2.0) + 0j,
                     np.exp(1j * phi) * np.sin(theta / 2.0)])


def qubit_observe(theta=THETA_DEFI, phi=PHI_DEFI):
    ket = np.asarray(etat_bloch(theta, phi), dtype=complex)
    x = float(np.vdot(ket, pauli_x() @ ket).real)
    y = float(np.vdot(ket, pauli_y() @ ket).real)
    z = float(np.vdot(ket, pauli_z() @ ket).real)
    return {
        "ket": ket,
        "p0": float(abs(ket[0]) ** 2),
        "p1": float(abs(ket[1]) ** 2),
        "x": x,
        "y": y,
        "z": z,
        "norme": float(math.sqrt(x * x + y * y + z * z)),
        "mesure0": np.array([1.0 + 0j, 0.0 + 0j]),
        "mesure1": np.array([0.0 + 0j, 1.0 + 0j]),
    }
