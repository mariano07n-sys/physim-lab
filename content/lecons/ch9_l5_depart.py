import math
import numpy as np


def pas_diffusion(u, r):
    """À RECOPIER depuis le Chapitre 3 (inchangé) : le pas FTCS de la chaleur
    1D — pour le CONTRASTE 1D/2D dans la zone de tests locale."""
    ...


def laplacien_2d(u, dx, dy):
    """Le laplacien discret en CROIX (stencil à 5 points) :
    w[i,j] = (u[i−1,j] + u[i+1,j])/dx² + (u[i,j−1] + u[i,j+1])/dy²
             − 2·(1/dx² + 1/dy²)·u[i,j]
    pour l'intérieur ; le CADRE (lignes et colonnes de bord) est RECOPIÉ —
    le stencil n'a pas de voisin au-dehors, exactement comme en 1D.
    Vectorisé : slicing 2D, AUCUNE boucle sur i/j.
    (Résultat attendu : np.ndarray 2D de la même forme que u.)
    """
    # TODO : w = copie de u, puis w[1:-1, 1:-1] = la croix en un seul slicing
    ...


def pas_chaleur_2d(u, rx, ry):
    """Un pas FTCS 2D : u_new[i,j] = u[i,j] + rx·(laplacien en X)
    + ry·(laplacien en Y) pour l'intérieur, bords recopiés.
    rx = κΔt/dx², ry = κΔt/dy² — la condition 2D est rx + ry ≤ 1/2 (PLUS DURE
    que la 1D : chaque direction ne peut plus avoir son r ≤ 1/2 indépendant).
    (Résultat attendu : np.ndarray 2D de la même forme que u.)
    """
    # TODO : s = copie de u, puis s[1:-1, 1:-1] = u + rx·(diff X) + ry·(diff Y)
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
u4 = np.array([[0.0, 0.0, 0.0, 0.0],
               [0.0, 1.0, 2.0, 0.0],
               [0.0, 3.0, 4.0, 0.0],
               [0.0, 0.0, 0.0, 0.0]])
print("laplacien à la main :", laplacien_2d(u4, 0.5, 0.5)[1:-1, 1:-1].ravel())
print("   (attendu : [4. −12. −28. −44.] — la croix, cadre recopié)")
N = 46
g = np.exp(-0.5 * (((np.arange(N + 2)[:, None] - 23.5) ** 2
                    + (np.arange(N + 2)[None, :] - 23.5) ** 2) / 9.0))
g[0, :] = 0.0
g[-1, :] = 0.0
g[:, 0] = 0.0
g[:, -1] = 0.0
u = g.copy()
for _ in range(200):
    u = pas_chaleur_2d(u, 0.25, 0.25)
print("marginal rx = ry = 0.25 : max|u| =", float(np.abs(u).max()),
      "   (attendu : ~0.08 — s'APLANIT)")
u = g.copy()
for _ in range(200):
    u = pas_chaleur_2d(u, 0.3, 0.3)
print("instable rx = ry = 0.3 : max|u| =", float(np.abs(u).max()),
      "   (attendu : ~1e10 — EXPLOSE : rx + ry ≤ 1/2)")
