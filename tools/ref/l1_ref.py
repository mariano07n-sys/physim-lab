# Référence L1 — solution parfaite (usage interne : outil de vérification, ignoré par l'app)
import numpy as np

def norme(v):
    return float(np.sqrt(float((np.asarray(v, dtype=float) ** 2).sum())))

def produit_scalaire(u, v):
    return float((np.asarray(u, dtype=float) * np.asarray(v, dtype=float)).sum())
