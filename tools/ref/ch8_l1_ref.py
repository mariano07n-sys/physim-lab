# Référence Ch.8/L1 — solution parfaite
import numpy as np


def ket(nom):
    base = {
        "0": np.array([1.0 + 0j, 0.0 + 0j]),
        "1": np.array([0.0 + 0j, 1.0 + 0j]),
    }
    base["+"] = (base["0"] + base["1"]) / np.sqrt(2.0)
    base["-"] = (base["0"] - base["1"]) / np.sqrt(2.0)
    base["y+"] = (base["0"] + 1j * base["1"]) / np.sqrt(2.0)
    return base[nom]


# AUCUNE branche aléatoire : tout est déterministe
def braket(a, b):
    return np.vdot(np.asarray(a, dtype=complex), np.asarray(b, dtype=complex))
