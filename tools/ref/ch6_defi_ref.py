# Référence Ch.6/minidéfi — solution parfaite
import numpy as np

# Duel imposé (identique au départ de l'apprenant) :
DT_DEFI = 0.25
N_DEFI = 50


def pas_rk4(f, t, y, dt):
    k1 = f(t, y)
    k2 = f(t + dt / 2.0, y + dt * k1 / 2.0)
    k3 = f(t + dt / 2.0, y + dt * k2 / 2.0)
    k4 = f(t + dt, y + dt * k3)
    return y + dt * (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0


def duel_energie(dt=DT_DEFI, n=N_DEFI):
    fosc = lambda t, y: np.array([y[1], -y[0]])
    xe, ve = 1.0, 0.0           # Euler explicite : x avance avec l'ANCIENNE v
    xs, vs = 1.0, 0.0           # Euler symplectique : x avance avec la NOUVELLE v
    xr, vr = 1.0, 0.0           # RK4 : le vecteur [x, v] passe par pas_rk4
    for _ in range(n):
        ve_n = ve - dt * xe
        xe = xe + dt * ve
        ve = ve_n
        vs_n = vs - dt * xs
        xs = xs + dt * vs_n
        vs = vs_n
        y = pas_rk4(fosc, 0.0, np.array([xr, vr]), dt)
        xr, vr = float(y[0]), float(y[1])
    return {"euler_x": xe, "sympl_x": xs, "rk4_x": xr,
            "euler_E": xe * xe + ve * ve, "sympl_E": xs * xs + vs * vs,
            "rk4_E": xr * xr + vr * vr}


resultat = duel_energie()
