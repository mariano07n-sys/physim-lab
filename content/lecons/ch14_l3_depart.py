import numpy as np


def matvec(donnees, indices, indptr, v):
    """matvec CSR : pour chaque ligne i, Σ donnees[p]·v[indices[p]] sur la
    TRANCHE [indptr[i], indptr[i+1]) — la COLONNE vient d'indices :
    l'ignorer = lire le dense. Ancres : témoin 3×3 [2, 9, 13] (nnz 5),
    témoin 4×4 [4, 8, 12, 11] (nnz 10), matvec(ham(8), ones) →
    [3, 4, 4, 4, 4, 4, 4, 3].
    (Résultat attendu : un tableau NumPy float64.)
    """
    # TODO : out = np.zeros(len(v), dtype=np.float64)
    #        for i in range(len(v)):
    #            som = 0.0
    #            for p in range(int(indptr[i]), int(indptr[i + 1])):
    #                som += donnees[p] * v[indices[p]]
    #            out[i] = som
    #        return out
    ...


def nnz_csr(indptr):
    """Le nombre de non-nuls stockés : int(indptr[-1]) — le pointeur final.
    Ancres : [0, 1, 3, 5] → 5, [0, 2, 5, 8, 10] → 10, ham(d) → 3d−2.
    (Résultat attendu : un int.)
    """
    # TODO : return int(indptr[-1])
    ...


def hamiltonien_liaison(d):
    """La tridiagonale de liaison (chaîne 1D) : diagonale 2.0, hors-
    diagonale 1.0 — nnz = 3d−2. i == 0 → [2.0, 1.0] à [0, 1] ;
    i == d−1 → [1.0, 2.0] à [d−2, d−1] ; sinon [1.0, 2.0, 1.0] à
    [i−1, i, i+1] ; indptr.append(len(donnees)) après CHAQUE ligne.
    Ancres : d = 4 → nnz 10, d = 8 → 22, d = 4096 → 12286,
    d = 16384 → 49150 (construit en ~0.04 s — mesuré, jamais ancré).
    (Résultat attendu : un tuple (donnees, indices, indptr).)
    """
    # TODO : donnees = [] ; indices = [] ; indptr = [0]
    #        for i in range(d):
    #            if i == 0:
    #                donnees += [2.0, 1.0] ; indices += [0, 1]
    #            elif i == d - 1:
    #                donnees += [1.0, 2.0] ; indices += [d - 2, d - 1]
    #            else:
    #                donnees += [1.0, 2.0, 1.0]
    #                indices += [i - 1, i, i + 1]
    #            indptr.append(len(donnees))
    #        return (np.array(donnees, dtype=np.float64),
    #                np.array(indices, dtype=np.int64),
    #                np.array(indptr, dtype=np.int64))
    ...


def ratio_dense_creuse(d):
    """L'économie du creux : d²/(3d−2) — le dense coûte d², le creux 3d−2.
    Ancres : d = 100 → 33.557046979865774, d = 10000 → 3333.555570371358
    (croissante avec d).
    (Résultat attendu : un float.)
    """
    # TODO : return float(d * d / (3 * d - 2))
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
print("matvec témoin 3×3 :",
      list(matvec([2.0, 3.0, 1.0, 1.0, 4.0], [0, 1, 2, 0, 2], [0, 1, 3, 5],
                  [1.0, 2.0, 3.0])),
      "   (attendu : [2.0, 9.0, 13.0])")
print("matvec témoin 4×4 :",
      list(matvec([2.0, 1.0, 1.0, 2.0, 1.0, 1.0, 2.0, 1.0, 1.0, 2.0],
                  [0, 1, 0, 1, 2, 1, 2, 3, 2, 3], [0, 2, 5, 8, 10],
                  [1.0, 2.0, 3.0, 4.0])),
      "   (attendu : [4.0, 8.0, 12.0, 11.0])")
don8, ind8, ptr8 = hamiltonien_liaison(8)
print("hamiltonien_liaison(8) : nnz", nnz_csr(ptr8),
      "   (attendu : 22 = 3·8−2) ; premier couple donnees :",
      list(don8[0:2]), "   (attendu : [2.0, 1.0])")
print("matvec(ham(8), ones) :",
      list(matvec(don8, ind8, ptr8, np.ones(8))),
      "   (attendu : [3.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 3.0])")
print("hamiltonien_liaison(16384) : nnz",
      nnz_csr(hamiltonien_liaison(16384)[2]),
      "   (attendu : 49150 = 3·16384−2 — construit LINÉAIREMENT)")
print("ratio_dense_creuse(100) :", ratio_dense_creuse(100),
      "   (attendu : 33.557046979865774)")
print("ratio_dense_creuse(10000) :", ratio_dense_creuse(10000),
      "   (attendu : 3333.555570371358 — l'économie GRANDIT)")
