# --- Suite de validation Ch.2/L5 « Erreurs par ordre, vectorisées » ---
import numpy as np
import time

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_axes = ("Tes axes sont inversés : les ORDRES se rangent le long de l'axe 0 (lignes), "
             "les points le long des colonnes. Fabrique les termes en colonnes : "
             "terms = xs**ks[:, None] / fact(ks)[:, None] puis np.cumsum(terms, axis=0).")
_msg_oracle = ("Compte les termes d'ordre 0 : k = 0 vaut 1 (1/0!). Un décalage d'indice "
               "se voit sur la première ligne.")
_msg_lent = ("Quelque part tu as une boucle `for` sur les N points de la grille. "
             "Utilise la diffusion NumPy (np.newaxis) — c'est l'objet de la leçon.")

from math import factorial

def oracle(xs, n_max):
    ks = np.arange(int(n_max) + 1)
    fact = np.array([factorial(int(k)) for k in ks], dtype=float)[:, None]
    termes = xs[None, :] ** ks[:, None] / fact
    P = np.cumsum(termes, axis=0)
    return np.abs(P - np.exp(xs)[None, :])

rng = np.random.default_rng(42)
xs = np.linspace(-2.0, 2.0, 41)
n_max = 20
M = np.asarray(erreurs_par_ordre_exp(xs, n_max), dtype=float)

chk_shape = (M.ndim == 2 and M.shape == (n_max + 1, len(xs)))
_chk("forme exacte (n_max+1, N)", chk_shape, _msg_axes)

if chk_shape:
    ligne0 = M[0]
    chk_l0 = np.allclose(ligne0, np.abs(1.0 - np.exp(xs)), rtol=0.0, atol=1e-12)
    _chk("ligne 0 ≡ |1 − e^x|", bool(chk_l0), _msg_oracle)

    ok_dec = bool(np.all(M[2:16] <= M[1:15] + 1e-15))
    _chk("décroissance par ordre (lignes 2..15 ≤ ligne précédente)", ok_dec, _msg_oracle)

    chk_dernier = np.allclose(M[-1], 0.0, rtol=0.0, atol=1e-9)
    _chk("dernier ordre ≈ 0 (atol 1e-9)", bool(chk_dernier), _msg_oracle)

    O = oracle(xs, n_max)
    _chk("oracle : égalité allclose (atol 1e-12)",
         bool(np.allclose(M, O, rtol=0.0, atol=1e-12)), _msg_oracle)

    t0 = time.perf_counter()
    xs_g = np.linspace(-2.0, 2.0, 10000)
    erreurs_par_ordre_exp(xs_g, 20)
    dt = time.perf_counter() - t0
    _chk("vitesse vectorisée : calcul 10⁴ points en < 30 ms", bool(dt < 0.030), _msg_lent)
