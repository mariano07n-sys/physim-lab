# --- Suite de validation Ch.7/L3 « Kepler : l'orbite fermée » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def pas_rk4(f, t, y, dt)` (recopié du Ch. 6), "
              "`def kepler_pas(y, dt)` et `def kepler_serie(y0, dt, n)` : la suite "
              "ne peut pas s'exécuter.")
_msg_serie = ("La série n'a pas la bonne FORME : kepler_serie(y0, dt, n) renvoie la "
              "liste COMPLÈTE de n + 1 états — [y₀] au départ (n = 0 → longueur 1, "
              "premier état IDENTIQUE à y₀, pas une copie transformée) et n "
              "applications ensuite (n = 5 → longueur 6). Une longueur qui déraille : "
              "y₀ oublié au départ, ou l'état final ajouté seulement.")
_msg_pas = ("Le pas figé ne coïncide pas avec l'oracle : à dt = 0.002 depuis "
            "(1, 0, 0, 1), RK4 sur f = [vₓ, v_y, −x/r³, −y/r³] vaut "
            "(0.9999980000006666, 0.001999998666666667, −0.0019999986666671666, "
            "0.9999980000006666) (rtol 1e-9). Deux soupçons : tes PENTES ne "
            "s'enchaînent pas (k2 doit repartir de y + dt·k1/2, k3 de y + dt·k2/2, "
            "k4 de y + dt·k3 — une seule pente figée, c'est Euler déguisé), ou le "
            "raccord déraille : les vitesses passent EN TÊTE (f[0] = vₓ, f[1] = v_y), "
            "et l'attraction qui suit ne cache PAS de signe : −x/r³ et −y/r³.")
_msg_rond = ("L'orbite ronde ne tient pas : depuis (1, 0, 0, 1) à Δt = 0.002 sur "
             "n = 2000 pas (t = 4 s), max |r_k − 1| doit rester ≤ 1e-9 (mesuré "
             "5.0e-13 — v² = GM/r pile fait le rayon CONSTANT). Un r qui gonfle ou "
             "s'effondre : ton attraction n'est pas −1/r³ en distance (un r² oublié, "
             "un r non élevé au cube, une normale manquante) — vérifie f[2] = "
             "−x/r³ et f[3] = −y/r³.")
_msg_inv = ("Les invariants ne restent pas PILE : sur la même orbite, "
            "max |E + 0.5| ≤ 1e-12 ET max |L − 1| ≤ 1e-12 (mesuré ~2.4e-15), avec "
            "E = ½(vₓ² + v_y²) − 1/r et L = x·v_y − y·vₓ. Dérive d'invariant : la "
            "dynamique ne décrit plus la gravitation exacte (même les petites "
            "coquilles se voient en gros sur 2000 pas).")
_msg_retour = ("L'orbite ne REVIENT pas à son départ : à Δt = 2π/1000, n = 1000 "
               "(t = T = 2π pile), |y(1000) − y₀| ≤ 1e-8 (mesuré 3.3e-10) — la "
               "période de l'orbite circulaire est 2π et le point revient. Un "
               "écart plus grand : la vitesse initiale a bougé (un 0.8 au lieu "
               "d'un 1.0 ferme une autre ellipse), ou le calepinage de la période "
               "a dérapé (n·dt ≠ 2π).")
_msg_ell = ("L'ellipse ne colle pas à la géométrie : depuis (1, 0, 0, 0.8) "
            "(Δt = 0.002, n = 3500), a = −1/(2E) = 0.7352941176470589 avec "
            "E = ½·0.8² − 1 = −0.68 et e = 0.36 : |r_max − a(1+e)| ≤ 1e-6 (mesuré 0) "
            "ET |r_min − a(1−e)| ≤ 5e-6 (mesuré 1.4e-7) — la vis-viva E = "
            "−GM/(2a) coud l'énergie à la géométrie. Mauvais r_min/r_max : ta f "
            "dévie de la gravitation exacte au fil de la course.")


def _f_kep(y):
    """La gravitation en flottants purs (oracle indépendant)."""
    x, yy, vx, vy = [float(v) for v in y]
    r = math.hypot(x, yy)
    r3 = r * r * r
    return np.array([vx, vy, -x / r3, -yy / r3])


