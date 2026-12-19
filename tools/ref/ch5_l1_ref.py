# Référence Ch.5/L1 — solution parfaite


def euler_pas(f, t, y, dt):
    return y + dt * f(t, y)


def f_decroissance(t, y):
    return -y


def f_temps(t, y):
    return 2.0 * t
