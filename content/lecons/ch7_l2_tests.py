# --- Suite de validation Ch.7/L2 « Le pendule double : quatre équations » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def pas_rk4(f, t, y, dt)` (recopié du Ch. 6), "
              "`def f_double(t, y)`, `def double_pas(y, dt)` et "
              "`def energie_double(y)` : la suite ne peut pas s'exécuter.")
_msg_repos = ("À l'équilibre (θ1, θ2, ω1, ω2) = (0, 0, 0, 0), les quatre dérivées "
              "s'annulent EXACTEMENT : les deux bras pendent tout droit, plus "
              "rien ne bouge. Si f(0, 0, 0, 0) ≠ 0, une formule en salt : "
              "vérifie le −3 sin θ1, le −sin(θ1 − 2θ2) et le facteur den = "
              "3 − cos(2Δ).")
_msg_cramer = ("Les équations ne coïncident pas avec l'ORACLE de Lagrange "
               "(résolution de Cramer : 2θ1'' + cos Δ·θ2'' = −2 sin θ1 − "
               "sin Δ·ω2² et cos Δ·θ1'' + θ2'' = − sin θ2 + sin Δ·ω1², "
               "det = 2 − cos²Δ) : max écart mesuré ≤ 1e-12 (1.11e-16) sur les "
               "cinq états figés. Reprends la forme verrouillée terme à terme : "
               "d = θ1 − θ2, den = 3 − cos(2d), a1 = (−3 sin θ1 − sin(θ1 − 2θ2) "
               "− 2 sin d (ω2² + ω1² cos d))/den, a2 = 2 sin d (2 ω1² + "
               "2 cos θ1 + ω2² cos d)/den — et renvoie [w1, w2, a1, a2].")
_msg_pas = ("Le pas figé ne coïncide pas avec l'oracle : à dt = 0.002 depuis "
            "(1.0, 0.5, 0.0, 0.0), RK4 sur les quatre équations vaut "
            "(0.9999979473792079, 0.5000008424940379, −0.0020526210851096135, "
            "0.0008424951966417878) (rtol 1e-9). Deux soupçons : ton double_pas "
            "n'appelle pas le vrai RK4 chaîné — si tu évalues f UNE fois par "
            "pas, tes PENTES sont figées et c'est Euler déguisé — ou f_double "
            "renvoie les composantes dans le mauvais ordre : [ω1, ω2, θ1'', "
            "θ2''], jamais [θ1'', θ2'', ω1, ω2].")
_msg_energie = ("L'énergie ne colle pas aux ancres : E(1.0, 0.5, 0, 0) = "
                "−1.9581871736266523, E(2.0, 1.0, 0, 0) = 0.29199136722614505, "
                "E(0, 0, 0, 0) = −3.0 (atol 1e-12). La forme verrouillée : "
                "E = ω1² + ½ω2² + ω1·ω2·cos(Δ) − 2 cos θ1 − cos θ2 — le ω1² "
                "en ENTIER (le bras 1 emporte les deux poids) : un ½·ω1² est "
                "FAUX et tout le chapitre en descend.")
_msg_serie = ("La série de 2500 pas (Δt = 0.002, t = 5 s) doit garder "
              "|E(fin)/E₀ − 1| ≤ 1e-9 (mesuré 2.3e-14), et à MÊME Δt = 0.01, "
              "n = 500, ta RK4 doit rester ≤ 1e-8 (mesuré 1.8e-11) là où le "
              "miroir d'Euler mesuré hors leçon gonfle de +2.09e-02. Si ta "
              "dérive ressemble à celle d'Euler, tes quatre PENTES ne "
              "s'enchaînent pas : k2 doit repartir de y + dt·k1/2, k3 de "
              "y + dt·k2/2, k4 de y + dt·k3 (tout autre ordre, c'est une "
              "pente figée).")
_msg_eq = ("Un équilibre y reste : depuis (0, 0, 0, 0), la série de 100 pas "
           "(Δt = 0.01) doit être identiquement NULLE (max |y| = 0.0 exact). "
           "Une ramification du (0,0,0,0) : ton pas ajoute dt·f à un état où "
           "f = 0 — donc l'ajout est nul. Si ton résultat bouge, une f Double "
           "historique est vivante (coquille ou ordre des composantes).")


def _cramer(y):
    """ORACLE indépendant : les dérivées par résolution de Cramer des
    équations de Lagrange (m = L = g = 1) — une AUTRE route que la formule
    compacte, censée coïncider au 10⁻¹⁶ près."""
    th1, th2, w1, w2 = [float(v) for v in y]
    d = th1 - th2
    c = math.cos(d)
    b1 = -2.0 * math.sin(th1) - math.sin(d) * w2 * w2   # 2θ1'' + c·θ2'' = b1
    b2 = -math.sin(th2) + math.sin(d) * w1 * w1          # c·θ1'' +  θ2'' = b2
    det = 2.0 - c * c
    return np.array([w1, w2, (b1 - c * b2) / det, (2.0 * b2 - c * b1) / det])


