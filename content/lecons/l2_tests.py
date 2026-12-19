# --- Suite de validation : Leçon 2 « Une matrice est une transformation » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

I2 = np.eye(2)
R0 = np.asarray(matrice_rotation(0.0), dtype=float)
_chk("R(0) = identité", np.allclose(R0, I2, rtol=1e-9, atol=1e-12),
     "R(0) doit être la matrice identité : theta = 0, rien ne bouge.")

Rq = np.asarray(matrice_rotation(np.pi / 2), dtype=float)
e1 = np.array([1.0, 0.0])
e2 = np.array([0.0, 1.0])
v1 = np.asarray(applique(Rq, e1), dtype=float)
v2 = np.asarray(applique(Rq, e2), dtype=float)
_chk("R(π/2) envoie (1,0) vers (0,1)", np.allclose(v1, [0.0, 1.0], rtol=0.0, atol=1e-12),
     "La 1ʳᵉ COLONNE de ta matrice est l'image de (1,0). Une rotation anti-horaire de 90° "
     "envoie (1,0) vers (0,1).")
# Test de détection de copie de ligne : exécuté seulement si (1,0) n'est pas bien transformé
if not np.allclose(v1, [0.0, 1.0], rtol=0.0, atol=1e-12):
    if np.allclose(applique(Rq, e1), Rq[0, :], atol=1e-9):
        _chk("pas de confusion ligne/colonne", False,
             "Tu as probablement copié une LIGNE de la matrice au lieu d'appeler l'application. "
             "La 1ʳᵉ colonne de R est (cos θ, sin θ).")
_chk("R(π/2) envoie (0,1) vers (-1,0)", np.allclose(v2, [-1.0, 0.0], rtol=0.0, atol=1e-12),
     "La 2ᵉ colonne est l'image de (0,1) : (−sin θ, cos θ).")

t6 = np.pi / 6
R6 = np.asarray(matrice_rotation(t6), dtype=float)
desc = np.asarray(applique(R6, np.array([3.0, 4.0])), dtype=float)
attendu = np.array([3.0 * np.cos(t6) - 4.0 * np.sin(t6), 3.0 * np.sin(t6) + 4.0 * np.cos(t6)])
_chk("R(π/6)@(3,4) correspond au calcul analytique",
     np.allclose(desc, attendu, rtol=1e-9, atol=1e-12),
     "applique(R, v) doit valider Av — vérifie le signe de sin θ dans les cases hors diagonale.")

det = float(np.linalg.det(R6))
_chk("det(R) = 1 (rotation pure)", np.isclose(det, 1.0, rtol=1e-9, atol=1e-12),
     "Une rotation pure PRÉSERVE les longueurs : son déterminant vaut 1, toujours. "
     "Cosinus et sinus sont peut-être échangés dans la matrice.")

A3 = np.asarray(applique(np.array([[2.0, 1.0], [0.0, -1.0]]), np.array([1.0, 2.0])), dtype=float)
chk_lin = np.allclose(A3, np.array([4.0, -2.0]), rtol=1e-9, atol=1e-12)
_chk("applique(A, v) = A @ v", chk_lin,
     "La transformation s'écrit A @ v (produit MATRICIEL). A * v multiplie terme à terme et donne une autre chose.")

rng = np.random.default_rng(42)
Aa = rng.uniform(-2.0, 2.0, size=(3, 3))
va = rng.uniform(-2.0, 2.0, size=3)
wa = rng.uniform(-2.0, 2.0, size=3)
g = np.asarray(applique(Aa, va + wa), dtype=float)
d = np.asarray(applique(Aa, va), dtype=float) + np.asarray(applique(Aa, wa), dtype=float)
_chk("linéarité : A(v+w) = Av + Aw", np.allclose(g, d, rtol=1e-9, atol=1e-12),
     "Une matrice est linéaire par définition : si ce test échoue, ton applique ne s'écrit pas A @ v.")