def _pas_oracle(y, dt):
    """Oracle pas : RK4 chaîné sur l'oracle de la gravitation (flottants purs)."""
    e0 = _f_kep(y)
    p = np.asarray(y, dtype=float) + dt / 2.0 * e0
    e1 = _f_kep(p)
    p = np.asarray(y, dtype=float) + dt / 2.0 * e1
    e2 = _f_kep(p)
    p = np.asarray(y, dtype=float) + dt * e2
    e3 = _f_kep(p)
    return np.asarray(y, dtype=float) + dt * (e0 + 2.0 * e1 + 2.0 * e2 + e3) / 6.0


def _energie(y):
    x, yy, vx, vy = [float(v) for v in y]
    return 0.5 * (vx * vx + vy * vy) - 1.0 / math.hypot(x, yy)


def _moment(y):
    return float(y[0]) * float(y[3]) - float(y[1]) * float(y[2])


Y0 = np.array([1.0, 0.0, 0.0, 1.0])

try:
    s0 = kepler_serie(Y0, 0.002, 0)
    s5 = kepler_serie(Y0, 0.002, 5)
    forme = (hasattr(s0, "__len__") and len(s0) == 1
             and bool(np.array_equal(np.asarray(s0[0], dtype=float), Y0))
             and hasattr(s5, "__len__") and len(s5) == 6
             and bool(np.array_equal(np.asarray(s5[0], dtype=float), Y0)))
    _chk("forme de la série : n = 0 → [y₀] (exact) et n = 5 → 6 états", forme,
         _msg_serie)

    fin = np.asarray(kepler_pas(Y0, 0.002), dtype=float)
    oracle = _pas_oracle(Y0, 0.002)
    _chk("pas figé : kepler_pas((1, 0, 0, 1), 0.002) == oracle RK4 = "
         "(0.9999980000006666, 0.001999998666666667, −0.0019999986666671666, "
         "0.9999980000006666) (rtol 1e-9)",
         fin.shape == (4,) and bool(np.allclose(fin, oracle, rtol=1e-9, atol=1e-15)),
         _msg_pas)

    orbite = [np.asarray(p, dtype=float) for p in kepler_serie(Y0, 0.002, 2000)]
    rr = [math.hypot(p[0], p[1]) for p in orbite]
    _chk("orbite circulaire : max |r_k − 1| ≤ 1e-9 sur toute la série "
         "(mesuré 5.0e-13)", max(abs(r - 1.0) for r in rr) <= 1e-9, _msg_rond)

    inv_e = max(abs(_energie(p) + 0.5) for p in orbite)
    inv_l = max(abs(_moment(p) - 1.0) for p in orbite)
    _chk("invariants PILE : max |E + 0.5| ≤ 1e-12 et max |L − 1| ≤ 1e-12 "
         "(mesuré ~2.4e-15)", max(inv_e, inv_l) <= 1e-12, _msg_inv)

    repere = [np.asarray(p, dtype=float) for p in kepler_serie(Y0, 2.0 * math.pi / 1000.0, 1000)]
    ecart_retour = float(np.linalg.norm(repere[-1] - Y0))
    _chk("retour à la période : |y(T) − y₀| ≤ 1e-8 à Δt = 2π/1000 (mesuré 3.3e-10)",
         ecart_retour <= 1e-8, _msg_retour)

    ell = [np.asarray(p, dtype=float) for p in kepler_serie(np.array([1.0, 0.0, 0.0, 0.8]), 0.002, 3500)]
    rs_ell = [math.hypot(p[0], p[1]) for p in ell]
    E_ell = 0.5 * 0.8 ** 2 - 1.0
    a_ell = -1.0 / (2.0 * E_ell)
    e_ell = math.sqrt(1.0 - 0.8 ** 2 / a_ell)
    ecart_max = abs(max(rs_ell) - a_ell * (1.0 + e_ell))
    ecart_min = abs(min(rs_ell) - a_ell * (1.0 - e_ell))
    _chk("ellipse vis-viva : |r_max − a(1+e)| ≤ 1e-6 (mesuré 0) et "
         "|r_min − a(1−e)| ≤ 5e-6 (mesuré 1.4e-7)",
         ecart_max <= 1e-6 and ecart_min <= 5e-6, _msg_ell)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
