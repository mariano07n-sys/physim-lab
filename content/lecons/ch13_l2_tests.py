# --- Suite de validation Ch.13/L2 « Complexité : compter les opérations » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def paires(n)`, `def paires_directes(n)`, "
              "`def facteur_croissance(compte, n)` et `def poids_octets(n)` : "
              "la suite ne peut pas s'exécuter.")
_msg_paires = ("Les paires uniques : paires(n) = n·(n−1)//2 — 45 (n=10), 4950 "
               "(n=100), 19900 (n=200), 499500 (n=1000), en INT (division "
               "entière //). Si tu rends un float (division /), le type saute ; "
               "si tu oublies le −1, n·n//2 donne 5000 à n = 100 au lieu de "
               "4950 (la paire (i, i) n'existe pas).")
_msg_naif = ("Le double comptage du moteur naïf : paires_directes(n) = n·(n−1) "
             "— 9900 à n = 100, et le ratio paires_directes/paires == 2.0 "
             "EXACTEMENT (10 et 1000 aussi) : chaque paire est évaluée DEUX "
             "fois, (i, j) puis (j, i). Un ratio différent signale une formule "
             "fausse (n*n, n*(n+1), un /2 qui traîne).")
_msg_lin = ("Le facteur linéaire : facteur_croissance(lambda n: n, 1000) == 2.0 "
            "EXACTEMENT — taille ×2 → coût ×2, la signature de O(N). La "
            "recette est compte(2·n)/compte(n) en division FLOTTANTE : un "
            "compte(2n) − compte(n) rendrait 1000 (une différence, pas un "
            "facteur).")
_msg_quad = ("Le facteur quadratique : facteur_croissance(lambda n: n*n, 1000) "
             "== 4.0 EXACTEMENT ET facteur_croissance(paires, 1000) == "
             "4.002002002002002 (1e-12) — ×4 sur un doublement = O(N²), et le "
             "terme −n laisse une trace mesurable (499500 × 4 = 1998000, pas "
             "1999000 : d'où le 4.002...).")
_msg_espace = ("L'espace linéaire : poids_octets(1000) == 8000 EXACTEMENT "
               "(int), == int(np.zeros(1000).nbytes), itemsize float64 == 8, "
               "ET np.zeros(100000).nbytes / np.zeros(1000).nbytes == 100.0 — "
               "cinq tableaux float64 (x, y, vx, vy, m) à 8 octets : "
               "l'ESPACE croît linéairement, le temps ne l'est pas.")
_msg_mur = ("Le lattice du labo : ceil(√n) vaut 10 (n=100), 15 (n=200), 40 "
            "(n=1600), avec k·k ≥ n dans les trois cas — l'état initial tient "
            "dans k·k cases. ET paires(1600) == 1279200 : à N = 1600 le labo "
            "affiche 1 279 200 paires — LE MUR que le curseur fait vivre.")


try:
    _chk("les paires exactes : 45 / 4950 / 19900 / 499500 en int",
         paires(10) == 45 and paires(100) == 4950 and paires(200) == 19900
         and paires(1000) == 499500
         and isinstance(paires(100), int), _msg_paires)

    _chk("le double comptage : paires_directes(100) == 9900, ratio 2.0 EXACT",
         paires_directes(100) == 9900
         and paires_directes(10) / paires(10) == 2.0
         and paires_directes(1000) / paires(1000) == 2.0, _msg_naif)

    _chk("le facteur linéaire : compte = n → 2.0 EXACTEMENT",
         facteur_croissance(lambda n: n, 1000) == 2.0, _msg_lin)

    _chk("le facteur quadratique : compte = n·n → 4.0, compte = paires → "
         "4.002002002002002",
         facteur_croissance(lambda n: n * n, 1000) == 4.0
         and abs(facteur_croissance(paires, 1000) - 4.002002002002002) <= 1e-12,
         _msg_quad)

    _chk("l'espace linéaire : poids 8000 == np.zeros(1000).nbytes, itemsize 8, "
         "ratio 1e5/1e3 == 100.0",
         poids_octets(1000) == 8000
         and poids_octets(1000) == int(np.zeros(1000).nbytes)
         and np.dtype(np.float64).itemsize == 8
         and np.zeros(100000).nbytes / np.zeros(1000).nbytes == 100.0,
         _msg_espace)

    k100 = int(math.ceil(math.sqrt(100)))
    k200 = int(math.ceil(math.sqrt(200)))
    k1600 = int(math.ceil(math.sqrt(1600)))
    _chk("le lattice du labo : k = 10 / 15 / 40, k·k ≥ n, paires(1600) == "
         "1279200 — le mur du curseur",
         k100 == 10 and k200 == 15 and k1600 == 40
         and k100 * k100 >= 100 and k200 * k200 >= 200
         and k1600 * k1600 >= 1600 and paires(1600) == 1279200, _msg_mur)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
