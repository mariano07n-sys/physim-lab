# Référence L2 — solution parfaite
import numpy as np

def matrice_rotation(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s], [s, c]], dtype=float)

def applique(A, v):
    return np.asarray(A) @ np.asarray(v, dtype=float)
