import sys

import numpy as np


def poids_modele(k):
    """Le modèle : 16·k octets — complex128 = 2 × float64 = 16 octets ;
    nbytes le confirme AU BIT. Ancres : 1024 → 16384 ==
    np.zeros(1024, complex128).nbytes ; 65536 → 1048576.
    (Résultat attendu : un int.)
    """
    # TODO : return 16 * k
    ...


def octets_tableau(k):
    """La mesure RÉELLE : int(sys.getsizeof(np.zeros(k, np.complex128))) —
    le modèle PLUS une ENTÊTE constante (56 dans ce bac-à-sable — sonde ;
    112 en CPython local : la VALEUR dépend de l'environnement).
    (Résultat attendu : un int ≥ 16·k.)
    """
    # TODO : return int(sys.getsizeof(np.zeros(k, dtype=np.complex128)))
    ...


def entete_octets(k):
    """L'entête : octets − poids — CONSTANTE à toutes les tailles (le même
    surcoût d'allocation) : ancre la CONSTANCE, jamais la valeur.
    Ancres : entete_octets(k) == entete_octets(1024) pour
    k ∈ {1, 2, 10, 1024, 4096, 65536}.
    (Résultat attendu : un int ≥ 0.)
    """
    # TODO : return octets_tableau(k) - poids_modele(k)
    ...


def ratio_mesure(nq):
    """La mesure d'un doublement : octets(2^(nq+1))/octets(2^nq) — la
    mesure tombe SOUS 2.0 (l'entête mange le doublement aux petites
    tailles) et croît vers 2. Bornes : 1.99 < ratio_mesure(10) < 2.0,
    ratio_mesure(10) < ratio_mesure(20) < 2.0 (valeurs jamais ancrées).
    (Résultat attendu : un float.)
    """
    # TODO : return octets_tableau(2 ** (nq + 1)) / octets_tableau(2 ** nq)
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
print("poids_modele(1024) :", poids_modele(1024),
      "   (attendu : 16384 == np.zeros(1024, complex128).nbytes)")
print("itemsize complex128 :", np.dtype(np.complex128).itemsize,
      "   (attendu : 16)")
for k in (1, 2, 10, 1024, 4096, 65536):
    print("octets_tableau(%d) :" % k, octets_tableau(k),
          "  entête :", entete_octets(k),
          "   (l'entête doit être la MÊME à toutes les tailles)")
r10 = ratio_mesure(10)
r20 = ratio_mesure(20)
print("ratio_mesure(10) :", r10, "   (attendu : entre 1.99 et 2.0)")
print("ratio_mesure(20) :", r20,
      "   (attendu : entre ratio_mesure(10) et 2.0 — croissant vers 2)")
print("le modèle double PILE : octets_etat(11)/octets_etat(10) =",
      (16 * 2 ** 11) / (16 * 2 ** 10), "   (attendu : 2.0)")
# le témoin tracemalloc : le PIC dépasse la donnée, retombe après del
import tracemalloc

tracemalloc.start()
base = tracemalloc.get_traced_memory()
a = np.zeros(4096, dtype=np.complex128)
apres = tracemalloc.get_traced_memory()
del a
relache = tracemalloc.get_traced_memory()
tracemalloc.stop()
print("tracemalloc : base", base, "→ apres", apres, "→ relache", relache,
      "   (le PIC doit dépasser 16·4096 =", 16 * 4096,
      "et le courant doit RETOMBER après del)")
