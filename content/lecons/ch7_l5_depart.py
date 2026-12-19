import math
import numpy as np

DT_L5 = 0.005      # pas de temps (s) — IMPOSÉ
N_L5 = 2000        # nombre de pas → t_final = 10 s — IMPOSÉ
D0 = 1e-8          # écart initial des jumelles — DÉTERMINISTE et FIXE (aucune graine)

def pas_rk4(f, t, y, dt):
    """Recopie ton pas RK4 du Chapitre 6 (quatre pentes chaînées, 1-2-2-1)."""
    # TODO : recopie la fonction du Chapitre 6
    ...

def f_double(t, y):
    """Recopie les quatre équations du pendule double (leçon 2, forme verrouillée)."""
    # TODO : recopie la fonction de la leçon 2
    ...

def double_pas(y, dt):
    """Recopie ton pas RK4 sur f_double (leçon 2)."""
    # TODO : recopie la fonction de la leçon 2
    ...

def energie_double(y):
    """Recopie l'énergie du pendule double (leçon 2)."""
    # TODO : recopie la fonction de la leçon 2
    ...

def jumelles(dt=DT_L5, n=N_L5):
    """Les JUMELLES de la méthode : deux trajectoires du pendule double,
    IDENTIQUES sauf l'écart initial D₀ = 1e-8 sur θ₁ — aucune graine, tout
    est déterministe — avancées CÔTE À CÔTE pendant n pas de dt, chacune par
    sa propre série (jamais l'un avec l'autre). Renvoie le dictionnaire de
    CINQ clés :
        "fin"        : l'état final de la principale (4 composantes)
        "finjumelle" : l'état final de la jumelle (4 composantes)
        "distance"   : ‖fin − finjumelle‖ (norme 2 des 4 composantes)
        "ratio"      : distance / 1e-8
        "lyapunov"   : ln(ratio) / (n·dt) — le λ estimé de d ≈ d₀·e^(λt)"""
    # TODO : les DEUX lancements imposés, n pas chacun, puis les trois nombres
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
m = jumelles()
print("ratio :", m["ratio"], "   (attendu : ~2653 — la divergence s'envole : c'est le CHAOS)")
print("λ estimé :", m["lyapunov"], "   (attendu : ~0.79 — la croissance d ≈ d₀·e^(λt))")
