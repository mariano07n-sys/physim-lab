import numpy as np

def pas_rk4(f, t, y, dt):
    """Recopie ton pas RK4 de la leçon 1 (quatre pentes chaînées, 1-2-2-1)."""
    # TODO : recopie la fonction de la leçon 1
    ...

def erreurs_un_pas(dt):
    """Les DEUX erreurs d'UN pas sur y' = −y depuis y₀ = 1.0, à l'instant dt :
        erreurs["euler"] = |(1 − dt) − e^(−dt)|     (le pas d'Euler vaut 1 − dt ici)
        erreurs["rk4"]   = |pas_rk4(·, 1.0, dt) − e^(−dt)|   (ton pas de la leçon 1)
    (Résultat attendu : le dictionnaire {"euler": …, "rk4": …} — les clés sont
    NOMMÉES, la suite les lit.)"""
    # TODO : les deux écarts à l'exact e^(−dt), mis dans le dictionnaire
    ...

# Zone de tests locale : tu peux mettre n'importe quel dt et observer
e = erreurs_un_pas(0.2)
print("dt = 0.2 :", e, "   (les formes closes : euler 0.018731, rk4 2.58e-06)")
ep = erreurs_un_pas(0.1)
print("dt = 0.1 :", ep)
print("ratio euler e(0.2)/e(0.1) ≈", e["euler"] / ep["euler"], "  → ≈ 2² = 4 : ordre 1")
print("ratio rk4   e(0.2)/e(0.1) ≈", e["rk4"] / ep["rk4"], "  → ≈ 2⁵ = 32 : ordre 4")
print("rapport euler/rk4 à dt = 0.2 ≈", e["euler"] / e["rk4"],
      "  (mille fois mieux pour quatre fois plus d'évaluations de f)")
