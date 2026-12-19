# --- Suite de validation Ch.4/L4 « Chronométrer honnêtement » ---
import numpy as np
import time

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = "Définis `def chrono(f, reps=3)` : la suite ne peut pas s'exécuter."
_msg_prechauf = ("Il manque le PRÉCHAUFFAGE : chrono doit appeler f() UNE FOIS de plus "
                 "que `reps`, AVANT les mesures (chargement des caches/imports), sans "
                 "compter cet appel. Commence la fonction par un simple `f()`.")
_msg_long = ("La liste renvoyée doit avoir EXACTEMENT `reps` mesures : ni une de "
             "moins (préchauffage absorbé par erreur), ni une de plus.")
_msg_positif = ("Chaque temps doit être strictement positif : même une fonction "
                "rapide coûte quelques microsecondes. Mesure au bon endroit "
                "(time.perf_counter AUTOUR de l'appel).")
_msg_type = ("Renvoie une LISTE (ou un tuple) de NOMBRES flottants — pas une moyenne, "
             "pas un ndarray : l'appelant choisit min ou médiane.")
_msg_reps1 = ("Cas aux bornes : chrono(f, 1) = 1 mesure pour 2 appels (préchauffage "
              "compris). Ta boucle doit lire le paramètre `reps`, pas une constante.")

try:
    # Fonction témoin : un travail mesurable (~1 ms) + un COMPTEUR d'appels
    compteur = {"n": 0}

    def f():
        # un peu de travail pour que le temps soit non nul à coup sûr
        s = 0.0
        for k in range(2000):
            s += k * 0.5
        compteur["n"] += 1
        return s

    ts = chrono(f, 5)

    _chk("préchauffage non compté : chrono(f, 5) effectue 6 appels au total",
         compteur["n"] == 6, _msg_prechauf)

    _chk("longueur : chrono(f, 5) renvoie 5 mesures", len(ts) == 5, _msg_long)

    collection = isinstance(ts, (list, tuple))
    tout_floats = collection and all(
        isinstance(t, (int, float)) or isinstance(t, np.floating) for t in ts)
    _chk("types : une liste (ou un tuple) de flottants", tout_floats, _msg_type)

    positifs = all(float(t) > 0.0 for t in ts)
    _chk("temps strictement positifs", positifs, _msg_positif)

    ts1 = chrono(f, 1)
    _chk("reps = 1 : 1 mesure, 2 appels de plus (préchauffage + mesure) → 8 au total",
         len(ts1) == 1 and compteur["n"] == 8, _msg_reps1)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
