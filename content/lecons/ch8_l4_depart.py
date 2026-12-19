import numpy as np


def hadamard():
    """La porte de Hadamard : la forgeronne des superpositions.
    H = (1/√2)·[[1, 1], [1, −1]] — le facteur 1/√2 est OBLIGATOIRE :
    sans lui H@H vaut 2·I et la "porte" n'est plus unitaire.
    Elle envoie |0> → |+> et |1> → |−> (la base diagonale).
    (Résultat attendu : np.array 2×2 de complexes.)"""
    # TODO : la matrice DIVISÉE par np.sqrt(2)
    ...


def double_h(psi):
    """L'ALLER-RETOUR de la leçon : double_h(psi) = H@(H@psi).
    Une double Hadamard est l'identité : le qubit repasse par la base
    de calcul et REVIENT à son état — mesuré 2.2e-16 d'écart.
    (Résultat attendu : le vecteur psi d'entrée, à 1e-12 près.)"""
    # TODO : deux @ dans cet ordre
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
k0 = np.array([1 + 0j, 0 + 0j])
k1 = np.array([0 + 0j, 1 + 0j])
r2 = np.sqrt(2.0)
print("H|0> =", hadamard() @ k0,
      "   (attendu : [0.70710678+0.j 0.70710678+0.j] = |+>)")
H = hadamard()
print("H@H :", H @ H,
      "   (attendu : I à 2.2e-16 près — sans le 1/√2 ce serait 2·I)")
psi = np.array([0.6 + 0j, 0.8 + 0j])
print("double_h(psi) :", double_h(psi),
      "   (attendu : [0.6+0.j 0.8+0.j] à 2.2e-16 près)")
