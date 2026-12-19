import numpy as np

def euler_pas(f, t, y, dt):
    """Recopie ton pas d'Euler de la leçon 1 (il marche aussi sur les tableaux)."""
    # TODO : y + dt * f(t, y)
    ...

def f_osc(t, y):
    """Oscillateur harmonique (ω = 1) écrit comme système du 1er ordre :
    y = np.array([x, v]) → les dérivées sont (v, −x)."""
    x, v = y
    return np.array([v, -x])

def pas_oscillateur(y, dt):
    """Un pas d'Euler appliqué au système ENTIER : x et v avancent d'un coup."""
    # TODO : euler_pas(f_osc, 0.0, y, dt)
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
y = np.array([1.0, 0.0])
print("énergies E/E0 (x0 = 1, v0 = 0), dt = 0.3 :")
for k in range(11):
    E = 0.5 * (y[0] ** 2 + y[1] ** 2)
    print(f"  t = {k * 0.3:4.1f}   E/E0 = {E / 0.5:8.3f}")
    if k < 10:
        y = pas_oscillateur(y, 0.3)
print("formule fermée (1 + dt²)^n :", ((1.0 + 0.09) ** np.arange(11)).round(3).tolist())
print("→ elle suit ta série d'énergie PAS À PAS : Euler ne conserve pas l'énergie ici.")
