# Référence Ch.10/défi — solution parfaite (outils recopiés des leçons)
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
    i = np.arange(N)
    x = i * dx
    g = np.exp(-((x - x0) ** 2) / (2.0 * sigma0 ** 2)) * np.exp(1j * p0 * x)
    psi = g.copy()
    psi[0] = 0.0
    psi[-1] = 0.0
    psi = psi / np.sqrt(np.sum(np.abs(psi) ** 2) * dx)
    return psi


def norme(psi, dx):
    """À RECOPIER depuis la leçon 1 (inchangé)."""
    return float(np.sqrt(np.sum(np.abs(psi) ** 2) * dx))


def hamiltonien(V, dx):
    """À RECOPIER depuis la leçon 2 (inchangé)."""
    N = V.shape[0]
    a = 1.0 / (2.0 * dx * dx)
    H = np.zeros((N, N), dtype=float)
    H += np.diag(2.0 * a + V)
    H += np.diag(np.full(N - 1, -a), 1)
    H += np.diag(np.full(N - 1, -a), -1)
    return H


def evolution_spectrale(H, psi0, t):
    """À RECOPIER depuis la leçon 3 (inchangé)."""
    vals, vecs = np.linalg.eigh(H)
    c = vecs.conj().T @ psi0
    return vecs @ (np.exp(-1j * vals * t) * c)


def transmission(E, V0, a):
    """À RECOPIER depuis la leçon 5 (inchangé) : les DEUX branches."""
    if E <= 0.0:
        return 0.0
    if E < V0:
        kap = math.sqrt(2.0 * (V0 - E))
        return 1.0 / (1.0 + (V0 * V0) * math.sinh(kap * a) ** 2
                      / (4.0 * E * (V0 - E)))
    kap = math.sqrt(2.0 * (E - V0))
    return 1.0 / (1.0 + (V0 * V0) * math.sin(kap * a) ** 2
                  / (4.0 * E * (E - V0)))


def masse_droite(psi, dx, i_seuil):
    """À RECOPIER depuis la leçon 5 (inchangé)."""
    return float(np.sum(np.abs(psi[i_seuil:]) ** 2) * dx)


def diagnostic_tunnel(v0=V0_DEFI, a=A_DEFI, t=T_DEFI):
    """Le RAPPORT DE DIAGNOSTIC complet : le paquet (E_c = p₀²/2) contre la
    barrière de hauteur v0 et de largeur a CENTRÉE à x = 20 (cases
    [round((XC − a/2)/dx), round((XC + a/2)/dx)) — round(), PAS int()), le
    puits −v0 sur les MÊMES cases, deux propagations spectrales indépendantes
    jusqu'à t. Dictionnaire de DIX clés (voir la leçon)."""
    dx = L_DEFI / N_DEFI
    i0 = round((XC_DEFI - a / 2.0) / dx)
    i1 = round((XC_DEFI + a / 2.0) / dx)
    V_bar = np.zeros(N_DEFI)
    V_bar[i0:i1] = v0
    V_puits = np.zeros(N_DEFI)
    V_puits[i0:i1] = -v0
    H_bar = hamiltonien(V_bar, dx)
    H_puits = hamiltonien(V_puits, dx)
    psi0 = paquet_gaussien(X0_DEFI, SIGMA_DEFI, P0_DEFI, dx, N_DEFI)
    psi_fin = evolution_spectrale(H_bar, psi0, t)
    psi_fin_w = evolution_spectrale(H_puits, psi0, t)
    E_init = float(np.real(np.vdot(psi0, H_bar @ psi0)) * dx)
    E_fin = float(np.real(np.vdot(psi_fin, H_bar @ psi_fin)) * dx)
    T_mes = masse_droite(psi_fin, dx, i1)
    masse_gauche = float(np.sum(np.abs(psi_fin[:i1]) ** 2) * dx)
    T_puits = masse_droite(psi_fin_w, dx, i1)
    return {
        "norme_finale": norme(psi_fin, dx),
        "energie_initiale": E_init,
        "energie_finale": E_fin,
        "T_mesure": T_mes,
        "T_analytique": transmission(P0_DEFI ** 2 / 2.0, v0, a),
        "masse_gauche": masse_gauche,
        "verdict_tunnel": "tunnel" if T_mes > 0.1 else "bloque",
        "T_puits_mesure": T_puits,
        "R_puits_mesure": 1.0 - T_puits,
        "verdict_puits": "reflechit" if 1.0 - T_puits >= 0.05 else "transparent",
    }


# AUCUNE branche aléatoire : tout est déterministe
