# Référence Ch.7/minidéfi — solution parfaite
import math
import numpy as np

DT_DEFI = 0.002
N_DEFI = 4000
D0 = 1e-8


def pas_rk4(f, t, y, dt):
    k1 = f(t, y)
    k2 = f(t + dt / 2.0, y + dt * k1 / 2.0)
    k3 = f(t + dt / 2.0, y + dt * k2 / 2.0)
    k4 = f(t + dt, y + dt * k3)
    return y + dt * (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0


def f_double(t, y):
    th1, th2, w1, w2 = y[0], y[1], y[2], y[3]
    d = th1 - th2
    den = 3.0 - np.cos(2.0 * d)
    a1 = (-3.0 * np.sin(th1) - np.sin(th1 - 2.0 * th2)
          - 2.0 * np.sin(d) * (w2 * w2 + w1 * w1 * np.cos(d))) / den
    a2 = (2.0 * np.sin(d) * (2.0 * w1 * w1 + 2.0 * np.cos(th1)
          + w2 * w2 * np.cos(d))) / den
    return np.array([w1, w2, a1, a2])


def double_pas(y, dt):
    return pas_rk4(f_double, 0.0, np.asarray(y, dtype=float), dt)


def energie_double(y):
    th1, th2, w1, w2 = y[0], y[1], y[2], y[3]
    return (w1 * w1 + 0.5 * w2 * w2 + w1 * w2 * np.cos(th1 - th2)
            - 2.0 * np.cos(th1) - np.cos(th2))


def espace_phases(dt=DT_DEFI, n=N_DEFI):
    y_a = np.array([2.8, 2.2, 0.0, 0.0])
    y_b = y_a.copy()
    y_b[0] += D0
    e0_a = float(energie_double(y_a))
    e0_b = float(energie_double(y_b))
    for _ in range(n):
        y_a = double_pas(y_a, dt)
        y_b = double_pas(y_b, dt)
    distance = float(np.linalg.norm(y_a - y_b))
    ratio = distance / D0
    return {
        "fin": y_a,
        "jumelle_fin": y_b,
        "E0": e0_a,
        "Efin": float(energie_double(y_a)),
        "E0jumelle": e0_b,
        "Efinjumelle": float(energie_double(y_b)),
        "distance": distance,
        "ratio": ratio,
        "lyapunov": math.log(ratio) / (n * dt),
    }
