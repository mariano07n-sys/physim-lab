# Référence Ch.11/defi — solution parfaite : le diagnostic de circuit complet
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
    """La règle de Born sur un qubit : re² + im²."""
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
    """La règle de Born sur les QUATRE amplitudes."""
    return np.array([psi[i].real ** 2 + psi[i].imag ** 2 for i in range(4)])


def marginales(psi):
    """Les probabilités de chaque qubit ISOLÉ."""
    p = probs4(psi)
    return np.array([p[0] + p[1], p[0] + p[2]])


def cnot01():
    """CNOT contrôle q0 → cible q1 : échange e₂ ↔ e₃."""
    C = np.zeros((4, 4), dtype=complex)
    C[0, 0] = C[1, 1] = C[2, 3] = C[3, 2] = 1.0
    return C


def cnot10():
    """CNOT contrôle q1 → cible q0 : échange e₁ ↔ e₃."""
    C = np.zeros((4, 4), dtype=complex)
    C[0, 0] = C[2, 2] = C[1, 3] = C[3, 1] = 1.0
    return C


def intrication(psi):
    """La CONCURRENCE : 2·|c00·c11 − c01·c10|."""
    return 2.0 * abs(psi[0] * psi[3] - psi[1] * psi[2])


def bell():
    """L'état de Bell Φ⁺ = (s, 0, 0, s)."""
    return cnot01() @ porte_sur(base(0, 0), porte_H(), 0)


def porte_sd():
    """L'adjointe de S : diag(1, −i) — l'annulation de la phase de quart."""
    return np.array([[1, 0], [0, -1j]], dtype=complex)


def applique(ops, psi):
    """Applique la séquence ops (["H:0", "C:0>1", …]) à l'état psi."""
    for op in ops:
        if op.startswith("C:"):
            c, t = int(op[2]), int(op[4])
            mat = cnot01() if (c, t) == (0, 1) else cnot10()
            psi = mat @ psi
        elif op.startswith("Sd:"):
            psi = porte_sur(psi, porte_sd(), int(op[3]))
        else:
            g = {"X": porte_X(), "Z": porte_Z(), "H": porte_H(),
                 "Y": porte_Y(), "S": porte_S()}[op[0]]
            psi = porte_sur(psi, g, int(op[2]))
    return psi


def diagnostic_circuit(ops):
    """Le RAPPORT complet du circuit : on applique la séquence depuis
    |00⟩ et on rapporte l'état, la norme, les probabilités, les
    marginales, la concurrence (+ verdict), la preuve d'UNITARITÉ
    (U construit PAR COLONNES, max|UU† − I| ≤ 1e-12), la preuve de
    RÉVERSIBILITÉ (circuit inversé, portes adjointes : S → S†, les
    autres sont auto-adjointes), l'écart à Bell et le nombre de portes.
    """
    ops = list(ops)
    etat = applique(ops, base(0, 0))
    p = probs4(etat)
    marg = marginales(etat)
    conc = intrication(etat)
    # U par COLONNES : le circuit appliqué à chaque vecteur de base
    cols = [applique(ops, base(a, b)) for a in (0, 1) for b in (0, 1)]
    U = np.array(cols).T
    udu = U @ U.conj().T
    ecart_unitaire = float(np.abs(udu - np.eye(4)).max())
    # le RETOUR : circuit inversé, portes adjointes (S† = diag(1, −i))
    back = []
    for op in reversed(ops):
        if op.startswith("C:"):
            back.append(op)
        elif op[0] == "S":
            back.append("Sd:" + op[2])
        else:
            back.append(op)
    psi_r = applique(back, etat)
    retour = float(np.abs(psi_r - base(0, 0)).max())
    ecart_bell = float(np.abs(etat - bell()).max())
    return {
        "etat": etat,
        "norme": float(np.linalg.norm(etat)),
        "probs": p,
        "marginales": marg,
        "concurrence": float(conc),
        "intriquee": bool(conc > 1e-12),
        "unitaire": bool(ecart_unitaire <= 1e-12),
        "retour": retour,
        "ecart_bell": ecart_bell,
        "nb_portes": len(ops),
    }


# AUCUNE branche aléatoire : tout est déterministe
