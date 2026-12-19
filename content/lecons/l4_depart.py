import numpy as np

def produit_hermitien(u, v):
    """Produit hermitien <u|v> = somme de conj(u_i) * v_i."""
    # TODO : sans np.vdot d'abord (np.conj + somme), puis compare
    ...

def est_hermitienne(A, tol=1e-10):
    """True si A est égale à sa transposée conjuguée."""
    ...

# --- Zone de tests locale : tu peux modifier et exécuter librement ---
u = np.array([1.0, 1j])
print("⟨u|u⟩ =", produit_hermitien(u, u), " (attendu : 2.0)")
A = np.array([[1.0, 2.0 + 1j],
              [2.0 - 1j, 3.0]])
print("est_hermitienne(A) =", est_hermitienne(A), " (attendu : True)")
