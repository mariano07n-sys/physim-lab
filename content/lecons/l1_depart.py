import numpy as np

def norme(v):
    """Norme euclidienne de v, calculée à la main (Pythagore)."""
    # TODO : une ligne est possible avec np.sqrt et v.sum()
    ...

def produit_scalaire(u, v):
    """Produit scalaire u · v = somme des produits composante à composante."""
    # TODO
    ...

# --- Zone de tests locale : tu peux modifier et exécuter librement ---
v = np.array([3.0, 4.0])
print("norme((3, 4)) =", norme(v), " (attendu : 5.0)")
print("produit_scalaire((1,-2,3), (4,5,6)) =",
      produit_scalaire(np.array([1.0, -2.0, 3.0]), np.array([4.0, 5.0, 6.0])),
      " (attendu : 12.0)")
