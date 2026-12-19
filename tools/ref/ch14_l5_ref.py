# Référence Ch.14/L5 — solution parfaite
import sys

import numpy as np


def poids_modele(k):
    """Le modèle : 16·k octets — complex128 = 2 × float64 = 16 octets ;
    nbytes le confirme AU BIT (np.zeros(1024, complex128).nbytes == 16384)."""
    return 16 * k


def octets_tableau(k):
    """La mesure RÉELLE : int(sys.getsizeof(np.zeros(k, np.complex128))) —
    stable en deux passes (structure). Elle vaut le modèle PLUS une
    ENTÊTE CONSTANTE (56 dans le bac-à-sable Pyodide, 112 en CPython
    local : la VALEUR n'est pas portable — la CONSTANCE l'est)."""
    return int(sys.getsizeof(np.zeros(k, dtype=np.complex128)))


def entete_octets(k):
    """L'entête : octets − poids — CONSTANTE à toutes les tailles (le même
    surcoût d'allocation) : ancre la CONSTANCE, jamais la valeur."""
    return octets_tableau(k) - poids_modele(k)


def ratio_mesure(nq):
    """La mesure d'un doublement : octets(2^(nq+1))/octets(2^nq) — la
    mesure tombe SOUS 2.0 (l'entête mange le doublement aux petites
    tailles) et croît vers 2 ; le MODÈLE double PILE (2.0)."""
    return octets_tableau(2 ** (nq + 1)) / octets_tableau(2 ** nq)
