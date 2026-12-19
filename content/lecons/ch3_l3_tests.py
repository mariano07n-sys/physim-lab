# --- Suite de validation Ch.3/L3 « Richardson » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def richardson(brut, fin, p)` et recopie ta "
              "`integrale_trapezes` de la leçon 1 : la suite ne peut pas s'exécuter.")
_msg_swap = ("Tu as très probablement permuté les arguments : `brut` est la valeur au "
             "pas h (la MOINS précise) et `fin` celle au pas h/2. La formule est "
             "(2^p·fin − brut)/(2^p − 1).")
_msg_formule = ("Formule de Richardson : (2^p·fin − brut)/(2^p − 1) — pour p = 2, "
                "2^p = 4, donc (4·fin − brut)/3.")
_msg_type = "Le résultat doit être numérique (float, ou flottant NumPy)."

try:
    # Cas exact d'ordre 4 : les deux erreurs h⁴ sont connues → annulation exacte
    S_art = float(np.asarray(richardson(2.0 - 1e-4, 2.0 - 6.25e-6, 4), dtype=float))
    art_ok = abs(S_art - 2.0) <= 1e-12
    _chk("cas artificiel d'ordre 4 : deux erreurs h⁴ connues → 2.0 (atol 1e-12)",
         art_ok, _msg_swap if abs(S_art - (2.0 - 1.0625e-4)) <= 2e-5 else _msg_formule)
    if not art_ok and abs(S_art - (2.0 - 1.0625e-4)) <= 2e-5:
        _chk("signature « arguments inversés » détectée", False, _msg_swap)

    I10 = float(np.asarray(integrale_trapezes(np.sin, 0.0, float(np.pi), 10), dtype=float))
    I20 = float(np.asarray(integrale_trapezes(np.sin, 0.0, float(np.pi), 20), dtype=float))
    S_sin = float(np.asarray(richardson(I10, I20, 2), dtype=float))
    _chk("trapèzes sin, p = 2 : |S* − 2| ≤ 2e-4 (théorie ≈ 6.8e-6)",
         abs(S_sin - 2.0) <= 2e-4, _msg_formule)

    S_type = richardson(2.0 - 1e-4, 2.0 - 6.25e-6, 4)
    _chk("type numérique du retour",
         isinstance(S_type, (int, float, complex, np.integer, np.floating))
         or np.asarray(S_type, dtype=float).shape == (),
         _msg_type)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
