import numpy as np

def pas_rk4(f, t, y, dt):
    """Un pas de Runge-Kutta d'ordre 4 (le schéma classique) : quatre pentes
    évaluées EN CHAÎNE, puis la synthèse pondérée 1-2-2-1 :
        k1 = f(t, y)                      (la pente du début — celle d'Euler)
        k2 = f(t + dt/2, y + dt·k1/2)     (le milieu, prédit par k1)
        k3 = f(t + dt/2, y + dt·k2/2)     (le milieu, reparti de k2)
        k4 = f(t + dt,   y + dt·k3)       (la fin, prédite par k3)
        y_{n+1} = y + dt/6 · (k1 + 2·k2 + 2·k3 + k4)
    Le MÊME code doit marcher pour un nombre (EDO scalaire)
    et pour un tableau NumPy (système).
    (Résultat attendu : même nature que y.)"""
    # TODO : quatre appels de f chaînés, puis la synthèse pondérée
    ...

# Trois champs de pentes pour essayer (les leçons suivantes les réutilisent) :
def f_decroissance(t, y):
    """y' = -y : la décroissance exponentielle (miroir R(−dt) des leçons 2-5)."""
    return -y

def f_temps(t, y):
    """y' = t : f dépend du TEMPS (quadrature — le degré 1 en t est avalé)."""
    return t

def f_osc(t, y):
    """Oscillateur harmonique ω = 1 : y = [x, v], dérivées (v, −x)."""
    return np.array([y[1], -y[0]])

# Zone de tests locale : tu peux modifier et exécuter librement
print("constante    :", pas_rk4(lambda t, y: 2.5, 0.7, 1.3, 0.2),
      " (attendu : 1.8 — sur f constante les quatre pentes coïncident)")
print("décroissance :", pas_rk4(f_decroissance, 0.0, 2.0, 0.25),
      " (attendu : 1.5576171875 ; l'exact vaut 2·e^-0.25 ≈ 1.55760157 :")
print("               écart RK4 ≈ 1.6e-5, là où Euler (1.5) rate de 5.8e-2)")
print("quadrature   :", pas_rk4(f_temps, 1.3, 0.9, 0.37),
      " (attendu :", 0.9 + (1.67**2 - 1.3**2) / 2.0, "— la règle de Simpson déguisée)")
print("système      :", pas_rk4(f_osc, 0.0, np.array([1.0, 0.0]), 0.25),
      " (attendu : [0.9689, -0.2474] — la matrice M₄ de la leçon 3)")
print("pas nul      :", pas_rk4(f_decroissance, 1.0, 2.5, 0.0), " (attendu : 2.5, inchangé)")
