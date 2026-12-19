# Ch. 16 / Leçon 3 — EDO raide : explicite contre implicite
#
# Candidat C prolongé : y' = −λy, y(0) = 1. Facteurs d'amplification
# R(z) pour z = λ·dt : explicite 1−z, RK4 1−z+z²/2−z³/6+z⁴/24,
# implicite 1/(1+z). Stabilité |R(z)| ≤ 1 (bord INCLUS).
import math

Z_RK4 = 2.785293563405282


def facteur(methode, z):
    """Facteur R(z) : "explicite" → 1 − z ; "rk4" → 1 − z + z²/2 − z³/6 + z⁴/24 ;
    "implicite" → 1/(1 + z) ; sinon ValueError.
    Ancres z = 5 : −4.0 / 13.708333333333336 / 0.16666666666666666 ;
    z = 0.5 : 0.5 / 0.6067708333333333 / 0.6666666666666666 ;
    z = 0 : 1.0 pour les trois.
    (Résultat attendu : un float.)
    """
    # TODO
    ...


def stable(methode, z):
    """Stabilité : abs(facteur(methode, z)) <= 1.0 — le bord est INCLUS.
    Ancres : z = 2.0 → |1−2| = 1.0 stable ; z = 2.0001 → instable ;
    z = 2.785293563405282 → RK4 stable (R ≈ 0.9999999999999996) ;
    z = 2.8 → RK4 instable ; z = 5 → (False, False, True).
    (Résultat attendu : un bool.)
    """
    # TODO
    ...


def integrer(lam, dt, n, methode):
    """y_n = R(λ·dt)^n par multiplications successives, y₀ = 1.0.
    Ancres (λ=50, dt=0.1, n=10, z=5) : explicite 1048576.0 (= 2²⁰),
    rk4 234340073814.263, implicite 1.6538171687920194e-08.
    (Résultat attendu : un float.)
    """
    # TODO
    ...


def cout(methode, n):
    """Coût en opérations élémentaires : n (explicite), 4n (rk4), 2n (implicite).
    Ancres n = 10 : 10 / 40 / 20 ; n = 100 : 100 / 400 / 200.
    (Résultat attendu : un int.)
    """
    # TODO
    ...


def erreur(lam, dt, n, methode):
    """Erreur absolue |y_n − exp(−λ·dt·n)|.
    Ancres (λ=5, dt=0.1, n=10, z=0.5) : explicite 0.005761384499085467,
    rk4 2.6728472295035714e-05, implicite 0.010603582916747139.
    (Résultat attendu : un float.)
    """
    # TODO
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
for z in (0.5, 2.0, 2.5, 5.0):
    print("z =", z, [(m, facteur(m, z), stable(m, z))
                     for m in ("explicite", "rk4", "implicite")])
for m in ("explicite", "rk4", "implicite"):
    print(m, "λ=50 dt=0.1 n=10 → y =", integrer(50, 0.1, 10, m),
          "coût =", cout(m, 10))
for m in ("explicite", "rk4", "implicite"):
    print(m, "λ=5 dt=0.1 n=10 → err =", erreur(5, 0.1, 10, m))
