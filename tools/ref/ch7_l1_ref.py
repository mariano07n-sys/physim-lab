# Référence Ch.7/L1 — solution parfaite
import numpy as np


def pas_rk4(f, t, y, dt):
    k1 = f(t, y)
    k2 = f(t + dt / 2.0, y + dt * k1 / 2.0)
    k3 = f(t + dt / 2.0, y + dt * k2 / 2.0)
    k4 = f(t + dt, y + dt * k3)
    return y + dt * (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0


def f_pendule(t, y):
    return np.array([y[1], -np.sin(y[0])])


def pendule_pas(y, dt):
    return pas_rk4(f_pendule, 0.0, np.asarray(y, dtype=float), dt)


def energie(y):
    return 0.5 * y[1] ** 2 + 1.0 - np.cos(y[0])
