import numpy as np

def matrice_rotation(theta):
    """Matrice de rotation 2x2 d'angle theta (en radians)."""
    # TODO : construire avec np.cos / np.sin
    ...

def applique(A, v):
    """Applique la transformation A au vecteur v."""
    # TODO : une seule opération NumPy
    ...

# --- Zone de tests locale : tu peux modifier et exécuter librement ---
theta = np.pi / 2
print("R(π/2) =")
print(matrice_rotation(theta))
print("R(π/2) @ (1,0) =", applique(matrice_rotation(theta), np.array([1.0, 0.0])),
      " (attendu : (0, 1))")
