import numpy as np
import time

# Défi « Le duel des implémentations » — la preuve chiffrée du Chapitre 4
# ---------------------------------------------------------------------------
# Grille IMPOSÉE (ne pas modifier) :
N_DUEL = 200_000

# Remplis les trois implémentations du MÊME noyau — la somme des carrés :
def duel_boucle(xs):
    """① la boucle Python : l'interpréteur paye à chaque élément."""
    ...

def duel_vect(xs):
    """② l'opération vectorisée NumPy (elle alloue son temporaire)."""
    ...

def duel_dot(xs):
    """③ le produit scalaire NumPy np.dot : BLAS fusionné, sans temporaire."""
    ...

# Recopie ta chrono de la leçon 4 (préchauffage non compté + liste des temps) :
def chrono(f, reps=3):
    ...

# --- Mesures (la grille est allouée UNE fois, HORS chronométrage) ---
xs = np.arange(1.0, N_DUEL + 1.0)
t_boucle = min(chrono(lambda: duel_boucle(xs), 3))
t_vect = min(chrono(lambda: duel_vect(xs), 3))
t_dot = min(chrono(lambda: duel_dot(xs), 3))

duel = {
    "t_boucle": t_boucle,   # min des 3 mesures (secondes)
    "t_vect": t_vect,
    "t_dot": t_dot,
    "ratio": t_boucle / min(t_vect, t_dot),
}

print(duel)
