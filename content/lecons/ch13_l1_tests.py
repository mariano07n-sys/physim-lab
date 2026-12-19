# --- Suite de validation Ch.13/L1 « Mesurer avant d'optimiser » ---
import time

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def fps_de(ms)`, `def mediane(xs)` et "
              "`def chrono_complet(f, reps=3)` : la suite ne peut pas "
              "s'exécuter.")
_msg_prechauf = ("Il manque le PRÉCHAUFFAGE : chrono_complet doit appeler f() "
                 "UNE FOIS de plus que `reps`, AVANT les mesures (imports, "
                 "caches, interprétation), sans compter cet appel. Commence la "
                 "fonction par un simple `f()` : le compteur d'appels doit "
                 "afficher reps+1 (ici 5 pour reps = 4), pas reps.")
_msg_positif = ("Chaque mesure doit être un flottant STRICTEMENT positif : "
                "même une fonction rapide coûte quelques microsecondes. "
                "Mesure au bon endroit (time.perf_counter AUTOUR de l'appel), "
                "et rends une LISTE de floats — pas une moyenne, pas des ints.")
_msg_cles = ("Le dict doit avoir EXACTEMENT les clés {\"mesures\", \"min\", "
             "\"mediane\", \"fps\"} et être AUTO-COHÉRENT : min == min des "
             "mesures, mediane == mediane(mesures), fps == fps_de(mediane) — "
             "exactement (==), sans recalcul qui dévierait.")
_msg_conv = ("Les conversions FPS : fps_de(20.0) == 50.0 pile, fps_de(50.0) == "
             "20.0, fps_de(200.0) == 5.0, ET fps_de(1000.0/60.0) == "
             "59.99999999999999 (≠ 60.0) — le budget « 60 FPS » est un budget "
             "flottant : 1000/60 = 16.666666666666668 ms, et l'inverse rend "
             "59.99999999999999. Si tu obtiens 60.0 pile, tu as RONDI — le "
             "verdict du labo en tiendrait compte à tort.")
_msg_med = ("La médiane est l'élément du milieu du TRI ASCENDANT — "
            "supérieure si la longueur est paire : [3.0, 1.0, 2.0] → 2.0, "
            "[4.0, 1.0, 3.0, 2.0] → 3.0, [5.0, 5.0, 1.0, 1.0, 9.0] → 5.0, "
            "[2.5] → 2.5. Recette : t = sorted(xs) ; return t[len(t)//2]. "
            "Une médiane moyenne-les-deux-du-milieu rendrait 2.5 sur la "
            "longueur paire : ce n'est pas la convention ancrée.")
_msg_struct = ("Les TEMPS ne sont JAMAIS ancrés — la STRUCTURE est le contrat : "
               "travail_fixe() == 3999000.0 exactement (le RÉSULTAT, lui, est "
               "déterministe), et chrono_complet(travail_fixe, 5) rend "
               "exactement 5 mesures, toutes positives, avec "
               "min ≤ médiane ≤ max. Les secondes elles-mêmes changent à "
               "chaque exécution : c'est normal, on ne les compare jamais.")


# témoin (FOURNI aussi dans le départ, redéfini ici pour l'autonomie)
def travail_fixe():
    s = 0.0
    for k in range(4000):
        s += k * 0.5
    return s


try:
    _compte = {"n": 0}

    def f_compteuse():
        _compte["n"] += 1

    d = chrono_complet(f_compteuse, 4)
    _chk("le préchauffage compté : compteur == reps+1 (5 pour reps = 4) ET "
         "len(mesures) == 4",
         _compte["n"] == 5 and len(d["mesures"]) == 4, _msg_prechauf)

    _chk("mesures positives : liste de flottants strictement positifs",
         all(isinstance(v, float) and v > 0.0 for v in d["mesures"]),
         _msg_positif)

    _chk("clés et cohérence : {\"mesures\", \"min\", \"mediane\", \"fps\"} et "
         "auto-cohérent au bit",
         set(d.keys()) == {"mesures", "min", "mediane", "fps"}
         and d["min"] == min(d["mesures"])
         and d["mediane"] == mediane(d["mesures"])
         and d["fps"] == fps_de(d["mediane"]), _msg_cles)

    f20 = fps_de(20.0)
    f60 = fps_de(1000.0 / 60.0)
    _chk("les conversions FPS : 20.0 → 50.0, 50.0 → 20.0, 200.0 → 5.0, "
         "budget → 59.99999999999999 (≠ 60.0)",
         f20 == 50.0 and fps_de(50.0) == 20.0 and fps_de(200.0) == 5.0
         and abs(f60 - 59.99999999999999) <= 1e-12 and f60 != 60.0
         and fps_de(16.666666666666668) == 59.99999999999999, _msg_conv)

    _chk("la médiane supérieure : 2.0 / 3.0 / 5.0 / 2.5",
         mediane([3.0, 1.0, 2.0]) == 2.0
         and mediane([4.0, 1.0, 3.0, 2.0]) == 3.0
         and mediane([5.0, 5.0, 1.0, 1.0, 9.0]) == 5.0
         and mediane([2.5]) == 2.5, _msg_med)

    d6 = chrono_complet(travail_fixe, 5)
    _chk("structure sur le témoin : travail_fixe() == 3999000.0, 5 mesures "
         "positives, min ≤ médiane ≤ max — les temps jamais ancrés",
         travail_fixe() == 3999000.0 and len(d6["mesures"]) == 5
         and all(v > 0.0 for v in d6["mesures"])
         and d6["min"] <= d6["mediane"] <= max(d6["mesures"]), _msg_struct)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
