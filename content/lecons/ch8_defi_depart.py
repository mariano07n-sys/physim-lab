import math
import numpy as np

# Les angles du défi — IMPOSÉS (ils calent toutes les ancres)
THETA_DEFI = math.pi / 3   # ≈ 1.0471975511965979 — latitude polaire
PHI_DEFI = math.pi / 4     # ≈ 0.7853981633974483 — longitude (phase relative)


def pauli_x():
    """Recopie ta matrice de Pauli X (leçon 2) : [[0, 1], [1, 0]]."""
    # TODO : recopie la fonction de la leçon 2
    ...


def pauli_y():
    """Recopie ta matrice de Pauli Y (leçon 2) : [[0, −i], [i, 0]]."""
    # TODO : recopie la fonction de la leçon 2
    ...


def pauli_z():
    """Recopie ta matrice de Pauli Z (leçon 2) : [[1, 0], [0, −1]]."""
    # TODO : recopie la fonction de la leçon 2
    ...


def etat_bloch(theta, phi):
    """Recopie ton ket de Bloch (leçon 5) :
    |ψ(θ, φ)> = cos(θ/2)·|0> + e^(iφ)·sin(θ/2)·|1>."""
    # TODO : recopie la fonction de la leçon 5
    ...


def qubit_observe(theta=THETA_DEFI, phi=PHI_DEFI):
    """Le TABLEAU DE BORD complet du qubit observé de bout en bout —
    le dictionnaire de NEUF clés :
        "ket"     : le vecteur complexe [α, β] = etat_bloch(theta, phi)
        "p0"      : P₀ = |α|²  — la règle de Born (leçon 3), CALCULÉE
        "p1"      : P₁ = |β|²
        "x", "y", "z" : Re⟨ψ|X|ψ⟩, Re⟨ψ|Y|ψ⟩, Re⟨ψ|Z|ψ⟩ — tes Pauli
        "norme"   : ‖(x, y, z)‖ (dans un état pur : 1 à 1e-12 près)
        "mesure0" : l'état d'effondrement pour k = 0 : |0> au bit près
        "mesure1" : l'état d'effondrement pour k = 1 : |1> au bit près
    La mesure CONSULTE Born et CONSTRUIT |k> : AUCUNE graine, aucun tirage."""
    # TODO : les neuf clés découlent de tes fonctions recopiées
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
res = qubit_observe()
print("p0 :", res["p0"], "   (attendu : 0.7500...001 = cos²(π/6))")
print("(x, y, z) :", res["x"], res["y"], res["z"],
      "   (attendu : √6/4, √6/4, 0.5 — x == y, la longitude π/4)")
print("P₀ − (1+z)/2 =", res["p0"] - (1.0 + res["z"]) / 2.0,
      "   (attendu : 0.0 EXACTEMENT — la suture Born-Bloch)")
print("norme :", res["norme"], "   (attendu : 1.0 pile)")
