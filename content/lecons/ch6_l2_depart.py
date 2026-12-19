import numpy as np

def pas_rk4(f, t, y, dt):
    """Recopie ton pas RK4 de la leçon 1 (quatre pentes chaînées, 1-2-2-1)."""
    # TODO : recopie la fonction de la leçon 1
    ...

def rk4_serie(f, y0, dt, n, t0=0.0):
    """n pas d'affilée depuis y0 avec le pas RK4 :
    la série y_0, y_1, …, y_n (n + 1 valeurs, y₀ compté).
    f reçoit le temps t_k = t0 + k·dt — le temps AVANCE à chaque itération.
    (Résultat attendu : une liste ou un tableau NumPy de longueur n + 1.)"""
    # TODO : commence la série avec y0, boucle n fois en avançant t_k à chaque pas
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
rz = 1.0 - 0.3 + 0.3**2 / 2.0 - 0.3**3 / 6.0 + 0.3**4 / 24.0   # R(−0.3)
serie = rk4_serie(lambda t, y: -y, 2.0, 0.3, 12)
print("série f = -y :", [round(v, 5) for v in serie])
print("  oracle 2·R(-0.3)^12 =", 2.0 * rz**12, "   exact 2·e^-3.6 =",
      2.0 * np.exp(-3.6), "  → la série ÉPOUSE le produit géométrique,")
print("  et ne rate l'exponentielle qu'au cinquième ordre (z⁵/120).")

serie_t = rk4_serie(lambda t, y: t, 0.5, 0.25, 8)            # y' = t, t₀ = 0
print("série f = t  : finale =", serie_t[-1], "  oracle exact :", 0.5 + 2.0**2 / 2.0,
      "  (Euler donnerait 2.25 — l'ordre 1 se voit en gros ; RK4 colle, degré ≤ 3)")
