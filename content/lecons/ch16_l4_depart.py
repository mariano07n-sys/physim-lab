# Ch. 16 / Leçon 4 — Convergence et somme honnête
#
# Deux mesures de la même exigence : l'ordre observé en divisant le pas
# par deux (log₂ du rapport des erreurs) et la somme compensée de
# Neumaier contre la somme naïve — et contre math.fsum.
import math


# ---- briques recopiées de la leçon 3 (inchangées) ----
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


# ---- les briques de la leçon ----
def ratio_convergence(lam, dt, n, methode):
    """Rapport e(dt, n) / e(dt/2, 2n) — même temps final T = dt·n.
    Ancres (λ=5, dt=0.01, n=100) : explicite 1.9699300704133687,
    rk4 16.337131764800457, implicite 2.028282301343999.
    (Résultat attendu : un float > 0.)
    """
    # TODO
    ...


def ordre_observe(lam, dt, n, methode):
    """Ordre observé : log₂(ratio_convergence).
    Ancres (λ=5, dt=0.01, n=100) : explicite 0.9781444170631268,
    rk4 4.030082813259511, implicite 1.0202584641780166.
    (Résultat attendu : un float.)
    """
    # TODO
    ...


def somme_naive(xs):
    """Somme séquentielle naïve (gauche à droite).
    Ancres : [1e16, 1.0, −1e16] → 0.0 ; [1e100, 1.0, 1.0, −1e100] → 0.0 ;
    [0.1]×10 → 0.9999999999999999.
    (Résultat attendu : un float.)
    """
    # TODO
    ...


def somme_neumaier(xs):
    """Somme compensée de Neumaier : s + c.
    Ancres : [1e16, 1.0, −1e16] → 1.0 ; [1e100, 1.0, 1.0, −1e100] → 2.0 ;
    [0.1]×10 → 1.0 — et == math.fsum AU BIT sur les quatre témoins.
    (Résultat attendu : un float.)
    """
    # TODO
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
for m in ("explicite", "rk4", "implicite"):
    print(m, "ratio =", ratio_convergence(5, 0.01, 100, m),
          "ordre =", ordre_observe(5, 0.01, 100, m))
for xs in ([1e16, 1.0, -1e16], [1e100, 1.0, 1.0, -1e100], [0.1] * 10):
    print(xs[:3], "naïve =", somme_naive(xs),
          "neumaier =", somme_neumaier(xs), "fsum =", math.fsum(xs))