def _pas_oracle(y, dt):
    """Oracle pas : RK4 chaîné sur l'oracle de Lagrange/Cramer (flottants purs)."""
    e0 = _cramer(y)
    p = np.asarray(y, dtype=float) + dt / 2.0 * e0
    e1 = _cramer(p)
    p = np.asarray(y, dtype=float) + dt / 2.0 * e1
    e2 = _cramer(p)
    p = np.asarray(y, dtype=float) + dt * e2
    e3 = _cramer(p)
    return np.asarray(y, dtype=float) + dt * (e0 + 2.0 * e1 + 2.0 * e2 + e3) / 6.0


def _energie_ref(y):
    th1, th2, w1, w2 = [float(v) for v in y]
    return (w1 * w1 + 0.5 * w2 * w2 + w1 * w2 * math.cos(th1 - th2)
            - 2.0 * math.cos(th1) - math.cos(th2))


ETATS = [(0.3, -0.2, 0.5, 0.4), (1.0, 0.5, 0.0, 0.0), (2.0, 1.0, 0.0, 0.0),
         (-0.7, 1.3, 0.2, -0.1), (3.0, 2.0, 1.1, -0.8)]

try:
    fr = np.asarray(f_double(0.0, np.array([0.0, 0.0, 0.0, 0.0])), dtype=float)
    _chk("f au repos : f(0, 0, 0, 0) == (0, 0, 0, 0) — l'équilibre pendule droit",
         fr.shape == (4,) and bool(np.allclose(fr, 0.0, rtol=0.0, atol=1e-15)),
         _msg_repos)

    mx = 0.0
    for st in ETATS:
        got = np.asarray(f_double(0.0, np.array(st)), dtype=float)
        want = _cramer(np.array(st))
        if got.shape == (4,):
            mx = max(mx, float(np.max(np.abs(got - want))))
        else:
            mx = 1.0
    _chk("formule == Cramer : f_double == l'oracle de Lagrange sur 5 états figés "
         "(max écart ≤ 1e-12, mesuré 1.11e-16)", mx <= 1e-12, _msg_cramer)

    y0 = np.array([1.0, 0.5, 0.0, 0.0])
    got = np.asarray(double_pas(y0, 0.002), dtype=float)
    oracle = _pas_oracle(y0, 0.002)
    _chk("un pas figé : double_pas((1.0, 0.5, 0, 0), 0.002) == oracle RK4 "
         "(rtol 1e-9)", got.shape == (4,)
         and bool(np.allclose(got, oracle, rtol=1e-9, atol=1e-12)), _msg_pas)

    okE = True
    for st, val in (((1.0, 0.5, 0.0, 0.0), -1.9581871736266523),
                    ((2.0, 1.0, 0.0, 0.0), 0.29199136722614505),
                    ((0.0, 0.0, 0.0, 0.0), -3.0)):
        v = energie_double(np.array(st))
        okE = okE and isinstance(v, (int, float)) \
            and math.isclose(float(v), val, rel_tol=0.0, abs_tol=1e-12)
    _chk("énergie : E(1.0, 0.5, 0, 0) = −1.9581871736266523, E(2.0, 1.0, 0, 0) = "
         "0.29199136722614505, E(0, 0, 0, 0) = −3.0 (atol 1e-12)", okE, _msg_energie)

    y5 = y0.copy()
    E0 = _energie_ref(y5)
    for _ in range(2500):
        y5 = np.asarray(double_pas(y5, 0.002), dtype=float)
    derive_fine = abs(_energie_ref(y5) / E0 - 1.0)
    y10 = y0.copy()
    for _ in range(500):
        y10 = np.asarray(double_pas(y10, 0.01), dtype=float)
    derive_gros = abs(_energie_ref(y10) / E0 - 1.0)
    # miroir Euler mesuré hors leçon (pour l'affichage du message) :
    ye = y0.copy()
    for _ in range(500):
        ye = ye + 0.01 * _cramer(ye)
    euler_miroir = abs(_energie_ref(ye) / E0 - 1.0)
    _chk("série fidèle + RK4 ≪ Euler : dérive ≤ 1e-9 (2500 pas, Δt = 0.002) et "
         "≤ 1e-8 (500 pas, Δt = 0.01 — Euler miroir : 2.09e-02)",
         derive_fine <= 1e-9 and derive_gros <= 1e-8, _msg_serie)

    yq = np.array([0.0, 0.0, 0.0, 0.0])
    for _ in range(100):
        yq = np.asarray(double_pas(yq, 0.01), dtype=float)
    _chk("équilibre vivant : la série depuis (0, 0, 0, 0) reste identiquement nulle",
         yq.shape == (4,) and float(np.max(np.abs(yq))) == 0.0, _msg_eq)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
