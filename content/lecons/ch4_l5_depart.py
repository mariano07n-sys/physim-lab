import numpy as np

def matrice_laplacien(J):
    """Recopie ta leçon 5 du Chapitre 3 : tridiag(1, −2, 1) de taille J×J
    (couples d'indices idx, idx+1)."""
    ...

def pas_diffusion(u, r):
    """Recopie ta leçon 4 du Chapitre 3 : un pas vectorisé du schéma explicite
    (bords figés, cœur u[j] + r·(u[j+1] − 2u[j] + u[j−1]))."""
    ...

def pas_matrice(u, r):
    """Un pas PAR PRODUIT MATRICE-VECTEUR : v[1:-1] = (I + rA) @ u[1:-1],
    bords figés. J = u.size − 2 points intérieurs ; une opération C par pas.
    Précision : la forme (I + rA) suppose des bords figés À ZÉRO (Dirichlet
    homogène, le cas de la bosse sin²) — la suite compare au pas vectorisé."""
    # TODO : G = np.eye(J) + r * matrice_laplacien(J) ; v = u.copy() ; v[1:-1] = G @ u[1:-1]
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
bosse = np.sin(np.pi * np.linspace(0.0, 1.0, 61)) ** 2
r = 0.35
print("écart pas_matrice vs pas_diffusion :",
      np.abs(pas_matrice(bosse, r) - pas_diffusion(bosse, r)).max(), "  (attendu : ~1e-15)")
