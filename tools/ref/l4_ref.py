# Référence L4 — solution parfaite
import numpy as np

def produit_hermitien(u, v):
    return complex(np.sum(np.conj(np.asarray(u)) * np.asarray(v)))

def est_hermitienne(A, tol=1e-10):
    A = np.asarray(A)
    return bool(np.allclose(A, np.conj(A.T), rtol=0.0, atol=tol))
