import numpy as np


def pauli_x():
    """La matrice de Pauli X : le FLIP — X|0> = |1>, X|1> = |0>.
    X = [[0, 1], [1, 0]] (nombres complexes)."""
    # TODO : une ligne de NumPy
    ...


def pauli_z():
    """La matrice de Pauli Z : le SIGNE — Z|0> = |0>, Z|1> = −|1>.
    C'est elle qui sépare |+> et |−> : Z|+> = |−>.
    Z = [[1, 0], [0, −1]]."""
    # TODO
    ...


def pauli_y():
    """La matrice de Pauli Y : FLIP + SIGNE IMAGINAIRE — Y|0> = i·|1>,
    Y|1> = −i·|0>. Le i n'est pas décoratif : c'est LUI qui rend Y
    hermitienne (Y† = Y) — avec les signes inversés, elle ne l'est plus.
    Y = [[0, −i], [i, 0]]."""
    # TODO : attention aux deux signes complexes
    ...


def anticommute(A, B):
    """L'anticommutateur {A, B} = AB + BA (une matrice 2×2).
    Sur les Pauli deux à deux il vaut ZERO (matrice nulle) :
    {σ_i, σ_j} = 2·δ_ij·I — δ vaut 1 seulement quand i == j."""
    # TODO : une ligne
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
k0 = np.array([1 + 0j, 0 + 0j])
k1 = np.array([0 + 0j, 1 + 0j])
print("X|0> =", pauli_x() @ k0, "   (attendu : [0.+0.j 1.+0.j] = |1>)")
print("Z|1> =", pauli_z() @ k1, "   (attendu : [0.+0.j -1.+0.j] = −|1>)")
print("Y|0> =", pauli_y() @ k0, "   (attendu : [0.+0.j 0.+1.j] = i·|1>)")
ident = np.eye(2, dtype=complex)
print("X@X =", pauli_x() @ pauli_x(), "  (attendu : I au bit près)")
print("{X, Z} =", anticommute(pauli_x(), pauli_z()),
      "  (attendu : la matrice nulle EXACTEMENT)")
