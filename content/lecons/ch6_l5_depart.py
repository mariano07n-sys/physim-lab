import numpy as np

def pas_rk4(f, t, y, dt):
    """Recopie ton pas RK4 de la leçon 1 (ou sa série de la leçon 2 : n applications)."""
    # TODO : recopie la fonction de la leçon 1
    ...

def erreurs_ordre(dt, n):
    """L'erreur GLOBALE à TEMPS FIXÉ t = n·dt sur y' = −y depuis y₀ = 1.0 :
        erreurs["euler"] = |(1 − dt)^n  − e^(−t)|   (la série d'Euler, n pas)
        erreurs["rk4"]   = |fin_rk4     − e^(−t)|   (ta série RK4, n applications)
    n change avec dt pour garder t = n·dt CONSTANT : (0.1, 20) comme (0.025, 80)
    tombent tous deux sur t = 2 s — la seule façon de mesurer un ordre.
    (Résultat attendu : {"euler": …, "rk4": …} — le MÊME t des deux côtés.)"""
    # TODO : les deux fins de série, puis les deux écarts à e^(−n·dt)
    ...

# Zone de tests locale : alterne les réglages en gardant t = n·dt constant
e = erreurs_ordre(0.1, 20)      # t = 2.0 s
print("(dt=0.1,    n=20) :", e, "   (exact : e^-2 ≈", np.exp(-2.0), ")")
p = erreurs_ordre(0.025, 80)    # même t = 2.0 s, pas /4
print("(dt=0.025,  n=80) :", p)
print("ordre global Euler ≈", e["euler"] / p["euler"], "  → ≈ 4 : refiler le pas par 4")
r = erreurs_ordre(0.1, 20)["rk4"] / erreurs_ordre(0.025, 80)["rk4"]
print("ordre global RK4   ≈", r, "  → ≈ 4⁴ = 256 (termes correcteurs en plus)")
