import numpy as np

def matrice_laplacien(J):
    """A = tridiagonal (J×J) : −2 sur la diagonale, +1 sur les deux sur-diagonales."""
    # TODO : np.eye(J)·(−2), puis +1 sur les sur/sous-diagonales via des couples
    # d'indices (idx = np.arange(J−1) ; A[idx, idx+1] += 1 ; A[idx+1, idx] += 1)
    ...

def rayon_amplification(r, J=41):
    """Rayon spectral du pas : max |eigvals(I + r·A)|."""
    ...

def est_stable(r, J=41, tol=1e-9):
    """True si rayon_amplification(r, J) ≤ 1 + tol."""
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
for r in (0.25, 0.5, 0.6, 0.9):
    print(f"r = {r} → rayon = {rayon_amplification(r):.6f}  (stable : {est_stable(r)})")
