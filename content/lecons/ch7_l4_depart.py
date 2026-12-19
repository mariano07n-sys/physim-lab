import math
import numpy as np

def pas_rk4(f, t, y, dt):
    """Un pas de RK4 — recopie ta fonction du Chapitre 6 (utile si tu veux
    faire tourner la constellation dans la zone de tests)."""
    # TODO : recopie ta fonction pas_rk4 du Chapitre 6
    ...

def acc_n_corps(pos, masses, G=1.0):
    """La SOMME DES PAIRES : l'accélération du corps i est la somme des
    tirées de tous les autres (G = 1 posé) :
        aᵢ = Σⱼ≠ᵢ  G·mⱼ·(rⱼ − rᵢ) / |rⱼ − rᵢ|³.
    pos : tableau (n, 2) des positions ; masses : tableau (n,) des masses.
    (Résultat attendu : un tableau NumPy (n, 2) — chaque accélération pointe
    vers le corps qui attire, jamais l'inverse.)"""
    # TODO : la double boucle i, j — attention à écarter i == j (ou paire i < j)
    ...

def energie_n_corps(pos, vel, masses, G=1.0):
    """L'énergie totale de la constellation :
    cinétique Σ ½·mᵢ·|vᵢ|²  MOINS  potentiel Σᵢ<j G·mᵢ·mⱼ/|rⱼ − rᵢ|
    (la potentiel est NÉGATIVE : c'est elle qui tient la constellation).
    (Résultat attendu : un nombre.)"""
    # TODO : la cinétique en une somme, la potentielle sur les paires i < j
    ...

def config_lagrange():
    """La configuration de Lagrange (FOURNIE) : trois masses égales aux
    sommets d'un triangle équilatéral de rayon R = 1, en rotation d'angle
    ω = √(√3/3) — vitesse tangentielle v = ω·R perpendiculaire au rayon.
    Renvoie (pos, vel, masses) : c'est la solution PARTICULIÈRE qui tourne
    RIGIDE, le banc d'essai du chapitre."""
    w = math.sqrt(math.sqrt(3.0) / 3.0)
    pos = np.array([[math.cos(2.0 * math.pi * k / 3.0),
                     math.sin(2.0 * math.pi * k / 3.0)] for k in range(3)])
    vel = np.array([[-w * p[1], w * p[0]] for p in pos])
    return pos, vel, np.full(3, 1.0)

# Zone de tests locale : tu peux modifier et exécuter librement
pos2 = np.array([[1.0, 0.0], [-1.0, 0.0]])
print("deux corps :", acc_n_corps(pos2, np.array([1.0, 1.0])),
      "  (attendu : a0 = [-0.25, 0], a1 = [0.25, 0] — la gravitation à r = 2 coûte 1/2²)")
pos, vel, masses = config_lagrange()
print("Lagrange : normes des accélérations =",
      [float(np.linalg.norm(a)) for a in acc_n_corps(pos, masses)],
      "  (attendu : 0.57735… = √3/3 pour les trois, toutes tirées vers le centre)")
print("E₀ de la constellation :", energie_n_corps(pos, vel, masses),
      "  (attendu : −0.8660254037844386 = −√3/2)")
