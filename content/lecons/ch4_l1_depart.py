import numpy as np
import time

def carres_boucle(xs):
    """Somme des carrés avec une boucle `for` : une itération par élément.
    (Résultat attendu : un nombre.)"""
    # TODO : s = 0.0 puis for x in xs : s += x * x
    ...

def carres_vect(xs):
    """Le même calcul en UNE opération vectorisée NumPy."""
    # TODO : une seule expression, sans boucle
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
xs = np.arange(1.0, 101.0)
print("boucle :", carres_boucle(xs), "  vect :", carres_vect(xs), "  (attendu : 338350.0)")

grand = np.linspace(-1.0, 1.0, 4001)
t0 = time.perf_counter()
a = carres_boucle(grand)
t1 = time.perf_counter()
b = carres_vect(grand)
t2 = time.perf_counter()
print(f"4001 points → boucle : {(t1 - t0) * 1e3:.3f} ms   vect : {(t2 - t1) * 1e3:.3f} ms")
print("mêmes valeurs ?", abs(a - b) < 1e-8)
