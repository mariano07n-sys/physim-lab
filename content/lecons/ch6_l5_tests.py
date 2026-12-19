# --- Suite de validation Ch.6/L5 « L'erreur à temps fixé » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def erreurs_ordre(dt, n)` (en recopiant `pas_rk4` de la "
              "leçon 1) : la suite ne peut pas s'exécuter.")
_msg_struct = ("Le dictionnaire requis est erreurs = {\"euler\": …, \"rk4\": …} — "
               "EXACTEMENT ces deux clés, toutes deux non None : la suite lit les "
               "clés nommées, pas des positions.")
_msg_euler = ("Forme close globale d'Euler manquée : à dt = 0.1, n = 20 (t = 2 s "
              "FIXÉ), e_euler = |(1 − 0.1)^20 − e^(−2)| = 1.3759e-02 (atol 1e-12). "
              "Un écart net : la série n'a fait ni 20 ni la même multiplication "
              "(1 − dt) à chaque pas, ou le t de l'exact n'a pas suivi n·dt.")
_msg_rk4 = ("Forme close globale de RK4 manquée : à dt = 0.1, n = 20, e_rk4 = "
            "|R(−0.1)^20 − e^(−2)| = 2.4519e-07 (atol 1e-12 — les séries "
            "flottantes coïncident à ~1e-15 près, mesuré). Trop d'erreur : tes "
            "n applications de pas n'ont pas toutes repris le MÊME pas_rk4 ; "
            "trop peu : l'exact a été remplacé par autre chose que e^(−n·dt).")
_msg_rapide = ("Rapport RK4/Euler global violé : à dt = 0.2, n = 10, e_rk4 ≤ "
               "e_euler/100 (4.2652e-06 contre 2.7961e-02, ratio réel 6556). "
               "Une erreur RK4 du gabarit d'Euler sur 10 pas : les quatre pentes "
               "ne se chaînent pas dans ta boucle de série.")
_msg_ordre_rk4 = ("Rapport global de RK4 manqué : e(0.1, 20)/e(0.025, 80) = 272.5 "
                  "doit rester dans [250, 290] — l'ordre 4 : ≈ 4⁴ = 256, et les "
                  "termes correcteurs (en Δt⁵ et au-delà) tirent le rapport un "
                  "PEU au-dessus de l'asymptote. Un rapport de 4 (ou de 272 via "
                  "euler) : les deux réglages n'ont pas couvert le MÊME temps "
                  "fixé t = 2 s, ou les deux erreurs lisent le même schéma.")
_msg_ordre_eu = ("Rapport global d'Euler manqué : e(0.2, 10)/e(0.05, 40) = 4.0980 "
                 "doit rester dans [3.7, 4.4] — l'ordre 1 : ≠ 4 car l'ordre "
                 "global d'Euler perd un rang sur l'erreur locale (ordre 2 → "
                 "ordre 1). Hors couloir : les temps n·dt des deux réglages "
                 "diffèrent (un 2.0 et un 2.25 par exemple) ou le pas n'a pas ; "
                 "le classement 272 contre 4 fait le verdict.")

try:
    e02 = erreurs_ordre(0.1, 20)          # t = 2 s
    struct = (isinstance(e02, dict)
              and sorted(e02.keys()) == ["euler", "rk4"]
              and e02["euler"] is not None and e02["rk4"] is not None)
    _chk("structure : dict aux clés EXACTEMENT \"euler\" et \"rk4\" (non None)",
         struct, _msg_struct)

    if struct:
        eu01 = float(e02["euler"])
        rk01 = float(e02["rk4"])

        ferme_eu = abs(float((1.0 - 0.1)**20) - float(np.exp(-2.0)))
        _chk("forme close Euler : dt = 0.1, n = 20 : == |(0.9)^20 − e^(−2)| = "
             "1.3759e-02 (atol 1e-12)", abs(eu01 - ferme_eu) <= 1e-12, _msg_euler)

        zz = -0.1
        stab = 1.0 + zz + zz**2 / 2.0 + zz**3 / 6.0 + zz**4 / 24.0
        ferme_rk = abs(float(stab**20) - float(np.exp(-2.0)))
        _chk("forme close RK4 : dt = 0.1, n = 20 : == |R(−0.1)^20 − e^(−2)| = "
             "2.4519e-07 (atol 1e-12)", abs(rk01 - ferme_rk) <= 1e-12, _msg_rk4)

        g02 = erreurs_ordre(0.2, 10)      # t = 2 s
        _chk("RK4 ≪ Euler en global : à dt = 0.2, n = 10 : erreurs[\"rk4\"] ≤ "
             "erreurs[\"euler\"]/100 (ratio réel 6556)",
             float(g02["rk4"]) <= float(g02["euler"]) / 100.0, _msg_rapide)

        petit = erreurs_ordre(0.025, 80)  # même t = 2 s, pas /4
        ratio_rk = rk01 / float(petit["rk4"])
        _chk("ordre global de RK4 : e(0.1, 20)/e(0.025, 80) = 272.5 ∈ [250, 290] "
             "(≈ 4⁴ = 256, termes correcteurs)", 250.0 <= ratio_rk <= 290.0,
             _msg_ordre_rk4)

        gros = erreurs_ordre(0.05, 40)    # même t = 2 s
        ratio_eu = float(g02["euler"]) / float(gros["euler"])
        _chk("ordre global d'Euler : e(0.2, 10)/e(0.05, 40) = 4.0980 ∈ [3.7, 4.4] "
             "(≈ 4) ; le classement fait 272 contre 4",
             3.7 <= ratio_eu <= 4.4, _msg_ordre_eu)
    else:
        _chk("forme close Euler", False, _msg_euler)
        _chk("forme close RK4", False, _msg_rk4)
        _chk("RK4 ≪ Euler en global", False, _msg_rapide)
        _chk("ordre global de RK4", False, _msg_ordre_rk4)
        _chk("ordre global d'Euler", False, _msg_ordre_eu)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
