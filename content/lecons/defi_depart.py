# --- Mini-défi « Anatomie d'un système à deux modes » ---
# Aucune fonction pré-écrite : tout est à écrire par toi, à partir des leçons 1 à 5.
import numpy as np

A = np.array([[1.02, 0.30],
              [0.10, 0.95]])

# 1) Les deux valeurs propres
# 2) Le ratio v2/v1 du vecteur propre dominant (invariant par signe/normalisation)
# 3) Une simulation d'au moins 200 itérations x <- A @ x
# 4) Le dictionnaire demandé :

anatomie = {
    "lambda_dominant": None,         # float
    "lambda_amorti": None,           # float
    "ratio_direction": None,         # float : v2 / v1 du vecteur propre dominant
    "coherent_avec_simulation": None # bool : |ratio_simulation - ratio_direction| < 0.05
}

# Prints de contrôle (libres) :
print("anatomie :", anatomie)
