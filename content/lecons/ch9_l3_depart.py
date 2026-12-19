import math
import numpy as np


def mode_sin(k, N):
    """À RECOPIER depuis la leçon 1 (inchangé) : sin(k·π·i/(N+1)), i = 0..N+1 —
    tableau de N+2 valeurs, bords nuls."""
    ...


def pas_diffusion(u, r):
    """À RECOPIER depuis le Chapitre 3 / la leçon 2 (inchangé) : le pas FTCS
    u_new[j] = u[j] + r·(u[j−1] − 2·u[j] + u[j+1]), bords figés."""
    ...


def facteur_amplification(r, beta):
    """Le facteur d'amplification de von Neumann du schéma FTCS :
    G(r, β) = 1 − 4·r·sin²(β/2), avec β = k·π/(N+1) le nombre d'onde du mode k.
    Chaque pas MULTIPLIE le mode k par G : la stabilité de TOUTE la solution
    se réduit à |G| ≤ 1 pour tout β — la frontière r ≤ 1/2 devient un théorème.
    (Résultat attendu : un float.)
    """
    # TODO : 1.0 − 4.0 * r * sin(beta / 2.0)**2  — le facteur 4 est STRUCTURANT
    ...


def croissance_mode(k, r, n, N):
    """L'amplitude RELATIVE du mode k après n pas du schéma, MESURÉE :
    max|u_n| / max|u_0| où u_0 = mode_sin(k, N) et u_n = n pas_diffusion.
    La théorie prédit |G|ⁿ — le test compare ta mesure à la prédiction :
    si les deux coïncident, von Neumann a raison (et il a toujours raison).
    (Résultat attendu : un float, 1.0 au départ.)
    """
    # TODO : u = mode_sin(k, N) copié, boucle n pas, rend max|u| / max|u0|
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
for rr, bb, nom in ((0.25, math.pi, "π"), (0.5, math.pi, "π"),
                    (0.45, math.pi / 3.0, "π/3")):
    print("G(%s, %s) = %s" % (rr, nom, facteur_amplification(rr, bb)))
print("   (attendu : 0.0, −1.0, 0.55 — la formule tient au bit)")
m = croissance_mode(48, 0.51, 50, 48)
g = facteur_amplification(0.51, math.pi * 48.0 / 49.0)
print("croissance du mode 48 à r = 0.51 :", m, "  vs |G|^50 =", abs(g) ** 50)
print("   (attendu : ~6.42 les deux — r = 0.51 EXPLOSE, von Neumann l'avait dit)")
rstar = 1.0 / (2.0 * math.sin(math.pi * 41.0 / 84.0) ** 2)
print("frontière discrète à J = 41 : r* =", rstar,
      "   (attendu : 0.5007000… ≈ 0.5007 — la bisection du Ch. 3 s'explique)")
