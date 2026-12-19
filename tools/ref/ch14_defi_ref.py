# Référence Ch.14/défi — solution parfaite
import sys

import numpy as np


# ---- briques à RECOPIER depuis les leçons 1-5 (inchangées) ----
def amplitudes(n):
    """À RECOPIER depuis la leçon 1 (inchangé) : 2**n."""
    return 2 ** n


def octets_etat(n):
    """À RECOPIER depuis la leçon 1 (inchangé) : 16·2**n."""
    return 16 * 2 ** n


def depasse(n, gib):
    """À RECOPIER depuis la leçon 1 (inchangé) : octets > gib·2**30."""
    return octets_etat(n) > gib * 1073741824


def facteur_qubit(n):
    """À RECOPIER depuis la leçon 1 (inchangé) : le doublement, 2.0."""
    return amplitudes(n) / amplitudes(n - 1)


def etat_base(n):
    """À RECOPIER depuis la leçon 2 (inchangé) : la chaîne de kron de [1, 0]."""
    psi = np.array([1.0, 0.0])
    for _ in range(n - 1):
        psi = np.kron(psi, np.array([1.0, 0.0]))
    return psi


def nnz(psi, eps):
    """À RECOPIER depuis la leçon 2 (inchangé) : le compte des |v| > eps."""
    return int(int((np.abs(np.asarray(psi)) > eps).sum()))


def matvec(donnees, indices, indptr, v):
    """À RECOPIER depuis la leçon 3 (inchangé) : matvec CSR par tranche."""
    out = np.zeros(len(v), dtype=np.float64)
    for i in range(len(v)):
        som = 0.0
        for p in range(int(indptr[i]), int(indptr[i + 1])):
            som += donnees[p] * v[indices[p]]
        out[i] = som
    return out


def nnz_csr(indptr):
    """À RECOPIER depuis la leçon 3 (inchangé) : int(indptr[-1])."""
    return int(indptr[-1])


def hamiltonien_liaison(d):
    """À RECOPIER depuis la leçon 3 (inchangé) : tridiagonale 2.0/1.0,
    nnz = 3d−2 — l'oracle la CONSTRUIT à d ≤ 16384 pour joindre la formule."""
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


def bonds_exact(n, chi):
    """À RECOPIER depuis la leçon 4 (inchangé) : min(2**i, 2**(n−i), χ)."""
    return [min(2 ** i, 2 ** (n - i), chi) for i in range(1, n)]


def parametres_mps(n, chi):
    """À RECOPIER depuis la leçon 4 (inchangé) : Σ pré·2·b, pré_0 = 1."""
    total = 0
    pre = 1
    for b in bonds_exact(n, chi):
        total += pre * 2 * b
        pre = b
    return total


def poids_modele(k):
    """À RECOPIER depuis la leçon 5 (inchangé) : 16·k."""
    return 16 * k


def octets_tableau(k):
    """À RECOPIER depuis la leçon 5 (inchangé) : int(sys.getsizeof(...))."""
    return int(sys.getsizeof(np.zeros(k, dtype=np.complex128)))


def entete_octets(k):
    """À RECOPIER depuis la leçon 5 (inchangé) : octets − poids."""
    return octets_tableau(k) - poids_modele(k)


# ---- la brique du défi ----
def rapport(n=14, chi=8, gib=8):
    """Le rapport d'empreinte complet : le mur (amplitudes, octets,
    depasse), le creux (nnz_base PAR CONSTRUCTION — l'état de base a UN
    non-nul, jamais de build à n grand ; nnz_hamil par FORMULE 3·2^n−2,
    joignable par construction à d ≤ 16384), le réseau (bonds_max,
    parametres_mps, gain), la mesure (entete — constante locale sur un
    PETIT tableau) et le doublement (facteur_qubit) — DIX clés."""
    return {
        "amplitudes": amplitudes(n),
        "octets": octets_etat(n),
        "depasse": depasse(n, gib),
        "nnz_base": 1,                    # par CONSTRUCTION (etat_base(12))
        "nnz_hamil": 3 * 2 ** n - 2,      # par FORMULE (ham(16384) joint)
        "bonds_max": min(2 ** (n // 2), chi),
        "parametres_mps": parametres_mps(n, chi),
        "gain": 2 ** n / parametres_mps(n, chi),
        "entete": entete_octets(1024),    # mesure sur un PETIT tableau
        "facteur_qubit": facteur_qubit(n),
    }
