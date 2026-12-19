# Référence L5 — solution parfaite
import numpy as np

def evolue(x0, A, n):
    x = np.asarray(x0, dtype=float).copy()
    M = np.asarray(A, dtype=float)
    traj = [x.copy()]
    for _ in range(int(n)):
        x = M @ x
        traj.append(x.copy())
    return np.array(traj)
