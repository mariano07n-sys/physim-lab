# Référence Ch.16/L4 — Convergence et somme honnête
import math


def facteur(methode, z):
    if methode == "explicite":
        return 1.0 - z
    if methode == "rk4":
        z2 = z * z
        return 1.0 - z + z2 / 2.0 - z2 * z / 6.0 + z2 * z2 / 24.0
    if methode == "implicite":
        return 1.0 / (1.0 + z)
    raise ValueError(methode)


def integrer(lam, dt, n, methode):
    f = facteur(methode, lam * dt)
    y = 1.0
    for _ in range(n):
        y *= f
    return y


def erreur(lam, dt, n, methode):
    return abs(integrer(lam, dt, n, methode) - math.exp(-lam * dt * n))


def ratio_convergence(lam, dt, n, methode):
    """Rapport e(dt, n) / e(dt/2, 2n) : même temps final T = dt·n."""
    e1 = erreur(lam, dt, n, methode)
    e2 = erreur(lam, dt / 2.0, 2 * n, methode)
    return e1 / e2


def ordre_observe(lam, dt, n, methode):
    """Ordre observé : log₂ du rapport de convergence."""
    return math.log2(ratio_convergence(lam, dt, n, methode))


def somme_naive(xs):
    """Somme séquentielle naïve (gauche à droite)."""
    s = 0.0
    for x in xs:
        s += x
    return s


def somme_neumaier(xs):
    """Somme compensée de Neumaier : accumulateur + compensation."""
    s = 0.0
    c = 0.0
    for x in xs:
        t = s + x
        if abs(s) >= abs(x):
            c += (s - t) + x
        else:
            c += (x - t) + s
        s = t
    return s + c
