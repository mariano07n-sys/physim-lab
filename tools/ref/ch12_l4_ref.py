# Référence Ch.12/L4 — solution parfaite
import math
import numpy as np


def fabrique_generator(graine):
    """Recopiée de la leçon 1 : le générateur SEMÉ (PCG64)."""
    return np.random.default_rng(graine)


def pas_metropolis(x, delta, rng):
    """UN pas de Metropolis vers la cible gaussienne N(0, 1) : DEUX tirages
    DANS CET ORDRE, TOUJOURS — 1) la proposition prop = x + δ·(2u₁−1),
    2) le tirage d'acceptation u₂ (même si le log-ratio est ≥ 0 : le flux
    doit avancer de deux crans quel que soit le verdict). Le log-ratio
    des densités : log p(prop)/p(x) = −(prop² − x²)/2 ; accepté si
    log_ratio ≥ 0, sinon si u₂ < exp(log_ratio). Rend (nouveau_x, accepté)."""
    prop = x + delta * (2.0 * rng.random() - 1.0)
    log_ratio = -0.5 * (prop * prop - x * x)
    u = rng.random()
    if log_ratio >= 0.0 or u < math.exp(log_ratio):
        return prop, True
    return x, False


def marche_metropolis(rng, n, delta, x0=0.0):
    """La chaîne de Markov : n pas de pas_metropolis, la position
    enregistrée APRÈS chaque décision (valeur répétée en cas de refus),
    taux d'acceptation = acceptés/n. Rend (np.array des n valeurs, taux)."""
    x = x0
    vals = np.empty(n)
    acc = 0
    for i in range(n):
        x, a = pas_metropolis(x, delta, rng)
        acc += a
        vals[i] = x
    return vals, acc / n


def rho1(vals):
    """La corrélation des VOISINS : np.corrcoef(vals[:-1], vals[1:])[0, 1]
    — ρ₁ proche de 1 : la chaîne rampe, n échantillons corrélés ne valent
    pas n tirages indépendants."""
    return float(np.corrcoef(vals[:-1], vals[1:])[0, 1])
