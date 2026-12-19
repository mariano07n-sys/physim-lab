import numpy as np

def pas_rk4(f, t, y, dt):
    """Un pas de RK4 — recopie ta fonction du Chapitre 6 (quatre pentes
    chaînées, synthèse 1-2-2-1)."""
    # TODO : recopie ta fonction pas_rk4 du Chapitre 6
    ...

def f_double(t, y):
    """Les QUATRE équations du pendule double (m = L = g = 1, Δ = θ1 − θ2) :
    y = [θ1, θ2, ω1, ω2] → renvoie [ω1, ω2, θ1'', θ2''] avec
        den   = 3 − cos(2Δ)
        θ1''  = (−3 sin θ1 − sin(θ1 − 2θ2) − 2 sin Δ·(ω2² + ω1²·cos Δ)) / den
        θ2''  = 2 sin Δ·(2 ω1² + 2 cos θ1 + ω2²·cos Δ) / den
    Forme compacte validée par un ORACLE indépendant (résolution de Cramer
    des équations de Lagrange) : écart mesuré ≤ 1.1e-16 sur cinq états."""
    # TODO : les deux formules verrouillées (t est ignoré : équations autonomes)
    ...

def double_pas(y, dt):
    """UN pas de RK4 sur f_double : y = [θ1, θ2, ω1, ω2] → [θ1⁺, θ2⁺, ω1⁺, ω2⁺].
    (Résultat attendu : un tableau NumPy de 4 composantes.)"""
    # TODO : une ligne — pas_rk4(f_double, 0.0, np.asarray(y, float), dt)
    ...

def energie_double(y):
    """Énergie totale du pendule double : ω1² + ½·ω2² + ω1·ω2·cos(θ1−θ2)
    − 2 cos θ1 − cos θ2. ATTENTION : le ω1² est ENTIER (le bras 1 emporte
    les deux poids en rotation avec lui)."""
    # TODO
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
rep = np.array([1.0, 0.5, 0.0, 0.0])
print("f    :", f_double(0.0, rep),
      "  (accélérations attendues : [-1.02631025, 0.42124644])")
print("pas  :", double_pas(rep, 0.002))
print("   (attendu : [0.99999795, 0.50000084, -0.00205262, 0.00084250])")
print("E    :", energie_double(rep), "  (attendu : -1.9581871736266523)")
y = rep.copy()
for _ in range(2500):
    y = double_pas(y, 0.002)
print("dérive d'énergie sur 2500 pas (dt=0.002, t=5 s) :",
      abs(energie_double(y) / energie_double(rep) - 1.0),
      "  (attendu : ~2e-14 — Euler à dt=0.01, même t, gonfle de +2.1e-2)")
