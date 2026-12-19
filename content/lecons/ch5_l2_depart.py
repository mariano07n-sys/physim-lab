import numpy as np

def euler_pas(f, t, y, dt):
    """Recopie ton pas d'Euler de la leçon 1 (une seule ligne)."""
    # TODO : y + dt * f(t, y)
    ...

def euler_serie(f, y0, dt, n, t0=0.0):
    """n pas d'affilée depuis y0 : la série y_0, y_1, …, y_n (n + 1 valeurs).
    f reçoit le temps t_k = t0 + k·dt.
    (Résultat attendu : une liste ou un tableau NumPy de longueur n + 1.)"""
    # TODO : commence la série avec y0, boucle n fois en avançant t_k à chaque pas
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
serie = euler_serie(lambda t, y: -y, 1.0, 0.25, 8)
print("série f = -y :", [round(v, 6) for v in serie])
print("produit geom :", 1.0 * (0.75 ** 8), "  exact : e^-2 =", np.exp(-2.0),
      "  → 0.75^8 < e^-2 : Euler décroît TROP vite")

serie_t = euler_serie(lambda t, y: t, 0.5, 0.25, 8)
oracle_t = 0.5 + (0.25 ** 2) * 8 * 7 / 2
print("série f = t  :", [round(v, 4) for v in serie_t], "  oracle :", oracle_t)
