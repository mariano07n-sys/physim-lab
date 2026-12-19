# Référence Ch.5/L2 — solution parfaite


def euler_pas(f, t, y, dt):
    return y + dt * f(t, y)


def euler_serie(f, y0, dt, n, t0=0.0):
    serie = [y0]
    y = y0
    t = t0
    for _ in range(n):
        y = y + dt * f(t, y)
        t = t + dt
        serie.append(y)
    return serie
