# Référence Ch.7/L3 — solution parfaite
import numpy as np


def pas_rk4(f, t, y, dt):
    k1 = f(t, y)
    k2 = f(t + dt / 2.0, y + dt * k1 / 2.0)
    k3 = f(t + dt / 2.0, y + dt * k2 / 2.0)
    k4 = f(t + dt, y + dt * k3)
    return y + dt * (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0


def f_kepler(t, y):
    r = float(np.hypot(y[0], y[1]))
    return np.array([y[2], y[3], -y[0] / r**3, -y[1] / r**3])


def kepler_pas(y, dt):
    return pas_rk4(f_kepler, 0.0, np.asarray(y, dtype=float), dt)


def kepler_serie(y0, dt, n):
    y = np.asarray(y0, dtype=float).copy()
    out = [y.copy()]
    for _ in range(n):
        y = kepler_pas(y, dt)
        out.append(y.copy())
    return out
