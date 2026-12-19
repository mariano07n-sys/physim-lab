import numpy as np

def derivee_grille(f, xs):
    """Dérivée numérique de f sur une grille uniforme xs.
    Intérieur : centré (f[i+1] − f[i−1]) / (2·Δx).
    Bords : unilatéral (f[1] − f[0]) / Δx et (f[−1] − f[−2]) / Δx."""
    # TODO : f = np.asarray(f(xs), dtype=float) ; Δx = xs[1] − xs[0]
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
xs = np.linspace(0.0, 4.0, 41)          # droite : TOUT schéma par différences est exact
d = derivee_grille(lambda t: 2.0 * t + 3.0, xs)
print("max |d − 2| sur la droite (bords inclus) :", np.abs(d - 2.0).max())

xs2 = np.linspace(0.0, np.pi, 201)
d2 = derivee_grille(np.sin, xs2)
print("erreur max (intérieur, sin) :",
      np.abs(d2[2:-2] - np.cos(xs2[2:-2])).max(), " (théorie ≈ 4.1e-5)")
