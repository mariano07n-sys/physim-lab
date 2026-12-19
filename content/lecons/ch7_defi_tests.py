# --- Suite de validation du défi Ch.7 « Le chaos chiffré » ---
import math

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def espace_phases(dt=DT_DEFI, n=N_DEFI)` (et recopie `pas_rk4`, "
              "`f_double`, `double_pas`, `energie_double` de la leçon 2) : la suite ne "
              "peut pas s'exécuter sans ces morceaux.")
_msg_struct = ("Le dictionnaire requis est espace_phases() = {\"fin\": …, \"jumelle_fin\": …, "
               "\"E0\": …, \"Efin\": …, \"E0jumelle\": …, \"Efinjumelle\": …, "
               "\"distance\": …, \"ratio\": …, \"lyapunov\": …} — EXACTEMENT ces NEUF "
               "clés (les deux états finaux, les quatre énergies, les trois mesures), "
               "aucune de moins, aucune de plus.")
_msg_types = ("Les valeurs doivent être du bon type FINI : \"fin\" et \"jumelle_fin\" "
              "sont des vecteurs de 4 nombres finis, les 7 autres des flottants finis. "
              "Un inf/nan : une divergence s'est glissée dans les équations ou le pas ; "
              "un type farfelu : un compteur ou un texte a remplacé une valeur dans "
              "le dictionnaire.")
_msg_ancre = ("L'ORACLE d'UN PAS ne coïncide pas — ancres fermées à dt = 0.002, "
              "n = 1 : fin = (2.7999999959120134, 2.199998386380836, "
              "−4.088346712333044e-06, −0.0016136191838009642), jumelle_fin = "
              "(2.800000005912035, 2.1999983863808183, −4.0883250287755536e-06, "
              "−0.0016136192017202615), E0 = 2.472945798592662, E0jumelle = "
              "2.472945805292425, distance = 1.0000061263342364e-08 (rtol 1e-9). "
              "UN PAS, et tout est déjà là : les lancements imposés ((2.8, 2.2, 0, 0) "
              "et θ₁ + 1e-8), les DEUX énergies initiales distinctes, la première "
              "mesure. Une ancre qui rate : les lancements ou l'ordre des composantes "
              "(θ₁, θ₂, ω₁, ω₂) dérapent.")
_msg_oracle = ("L'ORACLE pas à pas ne coïncide pas : les deux séries recomputées par "
               "la suite (équations de Lagrange résolues par Cramer, dt = 0.002, "
               "n = 4000 → t = 8 s, écart initial DÉTERMINISTE 1e-8) finissent à "
               "fin ≈ (−3.421270416621245, −8.362379154308737, −0.07838487767432949, "
               "−0.3224999481633155), jumelle_fin ≈ (−3.4212688371787183, "
               "−8.362378662899218, −0.07838369524991494, −0.3224993868545869), "
               "distance = 2.109340417107988e-06 (rtol 1e-9 sur les états, 1e-6 sur "
               "la distance). Soit l'ordre des composantes n'est pas (θ₁, θ₂, ω₁, ω₂), "
               "soit la jumelle part d'un autre écart que 1e-8, soit tes équations du "
               "pendule double dérangent (relis la leçon 2 : l'ORACLE passe par "
               "Cramer).")
_msg_fidele = ("La fidélité de la PRINCIPALE manque : |Efin/E0 − 1| ≤ 1e-9 "
               "(mesuré 2.7e-12 — l'intégrateur conserve l'énergie, comme aux "
               "leçons). Un dérangement : tes équations ou ton RK4 dérillent sur "
               "cette trajectoire chaotique (relis la forme de l'énergie : le ω₁² "
               "est ENTIER).")
_msg_jumelle = ("La jumelle n'est pas fidèle À SA PROPRE E₀ : |Efinjumelle/E0jumelle − "
                "1| ≤ 1e-9 (mesuré 2.7e-12). LE PIÈGE : si tu normalises l'énergie "
                "finale de la jumelle à l'E₀ de la PRINCIPALE, tu lis 2.7e-9 — c'est "
                "un résidu du décalage initial, PAS une erreur du schéma : la jumelle "
                "a SA PROPRE énergie initiale, calculée sur SON état de départ.")
_msg_decalage = ("Le décalage initial n'est pas honnête : E0jumelle − E0 doit tomber "
                 "dans [5e-9, 9e-9] (mesuré +6.6998e-9 ≈ 2·sin(2.8)·1e-8 — décaler "
                 "θ₁ change énergétiquement l'état). Si ton E0jumelle vaut "
                 "EXACTEMENT ton E0, tu as cousu le dictionnaire à la main ou calculé "
                 "l'énergie UNE fois : calcule energie_double sur les DEUX états "
                 "initiaux, SÉPARÉMENT, avant de partir.")
_msg_cohere = ("Les mesures ne se recoupent pas : ratio == distance/1e-8 (rtol 1e-9) "
               "ET lyapunov == ln(ratio)/(n·dt) (rtol 1e-9) ET ratio ≥ 50 (mesuré "
               "210.9) ET λ ∈ [0.3, 1.5] (mesuré 0.669). Le ratio à t = 2 s (~4.6) "
               "ne disait RIEN du ratio à t = 8 s : la croissance exponentielle "
               "fluctue d'intervalles en intervalles, la moyenne se lit sur la durée "
               "LONGUE — d'où les fenêtres honnêtes, pas une valeur unique.")


# --- ORACLE INDÉPENDANT : les dérivées par Cramer + le pas chaîné en flottants purs ---
def _derivees(y):
    th1, th2, w1, w2 = [float(v) for v in y]
    d = th1 - th2
    c = math.cos(d)
    b1 = -2.0 * math.sin(th1) - math.sin(d) * w2 * w2
    b2 = -math.sin(th2) + math.sin(d) * w1 * w1
    det = 2.0 - c * c
    return [w1, w2, (b1 - c * b2) / det, (2.0 * b2 - c * b1) / det]


def _pas_oracle(y, dt):
    e0 = _derivees(y)
    p = [float(y[i]) + dt / 2.0 * e0[i] for i in range(4)]
    e1 = _derivees(p)
    p = [float(y[i]) + dt / 2.0 * e1[i] for i in range(4)]
    e2 = _derivees(p)
    p = [float(y[i]) + dt * e2[i] for i in range(4)]
    e3 = _derivees(p)
    return [float(y[i]) + dt * (e0[i] + 2.0 * e1[i] + 2.0 * e2[i] + e3[i]) / 6.0
            for i in range(4)]


def _oracle_jumelles(dt, n):
    ya = [2.8, 2.2, 0.0, 0.0]
    yb = [2.8 + 1e-8, 2.2, 0.0, 0.0]
    for _ in range(n):
        ya = _pas_oracle(ya, dt)
        yb = _pas_oracle(yb, dt)
    return ya, yb


def _energie_ref(y):
    th1, th2, w1, w2 = [float(v) for v in y]
    return (w1 * w1 + 0.5 * w2 * w2 + w1 * w2 * math.cos(th1 - th2)
            - 2.0 * math.cos(th1) - math.cos(th2))


def _fini(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) \
        and math.isfinite(float(v))


def _vec4(v):
    if not hasattr(v, "__len__") or len(v) != 4:
        return False
    return all(_fini(x) for x in v)


CLEFS = {"fin", "jumelle_fin", "E0", "Efin", "E0jumelle", "Efinjumelle",
         "distance", "ratio", "lyapunov"}

# Constantes de la suite (auto-suffisantes, imposées par la mission) :
DT_O = 0.002      # pas de temps (s)
N_O = 4000        # pas → t_final = 8 s

ANCRE = {"fin": [2.7999999959120134, 2.199998386380836, -4.088346712333044e-06,
                 -0.0016136191838009642],
         "jumelle_fin": [2.800000005912035, 2.1999983863808183,
                         -4.0883250287755536e-06, -0.0016136192017202615],
         "E0": 2.472945798592662,
         "E0jumelle": 2.472945805292425,
         "distance": 1.0000061263342364e-08}


def _anis_close(v, repere, rtol):
    try:
        w = [float(x) for x in v]
    except (TypeError, ValueError):
        return False
    return len(w) == len(repere) \
        and all(math.isclose(w[i], float(repere[i]), rel_tol=rtol, abs_tol=1e-15)
                for i in range(len(repere)))


try:
    R = espace_phases(DT_O, N_O)     # les réglages imposés, en arguments explicites
    R1 = espace_phases(DT_O, 1)      # l'ancre à UN pas
except NameError:
    R = R1 = None

ok_struct = isinstance(R, dict) and set(R.keys()) == CLEFS \
    and all(R[k] is not None for k in CLEFS)
_chk("structure : EXACTEMENT les 9 clés (fin, jumelle_fin, E0, Efin, E0jumelle, "
     "Efinjumelle, distance, ratio, lyapunov) non None", ok_struct, _msg_struct)

ok_types = False
if ok_struct:
    try:
        ok_types = _vec4(R["fin"]) and _vec4(R["jumelle_fin"]) \
            and all(_fini(R[c]) for c in ("E0", "Efin", "E0jumelle", "Efinjumelle",
                                          "distance", "ratio", "lyapunov"))
    except (TypeError, ValueError):
        ok_types = False
_chk("types conformes : deux vecteurs de 4 finis + sept flottants finis", ok_types,
     _msg_types)

ancre_ok = False
if isinstance(R1, dict):
    try:
        ancre_ok = _anis_close(R1["fin"], ANCRE["fin"], 1e-9) \
            and _anis_close(R1["jumelle_fin"], ANCRE["jumelle_fin"], 1e-9) \
            and _fini(R1["E0"]) and math.isclose(float(R1["E0"]), ANCRE["E0"],
                                                 rel_tol=1e-9, abs_tol=1e-12) \
            and _fini(R1["E0jumelle"]) \
            and math.isclose(float(R1["E0jumelle"]), ANCRE["E0jumelle"],
                             rel_tol=1e-9, abs_tol=1e-12) \
            and _fini(R1["distance"]) \
            and math.isclose(float(R1["distance"]), ANCRE["distance"],
                             rel_tol=1e-9, abs_tol=1e-15)
    except (TypeError, ValueError, KeyError):
        ancre_ok = False
_chk("ancre n = 1 : (fin, jumelle_fin, E0, E0jumelle, distance) == les formes "
     "fermées du RK4 (les DEUX E₀ distinctes incluses)", ancre_ok, _msg_ancre)

fao, fbo = _oracle_jumelles(DT_O, N_O)
oracle_ok = False
if ok_struct:
    try:
        oracle_ok = _anis_close(R["fin"], fao, 1e-9) \
            and _anis_close(R["jumelle_fin"], fbo, 1e-9) \
            and math.isclose(float(R["distance"]),
                             math.sqrt(sum((fao[i] - fbo[i]) ** 2 for i in range(4))),
                             rel_tol=1e-6, abs_tol=1e-13)
    except (TypeError, ValueError, KeyError):
        oracle_ok = False
_chk("oracle pas à pas : fin, jumelle_fin ET distance == les séries re-calculées "
     "par la suite (distance ancrée : 2.109340417107988e-06)", oracle_ok, _msg_oracle)

ok_fidele = False
if ok_struct:
    try:
        ok_fidele = abs(float(R["Efin"]) / float(R["E0"]) - 1.0) <= 1e-9
    except (TypeError, ValueError, ZeroDivisionError):
        ok_fidele = False
_chk("fidélité principale : |Efin/E0 − 1| ≤ 1e-9 (mesuré 2.7e-12)", ok_fidele,
     _msg_fidele)

ok_jum = False
if ok_struct:
    try:
        ok_jum = abs(float(R["Efinjumelle"]) / float(R["E0jumelle"]) - 1.0) <= 1e-9
    except (TypeError, ValueError, ZeroDivisionError):
        ok_jum = False
_chk("jumelle fidèle À SA PROPRE E₀ : |Efinjumelle/E0jumelle − 1| ≤ 1e-9 "
     "(mesuré 2.7e-12)", ok_jum, _msg_jumelle)

ok_decalage = False
if ok_struct:
    try:
        decalage = float(R["E0jumelle"]) - float(R["E0"])
        ok_decalage = 5e-9 <= decalage <= 9e-9
    except (TypeError, ValueError):
        ok_decalage = False
_chk("décalage initial honnête : E0jumelle − E0 ∈ [5e-9, 9e-9] (mesuré "
     "+6.6998e-9)", ok_decalage, _msg_decalage)

ok_cohere = False
if ok_struct:
    try:
        r_ = float(R["ratio"])
        d_ = float(R["distance"])
        lam = float(R["lyapunov"])
        ok_cohere = r_ > 0 \
            and math.isclose(r_, d_ / 1e-8, rel_tol=1e-9, abs_tol=1e-14) \
            and math.isclose(lam, math.log(r_) / (DT_O * N_O),
                             rel_tol=1e-9, abs_tol=1e-12) \
            and r_ >= 50.0 and 0.3 <= lam <= 1.5
    except (TypeError, ValueError):
        ok_cohere = False
_chk("cohérence ratio/lyapunov + fenêtres honnêtes : ratio ≥ 50 (mesuré 210.9) "
     "et λ ∈ [0.3, 1.5] (mesuré 0.669)", ok_cohere, _msg_cohere)
