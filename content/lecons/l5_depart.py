import numpy as np

def evolue(x0, A, n):
    """Retourne la trajectoire : tableau (n+1, d).
    trajectoire[0] = x0, trajectoire[k] = A^k @ x0."""
    # TODO : accumulation dans une liste, puis conversion en tableau NumPy
    ...

# --- Zone de tests locale : tu peux modifier et exécuter librement ---
x0 = np.array([1.0, 1.0])
A = np.array([[1.1, 0.0],
              [0.0, 0.5]])
traj = evolue(x0, A, 50)
print("forme :", traj.shape, " (attendu : (51, 2))")
print("état final (n=50) :", traj[-1])
