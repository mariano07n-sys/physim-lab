import numpy as np


def paquet_gaussien(x0, sigma0, p0, dx, N):
    """À RECOPIER depuis la leçon 1 (inchangé)."""
    ...


def norme(psi, dx):
    """À RECOPIER depuis la leçon 1 (inchangé)."""
    ...


def hamiltonien(V, dx):
    """À RECOPIER depuis la leçon 2 (inchangé)."""
    ...


def euler_pas(psi, H, dt):
    """FOURNIE — Euler explicite ψ ← ψ − i·Δt·H·ψ, la démonstration du MAL :
    chaque mode propre est amplifié par |1 − i·E_n·Δt| = sqrt(1 + E²·Δt²) > 1
    POUR TOUT Δt > 0 — la norme grossit sans limite. Copiez-la telle quelle,
    ne la réécrivez pas : elle sert AU CONTRASTE avec Crank-Nicolson."""
    return psi - 1j * dt * (H @ psi)


def cn_coeffs(V, dx, dt):
    """Les coefficients tridiagonaux de Crank-Nicolson (A = I + i·Δt·H/2) :
        a = 1.0 / (2.0 * dx * dx)
        diag_c = 1.0 + 1j * dt * (2.0 * a + V) / 2.0     (N valeurs)
        off_c = (-1j * dt * a / 2.0) * np.ones(N - 1, dtype=complex)
    Le facteur DEMI (le /2) est LE facteur de Crank-Nicolson : sans lui, tu
    résous un AUTRE système (et l'état dérive).
    (Résultat attendu : le couple (diag_c, off_c), complexes.)
    """
    # TODO : a, diag_c, off_c — ATTENTION aux /2.0 des DEUX coefficients
    ...


def pas_cn(psi, diag_c, off_c):
    """Un pas de Crank-Nicolson résolu par l'algorithme de Thomas.
    A = diag(diag_c) + diag(off_c, +1) + diag(off_c, −1) : H réelle
    symétrique → A est complexe SYMÉTRIQUE (sous-diagonale = off_c, PAS
    off_c.conj()). B = diag(conj(diag_c)) ± (−off_c), rhs = B·ψ :
        rhs = diag_c.conj() * psi ; rhs[:-1] += (−off_c) * psi[1:]
        rhs[1:] += (−off_c) * psi[:-1]
    Puis Thomas (élimination en avant, substitution en arrière) :
        cp[0] = off_c[0]/diag_c[0], dp[0] = rhs[0]/diag_c[0]
        denom = diag_c[k] − off_c·cp[k−1] ; cp[k] = off_c/denom
        dp[k] = (rhs[k] − off_c·dp[k−1])/denom
        sol[-1] = dp[-1] ; sol[k] = dp[k] − cp[k]·sol[k+1]
    (Résultat attendu : np.ndarray complexe — le ψ au temps suivant.)
    """
    # TODO : rhs (B·ψ), puis les deux balayages de Thomas
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
V = np.zeros(100)
V[60:65] = 1.0
dx, dt = 0.2, 0.002
H = hamiltonien(V, dx)
diag_c, off_c = cn_coeffs(V, dx, dt)
A = np.diag(diag_c) + np.diag(off_c, 1) + np.diag(off_c, -1)
B = np.diag(diag_c.conj()) + np.diag(-off_c, 1) + np.diag(-off_c, -1)
psi0 = paquet_gaussien(4.0, 0.8, 1.0, dx, 100)
un = pas_cn(psi0, diag_c, off_c)
ref = np.linalg.solve(A, B @ psi0)
print("un pas vs np.linalg.solve : max|Δψ| =", float(np.abs(un - ref).max()),
      "   (attendu : ~1e-16 — le Thomas résout le MÊME système)")
psi_t = psi0.copy()
for _ in range(200):
    psi_t = pas_cn(psi_t, diag_c, off_c)
print("200 pas : norme =", norme(psi_t, dx),
      "   (attendu : 1.0 à ~1e-13 près — CN est UNITAIRE par construction)")
psi_e = psi0.copy()
for _ in range(300):
    psi_e = euler_pas(psi_e, H, 0.05)
print("Euler explicite, 300 pas à Δt = 0.05 : norme =", norme(psi_e, dx))
print("   (attendu : ~1e+121 — l'explosion ; CN, même Δt, 400 pas : reste 1)")
