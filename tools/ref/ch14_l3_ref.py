# Référence Ch.14/L3 — solution parfaite
import numpy as np


def matvec(donnees, indices, indptr, v):
    """matvec CSR : pour chaque ligne i, Σ donnees[p]·v[indices[p]] sur la
    TRANCHE [indptr[i], indptr[i+1]) — O(nnz) au lieu de O(d²). La COLONNE
    vient d'indices : l'ignorer = lire le dense."""
    out = np.zeros(len(v), dtype=np.float64)
    for i in range(len(v)):
        som = 0.0
        for p in range(int(indptr[i]), int(indptr[i + 1])):
            som += donnees[p] * v[indices[p]]
        out[i] = som
    return out


def nnz_csr(indptr):
    """Le nombre de non-nuls stockés : int(indptr[-1]) — le pointeur final."""
    return int(indptr[-1])


def hamiltonien_liaison(d):
    """La tridiagonale de liaison (chaîne 1D) : diagonale 2.0, hors-
    diagonale 1.0 — nnz = 3d−2. La construction est LINÉAIRE (0.04 s à
    d = 16384 — mesurée, jamais ancrée) ; indptr.append(len(donnees))
    après CHAQUE ligne."""
    donnees = []
    indices = []
    indptr = [0]
    for i in range(d):
        if i == 0:
            donnees += [2.0, 1.0]
            indices += [0, 1]
        elif i == d - 1:
            donnees += [1.0, 2.0]
            indices += [d - 2, d - 1]
        else:
            donnees += [1.0, 2.0, 1.0]
            indices += [i - 1, i, i + 1]
        indptr.append(len(donnees))
    return (np.array(donnees, dtype=np.float64),
            np.array(indices, dtype=np.int64),
            np.array(indptr, dtype=np.int64))


def ratio_dense_creuse(d):
    """L'économie du creux : d²/(3d−2) — le dense coûte d², le creux 3d−2 ;
    l'économie GRANDIT avec d (33.557046979865774 à 100, 3333.555570371358
    à 10000)."""
    return float(d * d / (3 * d - 2))
