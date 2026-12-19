import math
# Référence Ch.16/L3 — EDO raide : explicite contre implicite

Z_RK4 = 2.785293563405282


def facteur(methode, z):
    """Facteur d'amplification R(z) pour y' = −λy : explicite 1−z, RK4, implicite 1/(1+z)."""
    if methode == "explicite":
        return 1.0 - z
    if methode == "rk4":
        z2 = z * z
        return 1.0 - z + z2 / 2.0 - z2 * z / 6.0 + z2 * z2 / 24.0
    if methode == "implicite":
        return 1.0 / (1.0 + z)
    raise ValueError(methode)


def stable(methode, z):
    """Stabilité : |R(z)| ≤ 1.0 (bord INCLUS)."""
    return abs(facteur(methode, z)) <= 1.0


def integrer(lam, dt, n, methode):
    """y_n = R(λ·dt)^n par multiplications successives (y₀ = 1.0)."""
    f = facteur(methode, lam * dt)
    y = 1.0
    for _ in range(n):
        y *= f
    return y


def cout(methode, n):
    """Coût en opérations élémentaires : n, 4n, 2n."""
    return {"explicite": n, "rk4": 4 * n, "implicite": 2 * n}[methode]


def erreur(lam, dt, n, methode):
    """Erreur absolue contre la solution exacte y = exp(−λ·dt·n)."""
    return abs(integrer(lam, dt, n, methode) - math.exp(-lam * dt * n))
