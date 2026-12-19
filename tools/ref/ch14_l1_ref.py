# Référence Ch.14/L1 — solution parfaite
import numpy as np


def amplitudes(n):
    """L'espace de Hilbert de N qubits : 2**N amplitudes — l'exponentielle
    par construction : chaque qubit ajouté DOUBLE l'espace (2**40 dépasse
    32 bits, Python gère les grands entiers nativement)."""
    return 2 ** n


def octets_etat(n):
    """Le poids de l'état : 16·2**N octets — une amplitude complex128
    = DEUX float64 = 16 octets. 16·2**30 = 17179869184 (16 Gio)."""
    return 16 * 2 ** n


def depasse(n, gib):
    """Le test d'empreinte : l'état tient-il dans `gib` GiB ?
    1 Gio = 2**30 = 1073741824 octets (ENTIER exact) — depasse(30, 16)
    est False AU BIT (16·2**30 == 16·1073741824), depasse(31, 16) True."""
    return octets_etat(n) > gib * 1073741824


def facteur_qubit(n):
    """Le doublement : 2**n / 2**(n−1) = 2.0 EXACT — chaque qubit
    double TOUT (le mécanisme du mur)."""
    return amplitudes(n) / amplitudes(n - 1)
