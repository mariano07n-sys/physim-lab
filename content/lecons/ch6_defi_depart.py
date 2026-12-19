# Défi « Le grand duel d'énergie » — les trois intégrateurs alignés (Ch. 6)
# ---------------------------------------------------------------------------
# Duel IMPOSÉ (ne pas modifier) — oscillateur ω = 1, sans frottement :
DT_DEFI = 0.25      # pas de temps (s)
N_DEFI = 50         # nombre de pas → t_final = 12.5 s
# état initial IMPOSÉ : (x₀, v₀) = (1.0, 0.0) ; E₀ = ½·(1² + 0²) → E/E₀ = x² + v²
# Formules des trois pas, VERROUILLÉES :
#   Euler explicite    : v ← v − dt·x  puis  x ← x + dt·v          (l'ANCIENNE v)
#   Euler symplectique : v ← v − dt·x  puis  x ← x + dt·v_nouveau (la v FRAÎCHE)
#   RK4                : le vecteur [x, v] passe par ton pas_rk4 (leçon 1)
#                        avec f(t, y) = np.array([y[1], −y[0]])

def pas_rk4(f, t, y, dt):
    """Recopie ton pas RK4 de la leçon 1 (quatre pentes chaînées, 1-2-2-1)."""
    # TODO : recopie la fonction de la leçon 1
    ...

def duel_energie(dt=DT_DEFI, n=N_DEFI):
    """Le grand duel d'énergie : TROIS intégrateurs partent du MÊME état
    (x₀, v₀) = (1.0, 0.0) et font n pas de grandeur dt sur l'oscillateur ω = 1.
    Trois états séparés (xe, ve), (xs, vs), (xr, vr) — PAS d'état partagé.
    Énergie mécanique E = ½(x² + v²), normalisée par E₀ : E/E₀ = x² + v².
    (Résultat attendu : le dictionnaire de SIX flottants
        {"euler_x": …, "sympl_x": …, "rk4_x": …,
         "euler_E": …, "sympl_E": …, "rk4_E": …}  —
     la position finale et l'énergie finale NORMALISÉE de chaque concurrent.)"""
    # TODO : n pas pour chacun des trois états, puis le dictionnaire de six valeurs
    ...

# --- La mesure (attendue : euler_x ≈ 4.325, sympl_x ≈ 1.0037, rk4_x ≈ 0.9977 ;
#     euler_E ≈ 20.72, sympl_E ≈ 1.0085, rk4_E ≈ 0.99983) ---
resultat = duel_energie()
print(resultat)
print("repère : cos(12.5) ≈ 0.9978 — Euler explicite déraille, le symplectique")
print("borne (mais décale la fréquence), RK4 colle. La suite CHIFFRE chaque écart.")
