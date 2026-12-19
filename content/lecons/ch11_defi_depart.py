import numpy as np


def norme(psi):
    """À RECOPIER depuis la leçon 1 (inchangé)."""
    ...


def porte_X():
    """À RECOPIER depuis la leçon 1 (inchangé)."""
    ...


def porte_Z():
    """À RECOPIER depuis la leçon 1 (inchangé)."""
    ...


def porte_H():
    """À RECOPIER depuis la leçon 2 (inchangé)."""
    ...


def probs(psi):
    """À RECOPIER depuis la leçon 3 (inchangé)."""
    ...


def porte_S():
    """À RECOPIER depuis la leçon 3 (inchangé)."""
    ...


def porte_Y():
    """À RECOPIER depuis la leçon 3 (inchangé)."""
    ...


def base(a, b):
    """À RECOPIER depuis la leçon 4 (inchangé)."""
    ...


def kron(A, B):
    """À RECOPIER depuis la leçon 4 (inchangé)."""
    ...


def porte_sur(psi, g, q):
    """À RECOPIER depuis la leçon 4 (inchangé)."""
    ...


def probs4(psi):
    """À RECOPIER depuis la leçon 4 (inchangé)."""
    ...


def marginales(psi):
    """À RECOPIER depuis la leçon 4 (inchangé)."""
    ...


def cnot01():
    """À RECOPIER depuis la leçon 5 (inchangé)."""
    ...


def cnot10():
    """À RECOPIER depuis la leçon 5 (inchangé)."""
    ...


def intrication(psi):
    """À RECOPIER depuis la leçon 5 (inchangé)."""
    ...


def bell():
    """À RECOPIER depuis la leçon 5 (inchangé)."""
    ...


def porte_sd():
    """L'adjointe de S : diag(1, −i) — l'annulation de la phase de quart
    (les autres portes X, Z, H, Y et les CNOT sont AUTO-ADJOINTES : leur
    inverse est elles-mêmes).
    (Résultat attendu : np.ndarray (2, 2) complexe.)
    """
    # TODO : np.array([[1, 0], [0, -1j]], dtype=complex)
    ...


def applique(ops, psi):
    """Applique la séquence ops à l'état psi, DANS L'ORDRE de la liste.
    Les ops sont des chaînes : "H:0", "X:1", "Z:0", "Y:0", "S:1"
    (lettre fil), "C:0>1" et "C:1>0" (contrôle>cible).
    Recette : pour chaque op —
        "C:c>t"  → mat = cnot01() si (c, t) == (0, 1) sinon cnot10() ; psi = mat @ psi
        "Sd:q"   → psi = porte_sur(psi, porte_sd(), q)
        sinon    → g = {"X": porte_X(), "Z": porte_Z(), "H": porte_H(),
                        "Y": porte_Y(), "S": porte_S()}[op[0]] ;
                   psi = porte_sur(psi, g, int(op[2]))
    (Résultat attendu : np.ndarray (4,) complexe.)
    """
    # TODO : la boucle for op in ops avec les trois cas
    ...


def diagnostic_circuit(ops):
    """Le RAPPORT complet : applique la séquence depuis |00⟩ et renvoie
    le dictionnaire de DIX clés :
        "etat"        : le vecteur complexe (4,) après le circuit
        "norme"       : np.linalg.norm(etat)
        "probs"       : les quatre |amp|² (probs4)
        "marginales"  : marginales(etat)
        "concurrence" : intrication(etat)
        "intriquee"   : bool(concurrence > 1e-12) — le VERDICT
        "unitaire"    : True si max|UU† − I| ≤ 1e-12, U construit PAR
                        COLONNES (applique(ops, e) pour les 4 bases,
                        U = np.array(cols).T)
        "retour"      : max|ψ_retour − |00⟩| où ψ_retour = le circuit
                        INVERSÉ (reversed(ops), S → "Sd:q") appliqué
                        depuis l'état final
        "ecart_bell"  : max|etat − bell()| (module complexe)
        "nb_portes"   : len(ops)
    (Résultat attendu : un dict.)
    """
    # TODO : etat, probs4, marginales, intrication, U par colonnes,
    #        le retour inversé, ecart_bell — DIX clés exactes
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
d = diagnostic_circuit(["H:0", "C:0>1"])
print("etat :", d["etat"], "   (attendu : [s, 0, 0, s] — Bell Φ⁺)")
print("norme :", d["norme"], "   (attendu : 1.0 PILE)")
print("probs :", d["probs"],
      "   (attendu : [0.5000000000000001, 0, 0, 0.5000000000000001])")
print("marginales :", d["marginales"],
      "   (attendu : [0.5000000000000001, 0.5000000000000001])")
print("concurrence :", d["concurrence"],
      "   (attendu : 1.0000000000000002 — intrication maximale)")
print("intriquee :", d["intriquee"], "   (attendu : True)")
print("unitaire :", d["unitaire"],
      "   (attendu : True — max|UU† − I| = 2.22e-16 ≤ 1e-12)")
print("retour :", d["retour"],
      "   (attendu : ≤ 1e-12 (mesuré 2.22e-16) — le circuit inversé ramène "
      "à |00⟩)")
print("ecart_bell :", d["ecart_bell"],
      "   (attendu : 0.0 EXACT — c'est LUI)")
print("nb_portes :", d["nb_portes"], "   (attendu : 2)")
d1 = diagnostic_circuit(["H:0"])
print("[H:0] etat :", d1["etat"], "   (attendu : [s, 0, s, 0] — le PRODUIT)")
print("[H:0] concurrence :", d1["concurrence"],
      "   (attendu : 0.0 — séparable)  ecart_bell :",
      d1["ecart_bell"], "   (attendu : 0.7071067811865476 = s)")
d2 = diagnostic_circuit(["H:0", "C:1>0"])
print("[H:0, C:1>0] == [H:0] :", np.array_equal(d2["etat"], d1["etat"]),
      "   (attendu : True — le CNOT à rôles inversés est INOPÉRANT, contrôle "
      "q1 = 0)")
d3 = diagnostic_circuit(["X:0", "H:1", "S:1", "C:0>1"])
print("[long] etat re :", d3["etat"].real, " im :", d3["etat"].imag)
print("   (attendu : re [0, 0, 0, s] / im [0, 0, s, 0] — marginales",
      d3["marginales"], " attendues [0.0, 0.5000000000000001])")
