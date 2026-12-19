# Référence L3 — solution parfaite
import numpy as np

def modes(A):
    return np.linalg.eig(np.asarray(A))

def valeur_dominante(A):
    w, _ = np.linalg.eig(np.asarray(A))
    return w[int(np.argmax(np.abs(w)))]
