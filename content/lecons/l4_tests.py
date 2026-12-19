# --- Suite de validation : Leçon 4 « Le produit hermitien » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_vdot = ("np.dot ne conjugue pas : pour un vecteur complexe, np.dot(u, u) ≠ ⟨u|u⟩. "
             "Utilise np.vdot(u, v) — ou conjugue à la main avec np.conj.")
_msg_arg = ("Convention : le conjugué tombe sur le PREMIER argument. "
            "np.vdot(v, u) calcule l'autre convention.")
_msg_herm = ("Transpose ET conjugue : A == np.conj(A.T). "
             "L'ordre des deux opérations (T puis conj, ou l'inverse) ne change rien.")

u1 = np.array([1.0, 1j])
r1 = produit_hermitien(u1, u1)
ac = np.abs(complex(r1)) if hasattr(r1, "imag") else abs(float(r1))
im = complex(r1).imag if hasattr(r1, "imag") else 0.0
_chk("⟨u|u⟩ pour u = (1, i) ≈ 2 (réel non négatif)",
     np.isclose(ac, 2.0, rtol=1e-9, atol=1e-12) and abs(im) <= 1e-10, _msg_vdot)
if np.isclose(ac, 0.0, atol=1e-12):
    _chk("⟨u|u⟩ ≠ 0 (pas de np.dot non conjugué)", False, _msg_vdot)

rng = np.random.default_rng(42)
uc = rng.uniform(-1.0, 1.0, size=4) + 1j * rng.uniform(-1.0, 1.0, size=4)
vc = rng.uniform(-1.0, 1.0, size=4) + 1j * rng.uniform(-1.0, 1.0, size=4)
avl = produit_hermitien(uc, vc)
bvl = np.conj(produit_hermitien(vc, uc))
_chk("anti-symétrie conjuguée : ⟨u|v⟩ ≈ conj(⟨v|u⟩)",
     np.allclose(complex(avl), complex(bvl), rtol=1e-9, atol=1e-12), _msg_arg)

a_cnst = 2.0 + 0.5j
b_cnst = -1.0 + 1.5j
wc = rng.uniform(-1.0, 1.0, size=4) + 1j * rng.uniform(-1.0, 1.0, size=4)
gauche = produit_hermitien(uc, a_cnst * vc + b_cnst * wc)
droite = a_cnst * produit_hermitien(uc, vc) + b_cnst * produit_hermitien(uc, wc)
_chk("linéarité au 2ᵉ argument : ⟨u | αv + βw⟩ = α⟨u|v⟩ + β⟨u|w⟩",
     np.allclose(complex(gauche), complex(droite), rtol=1e-9, atol=1e-12),
     "Le produit hermitien est linéaire sur le second argument. "
     "Si ce test échoue, vérifie que tu ne conjugues que le premier.")

Ah = np.array([[1.0, 2.0 + 1j],
               [2.0 - 1j, 3.0]])
As_anti = np.array([[0.0, 1.0], [-1.0, 0.0]])
M3 = rng.uniform(-1.0, 1.0, size=(4, 4)) + 1j * rng.uniform(-1.0, 1.0, size=(4, 4))
Ah3 = M3 + np.conj(M3.T)
_chk("est_hermitienne([[1, 2+i],[2−i, 3]]) → True",
     est_hermitienne(Ah) is True or bool(est_hermitienne(Ah)), _msg_herm)
_chk("est_hermitienne([[0,1],[−1,0]]) → False",
     not bool(est_hermitienne(As_anti)), _msg_herm)
_chk("est_hermitienne (4×4 construite hermitienne) → True",
     bool(est_hermitienne(Ah3)), _msg_herm)

vals = np.linalg.eigvalsh(Ah3)
_chk("conséquence spectrale : eigvalsh(matrice hermitienne) → λ réels",
     np.allclose(np.abs(vals.imag).max(), 0.0, rtol=0.0, atol=1e-10),
     "Une matrice hermitienne a un spectre réel garanti — c'est pourquoi "
     "les observables quantiques (Ch. 8) le sont.")
