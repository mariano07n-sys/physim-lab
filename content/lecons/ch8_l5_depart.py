import numpy as np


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
    """Le ket de la sphère de Bloch en coordonnées polaires :
    |ψ(θ, φ)> = cos(θ/2)·|0> + e^(iφ)·sin(θ/2)·|1>
    θ ∈ [0, π] est la latitude polaire (θ = 0 : pôle nord |0>) ;
    φ ∈ [−π, π] est la LONGITUDE — la phase RELATIVE entre les deux
    amplitudes (e^(iφ) sur l'amplitude de |1>, pas ailleurs).
    (Résultat attendu : np.array de 2 complexes, norme 1.)"""
    # TODO : deux composantes
    ...


def sigma_bloch(ket):
    """Les coordonnées de Bloch (x, y, z) = les VALEURS MOYENNES des
    trois Pauli : x = Re⟨ψ|X|ψ⟩, y = Re⟨ψ|Y|ψ⟩, z = Re⟨ψ|Z|ψ⟩.
    Pour tout état PUR la norme vaut 1 : le qubit VIT sur la sphère.
    (Résultat attendu : un tuple ou np.array de 3 flottants.)"""
    # TODO : trois produit-conjugués np.vdot, parties réelles
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
import math
print("pôle nord  : sigma_bloch(etat_bloch(0, 0)) =",
      sigma_bloch(etat_bloch(0.0, 0.0)),
      "   (attendu : (0, 0, 1) au bit près)")
ketp = etat_bloch(math.pi / 2, 0.0)
print("|+> en polaire : sigma_bloch =", sigma_bloch(ketp),
      "   (attendu : (1, 0, ~0) — |+> est sur l'équateur, l'axe X)")
ket_y = etat_bloch(math.pi / 2, math.pi / 2)
print("phi = π/2  : sigma_bloch =", sigma_bloch(ket_y),
      "   (attendu : (~0, 1, ~0) — la longitude commande l'axe Y)")
th = math.pi / 3
ket = etat_bloch(th, math.pi / 4)
print("θ = π/3 : P₀ = abs(ket[0])**2 =", abs(ket[0]) ** 2,
      "   (attendu : ~0.75 = cos²(π/6) = (1 + z)/2)")
