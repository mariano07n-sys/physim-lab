# Référence Ch.12/L3 — solution parfaite
import math
import numpy as np


def fabrique_generator(graine):
    """Recopiée de la leçon 1 : le générateur SEMÉ (PCG64)."""
    return np.random.default_rng(graine)


def tirage_g(rng, n):
    """Tirer n x qui suivent la densité g(x) = eˣ/(e−1) sur [0, 1] : la
    fonction de répartition G(x) = (eˣ−1)/(e−1) s'inverse en
    CDF⁻¹(u) = log1p((e−1)·u) — tirer u uniforme et DÉFORMER : les x
    se concentrent là où g (donc f) pèse."""
    return np.log1p((math.e - 1.0) * rng.random(n))


def importance_exacte(rng, n):
    """L'estimateur pondéré ⟨f/g⟩_g avec g EXACTEMENT proportionnelle à
    f = eˣ : x suit g (tirage_g), le poids w = f/g = eˣ·(e−1)/eˣ est
    CONSTANT = e−1 → la variance est ANNULÉE, σ̂ ≈ 0. Rend (⟨w⟩, σ̂)."""
    x = tirage_g(rng, n)
    w = np.exp(x) * (math.e - 1.0) / np.exp(x)
    return float(w.mean()), float(w.std(ddof=1) / math.sqrt(n))


def importance_uniforme(rng, n):
    """g uniforme : x = u, poids w = eˣ — honnête, sans gain : c'est
    exactement l'estimateur de la leçon 2 (même flux, même moyenne)."""
    x = rng.random(n)
    w = np.exp(x)
    return float(w.mean()), float(w.std(ddof=1) / math.sqrt(n))


def importance_triangulaire(rng, n):
    """g = 2x (triangulaire, CDF⁻¹(u) = √u), poids w = eˣ/(2x) — un g qui
    ne colle pas à f CONCENTRE les tirages là où f est petite : la
    variance AGGRAVE (σ̂ > cas uniforme)."""
    x = np.sqrt(rng.random(n))
    w = np.exp(x) / (2.0 * x)
    return float(w.mean()), float(w.std(ddof=1) / math.sqrt(n))


def importance_pi(rng, n):
    """π par importance : f(x) = 4/(1+x²) sur [0, 1], g = f/π, dont
    l'inverse de répartition est CDF⁻¹(u) = tan(u·π/4) — les poids
    w = f·π/f = π sont constants → σ̂ ≈ 0, Î ≈ π à un ulp."""
    u = rng.random(n)
    x = np.tan(u * math.pi / 4.0)
    f = 4.0 / (1.0 + x * x)
    w = f * math.pi / f
    return float(w.mean()), float(w.std(ddof=1) / math.sqrt(n))
