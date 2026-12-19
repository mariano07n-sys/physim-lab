# Référence Ch.6/L4 — solution parfaite
import math


def pas_rk4(f, t, y, dt):
    k1 = f(t, y)
    k2 = f(t + dt / 2.0, y + dt * k1 / 2.0)
    k3 = f(t + dt / 2.0, y + dt * k2 / 2.0)
    k4 = f(t + dt, y + dt * k3)
    return y + dt * (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0


def erreurs_un_pas(dt):
    exact = math.exp(-dt)
    euler = abs((1.0 - dt) - exact)
    rk4 = abs(float(pas_rk4(lambda t, y: -y, 0.0, 1.0, dt)) - exact)
    return {"euler": euler, "rk4": rk4}
