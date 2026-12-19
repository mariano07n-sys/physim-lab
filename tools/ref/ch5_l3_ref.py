# Référence Ch.5/L3 — solution parfaite
import numpy as np


def euler_pas(f, t, y, dt):
    return y + dt * f(t, y)


def f_osc(t, y):
    x, v = y
    return np.array([v, -x])


def pas_oscillateur(y, dt):
    return euler_pas(f_osc, 0.0, y, dt)
