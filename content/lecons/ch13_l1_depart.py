import time


def fps_de(ms):
    """La conversion honnête : FPS = 1000/ms — une division ARITHMÉTIQUE
    exacte qui ne tombe pas rond : fps_de(20.0) = 50.0 pile, mais
    fps_de(1000.0/60.0) = 59.99999999999999 — le budget « 60 FPS » est un
    budget flottant (1000/60 = 16.666666666666668 ms), le traiter comme
    un entier crée des verdicts faux. NE RONDISSEZ pas.
    (Résultat attendu : un float.)
    """
    # TODO : return 1000.0 / ms
    ...


def mediane(xs):
    """La médiane = l'élément du milieu du TRI ASCENDANT — supérieure si
    la longueur est paire : 4.0, 1.0, 3.0, 2.0 → 3.0. Ancres :
    [3.0, 1.0, 2.0] → 2.0, [5.0, 5.0, 1.0, 1.0, 9.0] → 5.0, [2.5] → 2.5.
    (Résultat attendu : un float.)
    """
    # TODO : t = sorted(xs) ; return t[len(t) // 2]
    ...


def chrono_complet(f, reps=3):
    """Le chronométrage honnête : UN appel de PRÉCHAUFFAGE (jetable, non
    compté — la première exécution paie imports, caches, interprétation),
    puis `reps` mesures avec time.perf_counter AUTOUR de l'appel, rend le
    dict {"mesures", "min", "mediane", "fps"} : min = min des mesures,
    mediane = médiane (fonction du dessus), fps = fps_de de la médiane.
    Les TEMPS ne sont jamais ancrés : la STRUCTURE est le contrat (le
    compteur d'appels doit afficher reps+1).
    (Résultat attendu : un dict de 4 clés.)
    """
    # TODO : f()  # préchauffage, non compté
    #        mesures = []
    #        for _ in range(reps):
    #            t0 = time.perf_counter()
    #            f()
    #            mesures.append(time.perf_counter() - t0)
    #        med = mediane(mesures)
    #        return {"mesures": mesures, "min": min(mesures),
    #                "mediane": med, "fps": fps_de(med)}
    ...


def travail_fixe():
    """Le témoin du chapitre (FOURNI, ne pas modifier) : une somme de
    4000 termes — le RÉSULTAT est ancré (3999000.0), le TEMPS ne l'est
    jamais : chronométrez-le, pas lui."""
    s = 0.0
    for k in range(4000):
        s += k * 0.5
    return s


# Zone de tests locale : tu peux modifier et exécuter librement
_compte = {"n": 0}


def compteuse():
    _compte["n"] += 1


d = chrono_complet(compteuse, 4)
print("compteur d'appels après chrono_complet(f, 4) :", _compte["n"],
      "   (attendu : 5 = reps+1 — l'appel de PRÉCHAUFFAGE, non compté)")
print("longueur des mesures :", len(d["mesures"]),
      "   (attendu : 4), toutes positives :",
      all(v > 0.0 for v in d["mesures"]))
print("clés du dict :", sorted(d.keys()),
      "   (attendu : ['fps', 'mediane', 'mesures', 'min'])")
print("fps_de(20.0) :", fps_de(20.0), "   (attendu : 50.0 pile)")
print("fps_de(1000.0/60.0) :", fps_de(1000.0 / 60.0),
      "   (attendu : 59.99999999999999 — PAS 60.0 : le budget flottant)")
print("mediane([3.0, 1.0, 2.0]) :", mediane([3.0, 1.0, 2.0]),
      "   (attendu : 2.0)")
print("mediane([4.0, 1.0, 3.0, 2.0]) :", mediane([4.0, 1.0, 3.0, 2.0]),
      "   (attendu : 3.0 — supérieure si longueur paire)")
print("travail_fixe() :", travail_fixe(), "   (attendu : 3999000.0)")
d2 = chrono_complet(travail_fixe, 5)
print("chrono du témoin : mesures", len(d2["mesures"]),
      "min ≤ médiane ≤ max :", d2["min"] <= d2["mediane"] <= max(d2["mesures"]),
      "   (attendu : 5 mesures positives, hiérarchie respectée — "
      "les temps eux-mêmes changent à chaque exécution : normal)")
