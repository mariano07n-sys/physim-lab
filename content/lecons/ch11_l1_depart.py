import numpy as np


def norme(psi):
    """La norme du vecteur d'état : un qubit est un VECTEUR COMPLEXE de
    norme 1 — α|0⟩ + β|1⟩ avec |0⟩ = (1, 0), |1⟩ = (0, 1), et
    ‖ψ‖ = sqrt(|α|² + |β|²) = sqrt(re² + im²) PAR COMPOSANTE.
    Recette : np.sqrt(psi[0].real ** 2 + psi[0].imag ** 2
                      + psi[1].real ** 2 + psi[1].imag ** 2)
    (ou np.linalg.norm(psi), qui fait la même chose).
    (Résultat attendu : un float.)
    """
    # TODO : racine carrée de la somme des modules au carré
    ...


def porte_X():
    """La porte de Pauli X : [[0, 1], [1, 0]] — elle RENVERSE le qubit :
    X|0⟩ = |1⟩, X|1⟩ = |0⟩, et X@X = I (le renversement est réversible).
    (Résultat attendu : np.ndarray (2, 2) complexe.)
    """
    # TODO : np.array([[0, 1], [1, 0]], dtype=complex) — X = [[0, 1], [1, 0]],
    #        PAS l'identité !
    ...


def porte_Z():
    """La porte de Pauli Z : diag(1, −1) — une PHASE de signe :
    Z|0⟩ = |0⟩, Z|1⟩ = −|1⟩ (le SIGNE change, la norme non), Z@Z = I.
    (Résultat attendu : np.ndarray (2, 2) complexe.)
    """
    # TODO : np.array([[1, 0], [0, -1]], dtype=complex)
    ...


def unitaire(M):
    """M est unitaire si elle préserve la norme : ‖M·ψ‖ = ‖ψ‖ pour TOUT ψ.
    En dimension 2, tester les DEUX vecteurs de base SUFFIT (linéarité) :
    ‖M·e₀‖ ≈ 1 ET ‖M·e₁‖ ≈ 1 à 1e-12 près — une seule colonne suffit à
    tricher (M = [[1, 0], [1, 0]] préserve e0 mais ÉCRASE e1).
    (Résultat attendu : un booléen.)
    """
    # TODO : norme(M @ e0) et norme(M @ e1) toutes deux ≈ 1 à 1e-12
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
print("norme(|0⟩) :", norme(np.array([1.0, 0.0], dtype=complex)),
      "   (attendu : 1.0 — les états de base sont déjà normalisés)")
print("norme(|1⟩) :", norme(np.array([0.0, 1.0], dtype=complex)),
      "   (attendu : 1.0)")
print("norme((3, 4)) :", norme(np.array([3.0, 4.0], dtype=complex)),
      "   (attendu : 5.0 — Pythagore 3-4-5)")
v = np.array([3.0, 4.0], dtype=complex) / norme(np.array([3.0, 4.0],
                                                       dtype=complex))
print("(3, 4)/5 :", v, "   (attendu : [0.6000000000000001 0.8] — la division "
      "COMPLEXE de NumPy rend 0.6 à un ulp ; norme finale 1.0 PILE : "
      "0.36 + 0.6400000000000001 = 1.0000000000000002 → sqrt = 1.0)")
X = porte_X()
print("X|0⟩ :", X @ np.array([1.0, 0.0], dtype=complex),
      "   (attendu : [0 1] — le renversement)")
print("X@X = I :", np.array_equal(X @ X, np.eye(2)),
      "   (attendu : True — deux renversements ne font rien)")
Z = porte_Z()
print("Z|1⟩ :", Z @ np.array([0.0, 1.0], dtype=complex),
      "   (attendu : [0 -1] — le SIGNE change)")
M = np.array([[1.0, 1.0], [1.0, 1.0]], dtype=complex)
print("‖M|0⟩‖ :", np.linalg.norm(M @ np.array([1.0, 0.0], dtype=complex)),
      "   (attendu : 1.4142135623730951 = √2 — la norme a GROSSI : M n'est "
      "pas une porte)")
print("unitaire(M) :", unitaire(M), "   (attendu : False)")
U = np.array([[0.6, 0.8], [0.8, -0.6]], dtype=complex)
print("unitaire(U) :", unitaire(U),
      "   (attendu : True — colonnes de norme 1 : 0.36 + 0.64 = 1.0)")
