import numpy as np

def pas_rk4(f, t, y, dt):
    """Un pas de RK4 — recopie ta fonction du Chapitre 6 (quatre pentes
    chaînées k1 → k2 → k3 → k4, synthèse pondérée 1-2-2-1)."""
    # TODO : recopie ta fonction pas_rk4 du Chapitre 6
    ...

def f_kepler(t, y):
    """La gravitation de Kepler (GM = 1 posé) réduite à l'ordre 1 :
    y = [x, y, vₓ, v_y] et f = [vₓ, v_y, −x/r³, −y/r³], avec r = √(x² + y²).
    t est ignoré : le champ ne dépend pas du temps (l'étoile est immobile)."""
    r = float(np.hypot(y[0], y[1]))
    return np.array([y[2], y[3], -y[0] / r**3, -y[1] / r**3])

def kepler_pas(y, dt):
    """UN pas de RK4 sur f_kepler : y = [x, y, vₓ, v_y] → le pas suivant
    [x⁺, y⁺, vₓ⁺, v_y⁺]. Toujours TON pas_rk4 du Chapitre 6, sans le changer.
    (Résultat attendu : un tableau NumPy de 4 composantes.)"""
    # TODO : une ligne — pas_rk4(f_kepler, 0.0, np.asarray(y, float), dt)
    ...

def kepler_serie(y0, dt, n):
    """La liste COMPLÈTE des états : [y₀] au départ, puis n applications de
    kepler_pas — n + 1 valeurs (la série du Chapitre 6, leçon 2, au banc
    gravitationnel)."""
    # TODO : la boucle — chaque nouvel état rejoint la liste
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
rep = np.array([1.0, 0.0, 0.0, 1.0])
print("un pas :", kepler_pas(rep, 0.002))
print("   (attendu : [0.999998, 0.002, -0.002, 1.0] — l'attraction plie vₓ de −dt·GM/r²…)")
orbite = kepler_serie(rep, 0.002, 2000)
rr = [np.hypot(p[0], p[1]) for p in orbite]
print("orbite circulaire : dérive max de r =", max(abs(r - 1.0) for r in rr),
      "  (attendu : ~5e-13 — l'orbite ronde ne bouge presque pas)")
retour = kepler_serie(rep, 2.0 * np.pi / 1000.0, 1000)[-1]
print("retour après T = 2π : écart =", np.hypot(retour[0] - rep[0], retour[1] - rep[1]),
      "  (attendu : ~2e-10 — l'orbite REFERME exactement sa course)")
