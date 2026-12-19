import numpy as np

# Défi « La frontière CFL » — trouve numériquement la limite de stabilité
# ---------------------------------------------------------------------------
# La bisection est IMPOSÉE :
#   lo = 0.2   (côté stable)   ·   hi = 0.9   (côté instable)   ·   tolérance 1e-4
# → Tant que (hi − lo) > 1e-4 : mid = (lo + hi) / 2 ;
#   si est_stable(mid) : lo = mid ; sinon : hi = mid.
#   À la fin : r_crit = (lo + hi) / 2.
#
# Recopie ici tes fonctions des leçons 4 et 5 :
#   pas_diffusion(u, r)                ← leçon 4 (pour les contrôles empiriques)
#   matrice_laplacien(J)               ← leçon 5
#   rayon_amplification(r, J=41)       ← leçon 5
#   est_stable(r, J=41, tol=1e-9)      ← leçon 5

# 1) bisection → r_crit
# 2) rayon_a_crit = rayon_amplification(r_crit)

cfl = {
    "r_crit": None,        # float : la frontière mesurée (≈ 0.5007)
    "rayon_a_crit": None,  # float : rayon_amplification(r_crit) (≈ 1)
}

print(cfl)
