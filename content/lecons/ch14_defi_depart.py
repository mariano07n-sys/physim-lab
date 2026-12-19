import sys

import numpy as np


# ---- briques à RECOPIER depuis les leçons 1-5 (inchangées) ----
def amplitudes(n):
    """À RECOPIER depuis la leçon 1 (inchangé) : 2**n."""
    ...


def octets_etat(n):
    """À RECOPIER depuis la leçon 1 (inchangé) : 16·2**n."""
    ...


def depasse(n, gib):
    """À RECOPIER depuis la leçon 1 (inchangé) : octets > gib·2**30."""
    ...


def facteur_qubit(n):
    """À RECOPIER depuis la leçon 1 (inchangé) : le doublement, 2.0."""
    ...


def etat_base(n):
    """À RECOPIER depuis la leçon 2 (inchangé) : la chaîne de kron de [1, 0]."""
    ...


def nnz(psi, eps):
    """À RECOPIER depuis la leçon 2 (inchangé) : le compte des |v| > eps."""
    ...


def matvec(donnees, indices, indptr, v):
    """À RECOPIER depuis la leçon 3 (inchangé) : matvec CSR par tranche."""
    ...


def nnz_csr(indptr):
    """À RECOPIER depuis la leçon 3 (inchangé) : int(indptr[-1])."""
    ...


def hamiltonien_liaison(d):
    """À RECOPIER depuis la leçon 3 (inchangé) : tridiagonale 2.0/1.0,
    nnz = 3d−2."""
    ...


def bonds_exact(n, chi):
    """À RECOPIER depuis la leçon 4 (inchangé) : min(2**i, 2**(n−i), χ)."""
    ...


def parametres_mps(n, chi):
    """À RECOPIER depuis la leçon 4 (inchangé) : Σ pré·2·b, pré_0 = 1."""
    ...


def poids_modele(k):
    """À RECOPIER depuis la leçon 5 (inchangé) : 16·k."""
    ...


def octets_tableau(k):
    """À RECOPIER depuis la leçon 5 (inchangé) : int(sys.getsizeof(...))."""
    ...


def entete_octets(k):
    """À RECOPIER depuis la leçon 5 (inchangé) : octets − poids."""
    ...


# ---- la brique du défi ----
def rapport(n=14, chi=8, gib=8):
    """Le rapport d'empreinte complet : le MUR (amplitudes, octets,
    depasse), le CREUX (nnz_base = 1 PAR CONSTRUCTION — l'état de base a
    UN non-nul, jamais de build à n grand ; nnz_hamil = 3·2^n − 2 par
    FORMULE, joignable par construction à d ≤ 16384), le RÉSEAU
    (bonds_max = min(2^(n//2), chi), parametres_mps, gain), la MESURE
    (entete = entete_octets(1024) — constante locale, ≥ 0) et le
    DOUBLEMENT (facteur_qubit). DIX clés exactement :
    {"amplitudes", "octets", "depasse", "nnz_base", "nnz_hamil",
     "bonds_max", "parametres_mps", "gain", "entete", "facteur_qubit"}
    Ancres (défaut n = 14, χ = 8, gib = 8) : amplitudes 16384, octets
    262144, depasse False, nnz_base 1, nnz_hamil 49150, bonds_max 8,
    parametres_mps 1188, gain 13.79124579124579, facteur_qubit 2.0.
    Miroirs : n = 10 → (1024, 16384, False, 3070, 676,
    1.514792899408284) ; n = 30 → (1073741824, 17179869184, True,
    3221225470, 3236, 331811.4412855377) — RIEN n'est construit à n = 30 ;
    χ = 16 → bonds_max 16, params 3748, gain 4.371398078975454 ;
    gib = 16 & n = 30 → depasse False.
    (Résultat attendu : un dict de DIX clés.)
    """
    # TODO : return {
    #     "amplitudes": amplitudes(n),
    #     "octets": octets_etat(n),
    #     "depasse": depasse(n, gib),
    #     "nnz_base": 1,                    # PAR CONSTRUCTION
    #     "nnz_hamil": 3 * 2 ** n - 2,      # PAR FORMULE
    #     "bonds_max": min(2 ** (n // 2), chi),
    #     "parametres_mps": parametres_mps(n, chi),
    #     "gain": 2 ** n / parametres_mps(n, chi),
    #     "entete": entete_octets(1024),    # mesure sur un PETIT tableau
    #     "facteur_qubit": facteur_qubit(n),
    # }
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
# (recopie d'abord les briques des leçons 1-5 !)
d = rapport()
print("défaut n = 14, χ = 8, gib = 8 :")
for cle in ("amplitudes", "octets", "depasse", "nnz_base", "nnz_hamil",
            "bonds_max", "parametres_mps", "gain", "entete",
            "facteur_qubit"):
    print("  ", cle, "=", d[cle])
print("attendu : amplitudes 16384, octets 262144, depasse False,")
print("          nnz_base 1, nnz_hamil 49150, bonds_max 8, params 1188,")
print("          gain 13.79124579124579, entete constante locale,")
print("          facteur_qubit 2.0")
d10 = rapport(n=10)
print("miroir n = 10 : amplitudes", d10["amplitudes"], "octets",
      d10["octets"], "nnz_hamil", d10["nnz_hamil"], "params",
      d10["parametres_mps"], "gain", d10["gain"])
print("miroir n = 30 : amplitudes", rapport(n=30)["amplitudes"],
      "— RIEN n'est construit (16·2**30 octets : refus)")
