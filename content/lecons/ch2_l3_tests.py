# --- Suite de validation Ch.2/L3 « Reste de Lagrange » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

from math import factorial

def taylor_exp_ref(x, n):
    s = 0.0
    for k in range(int(n) + 1):
        s += (np.asarray(x, dtype=float) ** k) / float(factorial(k))
    return s if isinstance(x, np.ndarray) else float(s)

_msg_borne = ("Pour exp, la (n+1)-ième dérivée est e^ξ → majore par max(1, e^x) selon le "
              "signe de x. Et le dénominateur est (n+1)! — attention à l'indice.")
_msg_min = ("Ta borne est un minorant : vérifie |x|^(n+1) (valeur absolue — x peut être "
            "négatif) et le choix du max(1, e^x).")

b_15 = float(borne_reste_exp(1.0, 5))
attendu = float(np.exp(1.0)) / float(factorial(6))
_chk("borne_reste_exp(1, 5) ≈ e/720", np.allclose(b_15, attendu, rtol=1e-9, atol=1e-9), _msg_borne)

b_neg = float(borne_reste_exp(-1.0, 10))
attendu_neg = 1.0 / float(factorial(11))
_chk("borne_reste_exp(−1, 10) ≈ 1/11!", np.allclose(b_neg, attendu_neg, rtol=1e-9, atol=1e-13), _msg_borne)

b30 = float(borne_reste_exp(1.0, 30))
_chk("borne → 0 très vite : B(1, 30) < 1e-30", bool(b30 < 1e-30), _msg_borne)

rng = np.random.default_rng(42)
xs = rng.uniform(-2.0, 2.0, size=50)
ok_ineq = True
for n in (4, 8):
    bornes = np.array([borne_reste_exp(float(x), n) for x in xs])
    reelles = np.abs(np.exp(xs) - taylor_exp_ref(xs, n))
    if np.any(reelles > bornes):
        ok_ineq = False
_chk("inégalité : erreur réelle ≤ borne (≈ 100 tirages, n ∈ {4, 8})", ok_ineq, _msg_min)

# Borne « constructive » : la surcouche doit rester confortable. On reste sur
# la zone x ≥ 0.8 — les points trop proches de 0 ont un ratio limite ≈ 1 et
# n'apprennent rien (la borne reste néanmoins vraie, test précédent).
xs_pos = np.array([0.8, 1.0, 1.2, 1.5, 2.0])
les_ratios = []
for n in (4, 8):
    bornes = np.array([borne_reste_exp(float(x), n) for x in xs_pos])
    reelles = np.abs(np.exp(xs_pos) - taylor_exp_ref(xs_pos, n))
    les_ratios.extend((bornes / np.maximum(reelles, 1e-300)).tolist())
_chk("borne constructive : B(n)/err(n) ≥ 1.5 (x ≥ 0.8, n ∈ {4, 8})",
     bool(min(les_ratios) >= 1.5), _msg_min)
