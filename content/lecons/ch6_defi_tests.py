# --- Suite de validation du défi Ch.6 « Le grand duel d'énergie » ---
import math

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def duel_energie(dt=DT_DEFI, n=N_DEFI)` (et recopie `pas_rk4` "
              "de la leçon 1) puis `resultat = duel_energie()` : la suite ne peut "
              "pas s'exécuter sans ces morceaux.")
_msg_struct = ("Le dictionnaire requis est resultat = {\"euler_x\": …, \"sympl_x\": …, "
               "\"rk4_x\": …, \"euler_E\": …, \"sympl_E\": …, \"rk4_E\": …} — "
               "EXACTEMENT ces six clés (positions ET énergies normalisées), "
               "aucune de moins, aucune de plus.")
_msg_types = ("Les six valeurs doivent être des nombres FINIS (positions et "
              "énergies normalisées). Un inf/nan : une divergence s'est glissée "
              "dans un des trois pas ; un type farfelu : un compteur a remplacé "
              "un état dans le dictionnaire.")
_msg_ancre = ("L'ORACLE d'UN pas ne coïncide pas — ancres fermées à Δt = 0.25 depuis "
              "(1.0, 0.0) : Euler → (1.0, −0.25), E = 1.0625 ; symplectique → "
              "(0.9375, −0.25), E = 0.94140625 [x avance avec la v NOUVELLE : "
              "1 − 0.25² = 0.9375] ; RK4 → (0.96891, −0.24740), E = 0.9999966. "
              "Une seule dérive trahit le pas fautif : reprends les formules "
              "verrouillées une par une.")
_msg_oracle = ("L'ORACLE pas à pas ne coïncide pas : les trois séries recomputées "
               "par la suite (mêmes formules verrouillées, n = 50 pas de "
               "Δt = 0.25) donnent euler_x ≈ 4.32479, sympl_x ≈ 1.00367, "
               "rk4_x ≈ 0.99769, euler_E ≈ 20.7227, sympl_E ≈ 1.00849, "
               "rk4_E ≈ 0.99983 (rtol 1e-9). Reprends les formules d'un pas dans "
               "l'ordre : v d'abord, x ensuite — et TROIS états séparés.")
_msg_euler = ("DÉCROCHAGE d'Euler manquant : l'énergie d'Euler explicite vaut "
              "(1 + Δt²)^n = 1.0625^50 = 20.7227 (rtol 1e-9). Une valeur proche "
              "de 1 pour euler_E, c'est le schéma SYMPLECTIQUE (ou un Euler où x "
              "avance avec la nouvelle v) — l'ORACLE est sans appel sur ce "
              "classement : gros pour Euler, borné pour le symplectique, collé "
              "pour RK4.")
_msg_rk4 = ("L'énergie RK4 ne colle pas à sa forme fermée : elle vaut "
            "(a² + b²)^n = 0.999832 (rtol 1e-9) avec a = 1 − Δt²/2 + Δt⁴/24 et "
            "b = Δt − Δt³/6, ET reste à |E − 1| ≤ 0.01. Si tu vois 1.00849, tu "
            "affiches le symplectique à la place ; si tu vois 20.7227, c'est "
            "Euler qui se cache dans ton pas_rk4 ; si tu vois 0.94141, le "
            "premier pas n'a pas avancé x avec la bonne vitesse.")
_msg_sympl = ("L'énergie symplectique reste BORNÉE dans [0.85, 1.10] à ces "
              "réglages (facteurs par pas entre 0.9394 et 1.0645, car "
              "det M_sym = 1 : le courant tourne sans étirer) — mesuré ici : "
              "≈ 1.00849. Une explosion sort du couloir : un pas d'Euler "
              "explicite s'est déguisé en symplectique (la v fraîche a été "
              "oubliée).")
_msg_verdict = ("Verdict attendu sur les positions contre cos(12.5) = 0.99780 : "
                "|x_rk4 − exact| ≤ 0.05 (0.00011 mesuré), |x_sympl − exact| ≤ 0.05 "
                "(0.00587), MAIS |x_euler − exact| ≥ 1.5 (3.327) — Euler "
                "explicite déraille et le classement doit le montrer.")

# --- ORACLE INDÉPENDANT : les trois séries pas à pas, recodées à la main ---
def _oracle_duel(dt, m):
    """Les trois intégrateurs, mêmes formules verrouillées, en flottants purs."""
    xe, ve = 1.0, 0.0           # Euler explicite : x avance avec l'ANCIENNE v
    xs, vs = 1.0, 0.0           # Symplectique : x avance avec la v FRAÎCHE
    xr, vr = 1.0, 0.0           # RK4 : quatre pentes chaînées sur (x, v)
    for _ in range(m):
        ve_n = ve - dt * xe
        xe = xe + dt * ve
        ve = ve_n
        vs_n = vs - dt * xs
        xs = xs + dt * vs_n     # ← la NOUVELLE v, toute la différence
        vs = vs_n
        k1x, k1v = vr, -xr
        k2x, k2v = vr + dt / 2.0 * k1v, -(xr + dt / 2.0 * k1x)
        k3x, k3v = vr + dt / 2.0 * k2v, -(xr + dt / 2.0 * k2x)
        k4x, k4v = vr + dt * k3v, -(xr + dt * k3x)
        xr = xr + dt * (k1x + 2.0 * k2x + 2.0 * k3x + k4x) / 6.0
        vr = vr + dt * (k1v + 2.0 * k2v + 2.0 * k3v + k4v) / 6.0
    return {"euler_x": xe, "sympl_x": xs, "rk4_x": xr,
            "euler_E": xe * xe + ve * ve, "sympl_E": xs * xs + vs * vs,
            "rk4_E": xr * xr + vr * vr}


COS_O = math.cos(12.5)                    # le repère exact du duel imposé
FERME_E = (1.0 + 0.25**2) ** 50           # (1 + Δt²)^n : la forme d'Euler du Ch. 5
A_O = 1.0 - 0.25**2 / 2.0 + 0.25**4 / 24.0
B_O = 0.25 - 0.25**3 / 6.0
FERME_R = (A_O * A_O + B_O * B_O) ** 50   # (a² + b²)^n : la forme de RK4

ANCRE = {"euler_x": 1.0, "sympl_x": 0.9375, "rk4_x": 0.9689127604166666,
         "euler_E": 1.0625, "sympl_E": 0.94140625, "rk4_E": 0.9999966356489393}


def _cle(d, k):
    try:
        return d[k]
    except Exception:
        return None


def _proches(d, repere):
    if not isinstance(d, dict):
        return False
    ok = True
    for k in repere:
        v = _cle(d, k)
        ok = ok and isinstance(v, (int, float)) and not isinstance(v, bool) \
            and math.isclose(float(v), repere[k], rel_tol=1e-9, abs_tol=1e-12)
    return ok


def _nombre(d, k):
    v = _cle(d, k)
    return isinstance(v, (int, float)) and not isinstance(v, bool) \
        and math.isfinite(float(v))


try:
    _res = resultat
except NameError:
    _res = None
try:
    D1 = duel_energie(0.25, 1)      # l'ancre n = 1, sans réglage personnel
    D50 = duel_energie(0.25, 50)    # le duel complet, en réglages explicites
    Ddef = duel_energie()           # les réglages imposés (défauts)
except NameError:
    D1 = D50 = Ddef = None

struct = isinstance(_res, dict) and set(_res.keys()) == set(ANCRE) \
    and all(_res[k] is not None for k in ANCRE)
_chk("structure du dictionnaire « resultat » : EXACTEMENT les 6 clés non None",
     struct, _msg_struct if isinstance(_res, dict) else _msg_undef)

if struct:
    types = all(_nombre(_res, k) for k in ANCRE)
    _chk("types conformes : les 6 valeurs sont des flottants finis", types, _msg_types)
else:
    _chk("types conformes", False, _msg_undef)

_chk("ancre n = 1 : duel(0.25, 1) == {1.0, 0.9375, 0.96891, 1.0625, 0.94141, "
     "0.9999966} (rtol 1e-9, fermées recalculées par l'oracle)",
     _proches(D1, ANCRE), _msg_ancre)

oracle50 = _oracle_duel(0.25, 50)
_chk("oracle pas à pas : duel(0.25, 50) == les trois séries recomputées (rtol 1e-9)",
     _proches(D50, oracle50), _msg_oracle)

chk5 = isinstance(Ddef, dict) and _proches(Ddef, {"euler_E": FERME_E})
_chk("décrochage d'Euler : duel()[\"euler_E\"] == (1 + 0.0625)^50 = 20.7227 "
     "(rtol 1e-9)", chk5, _msg_euler)

chk6 = isinstance(Ddef, dict) and _proches(Ddef, {"rk4_E": FERME_R}) \
    and _nombre(Ddef, "rk4_E") and abs(float(_cle(Ddef, "rk4_E")) - 1.0) <= 0.01
_chk("RK4 colle : duel()[\"rk4_E\"] == (a² + b²)^50 = 0.999832 (rtol 1e-9) "
     "ET |E_rk4 − 1| ≤ 0.01", chk6, _msg_rk4)

chk7 = isinstance(Ddef, dict) and _nombre(Ddef, "sympl_E") \
    and 0.85 <= float(_cle(Ddef, "sympl_E")) <= 1.10
_chk("symplectique borné : duel()[\"sympl_E\"] ∈ [0.85, 1.10] (mesuré 1.00849)",
     chk7, _msg_sympl)

verdict = isinstance(Ddef, dict) \
    and all(_nombre(Ddef, k) for k in ("euler_x", "sympl_x", "rk4_x")) \
    and abs(float(_cle(Ddef, "rk4_x")) - COS_O) <= 0.05 \
    and abs(float(_cle(Ddef, "sympl_x")) - COS_O) <= 0.05 \
    and abs(float(_cle(Ddef, "euler_x")) - COS_O) >= 1.5
_chk("verdict des positions : |x_rk4 − cos| ≤ 0.05, |x_sympl − cos| ≤ 0.05, "
     "|x_euler − cos| ≥ 1.5 (Euler déraille)", verdict, _msg_verdict)
