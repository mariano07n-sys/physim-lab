import math
import numpy as np


def pas_diffusion(u, r):
    """À RECOPIER depuis le Chapitre 3 (inchangé) : le pas FTCS de la chaleur.
    La zone de tests locale s'en servira pour le CONTRASTE : la même bosse
    confiée à la chaleur s'APLANIT, confiée à l'onde se TRANSLATE."""
    ...


def pas_onde(u_avant, u_actuel, C):
    """Un pas du sauteur (leapfrog) de l'équation d'onde :
    u_new[j] = 2·u_actuel[j] − u_avant[j]
               + C²·(u_actuel[j−1] − 2·u_actuel[j] + u_actuel[j+1])
    pour les points intérieurs ; les bords de u_actuel sont RECOPIÉS (bords
    fixes). C = c·Δt/dx est le nombre de Courant — C ≤ 1 pour la stabilité
    (leçon 3 : rho_onde), C = 1 donne la translation EXACTE.
    (Résultat attendu : np.ndarray de la même longueur que u_actuel.)
    """
    # TODO : s = copie de u_actuel, puis s[1:-1] = 2·u_actuel[1:-1] − u_avant[1:-1]
    #        + C**2·(u_actuel[:-2] − 2·u_actuel[1:-1] + u_actuel[2:])
    ...


def rho_onde(C, beta):
    """La racine de von Neumann du sauteur : le module du facteur
    d'amplification sur le mode de nombre d'onde β.
    a = 2 − 4·C²·sin²(β/2) ; si |a| ≤ 2 (c'est-à-dire C ≤ 1) : rho = 1 EXACT ;
    sinon rho = |a|/2 + sqrt(a²/4 − 1) > 1 : le mode grossit à chaque pas.
    (Résultat attendu : un float, ≥ 1.)
    """
    # TODO : branche sur |a| ≤ 2 — la frontière C ≤ 1 rend rho = 1 PILE
    ...


def energie_onde(u_avant, u_actuel, dx, dt, C):
    """FOURNIE — la forme DÉCALÉE de l'énergie du sauteur (copiez-la telle
    quelle, ne la réécrivez pas) :
    E = (dx/(2·Δt²))·[ Σ(Δ_t u)² + C²·Σ(Δ_x u^{n+1} · Δ_x u^n) ]
    La cinétique est prise sur le couple (n, n+1), la potentielle est le
    PRODUIT des différences spatiales des DEUX niveaux — c'est CETTE forme
    qui est conservée exactement (la forme « moyenne » dérive : le test le
    prouve)."""
    v = (np.asarray(u_actuel, dtype=float) - np.asarray(u_avant, dtype=float)) / dt
    cin = 0.5 * dx * float(np.sum(v * v))
    pot = (C * C * dx / (2.0 * dt * dt)) * float(
        np.sum(np.diff(u_actuel) * np.diff(u_avant)))
    return cin + pot


# Zone de tests locale : tu peux modifier et exécuter librement
pulse = np.array([0.0, 0.0, 1.0, 0.0, 0.0])
print("pulse scindé :", pas_onde(pulse, pulse, 1.0),
      "   (attendu : [0. 1. −1. 1. 0.] — le pic se scinde en +1/−1)")
NX = 48
g = np.exp(-0.5 * ((np.arange(NX + 2) - 24.5) ** 2) / 9.0)
g[0] = 0.0
g[-1] = 0.0
dx = 1.0 / (NX + 1.0)
u_av = g.copy()
u_ac = np.zeros_like(g)
u_ac[1:-1] = g[:-2]                     # u¹ = u⁰ décalée d'UNE case
for _ in range(9):                      # 9 pas : le couple (u⁰, u¹) → u¹⁰
    u_av, u_ac = u_ac, pas_onde(u_av, u_ac, 1.0)
print("translation C = 1 : u¹⁰[34] =", u_ac[34],
      "  vs g[24] =", g[24], "   (attendu : identiques au bit)")
ua, ub = g.copy(), g.copy()
for _ in range(100):
    ua, ub = ub, pas_onde(ua, ub, 1.05)
print("explosion C = 1.05 : max|u| après 100 pas =", float(np.abs(ub).max()),
      "   (attendu : ~1e10 — C > 1 détruit tout)")
