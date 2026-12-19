# --- Suite de validation du défi Ch.5 « La chute chronométrée » ---
import math

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_struct = ('Le dictionnaire requis est resultat = {"n_pas": int, "t_final": float, '
               '"v_impact": float} — exactement ces trois clés, aucune de moins.')
_msg_types = ("Types attendus : n_pas un ENTIER strictement positif (un compteur de "
              "pas), t_final et v_impact des nombres. Un compteur flottant ou un "
              "temps en chaîne : la boucle n'a pas tourné comme prévu.")
_msg_temps = ("Le temps se CUMULE pas par pas : t_final = n_pas · dt = n_pas · 0.02 "
              "(± 1e-9) — ni tapé à la main, ni recalé sur un arrondi du franchissement, "
              "ni interpolé : le compteur de pas est la source de vérité.")
_msg_pas = ("n_pas ≠ 35 : l'oracle RECONSTRUIT la série d'Euler pas à pas (même "
            "convention : la vitesse avance d'abord, la position avec l'ancienne v) "
            "et trouve x₃₄ = 1.944 < 2 ≤ x₃₅ = 2.054. Soit ta boucle s'arrête au "
            "mauvais pas (compte les pas EXACTS : ni un de moins, ni un de plus), "
            "soit tu as changé dt/H/γ — les constantes sont IMPOSÉES.")
_msg_fenetre = ("Fenêtre temporelle : le temps exact du sol s'obtient par bisection "
                "de la solution analytique x(t) (T ≈ 0.682 s), et la tolérance "
                "1.5·dt + 0.02 = 0.05 s s'applique des DEUX côtés — Euler surestime "
                "la vitesse mais retarde la position d'un pas. Hors fenêtre : "
                "t_final n'a pas été bâti sur la boucle, ou un dt/H différent a servi.")
_msg_vitesse = ("v_impact attendu ≈ 5.6345 m/s : c'est la vitesse d'Euler DU pas de "
                "franchissement (le 35e ici) — pas la moyenne des deux bords, pas "
                "la vitesse exacte, pas la vitesse limite.")
_msg_bornes = ("Vitesse d'impact hors bornes physiques : avec le frottement linéaire elle "
               "reste sous v_lim = g/γ = 16.35 m/s et bien sous le plafond √(2gH) ≈ "
               "6.26 m/s du cas SANS frottement. La fourchette vérifiée est large "
               "[3, 7] pour rester juste aux dt voisins.")
_msg_energie = ("Bilan d'énergie violé : il faut v_impact² ≤ 2·g·H = 39.24 (J/kg). "
                "Le frottement a déjà consommé sa part en route : une vitesse qui "
                "ferait MIEUX que la chute sans frottement trahit une échelle ou "
                "un signe erroné.")

# --- Oracle INDÉPENDANT (le scénario, reconstruit à la main) ---
G_O = 9.81
GAM_O = 0.6
H_O = 2.0
DT_O = 0.02
LIM_O = G_O / GAM_O          # v_lim = 16.35 m/s

x_or = [0.0]                 # x_or[k] : position après k pas (Euler, ancienne v)
v_or = [0.0]                 # v_or[k] : vitesse après k pas
v, x = 0.0, 0.0
while x < H_O and len(x_or) < 200000:
    v_new = v + DT_O * (G_O - GAM_O * v)    # ① la vitesse avance (ancienne v)
    x_new = x + DT_O * v                    # ② la position avec l'ANCIENNE v
    v, x = v_new, x_new
    v_or.append(v)
    x_or.append(x)
n_or = len(x_or) - 1         # premier index avec x ≥ H (35)


def _temps_exact():
    """Temps exact du sol, PAR BISECTION de x(t) = v_lim·(t − (1 − e^(−ct))/c)."""
    lo, hi = 0.0, 10.0
    for _ in range(200):
        tm = 0.5 * (lo + hi)
        x_tm = LIM_O * tm - (LIM_O / GAM_O) * (1.0 - math.exp(-GAM_O * tm))
        if x_tm >= H_O:
            hi = tm
        else:
            lo = tm
    return 0.5 * (lo + hi)


T_O = _temps_exact()         # ≈ 0.6821 s

struct = (isinstance(resultat, dict)
          and all(k in resultat for k in ("n_pas", "t_final", "v_impact"))
          and resultat["n_pas"] is not None and resultat["t_final"] is not None
          and resultat["v_impact"] is not None)
_chk("structure du dictionnaire « resultat » : 3 clés non None", struct, _msg_struct)

if struct:
    npas = resultat["n_pas"]
    try:
        tf = float(resultat["t_final"])
        vi = float(resultat["v_impact"])
        conv = (isinstance(npas, int) and not isinstance(npas, bool) and npas > 0
                and isinstance(resultat["t_final"], (int, float))
                and isinstance(resultat["v_impact"], (int, float)))
    except (TypeError, ValueError):
        conv = False
    _chk("types conformes : n_pas entier > 0 ; t_final et v_impact flottants",
         conv, _msg_types)

    if conv:
        _chk("cohérence interne : t_final = n_pas · 0.02 (± 1e-9)",
             abs(tf - npas * DT_O) <= 1e-9, _msg_temps)

        _chk("oracle du franchissement : n_pas = 35 (x₃₄ = 1.944 < 2 ≤ x₃₅ = 2.054)",
             npas == n_or, _msg_pas)

        _chk("fenêtre temporelle : |t_final − T_exact| ≤ 1.5·dt + 0.02 (T ≈ 0.682 s)",
             abs(tf - T_O) <= 1.5 * DT_O + 0.02, _msg_fenetre)

        _chk("vitesse d'impact : |v_impact − v_oracle(35)| ≤ 1e-6 (5.63454 m/s)",
             abs(vi - v_or[n_or]) <= 1e-6, _msg_vitesse)

        _chk("bornes physiques : 3.0 ≤ v_impact ≤ 7.0 (sous v_lim, sous √(2gH))",
             3.0 <= vi <= 7.0, _msg_bornes)

        _chk("bilan d'énergie : v_impact² ≤ 2·g·H — le frottement a consommé sa part",
             vi * vi <= 2.0 * G_O * H_O + 1e-9, _msg_energie)
