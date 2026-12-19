import numpy as np

def euler_pas(f, t, y, dt):
    """Un pas d'Euler explicite : y_{n+1} = y_n + dt·f(t_n, y_n).
    Le MÊME code doit marcher pour un nombre (EDO scalaire)
    et pour un tableau NumPy (système).
    (Résultat attendu : même nature que y.)"""
    # TODO : une seule ligne, aucune boucle, aucune condition
    ...

# Deux champs de pentes pour essayer (les leçons suivantes les réutilisent) :
def f_decroissance(t, y):
    """y' = -y : la décroissance exponentielle (leçon 2)."""
    return -y

def f_temps(t, y):
    """y' = 2t : f dépend du TEMPS (et pas de y) — piège d'arguments."""
    return 2.0 * t

# Zone de tests locale : tu peux modifier et exécuter librement
print("constante    :", euler_pas(lambda t, y: 2.5, 0.7, 1.3, 0.2),
      " (attendu : 1.8 — Euler est EXACT sur les constantes)")
print("décroissance :", euler_pas(f_decroissance, 0.3, 2.0, 0.05),
      " (attendu : 1.9 ; l'exact vaut 2·e^-0.05 ≈ 1.90243 — l'écart, c'est la dérive en germe)")

f_osc = lambda t, y: np.array([y[1], -y[0]])   # oscillateur ω = 1 : dérivées (v, -x)
sys0 = np.array([1.0, 0.0])
print("système      :", euler_pas(f_osc, 0.0, sys0, 0.25), " (attendu : [1.0 -0.25])")
print("pas nul      :", euler_pas(f_decroissance, 1.0, 2.5, 0.0), " (attendu : 2.5, inchangé)")
