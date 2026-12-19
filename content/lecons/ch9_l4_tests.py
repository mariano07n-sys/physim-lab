# --- Suite de validation Ch.9/L4 « L'équation d'onde : le sauteur et son invariant d'énergie » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def pas_onde(u_avant, u_actuel, C)` et "
              "`def rho_onde(C, beta)` (energie_onde est fournie dans le "
              "depart, recopie-la) : la suite ne peut pas s'exécuter.")
_msg_pulse = ("Le pulse scindé : pas_onde([0, 0, 1, 0, 0], [0, 0, 1, 0, 0], "
              "1.0) = (0.0, 1.0, −1.0, 1.0, 0.0) EXACTEMENT — le pic 1 se "
              "scinde en +1/−1 qui partent chacun de leur côté. Si ton centre "
              "vaut +1 ou tes flancs sont nuls, ton stencil a inversé les "
              "deux niveaux (u_avant/u_actuel) ou perdu le facteur C².")
_msg_trans = ("La translation exacte à C = 1 : la bosse (50 points, centre "
              "24.5, σ = 3) lancée avec u¹ = u⁰ décalée d'une case se retrouve "
              "décalée de 10 après 10 pas — u¹⁰[34] = g[24] = "
              "0.9862071167439163 au bit près (écart global mesuré "
              "1.597257882834321e-06 : la queue g[40] absorbée par le bord "
              "fixe, u¹⁰[49] = 0.0). L'ONDE se translate, la CHALEUR "
              "s'aplanit : c'est la signature des deux familles. Si ta bosse "
              "repart en arrière, tes deux niveaux sont inversés.")
_msg_rho = ("La racine de von Neumann : rho_onde(0.8, β) = rho_onde(1.0, β) = "
            "1.0 EXACT pour tout β (frontière C ≤ 1 : |a| ≤ 2), et "
            "rho_onde(1.05, π·48/49) = 1.8709944668355825 (> 1 : le pire mode "
            "grossit de 87 % par pas). Si ton rho à C = 1 ne vaut pas 1 pile, "
            "ta branche |a| ≤ 2 est mal posée (a = 2 − 4C²·sin²(β/2)).")
_msg_ener = ("L'invariant en forme DÉCALÉE : E = (dx/(2Δt²))·[Σ(Δ_t u)² + "
             "C²·Σ(Δ_x u^{n+1}·Δ_x u^n)] est conservée à 4.773959005888173e-15 "
             "près sur 400 pas à C = 0.8 (E₀ = 7.137923104806681) — l'énergie "
             "du sauteur est le PRODUIT des différences spatiales des deux "
             "niveaux, pas leur moyenne. Si ton écart décolle, tu as "
             "substitué la forme « moyenne » : le test suivant la rejette.")
_msg_moy = ("La forme « moyenne » est rejetée : la MÊME trajectoire (C = 0.8, "
            "400 pas, potentielle (Σ(Δ_x u^n)² + Σ(Δ_x u^{n+1})²)/2) dérive de "
            "5.35e-2 — cinquante mille fois l'epsilon. Ce n'est pas un bug : "
            "l'invariant du sauteur EXISTE mais c'est le produit croisé des "
            "deux niveaux. Ta energie_onde (fournée) doit coller au produit.")
_msg_explo = ("L'explosion et le miroir : à C = 1.05, max|u| atteint "
              "9597116198.714191 après 100 pas (×9.7e9 — rho_pire = "
              "1.8709944668355825 par pas, 1.87^100 ≈ 1.6e27 : les chiffres "
              "se recoupent) ; à C = 0.8 la bosse centrée reste un PALINDROME "
              "300 pas (miroir mesuré 1.942890293094024e-15) — la symétrie "
              "est conservée tant que C ≤ 1. Si ton explosion est douce, ton "
              "C² n'est pas au carré ou tes niveaux ne s'échangent pas "
              "(ua, ub = ub, pas_onde(ua, ub, C)).")


def _pas_onde(u_avant, u_actuel, C):
    """pas_onde de référence du harnais (indépendante de la solution)."""
    s = np.array(u_actuel, dtype=float).copy()
    s[1:-1] = (2.0 * u_actuel[1:-1] - u_avant[1:-1]
               + C ** 2 * (u_actuel[:-2] - 2.0 * u_actuel[1:-1] + u_actuel[2:]))
    return s


def _bosse():
    g = np.exp(-0.5 * ((np.arange(50) - 24.5) ** 2) / 9.0)
    g[0] = 0.0
    g[-1] = 0.0
    return g


