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


def base(a, b):
    """Le vecteur de base |ab⟩ d'un système à DEUX qubits :
    dimension 4, index i = 2a + b — q0 est le bit FORT.
    base(0, 0) = e₀, base(0, 1) = e₁, base(1, 0) = e₂, base(1, 1) = e₃ :
    la convention d'index SE TESTE (c'est le piège n°1 du chapitre).
    Recette : v = np.zeros(4, dtype=complex) ; v[2 * a + b] = 1.0.
    (Résultat attendu : np.ndarray (4,) complexe.)
    """
    # TODO : le 1.0 posé à l'index 2a + b — PAS a + 2b !
    ...


def kron(A, B):
    """Le produit de KRONECKER : assemble deux opérateurs sur des fils
    différents (|a⟩ ⊗ |b⟩, A ⊗ B) — une matrice (2, 2) devient (4, 4).
    Recette : np.kron(A, B).
    (Résultat attendu : np.ndarray (4, 4).)
    """
    # TODO : np.kron
    ...


def porte_sur(psi, g, q):
    """La porte g posée sur le fil q : elle s'étend en A ⊗ I ou I ⊗ B.
    q == 0 (bit fort)  → kron(g, I2) @ psi   (H⊗I porte sur q0)
    q == 1 (bit faible) → kron(I2, g) @ psi   (I⊗H porte sur q1)
    H⊗I et I⊗H sont DIFFÉRENTES : (H⊗I)|00⟩ = (s, 0, s, 0) contre
    (I⊗H)|00⟩ = (s, s, 0, 0).
    (Résultat attendu : np.ndarray (4,) complexe.)
    """
    # TODO : full = kron(g, I2) si q == 0 sinon kron(I2, g), puis full @ psi
    ...


def probs4(psi):
    """La règle de Born sur les QUATRE amplitudes d'un état à 2 qubits :
    [re² + im² pour chaque composante].
    (Résultat attendu : np.ndarray (4,) réel, somme ≈ 1.)
    """
    # TODO : np.array([psi[i].real ** 2 + psi[i].imag ** 2 for i in range(4)])
    ...


def marginales(psi):
    """Les probabilités de chaque qubit ISOLÉ :
    P(q0=0) = probs[0] + probs[1]  (issues 00 et 01 : le bit fort vaut 0)
    P(q1=0) = probs[0] + probs[2]  (issues 00 et 10 : le bit faible vaut 0)
    Les DEUX sommes ne mélangent pas les mêmes cases — l'index décide.
    (Résultat attendu : np.ndarray (2,) réel.)
    """
    # TODO : p = probs4(psi), puis [p[0] + p[1], p[0] + p[2]]
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
s = np.sqrt(0.5)
H = porte_H()
I2 = np.eye(2, dtype=complex)
print("base(1, 0) == e₂ :", np.array_equal(base(1, 0), np.eye(4)[2]),
      "   (attendu : True — q0 = bit FORT : i = 2·1 + 0 = 2)")
print("base(0, 1) == e₁ :", np.array_equal(base(0, 1), np.eye(4)[1]),
      "   (attendu : True — i = 0 + 1 = 1)")
e00 = base(0, 0)
hi = porte_sur(e00, H, 0)
ih = porte_sur(e00, H, 1)
print("(H⊗I)|00⟩ :", hi, "   (attendu : [s, 0, s, 0] — q0 en superposition)")
print("(I⊗H)|00⟩ :", ih, "   (attendu : [s, s, 0, 0] — q1 en superposition)")
print("différentes :", not np.array_equal(hi, ih),
      "   (attendu : True — la MÊME porte sur des fils différents fait des "
      "états différents)")
unif = porte_sur(porte_sur(e00, H, 0), H, 1)
print("(H⊗H)|00⟩ :", unif,
      "   (attendu : 0.5000000000000001 ×4 — amplitudes s² égales)")
print("probs4(unif) :", probs4(unif),
      "   (attendu : 0.2500000000000001 ×4 — s⁴)")
print("marginales(unif) :", marginales(unif),
      "   (attendu : [0.5000000000000002, 0.5000000000000002] — chaque qubit "
      "isolé 50/50 : INDÉPENDANTS)")
u, v = H @ np.array([1.0, 0.0], dtype=complex), H @ np.array([0.0, 1.0],
                                                             dtype=complex)
print("norme(kron(u, v)) :", np.linalg.norm(np.kron(u, v)),
      "   (attendu : 1.0000000000000002 ≈ norme(u)·norme(v) = 1.0 — écart "
      "2.22e-16 : le produit conserve le produit des normes)")
print("kron(H|0⟩, H|0⟩) == (H⊗H)|00⟩ :",
      np.array_equal(np.kron(H @ np.array([1.0, 0.0], dtype=complex),
                             H @ np.array([1.0, 0.0], dtype=complex)), unif),
      "   (attendu : True AU BIT — le produit tensoriel distribue la porte)")
