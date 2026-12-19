# Défi « La chute chronométrée » — la simulation complète du Chapitre 5
# ---------------------------------------------------------------------------
# Grille IMPOSÉE (ne pas modifier) — m = 1 kg, v₀ = 0, x₀ = 0
# (x distance parcourue vers le bas, mesurée depuis le point de lâcher) :
H_DEFI = 2.0        # hauteur de la chute (m)
GAMMA_DEFI = 0.6    # frottement linéaire γ (N·s/m) → c = γ/m = 0.6 s⁻¹
DT_DEFI = 0.02      # pas de temps (s)
G_DEFI = 9.81       # pesanteur (m/s²)

def chute_euler(H=H_DEFI, gamma=GAMMA_DEFI, dt=DT_DEFI):
    """Simule la chute (m = 1 kg) jusqu'au sol et renvoie le dictionnaire
        resultat = {"n_pas": …, "t_final": …, "v_impact": …}
    où n_pas est le nombre de pas EXACT au franchissement (le compteur),
    t_final = n_pas·dt (sans lissage ni interpolation) et v_impact la vitesse
    d'Euler à CE pas exact (sans interpolation non plus).
    Convention d'Euler explicite sur le système (x, v), dans CET ordre :
      ①  v_new = v + dt·(g − (γ/m)·v)   — la vitesse avance avec l'ancienne v ;
      ②  x_new = x + dt·v               — la position avance avec l'ANCIENNE v
      (x ne bouge donc PAS au premier pas : v₀ = 0 — c'est le pas du chapitre)."""
    # TODO : boucle while (tant que x < H) — compteur n_pas, v avance d'abord,
    # puis x avec l'ancienne v ; au franchissement, remplis le dictionnaire.
    ...

# --- La mesure (attendue : {"n_pas": 35, "t_final": 0.7, "v_impact": ≈ 5.63}) ---
resultat = chute_euler()
print(resultat)

# Repère : le temps EXACT du sol (solution analytique de v' = g − c·v) vaut
# ≈ 0.682 s ; Euler explicite annonce 0.70 s — la position prend un retard
# d'un pas du fait de la convention ②, ce n'est pas un bug de ta boucle.
