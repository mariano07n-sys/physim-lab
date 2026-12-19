import math
import numpy as np


def mode_sin(k, N):
    """Le mode k de la grille à N points intérieurs (bords de Dirichlet fixes) :
    sin(k·π·i/(N+1)) aux indices i = 0..N+1 — un tableau de N+2 valeurs dont
    les DEUX bords (i = 0 et i = N+1) sont nuls PAR CONSTRUCTION : sin(0) = 0
    et sin(k·π) = 0. Ce sont les modes propres naturels de la chaleur sur une
    tige aux extrémités figées (la leçon les rendra vecteurs propres du d²).
    (Résultat attendu : np.ndarray de longueur N + 2.)
    """
    # TODO : i = np.arange(N + 2), puis np.sin(np.pi * k * i / (N + 1.0))
    ...


def d2_centre(u, dx):
    """La différence seconde centrée : d[j] = (u[j-1] − 2·u[j] + u[j+1]) / dx².
    Les BORDS sont RECOPIÉS : le stencil n'a pas de voisin au-dehors, donc
    d[0] = u[0] et d[-1] = u[-1] — copie d'abord, ne mets à jour que d[1:-1].
    C'est la seule brique d'espace dont le chapitre aura besoin (1D et, en
    croix, 2D).
    (Résultat attendu : np.ndarray de la même longueur que u.)
    """
    # TODO : copier u, puis d[1:-1] = (u[:-2] − 2·u[1:-1] + u[2:]) / dx**2
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
p = mode_sin(1, 8)
print("mode 1, N = 8 :", p)
print("   (attendu : 10 valeurs, bords nuls, [4] = [5] = 0.984807753012208)")
print("somme des carrés :", float(np.sum(p ** 2)), "   (attendu : 4.5 = (N+1)/2)")
print("d2 à la main :", d2_centre(np.array([1.0, 4.0, 9.0, 4.0, 1.0]), 0.1))
print("   (attendu : [1.0, 200, -1000, 200, 1.0] — les bords 1.0 sont RECOPIÉS)")
dx = 0.05
lamb4 = -(4.0 / dx ** 2) * np.sin(np.pi * 4.0 / (2.0 * 9.0)) ** 2
p4 = mode_sin(4, 8)
ecart = float(np.abs(d2_centre(p4, dx) - lamb4 * p4).max())
print("mode propre k = 4 : max|d2(p) − λ·p| =", ecart,
      "   (attendu : ~1e-13, λ = −661.081… — le mode EST un vecteur propre)")
