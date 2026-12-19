# --- Suite de validation Ch.3/L2 « La dérivée sur une grille » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_droite = ("Pour f = 2x + 3, TOUT schéma par différences est exact : si |d − 2| "
               "dépasse 1e-12, tu ne divises pas par le bon Δx (ou ta grille n'est pas "
               "uniforme). Δx = xs[1] − xs[0].")
_msg_inter = ("Erreur intérieure trop grande : le centré doit utiliser x[i+1] ET x[i−1] "
              "— soit DEUX pas de grille entre les deux points — et diviser par 2·Δx.")
_msg_bords = ("Aux bords il manque un voisin : schéma unilatéral "
              "(f[1] − f[0])/Δx au début et (f[−1] − f[−2])/Δx à la fin "
              "(attention au signe : Δx > 0).")
_msg_ordre = ("Ratio ≈ 2 = schéma d'ordre 1 : le centré doit utiliser x[i+1] ET x[i−1] "
              "(deux pas de grille), divisé par 2·Δx. Un centré correct donne un "
              "ratio ≈ 4 ici.")

d = np.asarray(derivee_grille(lambda t: 2.0 * t + 3.0, np.linspace(0.0, 4.0, 41)), dtype=float)
e_droite = float(np.abs(d - 2.0).max())
_chk("droite f = 2x+3 : |d − 2| ≤ 1e-12 partout (bords inclus)",
     e_droite <= 1e-12, _msg_droite)

xs1 = np.linspace(0.0, np.pi, 201)
d1 = np.asarray(derivee_grille(np.sin, xs1), dtype=float)
e_sin = float(np.abs(d1[2:-2] - np.cos(xs1[2:-2])).max())
_chk("sin [0, π] (201 pts) : erreur max intérieure ≤ 1.2e-4 (théorie ≈ 4.1e-5)",
     e_sin <= 1.2e-4, _msg_inter)

xs2 = np.linspace(0.0, 1.0, 101)
d2 = np.asarray(derivee_grille(np.exp, xs2), dtype=float)
e_bord0 = abs(float(d2[0]) - 1.0)
e_bord1 = abs(float(d2[-1]) - float(np.exp(1.0)))
_chk("exp, bord gauche : |d[0] − 1| ≤ 2.5e-2 (théorie ≈ h/2 = 5e-3)",
     e_bord0 <= 2.5e-2, _msg_bords)
_chk("exp, bord droit : |d[−1] − e| ≤ 6e-2 (théorie ≈ e·h/2 ≈ 1.4e-2)",
     e_bord1 <= 6e-2, _msg_bords)

xs4 = np.linspace(0.0, np.pi, 401)
d4 = np.asarray(derivee_grille(np.sin, xs4), dtype=float)
e_401 = float(np.abs(d4[2:-2] - np.cos(xs4[2:-2])).max())
ratio = (e_sin / e_401) if e_401 > 0 else float("inf")
_chk("ordre 2 observable : e(201 pts) / e(401 pts) ≥ 3.2 (théorie ≈ 4.0)",
     bool(ratio >= 3.2), _msg_ordre)
