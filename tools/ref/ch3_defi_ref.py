# Référence Ch.3/défi « La frontière CFL » — solution parfaite
import numpy as np


def pas_diffusion(u, r):
    u_new = np.array(u, dtype=float, copy=True)
    u_new[1:-1] = u_new[1:-1] + r * (u[2:] - 2.0 * u[1:-1] + u[:-2])
    return u_new


def matrice_laplacien(J):
    A = np.eye(J) * (-2.0)
    idx = np.arange(J - 1)
    A[idx, idx + 1] += 1.0     # sur-diagonale (couples (i, i+1))
    A[idx + 1, idx] += 1.0     # sous-diagonale (couples (i+1, i))
    return A


def rayon_amplification(r, J=41):
    G = np.eye(J) + r * matrice_laplacien(J)
    return float(np.abs(np.linalg.eigvals(G)).max())


def est_stable(r, J=41, tol=1e-9):
    return bool(rayon_amplification(r, J) <= 1.0 + tol)


lo, hi = 0.2, 0.9
TOL_BISECTION = 1e-4
while hi - lo > TOL_BISECTION:
    mid = 0.5 * (lo + hi)
    if est_stable(mid):
        lo = mid
    else:
        hi = mid
r_crit = 0.5 * (lo + hi)
rayon_a_crit = rayon_amplification(r_crit)

cfl = {"r_crit": r_crit, "rayon_a_crit": rayon_a_crit}
