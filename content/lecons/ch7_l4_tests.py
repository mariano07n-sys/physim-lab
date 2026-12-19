# --- Suite de validation Ch.7/L4 « N corps : la somme des paires » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def acc_n_corps(pos, masses)` et `def energie_n_corps(pos, "
              "vel, masses)` (la config_lagrange est fournie) : la suite ne peut "
              "pas s'exécuter.")
_msg_deux = ("La paire isolée ne pèse pas juste : deux masses 1 en (±1, 0) se tirent "
             "avec a₀ = (−0.25, 0) et a₁ = (0.25, 0) (atol 1e-12) — G·m/r² = 1/2² = "
             "0.25. Une norme qui rate : la distance n'est pas élevée au CUBE dans "
             "le quotient orienté (d/|d|³ == vecteur unitaire / r²), ou le sens "
             "i → j est inversé : l'accélération du corps i pointe VERS rⱼ.")
_msg_loi = ("La 3e loi de Newton n'est pas honorée : sur le doublet asymétrique "
            "(m = 2, 1) en (±1, 0), a₀ = (−0.25, 0) et a₁ = (0.5, 0) — donc "
            "m₀·a₀ + m₁·a₁ == 0 (atol 1e-12) ; sur la config de Lagrange, "
            "Σ mᵢ·aᵢ == 0 aussi. Une force qui ne se compense pas : un mⱼ oublié "
            "dans un des deux sens de la paire (aᵢ utilise mⱼ, aⱼ utilise mᵢ — et "
            "les DEUX fois le même |d|³).")
_msg_lag = ("Les accélérations de Lagrange ne collent pas : sur le triangle "
            "équilatéral de rayon R = 1, les trois normes valent √3/3 = "
            "0.5773502691896257 (atol 1e-9) ET la direction est PILE centrale "
            "(⟨r̂, â⟩ = −1, atol 1e-12). Une norme à côté : une boucle qui n'écarte "
            "pas le cas i == j (division par zéro), une distance non cubée, ou un "
            "rayon qui n'est pas 1.")
_msg_rigide = ("Le triangle ne tourne pas RIGIDE : intégré (ton acc_n_corps + le "
               "pas_rk4 de référence, Δt = 0.002, n = 2500, t = 5 s), les positions "
               "doivent recoller au triangle tourné de l'angle ω·5 (ω = "
               "√(√3/3)) à ≤ 1e-9 près (mesuré 5.9e-13). Une déformation : ta somme "
               "des paires dévie de la gravitation exacte — la constellation est le "
               "miroir le plus fin du chapitre.")
_msg_energie = ("L'énergie ne se tient pas : energie_n_corps sur la config de "
                "Lagrange == −√3/2 = −0.8660254037844386 (atol 1e-12), et sur la "
                "série intégrée sa dérive reste ≤ 1e-9 (mesuré 6.7e-16). Deux "
                "pièges : compter la potentielle POSITIVE (elle est NÉGATIVE, "
                "c'est elle qui lie) ou compter chaque paire DEUX fois — la somme "
                "i < j suffit, avec le signe −.")
_msg_antipode = ("L'antipode manque le rendez-vous : à la demi-période (n = 2067, "
                 "ω = √(√3/3), t ≈ 4.134 s), chaque corps s'est retrouvé À "
                 "L'OPPOSÉ de son point de départ : |pos(fin) + pos₀| ≤ 0.01 pour "
                 "les trois (mesuré 4.3e-4). Un rendez-vous raté : ta somme des "
                 "paires a tourné autour d'une autre dynamique — vérifie les "
                 "masses égales, le G = 1 et le cube de la distance.")


