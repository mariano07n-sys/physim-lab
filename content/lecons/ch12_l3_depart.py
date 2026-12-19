import math
import numpy as np


def fabrique_generator(graine):
    """À RECOPIER depuis la leçon 1 (inchangé) : np.random.default_rng(graine)."""
    ...


def tirage_g(rng, n):
    """Tirer n x qui suivent la densité g(x) = eˣ/(e−1) sur [0, 1] : la
    fonction de répartition G(x) = (eˣ−1)/(e−1) s'inverse en
    CDF⁻¹(u) = log1p((e−1)·u) — tirer u uniforme et DÉFORMER : les x se
    concentrent là où g (donc f = eˣ) pèse. Ancres (graine 42, n = 4) :
    x = (0.84581445, 0.56196551, 0.90636693, 0.78767288).
    (Résultat attendu : np.ndarray de n floats dans (0, 1].)
    """
    # TODO : return np.log1p((math.e - 1.0) * rng.random(n))
    ...


def importance_exacte(rng, n):
    """L'estimateur pondéré ⟨f/g⟩_g avec g EXACTEMENT proportionnelle à
    f = eˣ : x = tirage_g(rng, n), poids w = f/g = eˣ·(e−1)/eˣ = e−1
    CONSTANT → la variance est ANNULÉE. Ancres (graine 42, n = 10000) :
    Î = 1.7182818284590449 (à un ulp de e−1), σ̂ = 2.4193883984793375e-18.
    (Résultat attendu : le couple (⟨w⟩, σ̂) — deux floats.)
    """
    # TODO : x = tirage_g(rng, n)
    #        w = np.exp(x) * (math.e - 1.0) / np.exp(x)
    #        return (w.mean(), w.std(ddof=1) / math.sqrt(n))
    ...


def importance_uniforme(rng, n):
    """g uniforme : x = u, poids w = eˣ — honnête, sans gain : c'est
    EXACTEMENT l'estimateur de la leçon 2 (même flux, même moyenne).
    Ancre (graine 42, n = 10000) : Î = 1.7132106910860385, σ̂ = 0.004907875442449364.
    (Résultat attendu : le couple (⟨w⟩, σ̂).)
    """
    # TODO : x = rng.random(n) ; w = np.exp(x)
    #        return (w.mean(), w.std(ddof=1) / math.sqrt(n))
    ...


def importance_triangulaire(rng, n):
    """g = 2x (triangulaire, CDF⁻¹(u) = √u), poids w = eˣ/(2x) — un g qui
    ne colle pas à f CONCENTRE les tirages là où f est petite : la
    variance AGGRAVE. Ancre (graine 42, n = 10000) :
    Î = 1.7104939067028957, σ̂ = 0.010499762374727812 > σ̂_uniforme.
    (Résultat attendu : le couple (⟨w⟩, σ̂).)
    """
    # TODO : x = np.sqrt(rng.random(n)) ; w = np.exp(x) / (2.0 * x)
    #        return (w.mean(), w.std(ddof=1) / math.sqrt(n))
    ...


def importance_pi(rng, n):
    """π par importance : f(x) = 4/(1+x²) sur [0, 1], g = f/π, CDF⁻¹(u) =
    tan(u·π/4) — les poids w = f·π/f = π constants → Î ≈ π à un ulp.
    Ancre (graine 42, n = 10000) : Î = 3.141592653589794, σ̂ = 9.015789899485902e-18.
    (Résultat attendu : le couple (⟨w⟩, σ̂).)
    """
    # TODO : u = rng.random(n) ; x = np.tan(u * math.pi / 4.0)
    #        f = 4.0 / (1.0 + x * x) ; w = f * math.pi / f
    #        return (w.mean(), w.std(ddof=1) / math.sqrt(n))
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
u4 = fabrique_generator(42).random(4)
print("u(4) graine 42 :", u4)
print("x = tirage_g(u) :", tirage_g(fabrique_generator(42), 4),
      "   (attendu : [0.84581445 0.56196551 0.90636693 0.78767288] — "
      "la déformation log1p)")
Ie, se = importance_exacte(fabrique_generator(42), 10000)
print("importance exacte : Î =", Ie, "σ̂ =", se,
      "   (attendu : 1.7182818284590449, σ̂ ≈ 2.4e-18 — variance ANNULÉE)")
Iu, su = importance_uniforme(fabrique_generator(42), 10000)
print("importance uniforme : Î =", Iu, "σ̂ =", su,
      "   (attendu : 1.7132106910860385 ± 0.004907875442449364 — "
      "la leçon 2, rien de plus)")
It, stt = importance_triangulaire(fabrique_generator(42), 10000)
print("importance triangulaire : Î =", It, "σ̂ =", stt,
      "   (attendu : 1.7104939067028957 ± 0.010499762374727812 — PIRE "
      "que l'uniforme : un g mal choisi aggrave)")
xf = tirage_g(fabrique_generator(42), 10000)
vf = np.exp(xf)
print("SANS poids : Î =", float(vf.mean()),
      "   (attendu : 1.854195007637917 — biaisé vers (e+1)/2 = "
      "1.8591409142295225, loin de e−1 = 1.718281828459045 : "
      "l'estimateur est ⟨f/g⟩, jamais ⟨f⟩ sous g)")
Ipi, spi = importance_pi(fabrique_generator(42), 10000)
print("π par importance : Î =", Ipi, "σ̂ =", spi,
      "   (attendu : 3.141592653589794 à 8.9e-16 de π — les poids "
      "constants font le travail)")
