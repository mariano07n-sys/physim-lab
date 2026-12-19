# --- Suite de validation Ch.2/L2 « Taylor/Maclaurin : exp et sin » ---
import numpy as np
from math import factorial

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_fact = ("Les coefficients sont f^(k)(0)/k! — pour exp, f^(k)(0) = 1 ; "
             "chaque terme est x^k / k!, PAS x^k · k!. Vérifie factorial(k) au dénominateur.")
_msg_sin = ("Le j-ième terme impair est (−1)^j · x^(2j+1) / (2j+1)! — "
            "attention aux parenthèses sur l'exposant et au signe alterné.")
_msg_vec = ("Ta somme doit accepter un tableau NumPy : commence tes termes à "
            "np.zeros_like(x, dtype=float) et accumule terme par terme (x**k se diffuse).")

err_e = abs(complex(taylor_exp(1.0, 17)) - float(np.exp(1.0)))
_chk("taylor_exp(1, 17) ≈ e (atol 1e-12)", np.allclose(err_e, 0.0, rtol=0.0, atol=1e-12), _msg_fact)

err_s = abs(float(taylor_sin(float(np.pi) / 2.0, 15)) - 1.0)
_chk("taylor_sin(π/2, 15) ≈ 1 (atol 1e-10)", np.allclose(err_s, 0.0, rtol=0.0, atol=1e-10), _msg_sin)

pos = complex(taylor_exp(0.0, 0))
_chk("taylor_exp(0, 0) = 1 exact", np.allclose(pos, 1.0, rtol=0.0, atol=0.0), _msg_fact)

# Décroissance de l'erreur avec n (contour signé verrouillé sur graine 42)
rng = np.random.default_rng(42)
x_e = float(rng.uniform(-2.0, 2.0))
err_8 = abs(float(taylor_exp(x_e, 8)) - float(np.exp(x_e)))
err_15 = abs(float(taylor_exp(x_e, 15)) - float(np.exp(x_e)))
ok_dec = bool(err_15 < err_8 / 50.0)
if not ok_dec and err_8 == 0.0:
    ok_dec = True
_chk("erreur exp décroît vite : e(n=15) < e(n=8)/50", ok_dec, _msg_fact)

res_vec = np.asarray(taylor_exp(np.array([0.5, 1.0]), 14), dtype=float)
chk_vec = np.allclose(res_vec, [float(np.exp(0.5)), float(np.exp(1.0))], rtol=1e-9, atol=1e-11)
_chk("taylor_exp accepte un tableau NumPy", bool(chk_vec), _msg_vec)

# Motif sin vs cos : sin polynomial doit être pair-impair strict (aucun terme constant)
if err_s > 1e-9:
    d0 = taylor_sin(0.0, 3)
    if abs(complex(d0)) > 1e-12:
        _chk("sin Maclaurin : pas de terme constant", False,
             "sin(0) = 0 : la somme sin ne devrait compter que des puissances impaires. "
             "Tu as un terme k=0 qui ne devrait pas exister.")
