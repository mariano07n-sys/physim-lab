import numpy as np

def modes(A):
    """Retourne (valeurs_propres, vecteurs_propres) via np.linalg.eig."""
    # TODO : une ligne
    ...

def valeur_dominante(A):
    """Valeur propre de plus grand module (direction dominante de l'itération)."""
    # TODO : np.linalg.eig puis np.argmax(np.abs(...))
    ...

# --- Zone de tests locale : tu peux modifier et exécuter librement ---
A = np.array([[1.0, 2.0],
              [2.0, 1.0]])
vals, vecs = modes(A)
# Vérification demandée : A @ vecs[:, 0] doit coïncider avec vals[0] * vecs[:, 0]
for i in range(A.shape[0]):
    residu = np.linalg.norm(A @ vecs[:, i] - vals[i] * vecs[:, i])
    print(f"résidu mode {i} :", residu)
print("valeur dominante :", valeur_dominante(A))
