# --- Suite de validation Ch.2/L1 « La dérivée centrée » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_avant = ("Tu as probablement utilisé le schéma AVANT (f(x+h) − f(x)) / h. "
              "Le schéma demandé est centré : f(x+h) − f(x−h), divisé par 2h.")
_msg_ordre = ("Un ratio de ~10 est la signature d'un schéma d'ordre 1. "
              "Le centré donne un ratio de ~100 quand h est divisé par 10 : ordre 2. "
              "Vérifie le 2 du dénominateur.")

erreur_cos = abs(complex(derivee_num(np.cos, float(np.pi) / 2.0, 1e-3)) + 1.0)
_chk("cos'(π/2) ≈ −1 (atol 1e-5)", np.allclose(erreur_cos, 0.0, rtol=0.0, atol=1e-5), _msg_avant)

erreur_exp_lente = abs(float(derivee_num(np.exp, 1.0, 1e-3)) - float(np.exp(1.0)))
_chk("exp'(1) ≈ e (atol 5e-3)", np.allclose(erreur_exp_lente, 0.0, rtol=0.0, atol=5e-3), _msg_avant)

erreur_exp_rapide = abs(float(derivee_num(np.exp, 1.0, 1e-7)) - float(np.exp(1.0)))
_chk("exp'(1) à h = 1e-7 ≈ e (atol 1e-9)",
     np.allclose(erreur_exp_rapide, 0.0, rtol=0.0, atol=1e-9), _msg_ordre)

erreur_carre = abs(float(derivee_num(lambda t: 3.0 * t ** 2, 2.0, 1e-4)) - 12.0)
_chk("d'(3x²) en 2 ≈ 12 (atol 1e-6)", np.allclose(erreur_carre, 0.0, rtol=0.0, atol=1e-6), _msg_avant)

# Mesure de l'ordre : ratio des erreurs à h et h/10
g = lambda t: np.sin(t)          # f(x) = sin x autour de x0 = 1.0 ; f' = cos
g_ex = lambda t: float(np.cos(t))
x0 = 1.0
e_grand = abs(float(derivee_num(g, x0, 1e-1)) - g_ex(x0))
e_petit = abs(float(derivee_num(g, x0, 1e-2)) - g_ex(x0))
reason = (e_grand / e_petit) if e_petit > 0 else float("inf")
_chk("ordre 2 lisible : erreur(h) / erreur(h/10) ≥ 40", bool(reason >= 40.0), _msg_ordre)
if 5.0 <= reason < 40.0:
    _chk("signature ordre 1 détectée (ratio ≈ 10)", False, _msg_ordre)
