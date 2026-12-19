import math
import numpy as np


def fabrique_generator(graine):
    """À RECOPIER depuis la leçon 1 (inchangé) : np.random.default_rng(graine)."""
    ...


def tc():
    """La température critique d'Onsager pour Ising 2D :
    T_c = 2/ln(1+√2) ≈ 2.269185314213022 — la frontière ferro/para.
    (Résultat attendu : un float.)
    """
    # TODO : return 2.0 / math.log(1.0 + math.sqrt(2.0))
    ...


def facteurs_boltzmann(T):
    """Les deux facteurs de Boltzmann PRÉCALCULÉS pour la température T :
    exp(−4/T) (flip coûteux ΔE = +4) et exp(−8/T) (ΔE = +8) — exp est
    appelé UNE fois par température, jamais à chaque site. Ancres :
    T=2 → {4: 0.1353352832366127, 8: 0.01831563888873418} ;
    T=3 → {4: 0.26359713811572677, 8: 0.06948345122280154}.
    (Résultat attendu : un dict {4: …, 8: …}.)
    """
    # TODO : return {4: math.exp(-4.0 / T), 8: math.exp(-8.0 / T)}
    ...


def voisinage(st, i, j):
    """La somme des QUATRE voisins de (i, j), frontières périodiques par
    indices modulo — le bord s'enroule sur le bord opposé :
    st[(i−1)%L][j] + st[(i+1)%L][j] + st[i][(j−1)%C] + st[i][(j+1)%C].
    (Résultat attendu : un entier dans {−4, −2, 0, 2, 4}.)
    """
    # TODO : L = len(st) ; C = len(st[0]) ; return la somme modulo
    ...


def pas_ising(st, T, rng):
    """UN balayage row-major complet (i puis j) sur la grille st (listes
    de ±1), modifiée EN PLACE. À CHAQUE site, ΔE = 2·s·Σvoisins est
    RECALCULÉ FRAIS sur la grille COURANTE (les flips précédents du
    balayage comptent — un ΔE figé au début du balayage crée un damier
    antiferromagnétique stable : piège mesuré, E/spin positif à T = 2).
    ΔE ≤ 0 → flip systématique ; ΔE > 0 → flip si u < facteur[ΔE] —
    UN tirage SEULEMENT dans ce cas. Rend st.
    (Résultat attendu : la grille modifiée.)
    """
    # TODO : facteurs = facteurs_boltzmann(T)
    #        pour i, pour j : s = st[i][j]
    #        som = st[(i−1)%L][j] + st[(i+1)%L][j] + st[i][(j−1)%C] + st[i][(j+1)%C]
    #        dE = 2 * s * som
    #        si dE <= 0 : st[i][j] = -s
    #        sinon si rng.random() < facteurs[dE] : st[i][j] = -s
    ...


def magnetisation(st):
    """L'aimantation ORDONNÉE : |Σs|/N² — la VALEUR ABSOLUE : un ferro à
    +1 et un ferro à −1 sont le même ordre.
    (Résultat attendu : un float dans [0, 1].)
    """
    # TODO : return abs(sum(sum(row) for row in st)) / float(len(st) * len(st[0]))
    ...


def simule_ising(l, T, rng, sweeps):
    """L'expérience : départ FROID (tout +1), sweeps balayages de
    pas_ising, la trace |m| après chaque balayage.
    Ancres (L=16, 200 balayages, graine 42) : |m| final = 1.0 (T=1,
    E/spin −2.0), 0.96875 (T=2, E/spin −1.875), 0.1171875 (T=3,
    E/spin −0.5625), 0.0078125 (T=4) — la transition entre 2 et 3.
    (Résultat attendu : le couple (grille, [mags]).)
    """
    # TODO : st = [[1] * l for _ in range(l)] ; mags = []
    #        pour _ in range(sweeps) : pas_ising(st, T, rng)
    #                                   mags.append(magnetisation(st))
    #        return (st, mags)
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
print("T_c =", tc(), "   (attendu : 2.269185314213022)")
print("facteurs T=2 :", facteurs_boltzmann(2.0),
      "   (attendu : {4: 0.1353352832366127, 8: 0.01831563888873418})")
g = [[1] * 4 for _ in range(4)]
g[1][1] = -1
print("voisinage 4×4 (mer de +, un −1 en (1,1)) : voisins(1,1) =",
      voisinage(g, 1, 1), "voisins(0,1) =", voisinage(g, 0, 1),
      "voisins(0,0) =", voisinage(g, 0, 0),
      "   (attendu : 4, 2, 4 — les indices modulo couvrent les bords)")
print("ΔE(1,1) = 2·(−1)·4 =", 2 * g[1][1] * voisinage(g, 1, 1),
      "   (attendu : −8 → flip systématique)")
st1, m1 = simule_ising(16, 1.0, fabrique_generator(42), 200)
st2, m2 = simule_ising(16, 2.0, fabrique_generator(42), 200)
st3, m3 = simule_ising(16, 3.0, fabrique_generator(42), 200)
st4, m4 = simule_ising(16, 4.0, fabrique_generator(42), 200)
print("|m| final : T=1 →", m1[-1], " T=2 →", m2[-1], " T=3 →", m3[-1],
      " T=4 →", m4[-1],
      "   (attendu : 1.0 / 0.96875 / 0.1171875 / 0.0078125 — "
      "LA TRANSITION entre T = 2 et T = 3, T_c =", tc(), ")")
st7, m7 = simule_ising(16, 2.0, fabrique_generator(7), 200)
_, m20 = simule_ising(16, 2.0, fabrique_generator(42), 20)
_, m8 = simule_ising(8, 2.0, fabrique_generator(42), 200)
print("miroirs : graine 7 →", m7[-1], " 20 balayages →", m20[-1],
      " L=8 →", m8[-1],
      "   (attendu : 0.9453125 / 0.890625 / 0.96875 — autre graine et "
      "moins de balayages, MÊME verdict ferromagnétique)")
