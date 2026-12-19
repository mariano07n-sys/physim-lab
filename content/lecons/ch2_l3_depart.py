import numpy as np

def borne_reste_exp(x, n):
    """Borne de Lagrange du reste de taylor_exp : max(1, e^x) · |x|^(n+1) / (n+1)!."""
    ...

# Zone de tests locale
for n in range(0, 8):
    print(f"n={n} → borne={borne_reste_exp(1.0, n):.8f}")
