# Référence Ch.12/L5 — solution parfaite
import math
import numpy as np


def fabrique_generator(graine):
    """Recopiée de la leçon 1 : le générateur SEMÉ (PCG64)."""
    return np.random.default_rng(graine)


def tc():
    """La température critique d'Onsager pour Ising 2D :
    T_c = 2/ln(1+√2) ≈ 2.269185314213022 — la frontière ferro/para."""
    return 2.0 / math.log(1.0 + math.sqrt(2.0))


def facteurs_boltzmann(T):
    """Les deux facteurs de Boltzmann PRÉCALCULÉS pour la température T :
    exp(−4/T) (flip coûteux ΔE = +4) et exp(−8/T) (ΔE = +8) — on calcule
    exp UNE fois par température, pas à chaque site."""
    return {4: math.exp(-4.0 / T), 8: math.exp(-8.0 / T)}


def voisinage(st, i, j):
    """La somme des QUATRE voisins de (i, j), frontières périodiques par
    indices modulo — le bord s'enroule sur le bord opposé."""
    L = len(st)
    C = len(st[0])
    return (st[(i - 1) % L][j] + st[(i + 1) % L][j]
            + st[i][(j - 1) % C] + st[i][(j + 1) % C])


def pas_ising(st, T, rng):
    """UN balayage row-major complet (i puis j) sur la grille st (listes
    de ±1), modifiée EN PLACE. À CHAQUE site, ΔE = 2·s·Σvoisins est
    RECALCULÉ FRAIS sur la grille COURANTE (les flips précédents du
    balayage comptent — un ΔE figé au début du balayage crée un damier
    antiferromagnétique stable : piège mesuré, E/spin positif à T = 2).
    ΔE ≤ 0 → flip systématique ; ΔE > 0 → flip si u < exp(−ΔE/T), UN
    tirage SEULEMENT dans ce cas. Rend st."""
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
    """L'aimantation ORDONNÉE : |Σs|/N² — la VALEUR ABSOLUE : un ferro à
    +1 et un ferro à −1 sont le même ordre."""
    return abs(sum(sum(row) for row in st)) / float(len(st) * len(st[0]))


def simule_ising(l, T, rng, sweeps):
    """L'expérience : départ FROID (tout +1), sweeps balayages de
    pas_ising, la trace |m| après chaque balayage. Rend (grille, [mags])."""
    st = [[1] * l for _ in range(l)]
    mags = []
    for _ in range(sweeps):
        pas_ising(st, T, rng)
        mags.append(magnetisation(st))
    return st, mags
