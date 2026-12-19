# --- Suite de validation Ch.7/L5 « Le chaos se mesure » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def pas_rk4(f, t, y, dt)` (recopié du Ch. 6), `def f_double(t, y)`, "
              "`def double_pas(y, dt)` et `def energie_double(y)` (recopiées de la leçon 2), "
              "puis `def jumelles(dt=DT_L5, n=N_L5)` : la suite ne peut pas s'exécuter.")
_msg_struct = ("Le dictionnaire de jumelles doit porter EXACTEMENT les CINQ clés "
               "{\"fin\": …, \"finjumelle\": …, \"distance\": …, \"ratio\": …, "
               "\"lyapunov\": …} — toutes non None, aucune de moins, aucune de plus.")
_msg_oracle = ("Les jumelles ne coïncident pas avec l'ORACLE indépendant (les deux "
               "séries re-calculées par la suite, équations de Lagrange résolues par "
               "Cramer, Δt = 0.005, n = 2000, écart initial DÉTERMINISTE Δθ₁ = 1e-8) : "
               "fin ≈ (−4.36741811337895, −7.4883908537985615, −0.958281168127632, "
               "0.8829884202868438), finjumelle ≈ (−4.3674068282359, −7.488380839385504, "
               "−0.9582663683263255, 0.8830044579996269), distance = 2.653083625830709e-05 "
               "(rtol 1e-9 sur les états, 1e-6 sur la distance). Deux soupçons : tes "
               "PENTES ne s'enchaînent pas dans le pas RK4 recopié (k2 repart de "
               "y + dt·k1/2, k3 de y + dt·k2/2, k4 de y + dt·k3), ou ta jumelle part "
               "d'un autre écart (c'est θ₁ + 1e-8 exactement — pas un écart au "
               "hasard, pas une graine).")
_msg_fenetre = ("Le ratio n'est pas dans sa fenêtre honnête : 100 ≤ ratio ≤ 20000 "
                "(mesuré 2653.08 à t = 10 s). Si ton ratio monte à des millions : ta "
                "jumelle porte un écart plus grand que 1e-8 (ou un pas RK4 défaillant "
                "fait diverger les DEUX côtés). S'il est resté vers 1 : la divergence "
                "n'a pas eu lieu — les DEUX séries font n pas CHACUNE, séparément, "
                "côte à côte (jamais une seule série comparée à elle-même).")
_msg_lambda = ("Le λ estimé n'est pas dans sa fenêtre : lyapunov = ln(ratio)/(n·dt) doit "
               "tomber dans [0.3, 1.5] (mesuré 0.7883 à t = 10 s — la croissance "
               "exponentielle d ≈ d₀·e^(λt)). Un λ négatif : les deux états ont été "
               "échangés quelque part ; un λ trop petit : la jumelle n'a pas "
               "vraiment divergé.")
_msg_cohere = ("Le dictionnaire ne se recoupe PAS lui-même : ratio == distance/1e-8 et "
               "lyapunov == ln(ratio)/(n·dt) (rtol 1e-9 — les trois nombres racontent "
               "la MÊME mesure à trois échelles : la distance brute, le rapport à "
               "l'écart initial, l'exposant qui résume tout).")
_msg_physique = ("La physique ne se tient pas : le chaos fait DIVERGER les trajectoires, "
                 "pas l'énergie — |E(fin)/E₀ − 1| ≤ 1e-7 pour la principale "
                 "(mesuré 4.35e-10, E₀ = 2.472945798592662 au lancement (2.8, 2.2, 0, 0)). "
                 "Un dérangement d'énergie : tes équations ou ton pas RK4 dérillent — "
                 "la divergence honnête vient du SYSTÈME, pas du schéma.")


