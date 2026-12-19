import numpy as np

def pas_rk4(f, t, y, dt):
    """Recopie ton pas RK4 de la leçon 1 (quatre pentes chaînées, 1-2-2-1)."""
    # TODO : recopie la fonction de la leçon 1
    ...

def f_osc(t, y):
    """Oscillateur harmonique ω = 1 : y = [x, v], dérivées (v, −x)."""
    return np.array([y[1], -y[0]])

def pas_rk4_oscillateur(y, dt):
    """Le pas RK4 appliqué d'un coup au système entier y = np.array([x, v]).
    Forme fermée démontrée dans la leçon : y₊ = [a·x + b·v, −b·x + a·v] avec
        a = 1 − dt²/2 + dt⁴/24,   b = dt − dt³/6     (la matrice M₄),
    donc l'énergie E = ½(x² + v²) est multipliée EXACTEMENT par le facteur
        a² + b² = 1 − dt⁶/72 + dt⁸/576 − …   (< 1 : RK4 est faiblement amortissant,
    contre le facteur (1 + dt²) > 1 d'Euler explicite)."""
    # TODO : une ligne — pas_rk4(f_osc, 0.0, y, dt)
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
d = 0.25
a = 1.0 - d*d / 2.0 + d**4 / 24.0
b = d - d**3 / 6.0
print("un pas       :", pas_rk4_oscillateur(np.array([1.0, 0.0]), d),
      "  (attendu : [a, -b] = [", a, ",", -b, "])")
print("facteur d'E  :", a*a + b*b, "   (formule 1 − dt⁶/72 ≈", 1.0 - d**6 / 72.0, ")")

fin = np.array([1.0, 0.0])
for _ in range(10):
    fin = pas_rk4_oscillateur(fin, 0.5)
a5 = 1.0 - 0.5**2 / 2.0 + 0.5**4 / 24.0
b5 = 0.5 - 0.5**3 / 6.0
print("E/E₀ à n = 10 (dt = 0.5) :", fin[0]**2 + fin[1]**2, "   formule :", (a5*a5 + b5*b5)**10,
      "   (Euler ferait (1.25)^10 =", (1.25)**10, ")")
