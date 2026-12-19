import math
import numpy as np


def pas_diffusion(u, r):
    """À RECOPIER depuis le Chapitre 3 (LE MÊME schéma, bit-exact) :
    une itération du schéma explicite de la diffusion 1D (FTCS) :
    u_new[j] = u[j] + r·(u[j+1] − 2·u[j] + u[j−1]) pour les points intérieurs.
    Bords figés : u_new[0] = u[0] et u_new[-1] = u[-1]. Vectorisé — PAS de
    boucle sur j.
    Ici r = κ·Δt/dx² est le paramètre de stabilité dont la frontière (r ≤ 1/2)
    deviendra ANALYTIQUE à la leçon 3.
    (Résultat attendu : np.ndarray de la même longueur que u.)
    """
    # TODO : copier u, puis mettre à jour u_new[1:-1] en un seul slicing
    ...


def evolue_diffusion(u0, r, n):
    """n applications successives de pas_diffusion : le schéma complet.
    (Résultat attendu : np.ndarray de la même longueur que u0 — l'état après
    n pas, bords toujours figés aux valeurs de u0.)
    """
    # TODO : u = copie de u0, puis boucle for _ in range(int(n))
    ...


def perte_bord(u, r):
    """La masse qui QUITTE la grille en un pas : ΔS = −r·(u[1] + u[-2]).
    Le stencil enlève r·u[1] au bord gauche (via le voisin du point 1) et
    r·u[-2] au bord droit — la chaleur sort par les seules cases qui touchent
    le cadre. Somme u AVANT le pas pour vérifier : S(u_nouveau) − S(u) ==
    −perte_bord(u, r) à l'epsilon machine près.
    (Résultat attendu : un float, positif si la grille contient de la chaleur.)
    """
    # TODO : une ligne — r * (u[1] + u[-2])
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
u0 = np.array([0.0, 1.0, 2.0, 1.0, 0.0])
print("un pas à r = 0.25 :", pas_diffusion(u0, 0.25),
      "   (attendu : [0.0 1.0 1.5 1.0 0.0] — le pic s'aplanit)")
NX = 48
r = 0.45
u = np.exp(-0.5 * ((np.arange(NX + 2) - 12.0) ** 2) / 9.0)
u[0] = 0.0
u[-1] = 0.0
S0 = float(np.sum(u))
u60 = evolue_diffusion(u, r, 60)
print("bosse décentrée x₀ = 12 : S0 =", S0, "  S60 =", float(np.sum(u60)))
print("   (attendu : S60/S0 ≈ 0.8687 — 13 % de la chaleur fuient par les bords)")
bilan = abs(float(np.sum(pas_diffusion(u, r))) - float(np.sum(u))
            + perte_bord(u, r))
print("bilan de masse : |ΔS + perte_bord| =", bilan,
      "   (attendu : ~1e-16 — la somme ne change QUE par les bords)")
