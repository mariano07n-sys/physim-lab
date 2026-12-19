import numpy as np

def pas_oscillateur(y, dt):
    """Recopie ta fonction de la leçon 3 (euler_pas sur le système [x, v], ω = 1)."""
    # TODO : recopie euler_pas, f_osc et ici : euler_pas(f_osc, 0.0, y, dt)
    ...

def serie_energie(dt, n, y0=np.array([1.0, 0.0])):
    """La série des énergies NORMALISÉES e_k = E_k / E_0 de l'oscillateur (leçon 3),
    n pas depuis y0 → n + 1 valeurs (e_0 = 1.0 pour y0 = [1, 0])."""
    # TODO : e = [1.0], boucle : état suivant (pas_oscillateur) puis E/E_0
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
e = serie_energie(0.3, 30)
print("e_30 (dt = 0.3, n = 30) :", e[-1], "   formule : (1.09)^30 =", (1.09) ** 30)
print("à t = 1.5 s : fin(dt = 0.3, n = 5) =", serie_energie(0.3, 5)[-1],
      "  fin(dt = 0.1, n = 15) =", serie_energie(0.1, 15)[-1],
      "  → la dérive est plus forte à GRAND pas.")