def _pas_rk4_ref(f, t, y, dt):
    """Le pas RK4 de référence de la suite (celui du Ch. 6)."""
    k1 = f(t, y)
    k2 = f(t + dt / 2.0, y + dt * k1 / 2.0)
    k3 = f(t + dt / 2.0, y + dt * k2 / 2.0)
    k4 = f(t + dt, y + dt * k3)
    return y + dt * (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0


def _derivees(y):
    """ORACLE indépendant : les dérivées du double par résolution de Cramer
    des équations de Lagrange (une AUTRE route que la formule compacte)."""
    th1, th2, w1, w2 = [float(v) for v in y]
    d = th1 - th2
    c = math.cos(d)
    b1 = -2.0 * math.sin(th1) - math.sin(d) * w2 * w2
    b2 = -math.sin(th2) + math.sin(d) * w1 * w1
    det = 2.0 - c * c
    return np.array([w1, w2, (b1 - c * b2) / det, (2.0 * b2 - c * b1) / det])


def _pas_oracle(y, dt):
    """UN pas de RK4 chaîné sur l'oracle de Cramer (flottants purs)."""
    e0 = _derivees(y)
    p = np.asarray(y, dtype=float) + dt / 2.0 * e0
    e1 = _derivees(p)
    p = np.asarray(y, dtype=float) + dt / 2.0 * e1
    e2 = _derivees(p)
    p = np.asarray(y, dtype=float) + dt * e2
    e3 = _derivees(p)
    return np.asarray(y, dtype=float) + dt * (e0 + 2.0 * e1 + 2.0 * e2 + e3) / 6.0


def _oracle_jumelles(dt, n):
    """Les deux séries jumelles de l'oracle : lancement imposé + écart FIXE 1e-8."""
    ya = np.array([2.8, 2.2, 0.0, 0.0])
    yb = ya.copy()
    yb[0] += 1e-8
    for _ in range(n):
        ya = _pas_oracle(ya, dt)
        yb = _pas_oracle(yb, dt)
    return ya, yb


def _energie_ref(y):
    th1, th2, w1, w2 = [float(v) for v in y]
    return (w1 * w1 + 0.5 * w2 * w2 + w1 * w2 * math.cos(th1 - th2)
            - 2.0 * math.cos(th1) - math.cos(th2))


def _miroir(dt, n):
    """Le MIROIR régulier : l'oscillateur linéaire, MÊME intégrateur (RK4),
    MÊME réglage, MÊME écart déterministe — un système RÉGULIER garde ses
    jumelles quasi collées."""
    fh = lambda t, y: np.array([y[1], -y[0]])
    a = np.array([0.5, 0.0])
    b = np.array([0.5 + 1e-8, 0.0])
    for _ in range(n):
        a = np.asarray(_pas_rk4_ref(fh, 0.0, a, dt), dtype=float)
        b = np.asarray(_pas_rk4_ref(fh, 0.0, b, dt), dtype=float)
    return float(np.linalg.norm(a - b)) / 1e-8


E0_REPERE = _energie_ref([2.8, 2.2, 0.0, 0.0])   # = 2.472945798592662
MIROIR = _miroir(0.005, 2000)                    # re-calculé par la suite (≈ 1.000000)

try:
    m = jumelles(0.005, 2000)      # réglages explicites — ceux de la leçon
except NameError:
    m = None

ok_struct = isinstance(m, dict) and set(m.keys()) == \
    {"fin", "finjumelle", "distance", "ratio", "lyapunov"} \
    and all(m[k] is not None for k in m)
_chk("structure : EXACTEMENT les 5 clés (fin, finjumelle, distance, ratio, "
     "lyapunov) non None", ok_struct, _msg_struct)

yao, ybo = _oracle_jumelles(0.005, 2000)
oracle_ok = False
if isinstance(m, dict):
    try:
        fin = np.asarray(m["fin"], dtype=float)
        fj = np.asarray(m["finjumelle"], dtype=float)
        dist = float(m["distance"])
        oracle_ok = fin.shape == (4,) and fj.shape == (4,) \
            and bool(np.allclose(fin, yao, rtol=1e-9, atol=1e-15)) \
            and bool(np.allclose(fj, ybo, rtol=1e-9, atol=1e-15)) \
            and math.isclose(dist, float(np.linalg.norm(yao - ybo)),
                             rel_tol=1e-6, abs_tol=1e-13)
    except (TypeError, ValueError):
        oracle_ok = False
_chk("oracle des jumelles : les deux états finaux + la distance == l'oracle "
     "re-calculé (distance ancrée : 2.653083625830709e-05)", oracle_ok, _msg_oracle)

ok_ratio = isinstance(m, dict) and isinstance(m.get("ratio"), (int, float)) \
    and not isinstance(m.get("ratio"), bool) \
    and 100.0 <= float(m["ratio"]) <= 2e4
_chk("ratio dans sa fenêtre : 100 ≤ ratio ≤ 2e4 (mesuré 2653.08 ; miroir "
     f"linéaire re-calculé par la suite : {MIROIR:.6f})", ok_ratio,
     _msg_fenetre + f" (miroir re-calculé : {MIROIR:.6f} — l'écart n'y bouge "
     "pas, le chaos est une propriété du SYSTÈME)")

ok_lam = isinstance(m, dict) and isinstance(m.get("lyapunov"), (int, float)) \
    and not isinstance(m.get("lyapunov"), bool) \
    and 0.3 <= float(m["lyapunov"]) <= 1.5
_chk("λ dans sa fenêtre : lyapunov ∈ [0.3, 1.5] (mesuré 0.7883)", ok_lam, _msg_lambda)

ok_cohere = False
if isinstance(m, dict):
    try:
        r = float(m["ratio"])
        d = float(m["distance"])
        lam = float(m["lyapunov"])
        ok_cohere = r > 0 and math.isclose(r, d / 1e-8, rel_tol=1e-9, abs_tol=1e-14) \
            and math.isclose(lam, math.log(r) / (2000 * 0.005), rel_tol=1e-9, abs_tol=1e-12)
    except (TypeError, ValueError):
        ok_cohere = False
_chk("cohérence interne : ratio == distance/1e-8 et lyapunov == "
     "ln(ratio)/(n·dt) (rtol 1e-9)", ok_cohere, _msg_cohere)

ok_phys = False
if isinstance(m, dict):
    try:
        efin = _energie_ref(np.asarray(m["fin"], dtype=float))
        ok_phys = abs(efin / E0_REPERE - 1.0) <= 1e-7
    except (TypeError, ValueError):
        ok_phys = False
_chk("physique saine : |E(fin)/E₀ − 1| ≤ 1e-7 pour la principale (mesuré 4.35e-10)",
     ok_phys, _msg_physique)
