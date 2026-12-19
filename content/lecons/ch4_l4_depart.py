import numpy as np
import time

def chrono(f, reps=3):
    """Chronomètre honnête : 1 appel de PRÉCHAUFFAGE (non compté), puis `reps`
    mesures avec time.perf_counter ; renvoie la LISTE des temps en secondes."""
    # TODO : un appel f() d'abord (préchauffage), puis la boucle de mesures
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
xs = np.arange(1.0, 51.0)
ts = chrono(lambda: sum(v * v for v in xs), 4)
print("temps de la somme (secondes) :", ts, "  s")

def corrige():
    x2 = np.linspace(0.0, 1.0, 2000)
    return float(np.sum(x2 * x2))

print("min des 3 mesures NumPy :", min(chrono(corrige, 3)), " s")
