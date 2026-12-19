import numpy as np

def derivee_num(f, x, h):
    """Dérivée numérique centrée : (f(x+h) − f(x−h)) / (2h)."""
    # TODO : deux évaluations, une soustraction, une division
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
print("cos'(π/2) =", derivee_num(np.cos, np.pi / 2, 1e-3), " (attendu : ≈ −1)")
print("exp'(1) =", derivee_num(np.exp, 1.0, 1e-3), " (attendu : ≈ e ≈ 2.71828)")
