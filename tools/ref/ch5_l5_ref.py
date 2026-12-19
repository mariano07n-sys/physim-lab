# Référence Ch.5/L5 — solution parfaite
import numpy as np


def euler_pas(f, t, y, dt):
    return y + dt * f(t, y)


def f_osc(t, y):
    x, v = y
    return np.array([v, -x])


def pas_oscillateur(y, dt):
    return euler_pas(f_osc, 0.0, y, dt)


def serie_energie(dt, n, y0=np.array([1.0, 0.0])):
    y = np.array(y0, dtype=float)
    e0 = 0.5 * (y[0] ** 2 + y[1] ** 2)
    serie = [1.0]                      # le point initial : e₀ = E₀/E₀ = 1
    for _ in range(n):
        y = pas_oscillateur(y, dt)
        e = 0.5 * (y[0] ** 2 + y[1] ** 2)
        serie.append(e / e0)
    return serie
