# --- Suite de validation Ch.13/L4 « La loi d'Amdahl et la spécialisation » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def amdahl(p, s)`, `def plafond_amdahl(p)` et "
              "`def integrale_specialisee(n)` (profil, ncalls_de, "
              "integrale_generic et f_carre sont fournis) : la suite ne peut "
              "pas s'exécuter.")
_msg_gain = ("Le gain canonique : amdahl(0.95, 100) == 16.806722689075617 ET "
             "amdahl(0.95, 10) == 6.896551724137929 (1e-12) — ×100 sur 95 % "
             "du code ne donne que ~16.8, parce que les 5 % séquentiels "
             "restent. Recette : 1.0 / ((1.0 - p) + p / s), dans CET ORDRE.")
_msg_bornes = ("Les bornes : amdahl(0.0, 4) == 1.0 EXACTEMENT (au bit — rien "
               "à paralléliser, aucun gain), amdahl(0.8, 2) == "
               "1.6666666666666667, amdahl(0.5, 10) == 1.8181818181818181, "
               "amdahl(0.99, 1000) == 90.9918107370336 — la formule rend "
               "1.0 pour p = 0, jamais moins.")
_msg_plafond = ("Le plafond est un MUR flottant : plafond_amdahl(0.95) == "
                "19.999999999999982 (1e-9) ET != 20.0, parce que "
                "(1.0 - 0.95) == 0.050000000000000044 en flottant ; "
                "plafond_amdahl(0.5) == 2.0 pile, plafond_amdahl(0.99) == "
                "99.99999999999991, plafond_amdahl(0.0) == 1.0. Si tu rends "
                "20.0 pile, tu as RONDI — la mesure refuse ce mensonge.")
_msg_sous = ("Sous le plafond : amdahl(0.95, s) < plafond_amdahl(0.95) pour "
             "s ∈ {2, 10, 100, 1000}, ET la hiérarchie amdahl(0.95, 1000) > "
             "amdahl(0.95, 100) > amdahl(0.95, 10) — le gain grimpe avec le "
             "facteur s mais ne touche JAMAIS le plafond : plus s est grand, "
             "plus les 5 % séquentiels pèsent.")
_msg_bit = ("La spécialisation : integrale_generic(f_carre, 10000) == "
            "integrale_specialisee(10000) AU BIT (== exact), == "
            "0.33333333250000036 (1e-12), ET np.array_equal sur les deux — "
            "même résultat, aucune dégradation. Une valeur différente signale "
            "un point milieu ou un ordre d'accumulation changés : copiez le "
            "corps, ne changez QUE f(x) → x*x.")
_msg_dispatch = ("Le profil du dispatch : sous le générique, ncalls de "
                 "f_carre == 10000 (= n : un appel de dispatch par "
                 "itération) ; sous la spécialisée, ncalls de f_carre == 0 "
                 "(zéro dispatch) — la mécanique du JIT : spécialiser une "
                 "fonction chaude SUPPRIME le dispatch, le résultat reste "
                 "identique au bit. Cherche par NOM (profil du leçon 3), pas "
                 "par fichier.")


try:
    _chk("le gain canonique : amdahl(0.95, 100) == 16.806722689075617, "
         "amdahl(0.95, 10) == 6.896551724137929",
         abs(amdahl(0.95, 100) - 16.806722689075617) <= 1e-12
         and abs(amdahl(0.95, 10) - 6.896551724137929) <= 1e-12, _msg_gain)

    _chk("les bornes : 1.0 exact (p = 0), 1.6666666666666667, 1.8181818181818181, "
         "90.9918107370336",
         amdahl(0.0, 4) == 1.0
         and abs(amdahl(0.8, 2) - 1.6666666666666667) <= 1e-12
         and abs(amdahl(0.5, 10) - 1.8181818181818181) <= 1e-12
         and abs(amdahl(0.99, 1000) - 90.9918107370336) <= 1e-12, _msg_bornes)

    plaf95 = plafond_amdahl(0.95)
    _chk("le plafond PIÈGE : 19.999999999999982 (≠ 20.0), (1.0−0.95) == "
         "0.050000000000000044, 2.0 / 99.99999999999991 / 1.0",
         abs(plaf95 - 19.999999999999982) <= 1e-9 and plaf95 != 20.0
         and (1.0 - 0.95) == 0.050000000000000044
         and plafond_amdahl(0.5) == 2.0
         and abs(plafond_amdahl(0.99) - 99.99999999999991) <= 1e-9
         and plafond_amdahl(0.0) == 1.0, _msg_plafond)

    plaf = plafond_amdahl(0.95)
    _chk("sous le plafond : amdahl(0.95, s) < plafond pour s ∈ {2, 10, 100, "
         "1000} et hiérarchie croissante",
         all(amdahl(0.95, s) < plaf for s in (2, 10, 100, 1000))
         and amdahl(0.95, 1000) > amdahl(0.95, 100) > amdahl(0.95, 10),
         _msg_sous)

    ig = integrale_generic(f_carre, 10000)
    isv = integrale_specialisee(10000)
    _chk("la spécialisation identique : == au bit, == 0.33333333250000036, "
         "array_equal",
         ig == isv and abs(ig - 0.33333333250000036) <= 1e-12
         and np.array_equal([ig], [isv]), _msg_bit)

    stg = profil(lambda: integrale_generic(f_carre, 10000))
    sts = profil(lambda: integrale_specialisee(10000))
    _chk("le profil du dispatch : ncalls f_carre == 10000 sous le générique, "
         "== 0 sous la spécialisée",
         ncalls_de(stg, "f_carre") == 10000
         and ncalls_de(sts, "f_carre") == 0, _msg_dispatch)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
