# --- Suite de validation Ch.5/L4 « La vitesse limite » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

# Oracle INDÉPENDANT : les constantes du départ, recopiées à part.
G_O = 9.81
C_O = 0.6
VLIM_O = G_O / C_O          # 16.35 m/s
EXACT_2S = VLIM_O * (1.0 - np.exp(-C_O * 2.0))   # 11.4255 m/s à t = 2 s

_msg_undef = ("Définis `def pas_chute(v, dt)` et `def vitesses_chute(dt, n)` : "
              "la suite ne peut pas s'exécuter.")
_msg_pas = ("Un pas d'Euler : v + dt·(g − c·v) — ici g = 9.81 et c = 0.6 (γ/m, "
            "m = 1 kg). De v = 10 : 10 + 0.1·(9.81 − 6.0) = 10.381. Si tu inverse "
            "le signe du frottement, v dépasse la limite dès le pas suivant.")
_msg_forme = ("La série doit TOUCHER la forme close v_lim·(1 − (1 − h)^k), "
              "h = dt·c = 0.03, sur TOUTES les 41 valeurs (atol 1e-12) : si tu "
              "t'arrêtes à v_lim tout court, tu sautes la décroissance vers la limite.")
_msg_plafond = ("Le plafond v_lim = g/c = 16.35 est RESPECTÉ par Euler (c'est un "
                "point fixe du pas) et la série s'en approche : après 100 pas de "
                "dt = 0.05, v ≥ 0.9·v_lim. Si ta série dépasse v_lim, ton c est "
                "mal signé ; si elle plafonne trop bas, ton g est affaibli.")
_msg_convergence = ("À temps physique fixé (t = 2 s), le pas FIN doit être plus fidèle : "
                    "l'erreur renvoyée par vitesses_chute(0.02, 100) — ≈ 0.036 — doit "
                    "être plus petite que celle de (0.2, 10) ≈ 0.371. Inversé : tes "
                    "fenêtres ne couvrent pas le même temps (n·dt).")
_msg_croissance = ("Euler SURESTIME la vitesse de la chute frottée : v_euler(t) > "
                   "v_exact(t) car (1 − h)^n < e^(−c·t). Si ta fin de série est "
                   "SOUS l'exacte, tu as corrigé le schéma en route — reviens au "
                   "pas d'Euler du L1.")

try:
    p0 = pas_chute(0.0, 0.1)
    _chk("premier pas : pas_chute(0, 0.1) = 0.1·g = 0.981 (atol 1e-12)",
         abs(float(p0) - 0.981) <= 1e-12, _msg_pas)

    pe = pas_chute(10.0, 0.1)
    _chk("pas en régime établi : pas_chute(10, 0.1) = 10.381 (atol 1e-12)",
         abs(float(pe) - 10.381) <= 1e-12, _msg_pas)

    s = np.asarray(vitesses_chute(0.05, 40), dtype=float)
    h = 0.05 * C_O
    formule = VLIM_O * (1.0 - (1.0 - h) ** np.arange(41))
    _chk("série vs forme close : v(40 pas, dt = 0.05) = v_lim·(1 − (1 − h)^k), atol 1e-12",
         s.shape == (41,) and bool(np.allclose(s, formule, rtol=0.0, atol=1e-12)), _msg_forme)

    s100 = np.asarray(vitesses_chute(0.05, 100), dtype=float)
    _chk("plafond respecté : max ≤ v_lim et v(100) ≥ 0.9·v_lim",
         bool(np.all(s100 <= VLIM_O + 1e-12)) and float(s100[-1]) >= 0.9 * VLIM_O, _msg_plafond)

    s2 = np.asarray(vitesses_chute(0.02, 100), dtype=float)   # dt = 0.02, n = 100 → t = 2 s
    err_fin = abs(float(s2[-1]) - EXACT_2S)
    err_gros = abs(float(np.asarray(vitesses_chute(0.2, 10), dtype=float)[-1]) - EXACT_2S)
    _chk("convergence visible : erreur(dt = 0.02) ≈ 0.0356 < erreur(dt = 0.2) ≈ 0.371 (à t = 2 s)",
         err_fin < err_gros, _msg_convergence)

    _chk("dérive encore visible : v_euler(2 s) = 11.4611 > v_exact(2 s) = 11.4255 (strict)",
         err_fin > 0.0 and float(s2[-1]) > EXACT_2S, _msg_croissance)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
