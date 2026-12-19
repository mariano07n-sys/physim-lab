# Référence Ch.12/L2 — solution parfaite
import math
import numpy as np


def fabrique_generator(graine):
    """Recopiée de la leçon 1 : le générateur SEMÉ (PCG64)."""
    return np.random.default_rng(graine)


def integrale_mc(f, rng, n):
    """Intégrer par la MOYENNE : tirer n uniformes u dans [0, 1), moyenner
    f(u) — Î = ⟨f(u)⟩ — et rapporter la barre d'erreur σ̂ = std(f(u),
    ddof=1)/√n (l'écart-type ÉCHANTILLONNEL, ddof=1 divise par n−1).
    Rend le couple (Î, σ̂) : l'estimateur tient dans SA barre, ±3σ."""
    v = f(rng.random(n))
    return float(v.mean()), float(v.std(ddof=1) / math.sqrt(n))


def trapezes(f, a, b, N):
    """Le trapèze composite (Ch. 3) : x = linspace(a, b, N+1), chaque
    intervalle pèse h = (b−a)/N, les DEUX BOUTS pèsent moitié —
    sum(f(x))·h − (f(a)+f(b))·h/2 (le sum compte f(a) et f(b) entiers,
    on retire la moitié de chacun)."""
    x = np.linspace(a, b, N + 1)
    return float(np.sum(f(x)) * (b - a) / N
                 - (f(a) + f(b)) * (b - a) / (2.0 * N))


def sigma_theorique_ex():
    """La barre SANS tirer un seul échantillon : la variance de f = eˣ sur
    [0, 1] est ∫f² − (∫f)² = (e²−1)/2 − (e−1)², d'où σ_th = √(...) —
    l'erreur attendue tombe comme σ_th/√n."""
    return math.sqrt((math.e ** 2 - 1.0) / 2.0 - (math.e - 1.0) ** 2)
