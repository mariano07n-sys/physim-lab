import math
import numpy as np

DT_DEFI = 0.002     # pas de temps (s) — IMPOSÉ
N_DEFI = 4000       # nombre de pas → t_final = 8 s — IMPOSÉ
D0 = 1e-8           # écart initial des jumelles — DÉTERMINISTE et FIXE (aucune graine)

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
    """Recopie l'énergie du pendule double (leçon 2 : ω₁² + ½ω₂² + ω₁ω₂·cos Δ
    − 2cos θ₁ − cos θ₂)."""
    # TODO : recopie la fonction de la leçon 2
    ...

def espace_phases(dt=DT_DEFI, n=N_DEFI):
    """Le tableau de bord complet de l'espace des phases : la principale part
    de (2.8, 2.2, 0, 0) IMPOSÉ, la jumelle part du MÊME état décalé de D₀
    IMPOSÉ sur θ₁, chacune effectue n pas de dt DANS SA PROPRE série, puis
    NEUF grandeurs remplissent le dictionnaire :
        "fin", "jumelle_fin"                    : les deux états finaux (4 comp.)
        "E0", "Efin"                            : énergie initiale / finale de la PRINCIPALE
        "E0jumelle", "Efinjumelle"              : énergie initiale / finale de la JUMELLE
                                                  (SA PROPRE E₀ — décalée de ~+6.7e-9 !)
        "distance", "ratio", "lyapunov"         : ‖fin − jumelle_fin‖, /1e-8, ln(ratio)/(n·dt)
    ATTENTION : calcule les DEUX énergies initiales AVANT de partir (la jumelle
    n'a pas la même E₀ que la principale — c'est une sous-question du test)."""
    # TODO : les DEUX séries séparées, puis les NEUF clés
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
r = espace_phases()
for cle in ("E0", "Efin", "E0jumelle", "Efinjumelle", "distance", "ratio", "lyapunov"):
    print(f"{cle:>12} :", r[cle])
print("attendu : ratio ≈ 211 à t = 8 s, λ estimé ≈ 0.67, dérives d'énergie ~2.7e-12 (les deux côtés)")
