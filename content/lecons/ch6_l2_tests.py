# --- Suite de validation Ch.6/L2 « La série pas à pas » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def rk4_serie(f, y0, dt, n, t0=0.0)` (en recopiant `pas_rk4` "
              "de la leçon 1) : la suite ne peut pas s'exécuter.")
_msg_premier = ("Avec n = 0 il n'y a AUCUN pas : la série ne contient QUE y₀ "
                "(longueur 1, valeur exacte). Prépare la série avant la boucle, "
                "pas à l'intérieur.")
_msg_long = ("n précise le NOMBRE DE PAS : la série contient n + 1 valeurs "
             "(y₀ compté). Ici n = 8 → 9 valeurs, tableau (ou liste) 1-D : "
             "ni n, ni n + 2.")
_msg_geo = ("Produit géométrique raté : la série doit suivre 2·R(−0.3)^k pour "
            "TOUT k (rtol 1e-9, écart flottant mesuré 3.3e-16) avec "
            "R(z) = 1 + z + z²/2 + z³/6 + z⁴/24. Si ta série se rapproche de "
            "l'exponentielle exacte 2·e^-t, tu as écrit le miroir, pas RK4 — "
            "le pas se factorise : chaque application multiplie y par R(−dt), "
            "PAS par e^(−dt) (l'écart du facteur n'arrive qu'au cinquième ordre).")
_msg_avale = ("L'exactitude intégrale manque : sur y' = t (f dépend du temps), RK4 "
              "avale le degré 1 et la série finit EXACTEMENT sur "
              "0.5 + (t₀ + n·dt)²/2 = 2.5 (atol 1e-9). Si tu obtiens "
              "2.25 = 0.5 + Δt²·n(n−1)/2, tu as implémenté Euler : sa moisson "
              "d'erreur Δt²·n(n−1)/2 trahit l'ordre 1, là où la pondération "
              "1-2-2-1 recompose l'anti-dérivée sans erreur.")
_msg_tzero = ("Le paramètre t0 doit être honoré : à t₀ = 1.0, la série de y' = t "
              "finit sur (3² − 1²)/2 = 4.0 (atol 1e-9). Si tu obtiens 4.5 = 3²/2, "
              "le temps passé à f n'était pas t₀ + k·dt mais k·dt tout court — "
              "l'indexation du temps est là pour ça.")
_msg_vite = ("Compromis sur la série : à Δt = 0.5 sur n = 20 pas, l'erreur finale "
             "RK4 (3.61e-7) doit rester au moins 50 fois SOUS celle d'Euler "
             "(4.44e-5, ratio réel 123). Trop d'erreur côté rk4 : tes pas "
             "n'appliquent pas les quatre pentes à chaque itération de la série ; "
             "trop peu côté euler : tu as mis RK4 sur les deux rails.")

try:
    s0 = rk4_serie(lambda t, y: -y, 2.0, 0.3, 0)
    try:
        long0 = len(s0)
    except Exception:
        long0 = -1
    _chk("n = 0 : la série ne contient que y₀ (longueur 1)",
         long0 == 1 and float(np.asarray(s0[0], dtype=float)) == 2.0, _msg_premier)

    s = rk4_serie(lambda t, y: -y, 1.0, 0.25, 8)
    s_arr = np.asarray(s, dtype=float)
    _chk("longueur/forme : n = 8 → 9 valeurs, tableau (ou liste) 1-D",
         s_arr.shape == (9,), _msg_long)

    rz = 1.0 - 0.3 + 0.3**2 / 2.0 - 0.3**3 / 6.0 + 0.3**4 / 24.0
    geom = np.array([2.0 * rz**k for k in range(13)])
    s12 = np.asarray(rk4_serie(lambda t, y: -y, 2.0, 0.3, 12), dtype=float)
    _chk("produit géométrique : la série == 2·R(−0.3)^k pour tout k (rtol 1e-9)",
         s12.shape == (13,) and bool(np.allclose(s12, geom, rtol=1e-9, atol=0.0)),
         _msg_geo)

    st = np.asarray(rk4_serie(lambda t, y: t, 0.5, 0.25, 8), dtype=float)
    _chk("série exacte sur y' = t : y_n == 0.5 + 2²/2 = 2.5 (atol 1e-9 — Euler donne 2.25)",
         abs(float(st[-1]) - 2.5) <= 1e-9, _msg_avale)

    st0 = np.asarray(rk4_serie(lambda t, y: t, 0.0, 0.25, 8, t0=1.0), dtype=float)
    _chk("t₀ honoré : t₀ = 1.0 → y_n == (3² − 1²)/2 = 4.0 (atol 1e-9)",
         abs(float(st0[-1]) - 4.0) <= 1e-9, _msg_tzero)

    fin_rk4 = np.asarray(rk4_serie(lambda t, y: -y, 1.0, 0.5, 20), dtype=float)
    err_rk4 = abs(float(fin_rk4[-1]) - float(np.exp(-10.0)))
    err_eu = abs(0.5**20 - float(np.exp(-10.0)))
    _chk("RK4 ≪ Euler sur la série : erreur 3.61e-7 ≤ erreur Euler/50 (4.44e-5)",
         err_rk4 <= err_eu / 50.0, _msg_vite)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
