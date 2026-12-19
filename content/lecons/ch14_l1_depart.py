import numpy as np


def amplitudes(n):
    """L'espace de Hilbert de N qubits : 2**N amplitudes — chaque qubit
    ajouté DOUBLE l'espace. Ancres : 10 → 1024, 20 → 1048576,
    30 → 1073741824, 40 → 1099511627776.
    (Résultat attendu : un int.)
    """
    # TODO : return 2 ** n
    ...


def octets_etat(n):
    """Le poids de l'état : 16·2**N octets — une amplitude complex128 =
    DEUX float64 = 16 octets. Ancres : 10 → 16384, 20 → 16777216,
    30 → 17179869184, 31 → 34359738368.
    (Résultat attendu : un int.)
    """
    # TODO : return 16 * 2 ** n
    ...


def depasse(n, gib):
    """Le test d'empreinte : l'état tient-il dans `gib` GiB ? 1 Gio =
    2**30 = 1073741824 octets. Ancres : (30, 16) → False AU BIT
    (16·2**30 == 16·1073741824), (31, 16) → True, (30, 8) → True,
    (20, 16) → False, (26, 1) → False PILE au seuil (16·2**26 ==
    1073741824), (27, 1) → True.
    (Résultat attendu : un bool.)
    """
    # TODO : return octets_etat(n) > gib * 1073741824
    ...


def facteur_qubit(n):
    """Le doublement : 2**n / 2**(n−1) = 2.0 EXACT — chaque qubit double
    TOUT. Ancres : facteur_qubit(10) == facteur_qubit(20) ==
    facteur_qubit(30) == 2.0 ; octets_etat(11)/octets_etat(10) == 2.0.
    (Résultat attendu : un float.)
    """
    # TODO : return amplitudes(n) / amplitudes(n - 1)
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
for n in (10, 20, 30, 40):
    print("amplitudes(%d) :" % n, amplitudes(n),
          "   (attendu :", 2 ** n, ")")
for n in (10, 20, 30, 31):
    print("octets_etat(%d) :" % n, octets_etat(n),
          "   (attendu :", 16 * 2 ** n, ")")
print("depasse(30, 16) :", depasse(30, 16),
      "   (attendu : False — 16·2**30 == 16 Gio AU BIT)")
print("depasse(31, 16) :", depasse(31, 16), "   (attendu : True)")
print("depasse(30, 8) :", depasse(30, 8), "   (attendu : True)")
print("depasse(20, 16) :", depasse(20, 16), "   (attendu : False)")
print("depasse(26, 1) :", depasse(26, 1),
      "   (attendu : False — 1 Gio PILE à N = 26)")
print("depasse(27, 1) :", depasse(27, 1), "   (attendu : True)")
print("facteur_qubit(30) :", facteur_qubit(30), "   (attendu : 2.0 pile)")
print("octets_etat(31)/octets_etat(30) :", octets_etat(31) / octets_etat(30),
      "   (attendu : 2.0 — le doublement)")
print("échelle RAM : N = 26 →", octets_etat(26), "(1 Gio) ; N = 36 →",
      octets_etat(36), "(1 Tio) ; N = 46 →", octets_etat(46), "(1 Pio)")
