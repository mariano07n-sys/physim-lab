# --- Suite de validation Ch.5/L5 « L'énergie qui dérive » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def serie_energie(dt, n, y0=…)`, en recopiant `pas_oscillateur` "
              "(leçon 3) : la suite ne peut pas s'exécuter.")
_msg_long = ("n précise le nombre de PAS : la série contient n + 1 énergies (e₀ = 1.0 "
             "compté), ici dt = 0.3 → 31 valeurs, et e[0] vaut EXACTEMENT 1.0.")
_msg_un = ("UN pas multiplie E par (1 + dt²) : pour dt = 0.4, la série = [1.0, 1.16]. "
           "Si tu obtiens 0.58 (= E/2 sans la normalisation) ou 0.116, tu as raté le "
           "division par E₀ ou un facteur 10.")
_msg_formule = ("Ta série doit suivre la formule fermée (1 + dt²)^k à 1e-9 près "
                "(relatif) : si elle PART trop lentement, tu mesures E avec un "
                "e₀ ≠ 0.5 (autre état initial) ou tu divises deux fois.")
_msg_croissance = ("Le facteur du pas vaut 1 + dt² > 1 : l'énergie CROÎT STRICTEMENT "
                   "à chaque pas. Si une valeur baisse ou revient à 1, tu repars "
                   "de y₀ ou tu mesures E/k au lieu de E_k/E₀.")
_msg_temps = ("À t = 1.5 s couvert par les deux fenêtres, la dérive est plus FORTE "
              "à grand pas : fin(dt = 0.3, n = 5) ≈ 1.539 > fin(dt = 0.1, n = 15) ≈ "
              "1.161. L'ordre inversé = tes deux appels ne couvrent pas le même temps "
              "(n·dt) ou le n compte un pas de décalage.")

try:
    e = serie_energie(0.3, 30)
    e_arr = np.asarray(e, dtype=float)
    _chk("forme : 31 valeurs pour n = 30 ; e[0] = 1.0 exactement",
         e_arr.shape == (31,) and float(e_arr[0]) == 1.0, _msg_long)

    e1 = np.asarray(serie_energie(0.4, 1), dtype=float)
    _chk("facteur d'un pas : serie_energie(0.4, 1) = [1.0, 1.16] (rel 1e-12)",
         e1.shape == (2,) and bool(np.allclose(e1, [1.0, 1.16], rtol=1e-12, atol=0.0)),
         _msg_un)

    formule = (1.0 + 0.09) ** np.arange(31)
    _chk("formule fermée : la série == (1 + dt²)^k pour dt = 0.3, n = 30 (rtol 1e-9)",
         bool(np.allclose(e_arr, formule, rtol=1e-9, atol=0.0)), _msg_formule)

    _chk("croissance stricte : e(k+1) > e(k) pour TOUTE la série",
         bool(np.all(np.diff(e_arr) > 0.0)), _msg_croissance)

    fin_gros = serie_energie(0.3, 5)[-1]    # t = 1.5 s
    fin_petit = serie_energie(0.1, 15)[-1]  # t = 1.5 s
    _chk("dérive ∝ Δt à temps fixé : fin(dt = 0.3) ≈ 1.539 > fin(dt = 0.1) ≈ 1.161 (strict)",
         fin_gros > fin_petit, _msg_temps)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
