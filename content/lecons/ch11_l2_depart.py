import numpy as np


def norme(psi):
    """À RECOPIER depuis la leçon 1 (inchangé) : sqrt(re² + im²) par composante."""
    ...


def porte_X():
    """À RECOPIER depuis la leçon 1 (inchangé) : [[0, 1], [1, 0]]."""
    ...


def porte_Z():
    """À RECOPIER depuis la leçon 1 (inchangé) : diag(1, −1)."""
    ...


def unitaire(M):
    """À RECOPIER depuis la leçon 1 (inchangé) : les DEUX bases ≈ norme 1."""
    ...


def porte_H():
    """La Hadamard : la porte qui FABRIQUE la superposition.
    H = [[s, s], [s, −s]] avec s = √0.5 : les DEUX amplitudes à la même
    valeur sur |0⟩ — l'état |+⟩ = (s, s), équilibré.
    CONVENTION du chapitre (à respecter AU BIT) :
        s = np.sqrt(0.5)      # 0.7071067811865476 — RACINE CARRÉE de 0.5
    PAS 1/np.sqrt(2), qui donne 0.7071067811865475 — un ULP d'écart
    (1/√2 ≠ √(1/2) en float64 : le test de convention compare ==).
    (Résultat attendu : np.ndarray (2, 2) complexe.)
    """
    # TODO : s = np.sqrt(0.5), puis la matrice [[s, s], [s, -s]] :
    #        le facteur s multiplie CHAQUE entrée (sinon la norme vaut √2)
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
H = porte_H()
k0 = np.array([1.0, 0.0], dtype=complex)
k1 = np.array([0.0, 1.0], dtype=complex)
s = np.sqrt(0.5)
print("H|0⟩ :", H @ k0, "   (attendu : [0.70710678… 0.70710678…] = (s, s) = |+⟩)")
print("H|1⟩ :", H @ k1, "   (attendu : [s, −s] = |−⟩ — même magnitude, signe opposé)")
print("norme(H|0⟩) :", np.linalg.norm(H @ k0),
      "   (attendu : 1.0 PILE — sqrt(2·s²) = sqrt(1.0000000000000002) = 1.0 : "
      "la racine retombe pile)")
print("max|H@H − I| :", np.abs(H @ H - np.eye(2)).max(),
      "   (attendu : 2.22e-16, PAS 0.0 — la Hadamard n'est PAS involutive au bit "
      "exact : 1 ulp de flottant, l'identité tient à 1e-12 près)")
print("max|H@X@H − Z| :", np.abs(H @ porte_X() @ H - porte_Z()).max(),
      "   (attendu : 2.22e-16 — H, X, H équivaut à Z : la Hadamard échange "
      "les bases)")
print("H|−⟩ :", H @ (H @ k1),
      "   (attendu : [0, 1.0000000000000002] — le retour à |1⟩ à un ulp)")
print("H[0, 0] == 0.7071067811865476 :", H[0, 0] == 0.7071067811865476,
      "   (attendu : True — si False avec 0.7071067811865475, tu as fait "
      "1/np.sqrt(2) : l'autre ULP)")
print("norme(H|0⟩) sans le facteur :",
      np.linalg.norm(np.array([[1.0, 1.0], [1.0, -1.0]]) @ k0),
      "   (attendu : 1.4142135623730951 = √2 — le facteur de la RACINE "
      "1/√2 doit multiplier chaque entrée)")
