# Référence Ch.4/L4 — solution parfaite
import time


def chrono(f, reps=3):
    f()                                # préchauffage : exécuté, NON compté
    temps = []
    for _ in range(reps):
        t0 = time.perf_counter()
        f()
        t1 = time.perf_counter()
        temps.append(t1 - t0)
    return temps
