import numpy as np

# Défi « Le meilleur compromis » — approche de cos par sa série de Maclaurin
# -----------------------------------------------------------------------
# Grille et bornes IMPOSÉES (ne pas modifier) :
xs = np.linspace(-3.0, 3.0, 61)
n_max = 40

# 1) Construis la matrice des sommes partielles de cos :
#    lignes = ordres n = 0..40 (chaque ligne cumule tous les termes de
#    degré ≤ n), colonnes = points du tableau xs.
#    Pour cos, seuls les termes PAIRS existent :
#    cos x = 1 − x²/2! + x⁴/4! − x⁶/6! + …  (coefficient (−1)^j / (2j)!).
#    Astuce (leçon 5) : termes = xs[None, :] ** ks[:, None] * c[:, None]
#    puis P = np.cumsum(termes, axis=0).

# 2) Erreur maximale par ordre :
#    E = ...   # tableau (41,) : max sur les points de |P(n) − cos(x)|

# 3) n_min : premier ordre où E(n) < 1e-4
# 4) n_etoile : ordre où E(n) est minimale ; erreur_min = E(n_etoile)

meilleur = {
    "n_min": None,       # int
    "n_etoile": None,    # int
    "erreur_min": None,  # float
}

print(meilleur)
