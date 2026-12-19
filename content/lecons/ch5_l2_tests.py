# --- Suite de validation Ch.5/L2 « N pas d'affilée » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def euler_serie(f, y0, dt, n, t0=0.0)` (et recopie `euler_pas` "
              "de la leçon 1) : la suite ne peut pas s'exécuter.")
_msg_serie = ("Chaque pas MULTIPLIE par (1 − dt) : y(k+1) = y(k) + dt·(−y(k)) "
              "= (1 − 0.25)·y(k). Si ta série se rapproche de y₀·e^-t, tu as écrit "
              "la solution exacte, PAS Euler — la série d'Euler décroît plus vite "
              "(produit géométrique y₀·(1 − dt)^n).")
_msg_long = ("n précise le NOMBRE DE PAS : la série contient n + 1 valeurs "
             "(y₀ compté). Ici n = 8 → 9 valeurs, tableau (ou liste) 1-D : "
             "ni n, ni n + 2.")
_msg_premier = ("Avec n = 0 il n'y a AUCUN pas : la série ne contient QUE y₀ "
                "(longueur 1, valeur exacte). Prépare la série avant la boucle, "
                "pas à l'intérieur.")
_msg_temps = ("f reçoit le temps t_k = t0 + k·dt (PAS k·dt tout court, PAS l'index k) : "
              "pour f(t, y) = t depuis t₀ = 0, y_n = y₀ + dt²·n(n − 1)/2 = 2.25. "
              "Si tu obtiens 3.0 ou 1.5, ton index t est décalé d'au moins un pas.")
_msg_tzero = ("Le paramètre t0 doit être honoré : à t₀ = 2.0, la somme des temps "
              "est n·t0 + dt·n(n−1)/2 → y₄ = 2.875 (pas 0.5). Si tu reviens à 2.875 "
              "en prenant t0 = 0 arbitrairement, la consigne n'est pas suivie.")
_msg_vite = ("La fin de série 0.75^8 = 0.1001 doit rester SOUS l'exacte e^-2 = 0.1353 : "
             "si ta valeur finit au-dessus (proche de l'exponentielle), tu as "
             "implémenté un schéma plus fidèle qu'Euler — impossible ici.")

try:
    s0 = euler_serie(lambda t, y: -y, 2.0, 0.1, 0)
    try:
        long0 = len(s0)
    except Exception:
        long0 = -1
    _chk("n = 0 : la série ne contient que y₀ (longueur 1)",
         (long0 == 1) and abs(float(np.asarray(s0[0], dtype=float)) - 2.0) <= 0.0,
         _msg_premier)

    s = euler_serie(lambda t, y: -y, 1.0, 0.25, 8)
    s_arr = np.asarray(s, dtype=float)
    _chk("longueur/forme : n = 8 → 9 valeurs, tableau (ou liste) 1-D",
         s_arr.shape == (9,), _msg_long)

    oracle = [1.0]
    for k in range(8):
        oracle.append(oracle[-1] * (1.0 - 0.25))
    _chk("série f = −y : y₀·(1 − dt)^k exactement (oracle produit géométrique, atol 1e-12)",
         bool(np.allclose(s_arr, np.array(oracle), rtol=0.0, atol=1e-12)), _msg_serie)

    oracle_t = [0.5]
    t = 0.0
    for k in range(8):
        oracle_t.append(oracle_t[-1] + 0.25 * t)
        t = t + 0.25
    st = np.asarray(euler_serie(lambda t, y: t, 0.5, 0.25, 8), dtype=float)
    _chk("indexation du temps : f(t, y) = t, t₀ = 0 → y_n = y₀ + dt²·n(n−1)/2 = 2.25",
         bool(np.allclose(st, np.array(oracle_t), rtol=0.0, atol=1e-12)), _msg_temps)

    oracle_t0 = [0.5]
    t = 2.0
    for k in range(4):
        oracle_t0.append(oracle_t0[-1] + 0.25 * t)
        t = t + 0.25
    st0 = np.asarray(euler_serie(lambda t, y: t, 0.5, 0.25, 4, t0=2.0), dtype=float)
    _chk("t₀ honoré : t₀ = 2.0, n = 4 → y₄ = 0.5 + Σ dt·(2.0 + k·dt) = 2.875",
         bool(np.allclose(st0, np.array(oracle_t0), rtol=0.0, atol=1e-12)), _msg_tzero)

    _chk("miroir exact : 0.75^8 = 0.10011 < e^-2 = 0.13533 (Euler décroît TROP vite)",
         float(s_arr[-1]) < float(np.exp(-2.0)), _msg_vite)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
