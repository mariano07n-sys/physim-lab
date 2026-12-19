import numpy as np

def pas_rk4(f, t, y, dt):
    """Un pas de RK4 — recopie ta fonction du Chapitre 6 (quatre pentes
    chaînées k1 -> k2 -> k3 -> k4, synthèse pondérée 1-2-2-1)."""
    # TODO : recopie ta fonction pas_rk4 du Chapitre 6
    ...

def f_pendule(t, y):
    """Le pendule (m = L = g = 1, angle depuis la verticale) RÉDUIT à l'ordre 1 :
    y = [θ, ω] et les dérivées (ω, −sin θ) — le SINUS complet, pas la
    version linéaire −θ réservée aux petits angles."""
    return np.array([y[1], -np.sin(y[0])])

def pendule_pas(y, dt):
    """UN pas de RK4 sur le pendule réduit : y = [θ, ω] donne le pas suivant
    [θ⁺, ω⁺]. C'est TON pas_rk4 du Chapitre 6, appliqué sans rien changer —
    la réduction d'ordre est toute la nouveauté.
    (Résultat attendu : un tableau NumPy de 2 composantes.)"""
    # TODO : une ligne — pas_rk4(f_pendule, 0.0, np.asarray(y, float), dt)
    ...

def energie(y):
    """Énergie mécanique du pendule : E = ½·ω² + 1 − cos θ (m = L = g = 1)."""
    return 0.5 * y[1]**2 + 1.0 - np.cos(y[0])

# Zone de tests locale : tu peux modifier et exécuter librement
s = pendule_pas(np.array([0.5, 0.0]), 0.25)
print("un pas          :", s)
print("   (attendu : [0.48508657, -0.11875738] — l'oracle du Chapitre 6 sait déjà ce pas)")

y = np.array([0.5, 0.0])
E0 = energie(y)
for _ in range(1000):
    y = pendule_pas(y, 0.001)
print("dérive RK4 dt=0.001 n=1000 :", abs(energie(y) / E0 - 1.0),
      "   (attendu : 0.0 pile — là où Euler à dt=0.05 sur 20 pas gonfle de +4.8e-2)")

y = np.array([2.5, 0.0])
for _ in range(4000):
    y = pendule_pas(y, 0.001)
print("grand angle θ₀=2.5 : θ(4) =", y[0], "   (l'oscillateur linéaire donnerait 2.5·cos(4) =",
      2.5 * np.cos(4.0), "— la période s'allonge)")
