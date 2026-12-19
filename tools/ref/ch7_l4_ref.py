# Référence Ch.7/L4 — solution parfaite
import math
import numpy as np


def pas_rk4(f, t, y, dt):
    k1 = f(t, y)
    k2 = f(t + dt / 2.0, y + dt * k1 / 2.0)
    k3 = f(t + dt / 2.0, y + dt * k2 / 2.0)
    k4 = f(t + dt, y + dt * k3)
    return y + dt * (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0


def acc_n_corps(pos, masses, G=1.0):
    pos = np.asarray(pos, dtype=float)
    masses = np.asarray(masses, dtype=float)
    n = len(masses)
    a = np.zeros((n, 2))
    for i in range(n):
        for j in range(n):
            if i != j:
                d = pos[j] - pos[i]
                r = math.sqrt(d[0] * d[0] + d[1] * d[1])
                a[i] += G * masses[j] * d / r ** 3
    return a


def energie_n_corps(pos, vel, masses, G=1.0):
    pos = np.asarray(pos, dtype=float)
    vel = np.asarray(vel, dtype=float)
    masses = np.asarray(masses, dtype=float)
    cin = 0.5 * float(np.sum(masses * (vel[:, 0] ** 2 + vel[:, 1] ** 2)))
    pot = 0.0
    n = len(masses)
    for i in range(n):
        for j in range(i + 1, n):
            pot -= G * masses[i] * masses[j] / math.hypot(*(pos[i] - pos[j]))
    return cin + pot


def config_lagrange():
    w = math.sqrt(math.sqrt(3.0) / 3.0)
    pos = np.array([[math.cos(2.0 * math.pi * k / 3.0),
                     math.sin(2.0 * math.pi * k / 3.0)] for k in range(3)])
    vel = np.array([[-w * p[1], w * p[0]] for p in pos])
    return pos, vel, np.full(3, 1.0)
