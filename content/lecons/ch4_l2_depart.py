import numpy as np

def centrer_colonnes(g):
    """g de forme (N, M) : soustraire la moyenne de CHAQUE colonne.
    UNE expression vectorisée (aucune boucle sur i ou j)."""
    # TODO : g.mean(axis=0) renvoie un tableau (M,) qui se diffuse tout seul
    ...

def ajouter_profils(g, v):
    """g de forme (N, M), v de forme (M,) ou (1, M) :
    ajouter v à CHAQUE rangée de g (une expression, sans boucle)."""
    # TODO : rendre v de forme (1, M) avec v[None, :] pour qu'il se diffuse
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
g = np.arange(12, dtype=float).reshape(4, 3)
print("centrer_colonnes :\n", centrer_colonnes(g))
print("ajouter_profils :\n", ajouter_profils(g, np.array([100.0, 200.0, 300.0])))
