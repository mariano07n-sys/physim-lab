# Référence Ch.5/L4 — solution parfaite

G_CHUTE = 9.81      # pesanteur (m/s²)
C_CHUTE = 0.6       # γ/m : frottement linéaire normalisé (m = 1 kg), en s⁻¹


def pas_chute(v, dt):
    return v + dt * (G_CHUTE - C_CHUTE * v)


def vitesses_chute(dt, n):
    serie = [0.0]
    v = 0.0
    for _ in range(n):
        v = pas_chute(v, dt)
        serie.append(v)
    return serie
