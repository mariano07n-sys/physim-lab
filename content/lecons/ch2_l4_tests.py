# --- Suite de validation Ch.2/L4 « Troncature contre arrondi » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_u = ("Sans le schéma centré, pas de vallée : ton erreur_totale s'appuie peut-être "
          "sur le schéma avant (O(h), erreur croissante quand h chute, pas de U "
          "autour de h = 1e-4..1e-8).")
_msg_cat = ("À h = 1e-14, f(x+h) et f(x−h) diffèrent d'à peine ~e·1e-14 : leur différence "
            "est dominée par l'arrondi (≈ ε·f/h). Ton erreur ne traduit pas cet effet ? "
            "Assure-toi que ton erreur_totale appelle bien ta dérivée centrée (leçon 1).")
_msg_loi = ("L'ordre 2 exige le carré de h : si le ratio ≈ 45 (et pas ≥ 80), "
            "revois ta division par 2h.")

f_ex = np.exp
x0 = 1.0

e_6 = float(erreur_totale(np.exp, f_ex, x0, 1e-6))
e_1s = float(erreur_totale(np.exp, f_ex, x0, 1e-1))
e_14 = float(erreur_totale(np.exp, f_ex, x0, 1e-14))
e_4 = float(erreur_totale(np.exp, f_ex, x0, 1e-4))

_chk("vallée : erreur(1e-6) < erreur(1e-1) et < erreur(1e-14)",
     bool(e_6 < e_1s and e_6 < e_14), _msg_u)
_chk("soustraction catastrophique : erreur(1e-14) ≥ 100 × erreur(1e-4)",
     bool(e_14 >= 100.0 * e_4), _msg_cat)

e_2 = float(erreur_totale(np.exp, f_ex, x0, 1e-2))
e_4b = float(erreur_totale(np.exp, f_ex, x0, 1e-4))
ratio = (e_2 / e_4b) if e_4b > 0 else float("inf")
_chk("loi d'ordre 2 : erreur(1e-2)/erreur(1e-4) ≥ 80", bool(ratio >= 80.0), _msg_loi)
if 5.0 <= ratio < 80.0:
    _chk("signature d'ordre 1 (ratio ≈ 10)", False, _msg_loi)

# Plancher de confort : près de la vallée, l'erreur est minuscule
_chk("plancher : erreur(1e-8) ≤ 1e-8",
     bool(float(erreur_totale(np.exp, f_ex, x0, 1e-8)) <= 1e-8), _msg_u)
