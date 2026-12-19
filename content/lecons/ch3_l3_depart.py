import numpy as np

def integrale_trapezes(f, a, b, N):
    """Recopie ta leçon 1 ici."""
    ...

def richardson(brut, fin, p):
    """Extrapolation de Richardson : (2^p · fin − brut) / (2^p − 1).
    brut = valeur au pas h ; fin = valeur au pas h/2 ; p = ordre du schéma."""
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
I10 = integrale_trapezes(np.sin, 0.0, np.pi, 10)
I20 = integrale_trapezes(np.sin, 0.0, np.pi, 20)
print("richardson(sin) =", richardson(I10, I20, 2), " (cible : 2 ; erreur ≈ 7e-6)")
print("cas artificiel  =", richardson(2.0 - 1e-4, 2.0 - 6.25e-6, 4), " (cible : 2.0)")
