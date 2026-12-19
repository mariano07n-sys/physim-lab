import math

import numpy as np


def dim_totale(d1, d2):
    """dim(E ⊗ F) = dim(E)·dim(F). Ancres : (2, 2) → 4, (3, 4) → 12,
    (1024, 1024) → 1048576.
    (Résultat attendu : un int.)
    """
    # TODO : return d1 * d2
    ...


def kron(a, b):
    """np.kron : CHAQUE élément du PREMIER facteur × TOUS ceux du second —
    l'⊗ n'est PAS symétrique : kron(H2, I2) place H sur le PREMIER.
    Ancre : kron([1, 2], [3, −1]) = [3, −1, 6, −2].
    (Résultat attendu : un tableau NumPy float64.)
    """
    # TODO : return np.kron(np.asarray(a, dtype=np.float64),
    #                       np.asarray(b, dtype=np.float64))
    ...


def etat_base(n):
    """La chaîne de kron de [1, 0] : len = 2**n, UN SEUL non-nul (sparse
    par nature). Ancres : n = 4 → [1.0] + 15 zéros ; n = 12 → len 4096,
    nnz 1, premier 1.0, dernier 0.0.
    (Résultat attendu : un tableau NumPy float64.)
    """
    # TODO : psi = np.array([1.0, 0.0])
    #        for _ in range(n - 1):
    #            psi = np.kron(psi, np.array([1.0, 0.0]))
    #        return psi
    ...


def nnz(psi, eps):
    """Le compte des |v| STRICTEMENT supérieurs au seuil. Ancres :
    kron([1, 2], [3, −1]) → 4 (dense dans son support), etat_base(12) → 1,
    np.zeros(8) → 0.
    (Résultat attendu : un int.)
    """
    # TODO : return int(int((np.abs(np.asarray(psi)) > eps).sum()))
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
print("dim_totale(2, 2) :", dim_totale(2, 2), "   (attendu : 4)")
print("dim_totale(1024, 1024) :", dim_totale(1024, 1024),
      "   (attendu : 1048576)")
print("kron([1, 2], [3, -1]) :", list(kron([1.0, 2.0], [3.0, -1.0])),
      "   (attendu : [3.0, -1.0, 6.0, -2.0])")
eb4 = etat_base(4)
print("etat_base(4) :", [int(v) for v in eb4], "   (attendu : [1] + 15 zéros)")
eb12 = etat_base(12)
print("etat_base(12) : len", len(eb12), "nnz", nnz(eb12, 1e-12),
      "premier", eb12[0], "dernier", eb12[-1],
      "   (attendu : 4096, 1, 1.0, 0.0)")
print("nnz(kron([1,2],[3,-1])) :", nnz(kron([1.0, 2.0], [3.0, -1.0]), 1e-12),
      "   (attendu : 4 — dense dans son support)")
# la porte par kron : l'⊗ n'est PAS symétrique — H sur le PREMIER facteur
H2 = np.array([[1.0, 1.0], [1.0, -1.0]]) / math.sqrt(2.0)
porte = kron(H2, np.eye(2))
applique = porte @ etat_base(2)
print("kron(H2, I2) @ |00⟩ :", [float(v) for v in applique],
      "   (attendu : [0.7071067811865475, 0.0, 0.7071067811865475, 0.0])")
print("PIÈGE du 1/√2 : math.sqrt(0.5) =", math.sqrt(0.5),
      " contre 1/math.sqrt(2.0) =", 1.0 / math.sqrt(2.0),
      "— un ULP d'écart, deux « mêmes » constantes")
