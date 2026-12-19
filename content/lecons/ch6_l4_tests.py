# --- Suite de validation Ch.6/L4 « L'ordre qui se mesure » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def erreurs_un_pas(dt)` (en recopiant `pas_rk4` de la leçon 1) : "
              "la suite ne peut pas s'exécuter.")
_msg_struct = ("Le dictionnaire requis est erreurs = {\"euler\": …, \"rk4\": …} — "
               "EXACTEMENT ces deux clés, toutes deux non None : la suite lit les "
               "clés nommées (pas \"e\" ni \"methode_1\").")
_msg_euler = ("Forme close d'Euler manquée : à dt = 0.2, e_euler = |(1 − 0.2) − "
              "e^(−0.2)| = 0.0187307531 (atol 1e-12). Un écart gros comme le "
              "résultat : tu as mesuré à un autre pas, ou depuis une mauvaise "
              "condition initiale (y₀ ≠ 1), ou la pente de f = −y a été prise "
              "du mauvais côté.")
_msg_rk4 = ("Forme close de RK4 manquée : à dt = 0.2, e_rk4 = |R(−0.2) − e^(−0.2)| "
            "= 2.58e-06 (atol 1e-12), avec R recalculé par l'oracle via le "
            "polynôme de stabilité R(z) = 1 + z + z²/2 + z³/6 + z⁴/24. Un écart "
            "net : soit ton pas_rk4 applique une autre pondération, soit l'exact "
            "e^(−dt) a été remplacé par autre chose.")
_msg_rapide = ("Rapport RK4/Euler violé : à dt = 0.2, e_rk4 ≤ e_euler/100 "
               "(2.58e-06 contre 1.87e-02, ratio réel 7259). Une erreur RK4 du "
               "même gabarit qu'Euler : tes quatre pentes ne se chaînent pas — "
               "une seule pente, c'est Euler, et il n'y a pas d'ordre 4 là-dedans.")
_msg_ordre_eu = ("Rapport d'ordre d'Euler manqué : e(0.2)/e(0.1) = 3.872 doit "
                 "rester dans [3.5, 4.3] — l'ordre 2 attendu sur l'erreur d'UN "
                 "pas (≈ 2² = 4). Les deux mesures n'ont pas pris le même dt ou "
                 "pas la même condition : il n'y a rien à forcer, juste "
                 "découper le pas en deux et recomparer.")
_msg_ordre_rk4 = ("Rapport d'ordre de RK4 manqué : e(0.2)/e(0.1) = 31.480 doit "
                  "rester dans [28, 35] — l'erreur locale en h⁵ attendue (≈ 2⁵ = "
                  "32). Un rapport loin de 32 : tes deux appels n'ont pas mesuré "
                  "la même chose (ou le même schéma deux fois) — l'ordre 4 se "
                  "MESURE sur le rapport, il ne se décrète pas.")

try:
    e02 = erreurs_un_pas(0.2)
    struct = (isinstance(e02, dict)
              and sorted(e02.keys()) == ["euler", "rk4"]
              and e02["euler"] is not None and e02["rk4"] is not None)
    _chk("structure : dict aux clés EXACTEMENT \"euler\" et \"rk4\" (non None)",
         struct, _msg_struct)

    if struct:
        euler02 = float(e02["euler"])
        rk402 = float(e02["rk4"])

        ferme_eu = abs((1.0 - 0.2) - float(np.exp(-0.2)))
        _chk("forme close Euler : à dt = 0.2 : == |(0.8) − e^(−0.2)| = 0.0187307531 "
             "(atol 1e-12)", abs(euler02 - ferme_eu) <= 1e-12, _msg_euler)

        zz = -0.2
        stab = 1.0 + zz + zz**2 / 2.0 + zz**3 / 6.0 + zz**4 / 24.0
        ferme_rk = abs(float(stab) - float(np.exp(-0.2)))
        _chk("forme close RK4 : à dt = 0.2 : == |R(−0.2) − e^(−0.2)| = 2.58e-06 "
             "(atol 1e-12)", abs(rk402 - ferme_rk) <= 1e-12, _msg_rk4)

        _chk("RK4 ≪ Euler : erreurs[\"rk4\"] ≤ erreurs[\"euler\"]/100 à dt = 0.2 "
             "(ratio réel 7259)", rk402 <= euler02 / 100.0, _msg_rapide)

        e01 = erreurs_un_pas(0.1)
        ratio_eu = euler02 / float(e01["euler"])
        ratio_rk = rk402 / float(e01["rk4"])
        _chk("ordre mesuré d'Euler : e(0.2)/e(0.1) = 3.872 ∈ [3.5, 4.3] (≈ 2² = 4)",
             3.5 <= ratio_eu <= 4.3, _msg_ordre_eu)
        _chk("ordre mesuré de RK4 : e(0.2)/e(0.1) = 31.480 ∈ [28, 35] (≈ 2⁵ = 32, "
             "erreur locale en h⁵)", 28.0 <= ratio_rk <= 35.0, _msg_ordre_rk4)
    else:
        _chk("forme close Euler", False, _msg_euler)
        _chk("forme close RK4", False, _msg_rk4)
        _chk("RK4 ≪ Euler", False, _msg_rapide)
        _chk("ordre mesuré d'Euler", False, _msg_ordre_eu)
        _chk("ordre mesuré de RK4", False, _msg_ordre_rk4)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
