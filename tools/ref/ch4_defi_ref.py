# Référence Ch.4/minidéfi — solution parfaite
import time

import numpy as np

N_DUEL = 200_000


def duel_boucle(xs):
    s = 0.0
    for x in xs:
        s += x * x
    return s


def duel_vect(xs):
    return float(np.sum(xs * xs))


def duel_dot(xs):
    return float(np.dot(xs, xs))


def chrono(f, reps=3):
    f()                                # préchauffage : exécuté, NON compté
    temps = []
    for _ in range(reps):
        t0 = time.perf_counter()
        f()
        t1 = time.perf_counter()
        temps.append(t1 - t0)
    return temps


# La grille est allouée UNE fois, HORS chronométrage.
xs = np.arange(1.0, N_DUEL + 1.0)
t_boucle = min(chrono(lambda: duel_boucle(xs), 3))
t_vect = min(chrono(lambda: duel_vect(xs), 3))
t_dot = min(chrono(lambda: duel_dot(xs), 3))

duel = {
    "t_boucle": t_boucle,
    "t_vect": t_vect,
    "t_dot": t_dot,
    "ratio": t_boucle / min(t_vect, t_dot),
}
