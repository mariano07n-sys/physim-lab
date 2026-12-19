# Référence Ch.14/L2 — solution parfaite
import numpy as np


def dim_totale(d1, d2):
    """dim(E ⊗ F) = dim(E)·dim(F) — la dimension d'un produit tensoriel
    est le PRODUIT des dimensions."""
    return d1 * d2


def kron(a, b):
    """np.kron : CHAQUE élément du PREMIER facteur × TOUS ceux du second —
    kron([1, 2], [3, −1]) = [3, −1, 6, −2]. L'⊗ n'est PAS symétrique :
    kron(H2, I2) place H sur le PREMIER facteur."""
    return np.kron(np.asarray(a, dtype=np.float64),
                   np.asarray(b, dtype=np.float64))


def etat_base(n):
    """La chaîne de kron de [1, 0] : len = 2**n mais UN SEUL non-nul —
    l'état de base est SPARSE par nature."""
    psi = np.array([1.0, 0.0])
    for _ in range(n - 1):
        psi = np.kron(psi, np.array([1.0, 0.0]))
    return psi


def nnz(psi, eps):
    """Le compte des |v| STRICTEMENT supérieurs au seuil — le nb de
    non-nuls au sens numérique."""
    return int(int((np.abs(np.asarray(psi)) > eps).sum()))
