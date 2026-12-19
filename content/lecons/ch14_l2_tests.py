# --- Suite de validation Ch.14/L2 « Le produit tensoriel : assembler l'espace » ---
import math

import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def dim_totale(d1, d2)`, `def kron(a, b)`, "
              "`def etat_base(n)` et `def nnz(psi, eps)` : la suite ne "
              "peut pas s'exécuter.")
_msg_dim = ("dim(E ⊗ F) = dim(E)·dim(F) — la dimension d'un produit "
            "tensoriel est le PRODUIT des dimensions : 2·2 = 4, 3·4 = 12, "
            "1024·1024 = 1048576. Un produit tensoriel ne s'ADDITIONNE "
            "pas — il multiplie, c'est tout le mur 2**N.")
_msg_kron = ("np.kron : CHAQUE élément du PREMIER facteur × TOUS ceux du "
             "second — kron([1, 2], [3, −1]) = [3, −1, 6, −2] (taille 2·2 "
             "= 4), et len(kron(u, v)) == len(u)·len(v) (3·4 = 12). "
             "L'⊗ n'est PAS symétrique : le premier facteur est la boucle "
             "extérieure.")
_msg_base = ("etat_base(n) est la CHAÎNE de kron de [1, 0] : len = 2**n "
             "mais UN SEUL non-nul — l'état de base est SPARSE par "
             "nature : n = 4 → [1.0] + 15 zéros, n = 12 → len 4096, nnz 1, "
             "premier 1.0, dernier 0.0. Un état qui aurait plusieurs "
             "non-nuls n'est pas l'état de base.")
_msg_nnz = ("nnz(psi, eps) compte les |v| STRICTEMENT supérieurs au "
            "seuil : le produit kron([1, 2], [3, −1]) a 4 non-nuls "
            "(DENSE dans son support), np.zeros(8) en a 0, etat_base(3) "
            "en a 1 — le compte est un INT.")
_msg_porte = ("La porte par kron : porte = kron(H2, I2) avec H2 = "
              "np.array([[1.0, 1.0], [1.0, -1.0]]) / math.sqrt(2.0) et "
              "I2 = np.eye(2) — appliquée à |00⟩ = etat_base(2), elle "
              "donne [0.7071067811865475, 0.0, 0.7071067811865475, 0.0] : "
              "l'⊗ n'est PAS symétrique, H agit sur le PREMIER facteur "
              "(nnz 2, norme² à 1e-12 de 1). [s', 0, s', 0] et non "
              "[s', 0, 0, s'] : le premier facteur est placé en tête.")
_msg_ulp = ("PIÈGE du 1/√2 : math.sqrt(0.5) = 0.7071067811865476 mais "
            "1.0/math.sqrt(2.0) = 0.7071067811865475 — DEUX chemins vers "
            "la « même » constante, DEUX doubles (un ULP d'écart, frère "
            "du 1−0.95 d'Amdahl). Le noyau du labo utilise "
            "Math.sqrt(0.5) DES DEUX CÔTÉS (Python ↔ JS) pour rester au "
            "bit.")

try:
    _chk("les dimensions : 4 / 12 / 1048576",
         dim_totale(2, 2) == 4 and dim_totale(3, 4) == 12
         and dim_totale(1024, 1024) == 1048576, _msg_dim)

    _chk("le kron exact : [3, -1, 6, -2] et len(u ⊗ v) == len(u)·len(v)",
         list(kron([1.0, 2.0], [3.0, -1.0])) == [3.0, -1.0, 6.0, -2.0]
         and len(kron(list(range(3)), list(range(4)))) == 12, _msg_kron)

    _chk("l'état de base : [1] + 15 zéros, n = 12 → len 4096, nnz 1",
         list(etat_base(4)) == [1.0] + [0.0] * 15
         and len(etat_base(12)) == 4096
         and nnz(etat_base(12), 1e-12) == 1
         and etat_base(12)[0] == 1.0 and etat_base(12)[-1] == 0.0,
         _msg_base)

    _chk("le compte au seuil : produit 4, zéros 0, base 1",
         nnz(kron([1.0, 2.0], [3.0, -1.0]), 1e-12) == 4
         and nnz(np.zeros(8), 1e-12) == 0
         and nnz(etat_base(3), 1e-12) == 1, _msg_nnz)

    porte = kron(np.array([[1.0, 1.0], [1.0, -1.0]]) / math.sqrt(2.0),
                 np.eye(2))
    applique = porte @ etat_base(2)
    _chk("la porte par kron : [0.7071067811865475, 0.0, ..., 0.0] — H sur "
         "le PREMIER facteur",
         np.allclose(applique, [0.7071067811865475, 0.0,
                                0.7071067811865475, 0.0],
                     atol=1e-12, rtol=0.0)
         and nnz(applique, 1e-12) == 2
         and abs(float(np.sum(applique ** 2)) - 1.0) < 1e-12, _msg_porte)

    _chk("le PIÈGE du 1/√2 : 0.7071067811865476 ≠ 0.7071067811865475",
         math.sqrt(0.5) == 0.7071067811865476
         and 1.0 / math.sqrt(2.0) == 0.7071067811865475
         and math.sqrt(0.5) != 1.0 / math.sqrt(2.0), _msg_ulp)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
