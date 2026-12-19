# Référence Ch.5/minidéfi — solution parfaite

# Grille imposée (identique au départ de l'apprenant) :
H_DEFI = 2.0
GAMMA_DEFI = 0.6
DT_DEFI = 0.02
G_DEFI = 9.81


def chute_euler(H=H_DEFI, gamma=GAMMA_DEFI, dt=DT_DEFI):
    c = gamma                    # m = 1 kg → c = γ/m = γ
    v, x, n_pas = 0.0, 0.0, 0
    while x < H and n_pas < 200000:
        v_new = v + dt * (G_DEFI - c * v)   # la vitesse avance (ancienne v)
        x_new = x + dt * v                  # la position avec l'ANCIENNE v
        v, x = v_new, x_new
        n_pas += 1
    return {"n_pas": n_pas, "t_final": n_pas * dt, "v_impact": v}


resultat = chute_euler()
