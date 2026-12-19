# Référence Ch.12/défi — solution parfaite : le diagnostic Monte Carlo complet
# Les briques des leçons 1-5 sont RECOPIÉES (le flux avance d'un outil à
# l'autre : le diagnostic CHAÎNE le hasard, ses valeurs diffèrent des
# leçons isolées — c'est voulu et documenté).
import math
import numpy as np


# ---- leçon 1 ----
def fabrique_generator(graine):
    """Le générateur SEMÉ (PCG64) — la graine est le contrat du chapitre."""
    return np.random.default_rng(graine)


def estime_pi_rejet(rng, n):
    """π par rejet : x = 2u−1 puis y = 2u−1 DANS CET ORDRE, π̂ = 4·dedans/n."""
    x = rng.random(n) * 2.0 - 1.0
    y = rng.random(n) * 2.0 - 1.0
    dedans = int(((x * x + y * y) <= 1.0).sum())
    return 4.0 * dedans / n


# ---- leçon 2 ----
def integrale_mc(f, rng, n):
    """Intégrer par la moyenne : (Î = ⟨f(u)⟩, σ̂ = std(f(u), ddof=1)/√n)."""
    v = f(rng.random(n))
    return float(v.mean()), float(v.std(ddof=1) / math.sqrt(n))


# ---- leçon 3 ----
def tirage_g(rng, n):
    """Tirer x suivant g(x) = eˣ/(e−1) : CDF⁻¹(u) = log1p((e−1)·u)."""
    return np.log1p((math.e - 1.0) * rng.random(n))


def importance_exacte(rng, n):
    """⟨f/g⟩ avec g ∝ f : poids constants e−1 → variance ANNULÉE."""
    x = tirage_g(rng, n)
    w = np.exp(x) * (math.e - 1.0) / np.exp(x)
    return float(w.mean()), float(w.std(ddof=1) / math.sqrt(n))


# ---- leçon 4 ----
def pas_metropolis(x, delta, rng):
    """UN pas : proposition puis acceptation — DEUX tirages, toujours."""
    prop = x + delta * (2.0 * rng.random() - 1.0)
    log_ratio = -0.5 * (prop * prop - x * x)
    u = rng.random()
    if log_ratio >= 0.0 or u < math.exp(log_ratio):
        return prop, True
    return x, False


def marche_metropolis(rng, n, delta, x0=0.0):
    """La chaîne : n pas, valeurs après décision, taux d'acceptation."""
    x = x0
    vals = np.empty(n)
    acc = 0
    for i in range(n):
        x, a = pas_metropolis(x, delta, rng)
        acc += a
        vals[i] = x
    return vals, acc / n


# ---- leçon 5 ----
def tc():
    """La température critique d'Onsager : 2/ln(1+√2)."""
    return 2.0 / math.log(1.0 + math.sqrt(2.0))


def facteurs_boltzmann(T):
    """Les facteurs de Boltzmann précalculés : {4: exp(−4/T), 8: exp(−8/T)}."""
    return {4: math.exp(-4.0 / T), 8: math.exp(-8.0 / T)}


def voisinage(st, i, j):
    """La somme des quatre voisins, frontières périodiques (indices modulo)."""
    L = len(st)
    C = len(st[0])
    return (st[(i - 1) % L][j] + st[(i + 1) % L][j]
            + st[i][(j - 1) % C] + st[i][(j + 1) % C])


def pas_ising(st, T, rng):
    """UN balayage row-major : ΔE = 2·s·Σvoisins RECALCULÉ FRAIS à chaque
    site ; flip si ΔE ≤ 0, sinon u < facteur[ΔE] (1 tirage seulement)."""
    L = len(st)
    C = len(st[0])
    facteurs = facteurs_boltzmann(T)
    for i in range(L):
        im = (i - 1) % L
        ip = (i + 1) % L
        row = st[i]
        for j in range(C):
            jm = (j - 1) % C
            jp = (j + 1) % C
            s = row[j]
            som = st[im][j] + st[ip][j] + row[jm] + row[jp]
            dE = 2 * s * som
            if dE <= 0:
                row[j] = -s
            elif rng.random() < facteurs[dE]:
                row[j] = -s
    return st


def magnetisation(st):
    """L'aimantation ordonnée : |Σs|/N²."""
    return abs(sum(sum(row) for row in st)) / float(len(st) * len(st[0]))


def simule_ising(l, T, rng, sweeps):
    """Départ froid, sweeps balayages, trace |m| — rend (grille, [mags])."""
    st = [[1] * l for _ in range(l)]
    mags = []
    for _ in range(sweeps):
        pas_ising(st, T, rng)
        mags.append(magnetisation(st))
    return st, mags


# ---- le défi : CINQ outils sur UN SEUL flux, DANS CET ORDRE ----
def diagnostic(graine=42, n_pi=10000, n_int=10000, n_mcmc=20000, delta=2.0,
               l_ising=16, n_sweeps=200):
    """Le diagnostic Monte Carlo complet : r = fabrique_generator(graine),
    puis π par rejet → intégrale eˣ → importance exacte → Metropolis →
    Ising à T = 2.0 puis T = 3.0 — chaque outil CONSOMME le flux, les
    valeurs diffèrent donc des leçons isolées (même hasard partagé).
    Rapporte le TOUT en DIX clés ; tc est calculée, pas tirée : elle est
    INVARIANTE à toute graine."""
    r = fabrique_generator(graine)
    pi_hat = estime_pi_rejet(r, n_pi)
    integrale, sigma_int = integrale_mc(np.exp, r, n_int)
    imp, _ = importance_exacte(r, n_int)
    _, acc = marche_metropolis(r, n_mcmc, delta)
    _, mf = simule_ising(l_ising, 2.0, r, n_sweeps)
    _, mc = simule_ising(l_ising, 3.0, r, n_sweeps)
    return {
        "pi_rejet": pi_hat,
        "erreur_pi": abs(pi_hat - math.pi),
        "integrale": integrale,
        "sigma_integrale": sigma_int,
        "importance": imp,
        "ecart_importance": abs(imp - (math.e - 1.0)),
        "acceptation": acc,
        "mag_froide": mf[-1],
        "mag_chaude": mc[-1],
        "tc": tc(),
    }
