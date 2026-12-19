# Référence Ch.2/défi — solution parfaite (adaptée à cos, comme la leçon 5)
import numpy as np
from math import factorial

xs = np.linspace(-3.0, 3.0, 61)
n_max = 40

ks = np.arange(int(n_max) + 1)
coefs = np.zeros(len(ks))          # coefficient (−1)^j / (2j)! pour k = 2j, 0 pour k impair
pairs = ks[ks % 2 == 0]
for j, k in enumerate(pairs):      # j = numérotation des termes pairs
    coefs[k] = (1.0 if j % 2 == 0 else -1.0) / float(factorial(k))

termes = xs[None, :] ** ks[:, None] * coefs[:, None]
P = np.cumsum(termes, axis=0)      # ligne n = somme partielle jusqu'au degré n
E = np.abs(P - np.cos(xs)[None, :]).max(axis=1)

meilleur = {
    "n_min": int(np.argmax(E < 1e-4)),
    "n_etoile": int(np.argmin(E)),
    "erreur_min": float(E[int(np.argmin(E))]),
}
