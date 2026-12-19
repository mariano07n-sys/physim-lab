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
    """À RECOPIER depuis la leçon 4 (inchangé) : e_{2a+b}, q0 bit fort."""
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
    """La CNOT contrôle q0 → cible q1 : SI le qubit CONTRÔLE vaut 1, le
    qubit CIBLE bascule — sinon rien. C'est une permutation : elle
    échange e₂ ↔ e₃ (|10⟩ ↔ |11⟩), laisse |00⟩ et |01⟩ inchangés.
    Recette : C = np.zeros((4, 4), dtype=complex) ;
             C[0, 0] = C[1, 1] = C[2, 3] = C[3, 2] = 1.0
    (Résultat attendu : np.ndarray (4, 4) complexe.)
    """
    # TODO : les quatre 1.0 aux positions identité + l'échange (2, 3)
    ...


def cnot10():
    """La CNOT à rôles INVERSÉS : contrôle q1 → cible q0. Le PREMIER
    chiffre est le CONTRÔLE : C:1>0 échange e₁ ↔ e₃ (|01⟩ ↔ |11⟩),
    laisse |00⟩ et |10⟩ inchangés.
    Recette : C[0, 0] = C[2, 2] = C[1, 3] = C[3, 1] = 1.0
    (Résultat attendu : np.ndarray (4, 4) complexe.)
    """
    # TODO : les quatre 1.0 aux positions identité + l'échange (1, 3)
    ...


def intrication(psi):
    """La CONCURRENCE : 2·|c00·c11 − c01·c10| — le MÈTRE de l'intrication :
    1.0 pour un état de Bell (intrication maximale), 0.0 pour un état
    produit (séparable). Le module complexe natif abs fait re² + im².
    Recette : 2.0 * abs(psi[0] * psi[3] - psi[1] * psi[2])
    (Résultat attendu : un float.)
    """
    # TODO : les deux produits croisés, la différence, le module, ×2
    ...


def bell():
    """L'état de Bell Φ⁺ : H sur q0 PUIS CNOT(0→1), depuis |00⟩ :
    Φ⁺ = (s, 0, 0, s) — les deux bits sont TOUJOURS d'accord.
    Recette : cnot01() @ porte_sur(base(0, 0), porte_H(), 0)
    (Résultat attendu : np.ndarray (4,) complexe, norme 1.0 PILE.)
    """
    # TODO : H d'ABORD, CNOT ENSUITE — l'ordre décide
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
s = np.sqrt(0.5)
C = cnot01()
e2, e3 = np.eye(4, dtype=complex)[2], np.eye(4, dtype=complex)[3]
print("CNOT01|10⟩ :", C @ e2, "   (attendu : e₃ — le contrôle q0 = 1, la "
      "cible q1 bascule 0→1)")
print("CNOT01|11⟩ :", C @ e3, "   (attendu : e₂ — le contrôle q0 = 1, la "
      "cible q1 bascule 1→0)")
print("CNOT01@CNOT01 = I :", np.array_equal(C @ C, np.eye(4)),
      "   (attendu : True — une permutation, exactement réversible)")
C10 = cnot10()
print("CNOT10|01⟩ :", C10 @ np.eye(4, dtype=complex)[1],
      "   (attendu : e₃ — rôles inversés : contrôle q1 = 1, cible q0 bascule)")
e00 = base(0, 0)
sep = porte_sur(e00, porte_H(), 0)
print("CNOT10 sur (H⊗I)|00⟩ :", np.array_equal(C10 @ sep, sep),
      "   (attendu : True — le contrôle q1 vaut 0 : RIEN ne bouge, le circuit "
      "est inopérant)")
b = bell()
print("bell() :", b, "   (attendu : [s, 0, 0, s] — Φ⁺)")
print("norme(bell()) :", np.linalg.norm(b),
      "   (attendu : 1.0 PILE)")
print("concurrence(bell()) :", intrication(b),
      "   (attendu : 1.0000000000000002 — intrication MAXIMALE)")
print("concurrence((H⊗I)|00⟩) :", intrication(sep),
      "   (attendu : 0.0 PILE — un état produit n'est PAS intriqué)")
print("marginales(bell()) :", marginales(b))
print("   (attendu : [0.5000000000000001, 0.5000000000000001] — 50/50 chacun)")
print("marginales((H⊗I)|00⟩) :", marginales(sep))
print("   (attendu : [0.5000000000000001, 1.0000000000000002] — q1 "
      "DÉTERMINISTE : les marginales seules ne disent pas l'intrication)")
unif = porte_sur(porte_sur(e00, porte_H(), 0), porte_H(), 1)
print("P(00)+P(11) de Bell :", probs4(b)[0] + probs4(b)[3],
      "vs uniforme :", probs4(unif)[0] + probs4(unif)[3])
print("   (attendu : 1.0000000000000002 vs 0.5000000000000002 — les "
      "CORRÉLATIONS distinguent, pas les marginales)")
psi_p = cnot01() @ porte_sur(porte_sur(e00, porte_X(), 1), porte_H(), 0)
print("Ψ⁺ :", psi_p, "   (attendu : [0, s, s, 0] — le deuxième état de Bell)")
print("concurrence(Ψ⁺) :", intrication(psi_p),
      "   (attendu : 1.0000000000000002)")
