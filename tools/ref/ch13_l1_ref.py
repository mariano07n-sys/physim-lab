# Référence Ch.13/L1 — solution parfaite
import time


def fps_de(ms):
    """La conversion honnête : FPS = 1000/ms — une division ARITHMÉTIQUE
    exacte qui ne tombe pas rond : fps_de(20.0) = 50.0 pile, mais
    fps_de(1000.0/60.0) = 59.99999999999999 — le budget « 60 FPS » est un
    budget flottant (1000/60 = 16.666666666666668 ms), le traiter comme
    un entier crée des verdicts faux."""
    return 1000.0 / ms


def mediane(xs):
    """La médiane = l'élément du milieu du TRI ASCENDANT — supérieure si
    la longueur est paire (sorted(xs)[len(xs)//2]) : 4.0, 1.0, 3.0, 2.0
    → 3.0. Le minimum peut être un coup de chance, la moyenne avale les
    pics : la médiane résiste au bruit."""
    t = sorted(xs)
    return t[len(t) // 2]


def chrono_complet(f, reps=3):
    """Le chronométrage honnête : UN appel de PRÉCHAUFFAGE (jetable, non
    compté — imports, caches, interprétation), puis `reps` mesures à
    time.perf_counter (horloge monotone à haute résolution, elle ne recule
    jamais), rend le dict {"mesures", "min", "mediane", "fps"} : min =
    min des mesures, mediane = médiane supérieure, fps = fps_de de la
    médiane. Les TEMPS ne sont jamais ancrés : la structure est le
    contrat, la seconde est l'opinion de la machine."""
    f()  # préchauffage : un appel jetable, non compté
    mesures = []
    for _ in range(reps):
        t0 = time.perf_counter()
        f()
        mesures.append(time.perf_counter() - t0)
    med = mediane(mesures)
    return {"mesures": mesures, "min": min(mesures), "mediane": med,
            "fps": fps_de(med)}