try:
    pulse = np.array([0.0, 0.0, 1.0, 0.0, 0.0])
    p = np.asarray(pas_onde(pulse, pulse, 1.0), dtype=float)
    attendu = np.array([0.0, 1.0, -1.0, 1.0, 0.0])
    _chk("pulse scindé : pas_onde([0, 0, 1, 0, 0], [0, 0, 1, 0, 0], 1.0) == "
         "(0.0, 1.0, −1.0, 1.0, 0.0) au bit près",
         p.shape == (5,) and bool(np.allclose(p, attendu, rtol=0.0, atol=1e-15)),
         _msg_pulse)

    g = _bosse()
    dx = 1.0 / 49.0
    u_av = g.copy()
    u_ac = np.zeros_like(g)
    u_ac[1:-1] = g[:-2]
    for _ in range(9):                  # le couple (u⁰, u¹) fourni → u¹⁰
        u_av, u_ac = u_ac, np.asarray(pas_onde(u_av, u_ac, 1.0), dtype=float)
    attendu = np.zeros_like(g)
    attendu[10:] = g[:40]
    ecart = float(np.abs(u_ac[:49] - attendu[:49]).max())
    _chk("translation C = 1 : u¹⁰[34] == g[24] = 0.9862071167439163 au bit "
         "près et max|u¹⁰ − shift₁₀| ≤ 2e-06 (mesuré 1.597257882834321e-06)",
         u_ac.shape == (50,)
         and abs(float(u_ac[34]) - float(g[24])) <= 1e-15
         and ecart <= 2e-06 and float(u_ac[49]) == 0.0,
         _msg_trans)

    rho_ok = True
    for bv in (math.pi / 3.0, math.pi / 2.0, 2.0 * math.pi / 3.0,
               math.pi * 48.0 / 49.0):
        rho_ok = rho_ok and abs(float(rho_onde(0.8, bv)) - 1.0) <= 1e-15 \
            and abs(float(rho_onde(1.0, bv)) - 1.0) <= 1e-15
    rho_ok = rho_ok and abs(float(rho_onde(1.05, math.pi * 48.0 / 49.0))
                            - 1.8709944668355825) <= 1e-12
    _chk("rho von Neumann : rho_onde(C, β) == 1.0 exact à C = 0.8 et 1.0, "
         "rho_onde(1.05, π·48/49) == 1.8709944668355825", rho_ok, _msg_rho)

    dxo = 1.0 / 49.0
    Cst = 0.8
    dto = Cst * dxo
    E0 = float(energie_onde(g, g, dxo, dto, Cst))
    ua, ub = g.copy(), g.copy()
    pire = 0.0
    for _ in range(400):
        ua, ub = ub, np.asarray(pas_onde(ua, ub, Cst), dtype=float)
        pire = max(pire, abs(float(energie_onde(ua, ub, dxo, dto, Cst)) / E0
                             - 1.0))
    _chk("invariant (forme décalée) : max|E/E₀ − 1| ≤ 1e-12 sur 400 pas à "
         "C = 0.8 (mesuré 4.773959005888173e-15, E₀ = 7.137923104806681)",
         abs(E0 - 7.137923104806681) <= 1e-9 and pire <= 1e-12, _msg_ener)

    def _energie_moyenne(u_a, u_b, dx, dt, C):
        v = (np.asarray(u_b, dtype=float) - np.asarray(u_a, dtype=float)) / dt
        cin = 0.5 * dx * float(np.sum(v * v))
        pot = (C * C * dx / (2.0 * dt * dt)) * (
            float(np.sum(np.diff(u_a) ** 2)) + float(np.sum(np.diff(u_b) ** 2)))
        return cin + 0.5 * pot

    E0m = float(_energie_moyenne(g, g, dxo, dto, Cst))
    ua, ub = g.copy(), g.copy()
    pire_m = 0.0
    for _ in range(400):
        ua, ub = ub, np.asarray(pas_onde(ua, ub, Cst), dtype=float)
        pire_m = max(pire_m, abs(float(_energie_moyenne(ua, ub, dxo, dto, Cst))
                                 / E0m - 1.0))
    _chk("forme « moyenne » rejetée : la même trajectoire dérive > 1e-3 avec "
         "l'énergie moyennée (mesuré 0.053524130370448564)",
         pire_m > 1e-3, _msg_moy)

    Cb = 1.05
    ua, ub = g.copy(), g.copy()
    for _ in range(100):
        ua, ub = ub, np.asarray(pas_onde(ua, ub, Cb), dtype=float)
    explo = float(np.abs(ub).max())
    mir_ok = True
    ua, ub = g.copy(), g.copy()
    for _ in range(300):
        ua, ub = ub, np.asarray(pas_onde(ua, ub, 0.8), dtype=float)
        mir_ok = mir_ok and float(np.abs(ub - ub[::-1]).max()) <= 1e-12
    _chk("explosion C = 1.05 : max|u| > 1e9 après 100 pas (mesuré "
         "9597116198.714191) ET bosse centrée palindrome 300 pas à C = 0.8 "
         "(mesuré 1.942890293094024e-15)",
         explo > 1e9 and mir_ok, _msg_explo)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
