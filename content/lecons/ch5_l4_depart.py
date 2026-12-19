import numpy as np

# Constantes de la chute (imposées, les tests les reprennent) :
G_CHUTE = 9.81      # gravité (m/s²)
C_CHUTE = 0.6       # γ/m : frottement linéaire normalisé (m = 1 kg) — unité : s⁻¹

def pas_chute(v, dt):
    """Un pas d'Euler sur v' = g − c·v (v = vitesse vers le bas, en m/s)."""
    # TODO : v + dt * (G_CHUTE - C_CHUTE * v)
    ...

def vitesses_chute(dt, n):
    """La série des vitesses depuis v₀ = 0 : n pas → n + 1 valeurs."""
    # TODO : v = 0.0, boucle n fois sur pas_chute
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
v_lim = G_CHUTE / C_CHUTE
s = vitesses_chute(0.05, 40)
print("v_lim = g/c =", v_lim, " m/s")
print("fin de série (t = 2 s) :", s[-1], "  forme close :", v_lim * (1 - (1 - C_CHUTE * 0.05) ** 40))
print("pente des 3 étapes :", [v_lim * (1 - (1 - C_CHUTE * 0.05) ** k) for k in (10, 20, 40)])
