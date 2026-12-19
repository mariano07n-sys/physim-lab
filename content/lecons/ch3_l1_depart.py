import numpy as np

def integrale_trapezes(f, a, b, N):
    """∫[a,b] f(x)·dx par la règle des trapèzes : N tranches = N+1 points.
    Poids : 1/2 pour f(a) et f(b), 1 pour chaque point intérieur."""
    # TODO : np.linspace puis pondération des deux bords à 1/2
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
print(integrale_trapezes(lambda x: x, 0.0, 1.0, 20), " (attendu : 0.5 exactement)")
print(integrale_trapezes(np.sin, 0.0, np.pi, 10), "  (attendu : ≈ 2)")
for n in (10, 100):
    print("N =", n, "→ erreur =",
          abs(integrale_trapezes(np.exp, 0.0, 1.0, n) - (float(np.exp(1.0)) - 1.0)))
