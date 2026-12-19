# Référence Ch.6/L2 — solution parfaite


def pas_rk4(f, t, y, dt):
    k1 = f(t, y)
    k2 = f(t + dt / 2.0, y + dt * k1 / 2.0)
    k3 = f(t + dt / 2.0, y + dt * k2 / 2.0)
    k4 = f(t + dt, y + dt * k3)
    return y + dt * (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0


def rk4_serie(f, y0, dt, n, t0=0.0):
    y = y0
    t = t0
    serie = [y0]
    for _ in range(n):
        y = pas_rk4(f, t, y, dt)
        t = t + dt
        serie.append(y)
    return serie
