# --- Suite de validation Ch.3/L1 « Grilles, pas et trapèzes » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_rect = ("Les trapèzes intègrent une droite EXACTEMENT (poids ½ … ½ : la somme "
             "pondérée des ordonnées retombe sur la corde). Si ton résultat est "
             "sensiblement faux ici, tu as sûrement des RECTANGLES (poids simples d'un "
             "seul côté) : chaque point intérieur compte UNE fois, les deux bords UNE "
             "DEMI-fois.")
_msg_erreur = ("Erreur trop grande pour des trapèzes : vérifie les poids (½ en chaque "
               "bord), que tu utilises bien N tranches (N+1 points) et que "
               "Δx = (b − a)/N — pas /(N − 1).")
_msg_ordre = ("Le ratio des erreurs mesure l'ORDRE du schéma : e(N=10)/e(N=100) ≈ 100 "
              "pour des trapèzes (ordre 2). Un ratio ≈ 10 = ordre 1 (signe des "
              "rectangles) : revois tes poids.")

T_droite = integrale_trapezes(lambda x: x, 0.0, 1.0, 20)
e_droite = abs(float(np.asarray(T_droite, dtype=float)) - 0.5)
_chk("f = x : trapèzes EXACTS (|T − 0.5| ≤ 1e-12)", e_droite <= 1e-12, _msg_rect)

cible_exp = float(np.exp(1.0)) - 1.0   # ∫₀¹ e^x dx = e − 1
e10 = abs(float(np.asarray(integrale_trapezes(np.exp, 0.0, 1.0, 10), dtype=float)) - cible_exp)
_chk("exp, N = 10 : |T − (e − 1)| ≤ 0.02 (théorie ≈ 1.4e-3)", e10 <= 0.02, _msg_erreur)

e100 = abs(float(np.asarray(integrale_trapezes(np.exp, 0.0, 1.0, 100), dtype=float)) - cible_exp)
_chk("exp, N = 100 : |T − (e − 1)| ≤ 2e-4 (théorie ≈ 1.4e-5)", e100 <= 2e-4, _msg_erreur)

T_sin = float(np.asarray(integrale_trapezes(np.sin, 0.0, float(np.pi), 10), dtype=float))
_chk("sin sur [0, π], N = 10 : |T − 2| ≤ 0.05 (théorie ≈ 1.6e-2)",
     abs(T_sin - 2.0) <= 0.05, _msg_erreur)

ratio = (e10 / e100) if e100 > 0 else float("inf")
_chk("ordre 2 observable : e(10) / e(100) ≥ 40 (théorie ≈ 100)",
     bool(ratio >= 40.0), _msg_ordre)
if 5.0 <= ratio < 40.0:
    _chk("signature d'ordre 1 détectée (ratio ≈ 10)", False, _msg_ordre)
