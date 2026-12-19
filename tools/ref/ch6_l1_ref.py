# Référence Ch.6/L1 — solution parfaite
import numpy as np


def pas_rk4(f, t, y, dt):
    k1 = f(t, y)
    k2 = f(t + dt / 2.0, y + dt * k1 / 2.0)
    k3 = f(t + dt / 2.0, y + dt * k2 / 2.0)
    k4 = f(t + dt, y + dt * k3)
    return y + dt * (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0


def f_decroissance(t, y):
    return -y


def f_temps(t, y):
    return t


def f_osc(t, y):
    return np.array([y[1], -y[0]])
