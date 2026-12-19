# --- Suite de validation Ch.14/L3 « Les matrices creuses » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def matvec(donnees, indices, indptr, v)`, "
              "`def nnz_csr(indptr)`, `def hamiltonien_liaison(d)` et "
              "`def ratio_dense_creuse(d)` : la suite ne peut pas "
              "s'exécuter.")
_msg_tranche = ("matvec lit la TRANCHE de ligne [indptr[i], indptr[i+1]) "
                "et la COLONNE vient d'indices : donnees[p]·v[indices[p]] "
                "— témoin 3×3 : donnees [2, 3, 1, 1, 4], indices "
                "[0, 1, 2, 0, 2], indptr [0, 1, 3, 5], v [1, 2, 3] → "
                "[2.0, 9.0, 13.0] et nnz_csr == 5. Ignorer la tranche "
                "(chaque ligne additionne TOUS les non-nuls) ou la "
                "colonne (un v[p] sans indices) casse le témoin : le CSR "
                "est un CONTRAT de format, le CREUSE le vit.")
_msg_temoins = ("Le témoin tridiagonal 4×4 : donnees [2, 1, 1, 2, 1, 1, "
                "2, 1, 1, 2], indices [0, 1, 0, 1, 2, 1, 2, 3, 2, 3], "
                "indptr [0, 2, 5, 8, 10], v [1, 2, 3, 4] → [4.0, 8.0, "
                "12.0, 11.0], nnz 10 — le matvec O(nnz) du CREUSE au "
                "lieu du produit dense O(d²). Une colonne fausse OU une "
                "tranche violée donne un AUTRE vecteur : le CREUSE "
                "exige le respect des TROIS tableaux à la fois.")
_msg_liaison = ("hamiltonien_liaison(d) : diagonale 2.0, hors-diagonale "
                "1.0 — i == 0 → [2.0, 1.0] à [0, 1], i == d−1 → [1.0, "
                "2.0] à [d−2, d−1], sinon [1.0, 2.0, 1.0] à [i−1, i, "
                "i+1], et indptr.append(len(donnees)) après CHAQUE ligne "
                "— nnz = 3d−2 (22 à d = 8, len(indptr) = d+1 = 9, "
                "premier couple de donnees [2.0, 1.0]) et "
                "matvec(ham(8), ones(8)) = [3.0, 4.0, 4.0, 4.0, 4.0, 4.0, "
                "4.0, 3.0] : les extrémités ont UNE liaison, le milieu "
                "DEUX.")
_msg_construit = ("La construction CSR est LINÉAIRE : nnz_csr("
                  "hamiltonien_liaison(4096)[2]) == 12286 == 3·4096−2 et "
                  "nnz_csr(hamiltonien_liaison(16384)[2]) == 49150 == "
                  "3·16384−2, len(donnees) == 49150 — le CREUX se "
                  "construit JUSQU'À d = 16384 (~0.04 s mesurée, jamais "
                  "ancrée) là où le dense exigerait 268435456 valeurs.")
_msg_economie = ("ratio_dense_creuse(d) = d²/(3d−2) : 33.557046979865774 "
                 "à d = 100, 3333.555570371358 à d = 10000 — "
                 "l'économie du CREUX GRANDIT avec d (ratio(10000) > "
                 "ratio(100)) : plus la matrice est grande, plus le "
                 "dense paie.")
_msg_format = ("Le FORMAT est le contrat : hamiltonien_liaison(4) "
               "reproduit EXACTEMENT le témoin 4×4 — donnees [2, 1, 1, "
               "2, 1, 1, 2, 1, 1, 2], indices [0, 1, 0, 1, 2, 1, 2, 3, "
               "2, 3], indptr [0, 2, 5, 8, 10] — c'est le même "
               "partitionnement que scipy.sparse (cité : données / "
               "indices / indptr).")

try:
    _chk("le témoin 3×3 : [2.0, 9.0, 13.0], nnz 5",
         list(matvec([2.0, 3.0, 1.0, 1.0, 4.0], [0, 1, 2, 0, 2],
                     [0, 1, 3, 5], [1.0, 2.0, 3.0])) == [2.0, 9.0, 13.0]
         and nnz_csr([0, 1, 3, 5]) == 5, _msg_tranche)

    _chk("le témoin 4×4 : [4.0, 8.0, 12.0, 11.0], nnz 10",
         list(matvec([2.0, 1.0, 1.0, 2.0, 1.0, 1.0, 2.0, 1.0, 1.0, 2.0],
                     [0, 1, 0, 1, 2, 1, 2, 3, 2, 3], [0, 2, 5, 8, 10],
                     [1.0, 2.0, 3.0, 4.0])) == [4.0, 8.0, 12.0, 11.0]
         and nnz_csr([0, 2, 5, 8, 10]) == 10, _msg_temoins)

    don8, ind8, ptr8 = hamiltonien_liaison(8)
    _chk("la tridiagonale : nnz 22 == 3·8−2, len(indptr) 9, donnees[0:2] "
         "== [2.0, 1.0], matvec ones [3, 4, 4, 4, 4, 4, 4, 3]",
         nnz_csr(ptr8) == 22 == 3 * 8 - 2 and len(ptr8) == 9
         and list(don8[0:2]) == [2.0, 1.0]
         and list(matvec(don8, ind8, ptr8, np.ones(8)))
         == [3.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 3.0], _msg_liaison)

    _chk("l'échelle linéaire : nnz 12286 == 3·4096−2, 49150 == 3·16384−2",
         nnz_csr(hamiltonien_liaison(4096)[2]) == 12286 == 3 * 4096 - 2
         and nnz_csr(hamiltonien_liaison(16384)[2]) == 49150 == 3 * 16384 - 2
         and len(hamiltonien_liaison(16384)[0]) == 49150, _msg_construit)

    _chk("le ratio : 33.557046979865774 / 3333.555570371358, croissant",
         abs(ratio_dense_creuse(100) - 33.557046979865774) <= 1e-12
         and abs(ratio_dense_creuse(10000) - 3333.555570371358) <= 1e-9
         and ratio_dense_creuse(10000) > ratio_dense_creuse(100),
         _msg_economie)

    don4, ind4, ptr4 = hamiltonien_liaison(4)
    _chk("le format = témoin : ham(4) == le CSR témoin 4×4",
         list(don4) == [2.0, 1.0, 1.0, 2.0, 1.0, 1.0, 2.0, 1.0, 1.0, 2.0]
         and list(ind4) == [0, 1, 0, 1, 2, 1, 2, 3, 2, 3]
         and list(ptr4) == [0, 2, 5, 8, 10], _msg_format)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
