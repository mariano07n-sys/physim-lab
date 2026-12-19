# --- Suite de validation : Leçon 1 « Le vecteur : la brique de base » ---
# Exécutée après le code de l'apprenant, dans son espace de noms.
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_norme = ("La norme est √(v₁² + v₂² + …). En NumPy : np.sqrt((v**2).sum()). "
              "Astuce : compare avec np.linalg.norm(v) pour t'auto-corriger.")
_msg_scalaire = ("Le produit scalaire est UN seul nombre. "
                 "Attention : retourne un tableau ? Ajoute .sum() après la multiplication terme à terme.")

u_34 = np.array([3.0, 4.0])
_chk("norme((3,4)) ≈ 5", np.allclose(norme(u_34), 5.0, rtol=1e-9, atol=1e-12), _msg_norme)
_chk("norme((0,0)) ≈ 0", np.allclose(norme(np.zeros(3)), 0.0, rtol=1e-9, atol=1e-12), _msg_norme)
_chk("norme((1,2,3)) ≈ √14", np.allclose(norme(np.array([1.0, 2.0, 3.0])), np.sqrt(14.0), rtol=1e-9, atol=1e-12), _msg_norme)

# Erreur classique : len(v) au lieu de la norme
if np.isclose(norme(u_34), len(u_34)):
    _chk("norme ≠ nombre de composantes", False,
         "len(v) donne le NOMBRE de composantes, pas la longueur du vecteur.")

rng = np.random.default_rng(42)
u_alea = rng.uniform(-3.0, 3.0, size=5)
ecart = abs(norme(u_alea) - np.linalg.norm(u_alea))
_chk("norme (valeur aléatoire, 5-D) coïncide avec np.linalg.norm",
     np.allclose(ecart, 0.0, rtol=0.0, atol=1e-12), _msg_norme)

u_p = np.array([3.0, 4.0])
v_p = np.array([4.0, -3.0])
_chk("produit_scalaire ⊥ ≈ 0",
     np.allclose(produit_scalaire(u_p, v_p), 0.0, rtol=1e-9, atol=1e-12), _msg_scalaire)

u_d = np.array([1.0, -2.0, 3.0])
v_d = np.array([4.0, 5.0, 6.0])
_chk("produit_scalaire((1,-2,3),(4,5,6)) ≈ 12",
     np.allclose(produit_scalaire(u_d, v_d), 12.0, rtol=1e-9, atol=1e-12), _msg_scalaire)

w1 = rng.uniform(-2.0, 2.0, size=3)
w2 = rng.uniform(-2.0, 2.0, size=3)
w3 = rng.uniform(-2.0, 2.0, size=3)
lin_g = produit_scalaire(2.0 * w1 + w2, w3)
lin_d = 2.0 * produit_scalaire(w1, w3) + produit_scalaire(w2, w3)
_chk("linéarité du produit scalaire", np.allclose(lin_g, lin_d, rtol=1e-9, atol=1e-12),
     "Le produit scalaire est linéaire : selon la définition, u·(2a+b) doit valoir 2 u·a + u·b. Relis ta boucle.")
