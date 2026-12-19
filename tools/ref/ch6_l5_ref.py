# Référence Ch.6/L5 — solution parfaite
import math


def pas_rk4(f, t, y, dt):
    k1 = f(t, y)
    k2 = f(t + dt / 2.0, y + dt * k1 / 2.0)
    k3 = f(t + dt / 2.0, y + dt * k2 / 2.0)
    k4 = f(t + dt, y + dt * k3)
    return y + dt * (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0


def erreurs_ordre(dt, n):
    exact = math.exp(-dt * n)
    y_euler = 1.0
    for _ in range(n):
        y_euler = y_euler - dt * y_euler
    y_rk4 = 1.0
    t = 0.0
    f_moins = lambda t, y: -y
    for _ in range(n):
        y_rk4 = pas_rk4(f_moins, t, y_rk4, dt)
        t = t + dt
    return {"euler": abs(y_euler - exact), "rk4": abs(float(y_rk4) - exact)}
