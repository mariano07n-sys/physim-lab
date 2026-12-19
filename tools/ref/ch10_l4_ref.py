# Référence Ch.10/L4 — solution parfaite
import numpy as np


def paquet_gaussien(x0, sigma0, p0, dx, N):
    """À RECOPIER depuis la leçon 1 (inchangé)."""
    i = np.arange(N)
    x = i * dx
    g = np.exp(-((x - x0) ** 2) / (2.0 * sigma0 ** 2)) * np.exp(1j * p0 * x)
    psi = g.copy()
    psi[0] = 0.0
    psi[-1] = 0.0
    psi = psi / np.sqrt(np.sum(np.abs(psi) ** 2) * dx)
    return psi


def norme(psi, dx):
    """À RECOPIER depuis la leçon 1 (inchangé)."""
    return float(np.sqrt(np.sum(np.abs(psi) ** 2) * dx))


def hamiltonien(V, dx):
    """À RECOPIER depuis la leçon 2 (inchangé)."""
    N = V.shape[0]
    a = 1.0 / (2.0 * dx * dx)
    H = np.zeros((N, N), dtype=float)
    H += np.diag(2.0 * a + V)
    H += np.diag(np.full(N - 1, -a), 1)
    H += np.diag(np.full(N - 1, -a), -1)
    return H


def euler_pas(psi, H, dt):
    """FOURNIE — Euler explicite, la démonstration du MAL : la norme grossit
    de sqrt(1 + E²·Δt²) par mode, à chaque pas."""
    return psi - 1j * dt * (H @ psi)


def cn_coeffs(V, dx, dt):
    """Les coefficients tridiagonaux de Crank-Nicolson :
    A = I + i·Δt·H/2 (diag diag_c, hors-diagonales off_c des DEUX côtés)."""
    N = V.shape[0]
    a = 1.0 / (2.0 * dx * dx)
    diag_c = 1.0 + 1j * dt * (2.0 * a + V) / 2.0
    off_c = (-1j * dt * a / 2.0) * np.ones(N - 1, dtype=complex)
    return diag_c, off_c


def pas_cn(psi, diag_c, off_c):
    """Un pas de Crank-Nicolson par l'algorithme de Thomas.
    A = diag(diag_c) + diag(off_c, +1) + diag(off_c, −1) : H réelle
    symétrique → A est complexe SYMÉTRIQUE, la sous-diagonale EST off_c
    (pas off_c.conj()). B = diag(conj(diag_c)) ± (−off_c) : rhs = B·ψ.
    """
    N = diag_c.shape[0]
    sub = off_c
    # rhs = B @ psi, B = diag(conj(diag_c)) + diag(−off_c, ±1)
    rhs = np.zeros(N, dtype=complex)
    rhs += diag_c.conj() * psi
    rhs[:-1] += (-off_c) * psi[1:]
    rhs[1:] += (-off_c) * psi[:-1]
    # élimination en avant (coefficients c', d')
    cp = np.zeros(N - 1, dtype=complex)
    dp = np.zeros(N, dtype=complex)
    denom = diag_c[0]
    cp[0] = off_c[0] / denom
    dp[0] = rhs[0] / denom
    for k in range(1, N):
        denom = diag_c[k] - sub[k - 1] * cp[k - 1]
        if k < N - 1:
            cp[k] = off_c[k] / denom
        dp[k] = (rhs[k] - sub[k - 1] * dp[k - 1]) / denom
    # substitution en arrière
    sol = np.zeros(N, dtype=complex)
    sol[-1] = dp[-1]
    for k in range(N - 2, -1, -1):
        sol[k] = dp[k] - cp[k] * sol[k + 1]
    return sol


# AUCUNE branche aléatoire : tout est déterministe
