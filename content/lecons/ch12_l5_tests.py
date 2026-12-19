# --- Suite de validation Ch.12/L5 « Ising 2D : la transition de phase » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

# Chaque simule_ising n'est exécuté qu'UNE FOIS par paramétrage (mise en
# cache) : la suite reste sous le budget de temps du chapitre.
_cache_ising = {}

def _ising(l, T, graine, sweeps):
    cle = (l, T, graine, sweeps)
    if cle not in _cache_ising:
        _cache_ising[cle] = simule_ising(l, T, fabrique_generator(graine), sweeps)
    return _cache_ising[cle]

def _energie_spin(st):
    """E/spin = −Σ s·Σvoisins / (2·N²) — chaque paire comptée deux fois."""
    L, C, N = len(st), len(st[0]), len(st) * len(st[0])
    som = 0
    for i in range(L):
        for j in range(C):
            som += st[i][j] * (st[(i - 1) % L][j] + st[(i + 1) % L][j]
                               + st[i][(j - 1) % C] + st[i][(j + 1) % C])
    return -som / (2.0 * N)

_msg_undef = ("Définis `def tc()`, `def facteurs_boltzmann(T)`, `def voisinage(st, i, j)`, "
              "`def pas_ising(st, T, rng)`, `def magnetisation(st)` et `def "
              "simule_ising(l, T, rng, sweeps)` (avec fabrique_generator recopiée "
              "de la leçon 1) : la suite ne peut pas s'exécuter.")
_msg_tc = ("T_c et facteurs : tc() == 2.269185314213022 à 1e-12 (2/ln(1+√2)) ; "
           "facteurs_boltzmann(2.0) == {4: 0.1353352832366127, "
           "8: 0.01831563888873418} et facteurs_boltzmann(3.0) == "
           "{4: 0.26359713811572677, 8: 0.06948345122280154} à 1e-15 ; ET la "
           "table ΔE complète {2·s·Σ pour s ∈ {1, −1}, Σ ∈ {−4, −2, 0, 2, 4}} "
           "== {−8, −4, 0, 4, 8} — les facteurs se PRÉCALCULENT (exp appelé "
           "une fois par température, pas à chaque site).")
_msg_vois = ("Le voisinage périodique : sur la grille 4×4 de tout +1 avec −1 en "
             "(1, 1), voisinage(1, 1) == 4, voisinage(0, 1) == 2, "
             "voisinage(0, 0) == 4 EXACTEMENT (entiers), ET ΔE(1, 1) = 2·(−1)·4 "
             "== −8 (flip systématique), ΔE(0, 1) = 2·(+1)·2 == +4 (flip au "
             "facteur exp(−4/T)) — les indices modulo couvrent les BORDS : le "
             "réseau s'enroule. Si voisins(0, 1) ≠ 2, ta grille ne s'enroule pas.")
_msg_t1 = ("T = 1 : gelé. simule_ising(16, 1.0, graine 42, 200) : |m| final == "
           "1.0 EXACTEMENT (== au bit), moyenne des 100 dernières == 0.9990625, "
           "ET E/spin == −2.0 exact — l'état FONDAMENTAL : à si basse "
           "température l'exp(−ΔE/T) ≈ 0 refuse les flips coûteux, le réseau "
           "reste collé à tout +1. Si ton |m| s'effondre, ton acceptation "
           "n'est pas liée à T (flip à p fixe : voir MAGNETISATION).")
_msg_t2 = ("T = 2 : ferromagnétique. |m| final == 0.96875 EXACTEMENT, moyenne "
           "des 100 dernières == 0.9021875, E/spin == −1.875, ET (2.0 < tc()) "
           "== True — le verdict : T < T_c ⟹ FERROMAGNÉTIQUE, l'ordre "
           "collectif tient (presque tous les spins alignés, |m| > 0.5).")
_msg_t34 = ("T = 3 et T = 4 : paramagnétique. |m|(3.0) == 0.1171875, "
            "|m|(4.0) == 0.0078125, moyenne(3.0) == 0.17921875, E/spin(3.0) == "
            "−0.5625, ET (3.0 > tc() and 4.0 > tc()) == True ET "
            "|m|(2.0) > 0.5 > |m|(3.0) — LA TRANSITION vit entre T = 2 et "
            "T = 3, autour de T_c = 2.269185314213022 : l'ordre MEURT, "
            "l'aimantation s'effondre.")