def _pas_rk4_ref(f, t, y, dt):
    """Le pas RK4 de référence (celui du Ch. 6, celui de la suite)."""
    k1 = f(t, y)
    k2 = f(t + dt / 2.0, y + dt * k1 / 2.0)
    k3 = f(t + dt / 2.0, y + dt * k2 / 2.0)
    k4 = f(t + dt, y + dt * k3)
    return y + dt * (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0


def _energie_ref(pos, vel, masses):
    """L'énergie N corps de la suite (indépendante aussi du code de l'étudiant)."""
    pos = np.asarray(pos, dtype=float)
    vel = np.asarray(vel, dtype=float)
    masses = np.asarray(masses, dtype=float)
    cin = 0.5 * float(np.sum(masses * (vel[:, 0] ** 2 + vel[:, 1] ** 2)))
    pot = 0.0
    n = len(masses)
    for i in range(n):
        for j in range(i + 1, n):
            pot -= masses[i] * masses[j] / math.hypot(*(pos[i] - pos[j]))
    return cin + pot


def _serie_n(acc_fn, masses, pos0, vel0, dt, n):
    """Intègre la constellation : état = [x, y, vₓ, v_y, …] aplati, le champ
    de vitesses/accélérations venant de TA acc_n_corps, le pas du RK4 de
    référence. Renvoie la liste des états aplatis."""
    pos0 = np.asarray(pos0, dtype=float)
    vel0 = np.asarray(vel0, dtype=float)
    m = len(masses)

    def f(t, y):
        pos = y[:2 * m].reshape(m, 2)
        vel = y[2 * m:].reshape(m, 2)
        a = np.asarray(acc_fn(pos, masses), dtype=float)
        return np.concatenate([vel.reshape(-1), a.reshape(-1)])

    y = np.concatenate([pos0.reshape(-1), vel0.reshape(-1)])
    out = [y.copy()]
    for _ in range(n):
        y = np.asarray(_pas_rk4_ref(f, 0.0, y, dt), dtype=float)
        out.append(y.copy())
    return out


def _w_lagrange():
    return math.sqrt(math.sqrt(3.0) / 3.0)


P3, V3, M3 = config_lagrange()
W3 = _w_lagrange()

try:
    a2 = np.asarray(acc_n_corps(np.array([[1.0, 0.0], [-1.0, 0.0]]),
                                np.array([1.0, 1.0])), dtype=float)
    ok_deux = a2.shape == (2, 2) \
        and bool(np.allclose(a2, np.array([[-0.25, 0.0], [0.25, 0.0]]),
                             rtol=0.0, atol=1e-12))
    _chk("deux corps : acc en (±1, 0), m = 1 == (−0.25, 0) et (0.25, 0) "
         "(atol 1e-12)", ok_deux, _msg_deux)

    pa = np.asarray(acc_n_corps(np.array([[1.0, 0.0], [-1.0, 0.0]]),
                                np.array([2.0, 1.0])), dtype=float)
    a3 = np.asarray(acc_n_corps(P3, M3), dtype=float)
    somme_lag = float(np.sum(M3[:, None] * a3))
    _chk("3e loi : m₀·a₀ + m₁·a₁ == 0 (doublet 2/1) ET Σ mᵢ·aᵢ == 0 (Lagrange) "
         "(atol 1e-12)",
         pa.shape == (2, 2)
         and abs(float(2.0 * pa[0][0] + 1.0 * pa[1][0])) <= 1e-12
         and abs(float(2.0 * pa[0][1] + 1.0 * pa[1][1])) <= 1e-12
         and abs(somme_lag) <= 1e-12, _msg_loi)

    normes = [float(np.linalg.norm(a)) for a in a3]
    dots = []
    for k in range(3):
        u = P3[k] / float(np.linalg.norm(P3[k]))
        if normes[k] > 0:
            v = a3[k] / float(np.linalg.norm(a3[k]))
            dots.append(float(u @ v))
    ok_lag = all(abs(v - math.sqrt(3.0) / 3.0) <= 1e-9 for v in normes) \
        and len(dots) == 3 and all(abs(dd + 1.0) <= 1e-12 for dd in dots)
    _chk("Lagrange : trois normes == √3/3 = 0.5773502691896257 (atol 1e-9) et "
         "direction PILE centrale (⟨r̂, â⟩ = −1, atol 1e-12)", ok_lag, _msg_lag)

    serie5 = _serie_n(acc_n_corps, M3, P3, V3, 0.002, 2500)
    pos5 = serie5[-1][:6].reshape(3, 2)
    ang = W3 * 5.0
    rot = np.array([[math.cos(ang), -math.sin(ang)], [math.sin(ang), math.cos(ang)]])
    rigide = (rot @ P3.T).T
    ecart = max(float(np.linalg.norm(pos5[k] - rigide[k])) for k in range(3))
    _chk("triangle rigide : après 2500 pas (t = 5 s), écart au triangle tourné "
         "de ω·5 ≤ 1e-9 (mesuré 5.9e-13)", ecart <= 1e-9, _msg_rigide)

    pos3, vel3, masses3 = config_lagrange()
    e_direct = energie_n_corps(pos3, vel3, masses3)
    e_serie = _energie_ref(serie5[-1][:6].reshape(3, 2),
                           serie5[-1][6:].reshape(3, 2), M3)
    E0n = _energie_ref(P3, V3, M3)
    ok_e = isinstance(e_direct, (int, float)) and not isinstance(e_direct, bool) \
        and math.isclose(float(e_direct), -math.sqrt(3.0) / 2.0, rel_tol=0.0, abs_tol=1e-12) \
        and abs(e_serie / E0n - 1.0) <= 1e-9
    _chk("énergie N corps : energie_n_corps == −√3/2 = −0.8660254037844386 "
         "(atol 1e-12) et dérive sur la série ≤ 1e-9 (mesuré 6.7e-16)",
         ok_e, _msg_energie)

    nhalf = round(math.pi / W3 / 0.002)
    serie_h = _serie_n(acc_n_corps, M3, P3, V3, 0.002, nhalf)
    pos_h = serie_h[-1][:6].reshape(3, 2)
    ecart_anti = max(float(np.linalg.norm(pos_h[k] + P3[k])) for k in range(3))
    _chk("antipode : à la demi-période (n = 2067, t ≈ 4.134 s), "
         "|pos(fin) + pos₀| ≤ 0.01 pour les trois (mesuré 4.3e-4)",
         ecart_anti <= 0.01, _msg_antipode)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
