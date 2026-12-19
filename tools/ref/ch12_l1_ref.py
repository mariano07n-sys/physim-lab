# Référence Ch.12/L1 — solution parfaite
import numpy as np


def fabrique_generator(graine):
    """Le générateur SEMÉ : np.random.default_rng(graine) fabrique un objet
    Generator (PCG64). La même graine rend la MÊME suite, toujours — le
    hasard est un calcul, donc reproductible. JAMAIS le flux legacy global
    (np.random.seed + np.random.*) : il avance tout seul, sans toi, et deux
    appels ne rendront jamais la même chose."""
    return np.random.default_rng(graine)


def uniformes(rng, n):
    """n uniformes dans [0, 1) tirés du rng PASÉ en argument."""
    return rng.random(n)


def estime_pi_rejet(rng, n):
    """π par rejet dans le carré [−1, 1)² : x = 2u−1 PUIS y = 2u−1 DANS
    CET ORDRE (le flux consomme les n premiers uniformes pour x, les n
    suivants pour y), dedans si x² + y² ≤ 1, π̂ = 4·dedans/n — le carré
    a une aire 4, le disque une aire π : la fraction dedans × 4 estime π."""
    x = rng.random(n) * 2.0 - 1.0
    y = rng.random(n) * 2.0 - 1.0
    dedans = int(((x * x + y * y) <= 1.0).sum())
    return 4.0 * dedans / n


def freq_somme_des(rng, n):
    """Deux dés tirés du MÊME flux : d1 = rng.integers(1, 7, size=n) PUIS
    d2 = rng.integers(1, 7, size=n) — deux tirages SUCCESSIFS du même
    générateur (deux générateurs à la même graine rendraient des suites
    IDENTIQUES : la somme serait toujours paire, la fréquence du 7
    tomberait à 0 — le piège de la graine dupliquée). Rend le TABLEAU
    des n sommes d1 + d2 ; la fréquence du 7 se lit (sommes == 7).mean()."""
    d1 = rng.integers(1, 7, size=n)
    d2 = rng.integers(1, 7, size=n)
    return d1 + d2
