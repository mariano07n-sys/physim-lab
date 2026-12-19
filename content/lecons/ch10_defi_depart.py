import math

import numpy as np

# Constantes IMPOSÉES du défi — le scénario tunnel complet
L_DEFI = 40.0
N_DEFI = 400
X0_DEFI = 8.0
SIGMA_DEFI = 1.5
P0_DEFI = 2.0
V0_DEFI = 2.5
A_DEFI = 1.2
T_DEFI = 10.0
XC_DEFI = 20.0


def paquet_gaussien(x0, sigma0, p0, dx, N):
    """À RECOPIER depuis la leçon 1 (inchangé)."""
    ...


def norme(psi, dx):
    """À RECOPIER depuis la leçon 1 (inchangé)."""
    ...


def hamiltonien(V, dx):
    """À RECOPIER depuis la leçon 2 (inchangé)."""
    ...


def evolution_spectrale(H, psi0, t):
    """À RECOPIER depuis la leçon 3 (inchangé)."""
    ...


def transmission(E, V0, a):
    """À RECOPIER depuis la leçon 5 (inchangé) : les DEUX branches."""
    ...


def masse_droite(psi, dx, i_seuil):
    """À RECOPIER depuis la leçon 5 (inchangé)."""
    ...


def diagnostic_tunnel(v0=V0_DEFI, a=A_DEFI, t=T_DEFI):
    """Le RAPPORT DE DIAGNOSTIC complet : le paquet (x₀ = 8, σ₀ = 1.5,
    p₀ = 2, donc E_c = p₀²/2 = 2) contre la barrière de hauteur v0 et de
    largeur a CENTRÉE à x = XC_DEFI — cases [round((XC − a/2)/dx),
    round((XC + a/2)/dx)) avec dx = L_DEFI/N_DEFI : ATTENTION, round() est
    OBLIGATOIRE (int() tronque : int(19.4/0.1) = 193, la barrière serait
    décalée d'une case). Le puits −v0 sur les MÊMES cases. DEUX propagations
    spectrales indépendantes (barrière, puits) jusqu'à t.
    Renvoie le dictionnaire de DIX clés :
        "norme_finale"     : norme(psi_barrière, dx) après propagation
        "energie_initiale" : ⟨ψ₀|H_barrière|ψ₀⟩·dx (float)
        "energie_finale"   : ⟨ψ_fin|H_barrière|ψ_fin⟩·dx (float)
        "T_mesure"         : masse_droite(psi_fin_barrière, dx, i1)
        "T_analytique"     : transmission(E_c, v0, a) avec E_c = P0_DEFI²/2
        "masse_gauche"     : Σ_{j < i1}|ψ_fin_barrière[j]|²·dx (calculée)
        "verdict_tunnel"   : "tunnel" si T_mesure > 0.1 sinon "bloque"
        "T_puits_mesure"   : masse_droite(psi_fin_puits, dx, i1)
        "R_puits_mesure"   : 1.0 − T_puits_mesure
        "verdict_puits"    : "reflechit" si R ≥ 0.05 sinon "transparent"
    """
    # TODO : i0/i1 par round(), deux potentiels, deux propagations, dix clés
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
res = diagnostic_tunnel()
for cle in ("norme_finale", "energie_initiale", "energie_finale", "T_mesure",
            "T_analytique", "masse_gauche", "verdict_tunnel",
            "T_puits_mesure", "R_puits_mesure", "verdict_puits"):
    print("%-17s = %r" % (cle, res[cle]))
print("   (attendu : norme ~1.0, E conservée à ~1e-15, T ~0.2864 contre")
print("    T_analytique ~0.2193, verdicts \"tunnel\" et \"reflechit\" —")
print("    le puits −2.5 AUSSI réfléchit : R ~0.0839 ≥ 0.05)")