_msg_miroirs = ("Les miroirs : simule_ising(16, 2.0, graine 7, 200) : |m| == "
                "0.9453125 ET > 0.5 (même VERDICT, autre graine — la valeur "
                "change, la physique non) ; simule_ising(16, 2.0, graine 42, 20) : "
                "|m| == 0.890625 ET > 0.5 (l'ordre s'installe VITE sous T_c, "
                "20 balayages suffisent) ; simule_ising(8, 2.0, graine 42, 200) : "
                "|m| == 0.96875 — la physique se répète aux tailles et graines "
                "voisines. Un |m| ≈ 0 partout trahit un pas qui accepte TOUT "
                "sans facteur de Boltzmann (voir MAGNETISATION).")


try:
    tcv = tc()
    f2 = facteurs_boltzmann(2.0)
    f3 = facteurs_boltzmann(3.0)
    table = sorted({2 * s * som for s in (1, -1)
                    for som in (-4, -2, 0, 2, 4)})
    _chk("T_c et facteurs : tc() == 2.269185314213022, facteurs(2.0) == "
         "{4: 0.1353352832366127, 8: 0.01831563888873418}, facteurs(3.0) == "
         "{4: 0.26359713811572677, 8: 0.06948345122280154}, table ΔE == "
         "[−8, −4, 0, 4, 8]",
         abs(tcv - 2.269185314213022) <= 1e-12
         and abs(f2[4] - 0.1353352832366127) <= 1e-15
         and abs(f2[8] - 0.01831563888873418) <= 1e-15
         and abs(f3[4] - 0.26359713811572677) <= 1e-15
         and abs(f3[8] - 0.06948345122280154) <= 1e-15
         and table == [-8, -4, 0, 4, 8], _msg_tc)

    g = [[1] * 4 for _ in range(4)]
    g[1][1] = -1
    v11, v01, v00 = voisinage(g, 1, 1), voisinage(g, 0, 1), voisinage(g, 0, 0)
    _chk("voisinage périodique : voisins(1,1) == 4, voisins(0,1) == 2, "
         "voisins(0,0) == 4, ΔE(1,1) == −8, ΔE(0,1) == +4",
         v11 == 4 and v01 == 2 and v00 == 4
         and 2 * g[1][1] * v11 == -8 and 2 * g[0][1] * v01 == 4, _msg_vois)

    st1, m1 = _ising(16, 1.0, 42, 200)
    _chk("T = 1 : gelé — |m| final == 1.0 au bit, moyenne 100 dernières == "
         "0.9990625, E/spin == −2.0 (état fondamental)",
         m1[-1] == 1.0 and abs(sum(m1[-100:]) / 100.0 - 0.9990625) <= 1e-12
         and _energie_spin(st1) == -2.0, _msg_t1)

    st2, m2 = _ising(16, 2.0, 42, 200)
    _chk("T = 2 : ferromagnétique — |m| == 0.96875, moyenne == 0.9021875, "
         "E/spin == −1.875, 2.0 < tc()",
         m2[-1] == 0.96875 and abs(sum(m2[-100:]) / 100.0 - 0.9021875) <= 1e-12
         and abs(_energie_spin(st2) - (-1.875)) <= 1e-12
         and (2.0 < tc()) == True, _msg_t2)

    st3, m3 = _ising(16, 3.0, 42, 200)
    st4, m4 = _ising(16, 4.0, 42, 200)
    _chk("T = 3, 4 : paramagnétique — |m| == 0.1171875 / 0.0078125, "
         "moyenne(3.0) == 0.17921875, E/spin(3.0) == −0.5625, "
         "T_c franchie, ET |m|(2.0) > 0.5 > |m|(3.0) : LA TRANSITION",
         m3[-1] == 0.1171875 and m4[-1] == 0.0078125
         and abs(sum(m3[-100:]) / 100.0 - 0.17921875) <= 1e-12
         and abs(_energie_spin(st3) - (-0.5625)) <= 1e-12
         and (3.0 > tc() and 4.0 > tc()) == True
         and (m2[-1] > 0.5 > m3[-1]) == True, _msg_t34)

    _, m7 = _ising(16, 2.0, 7, 200)
    _, m20 = _ising(16, 2.0, 42, 20)
    _, m8 = _ising(8, 2.0, 42, 200)
    _chk("miroirs : graine 7 → 0.9453125 (> 0.5), 20 balayages → 0.890625 "
         "(> 0.5), L=8 → 0.96875",
         m7[-1] == 0.9453125 and (m7[-1] > 0.5) == True
         and m20[-1] == 0.890625 and (m20[-1] > 0.5) == True
         and m8[-1] == 0.96875, _msg_miroirs)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
