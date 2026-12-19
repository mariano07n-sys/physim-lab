# Référence Ch.9/défi — solution parfaite (outils recopiés des leçons)
import math
import numpy as np

R_DEFI = 0.45
C_DEFI = 0.9
N_PAS_DEFI = 200
NX_DEFI = 48
SIGMA_DEFI = 3.0


def pas_diffusion(u, r):
    s = np.array(u, dtype=float).copy()
    s[1:-1] = u[1:-1] + r * (u[:-2] - 2.0 * u[1:-1] + u[2:])
    return s


def pas_onde(u_avant, u_actuel, C):
    s = np.array(u_actuel, dtype=float).copy()
    s[1:-1] = (2.0 * u_actuel[1:-1] - u_avant[1:-1]
               + C ** 2 * (u_actuel[:-2] - 2.0 * u_actuel[1:-1] + u_actuel[2:]))
    return s


def rho_onde(C, beta):
    a = 2.0 - 4.0 * C * C * math.sin(beta / 2.0) ** 2
    if abs(a) <= 2.0:
        return 1.0
    return abs(a) / 2.0 + math.sqrt(a * a / 4.0 - 1.0)


def energie_onde(u_avant, u_actuel, dx, dt, C):
    v = (np.asarray(u_actuel, dtype=float) - np.asarray(u_avant, dtype=float)) / dt
    cin = 0.5 * dx * float(np.sum(v * v))
    pot = (C * C * dx / (2.0 * dt * dt)) * float(
        np.sum(np.diff(u_actuel) * np.diff(u_avant)))
    return cin + pot


def diagnostic_cfl(r=R_DEFI, C=C_DEFI, n_pas=N_PAS_DEFI):
    u0 = np.exp(-0.5 * ((np.arange(NX_DEFI + 2) - (NX_DEFI + 1) / 2.0) ** 2)
                / SIGMA_DEFI ** 2)
    u0[0] = 0.0
    u0[-1] = 0.0
    max0 = float(np.abs(u0).max())
    fin = u0.copy()
    for _ in range(int(n_pas)):
        fin = pas_diffusion(fin, r)
    u_av, u_ac = u0.copy(), u0.copy()
    for _ in range(int(n_pas)):
        u_av, u_ac = u_ac, pas_onde(u_av, u_ac, C)
    g_pire_ch = max(abs(1.0 - 4.0 * r
                        * math.sin(math.pi * k / (NX_DEFI + 1.0) / 2.0) ** 2)
                    for k in range(1, NX_DEFI + 1))
    g_pire_on = max(rho_onde(C, math.pi * k / (NX_DEFI + 1.0))
                    for k in range(1, NX_DEFI + 1))
    dx = 1.0 / (NX_DEFI + 1.0)
    return {
        "r": r,
        "C": C,
        "n_pas": n_pas,
        "g_pire_chaleur": float(g_pire_ch),
        "g_pire_onde": float(g_pire_on),
        "amplitude_chaleur": float(np.abs(fin).max()) / max0,
        "amplitude_onde": float(np.abs(u_ac).max()) / max0,
        "energie_onde": (float(energie_onde(u_av, u_ac, dx, C * dx, C))
                         / float(energie_onde(u0, u0, dx, C * dx, C))),
        "verdict_chaleur": "stable" if r <= 0.5 else "instable",
        "verdict_onde": "stable" if C <= 1.0 else "instable",
    }


# AUCUNE branche aléatoire : tout est déterministe
