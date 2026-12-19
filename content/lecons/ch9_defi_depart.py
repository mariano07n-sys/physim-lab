import math
import numpy as np

# Constantes IMPOSÉES du défi — grille commune aux deux schémas
R_DEFI = 0.45
C_DEFI = 0.9
N_PAS_DEFI = 200
NX_DEFI = 48
SIGMA_DEFI = 3.0


def pas_diffusion(u, r):
    """À RECOPIER depuis le Chapitre 3 (inchangé) : le pas FTCS de la
    chaleur, bords figés."""
    ...


def pas_onde(u_avant, u_actuel, C):
    """À RECOPIER depuis la leçon 4 (inchangé) : le sauteur de l'équation
    d'onde, bords de u_actuel recopiés."""
    ...


def rho_onde(C, beta):
    """À RECOPIER depuis la leçon 4 (inchangé) : la racine de von Neumann du
    sauteur (1.0 si |a| ≤ 2, sinon |a|/2 + sqrt(a²/4 − 1))."""
    ...


def energie_onde(u_avant, u_actuel, dx, dt, C):
    """À RECOPIER depuis la leçon 4 (fournée là-bas, inchangée) : la forme
    DÉCALÉE de l'énergie du sauteur."""
    ...


def diagnostic_cfl(r=R_DEFI, C=C_DEFI, n_pas=N_PAS_DEFI):
    """Le RAPPORT DE DIAGNOSTIC complet : les DEUX schémas en un seul appel,
    sur la MÊME grille et la MÊME condition initiale.
    Grille : NX_DEFI + 2 = 50 points, dx = 1/(NX_DEFI + 1), bosse
    exp(−0.5·(i − (NX_DEFI+1)/2)²/SIGMA_DEFI²) avec les bords nuls.
    Renvoie le dictionnaire de DIX clés :
        "r", "C", "n_pas"   : écho des paramètres demandés
        "g_pire_chaleur"    : max_k |1 − 4·r·sin²(kπ/(NX+1))| sur k = 1..NX
        "g_pire_onde"       : max_k rho_onde(C, kπ/(NX+1)) sur k = 1..NX
        "amplitude_chaleur" : max|u_chaleur_fin| / max|u₀|
        "amplitude_onde"    : max|u_onde_fin| / max|u₀|
        "energie_onde"      : E_fin / E₀ (ta energie_onde, forme décalée)
        "verdict_chaleur"   : "stable" si r ≤ 0.5 sinon "instable"
        "verdict_onde"      : "stable" si C ≤ 1.0 sinon "instable"
    (Résultat attendu : dict de 10 clés, verdicts = chaînes exactes.)
    """
    # TODO : la bosse, les deux évolutions (n_pas pas chacune), les deux
    #        g_pire sur la plage k = 1..NX, les amplitudes, l'énergie, les
    #        deux verdicts — dix clés, aucune improvisation
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
res = diagnostic_cfl()
print("verdicts :", res["verdict_chaleur"], "/", res["verdict_onde"],
      "   (attendu : stable / stable — r = 0.45 ≤ 1/2, C = 0.9 ≤ 1)")
print("amplitudes :", res["amplitude_chaleur"], "/", res["amplitude_onde"],
      "   (attendu : 0.2201… aplanie, 0.5020… translatée, pic à l'index 41)")
print("énergie de l'onde E/E₀ :", res["energie_onde"],
      "   (attendu : 1.0000000000000009 — l'invariant du sauteur)")
res_m = diagnostic_cfl(C=1.05)
print("miroir C = 1.05 : onde", res_m["verdict_onde"],
      "amplitude", res_m["amplitude_onde"])
print("   (attendu : instable, ~1.5e+37) — la chaleur, elle, n'a RIEN vu")
