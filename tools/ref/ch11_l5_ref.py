# Référence Ch.11/L5 — solution parfaite
import numpy as np


def norme(psi):
    """La norme du vecteur d'état : sqrt(re² + im²) PAR COMPOSANTE."""
    return float(np.sqrt(psi[0].real ** 2 + psi[0].imag ** 2
                         + psi[1].real ** 2 + psi[1].imag ** 2))


def porte_X():
    """La porte de Pauli X : elle renverse le qubit (X|0⟩ = |1⟩)."""
    return np.array([[0, 1], [1, 0]], dtype=complex)


def porte_Z():
    """La porte de Pauli Z : diag(1, −1) — une PHASE de signe."""
    return np.array([[1, 0], [0, -1]], dtype=complex)


def porte_H():
    """La Hadamard : H = [[s, s], [s, −s]], s = np.sqrt(0.5)."""
    s = np.sqrt(0.5)
    return np.array([[s, s], [s, -s]], dtype=complex)


def probs(psi):
    """La règle de Born : P(k) = |amp_k|² = re_k² + im_k²."""
    return np.array([psi[0].real ** 2 + psi[0].imag ** 2,
                     psi[1].real ** 2 + psi[1].imag ** 2])


def porte_S():
    """La porte S : diag(1, i) — la PHASE de quart de tour."""
    return np.array([[1, 0], [0, 1j]], dtype=complex)


def porte_Y():
    """La porte de Pauli Y : [[0, −i], [i, 0]]."""
    return np.array([[0, -1j], [1j, 0]], dtype=complex)


def base(a, b):
    """Le vecteur de base |ab⟩ = e_{2a+b} — q0 = bit FORT."""
    v = np.zeros(4, dtype=complex)
    v[2 * a + b] = 1.0
    return v


def kron(A, B):
    """Le produit de Kronecker."""
    return np.kron(A, B)


def porte_sur(psi, g, q):
    """La porte g posée sur le fil q : kron(g, I) sur q0, kron(I, g) sur q1."""
    I2 = np.eye(2, dtype=complex)
    full = np.kron(g, I2) if q == 0 else np.kron(I2, g)
    return full @ psi


def probs4(psi):
    """La règle de Born sur les QUATRE amplitudes d'un état à 2 qubits."""
    return np.array([psi[i].real ** 2 + psi[i].imag ** 2 for i in range(4)])


def marginales(psi):
    """Les probabilités de chaque qubit ISOLÉ : P(q0=0) = p0+p1, P(q1=0) = p0+p2."""
    p = probs4(psi)
    return np.array([p[0] + p[1], p[0] + p[2]])


def cnot01():
    """La CNOT contrôle q0 → cible q1 : SI q0 vaut 1, q1 bascule —
    permutation qui échange e₂ ↔ e₃ (|10⟩ ↔ |11⟩)."""
    C = np.zeros((4, 4), dtype=complex)
    C[0, 0] = C[1, 1] = C[2, 3] = C[3, 2] = 1.0
    return C


def cnot10():
    """La CNOT contrôle q1 → cible q0 : permutation qui échange e₁ ↔ e₃
    (|01⟩ ↔ |11⟩) — ATTENTION au sens : le PREMIER chiffre est le CONTRÔLE."""
    C = np.zeros((4, 4), dtype=complex)
    C[0, 0] = C[2, 2] = C[1, 3] = C[3, 1] = 1.0
    return C


def intrication(psi):
    """La CONCURRENCE : 2·|c00·c11 − c01·c10| — 1.0 pour un état de Bell
    (intrication maximale), 0.0 pour un état produit (séparable)."""
    return 2.0 * abs(psi[0] * psi[3] - psi[1] * psi[2])


def bell():
    """L'état de Bell Φ⁺ : H sur q0 puis CNOT(0→1) depuis |00⟩
    → (s, 0, 0, s) : les deux bits sont TOUJOURS d'accord."""
    return cnot01() @ porte_sur(base(0, 0), porte_H(), 0)


# AUCUNE branche aléatoire : tout est déterministe
