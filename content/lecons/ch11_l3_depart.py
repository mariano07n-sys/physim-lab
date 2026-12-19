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
    """À RECOPIER depuis la leçon 2 (inchangé) : s = np.sqrt(0.5)."""
    ...


def probs(psi):
    """La règle de BORN : mesurer tire l'issue k avec la probabilité
    P(k) = |amp_k|² = re_k² + im_k² — la partie IMAGINAIRE pèse AUTANT
    que la partie réelle (|i|² = 0² + 1² = 1, PAS 0).
    Recette : np.array([psi[0].real ** 2 + psi[0].imag ** 2,
                        psi[1].real ** 2 + psi[1].imag ** 2])
    (ou (np.abs(psi) ** 2) : np.abs COMPLEXE est sqrt(re² + im²)).
    (Résultat attendu : np.ndarray (2,) réel, somme ≈ 1.)
    """
    # TODO : les deux carrés de modules — re² + im², JAMAIS re² seul
    ...


def porte_S():
    """La porte S : diag(1, i) — la PHASE de quart de tour.
    S|+⟩ = (s, i·s) : la phase i est TOTALEMENT invisible à la mesure
    directe (les probabilités ne bougent pas) — elle ne se voit que par
    INTERFÉRENCE (re-Hadamarder).
    (Résultat attendu : np.ndarray (2, 2) complexe.)
    """
    # TODO : np.array([[1, 0], [0, 1j]], dtype=complex)
    ...


def porte_Y():
    """La porte de Pauli Y : [[0, −i], [i, 0]] — Y|0⟩ = i|1⟩ :
    une amplitude IMAGINAIRE PURE dont la probabilité |i|² = 1.0 PILE.
    (Résultat attendu : np.ndarray (2, 2) complexe.)
    """
    # TODO : np.array([[0, -1j], [1j, 0]], dtype=complex) — attention
    #        aux SIGNES et au i : Y|0⟩ = i|1⟩, pas −i|1⟩
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
k0 = np.array([1.0, 0.0], dtype=complex)
plus = porte_H() @ k0
print("P(|+⟩) :", probs(plus),
      "   (attendu : [0.5000000000000001 0.5000000000000001] = s² chacun — "
      "la somme vaut 1.0000000000000002)")
zplus = porte_Z() @ plus
print("probs(Z|+⟩) == probs(|+⟩) :", np.array_equal(probs(zplus), probs(plus)),
      "   (attendu : True — le SIGNE est une phase, invisible à la mesure "
      "directe)")
splus = porte_S() @ plus
print("S|+⟩ :", splus, "   (attendu : [s, i·s] — composante imaginaire pure)")
print("probs(S|+⟩) == probs(|+⟩) :", np.array_equal(probs(splus), probs(plus)),
      "   (attendu : True — la phase i est invisible aussi)")
hzh = porte_H() @ porte_Z() @ porte_H() @ k0
print("HZH|0⟩ :", hzh, "   (attendu : [0, 1.0000000000000002] — "
      "DEUX amplitudes opposées s'annulent PILE, l'autre double)")
print("P(1) de HZH :", probs(hzh)[1],
      "   (attendu : 1.0000000000000004 — l'interférence DÉPASSE 1 d'un ulp)")
y0 = porte_Y() @ k0
print("Y|0⟩ :", y0, "   (attendu : [0, i] — amplitude imaginaire pure)")
print("P(1) de Y|0⟩ :", probs(y0)[1],
      "   (attendu : 1.0 PILE — |i|² = 0² + 1² = 1 : la partie IMAGINAIRE pèse)")
print("Y@Y = I :", np.array_equal(porte_Y() @ porte_Y(), np.eye(2)),
      "   (attendu : True)")
psic = np.array([0.6, 0.8j], dtype=complex)
print("probs((0.6, 0.8i)) :", probs(psic),
      "   (attendu : [0.36, 0.6400000000000001] — 0.8² : un ulp au-dessus de "
      "0.64, et la somme tombe PILE sur 1.0)")
