# --- Suite de validation Ch.4/L1 « La boucle qui coûte » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def carres_boucle(xs)` et `def carres_vect(xs)` : la suite "
              "ne peut pas s'exécuter.")
_msg_boucle = ("`carres_boucle` doit accumuler x*x pour CHAQUE élément dans une boucle "
               "`for x in xs :` — quand le résultat est 338350, tu utilises bien "
               "`s = 0.0` initialisé AVANT la boucle ?")
_msg_vect = ("`carres_vect` doit être UNE expression vectorisée : np.sum(xs * xs) — "
             "pas une boucle, pas un appel de carres_boucle.")
_msg_type = "Les deux fonctions doivent renvoyer un NOMBRE (pas un tableau NumPy)."
_msg_egal = ("Les deux doivent calculer le MÊME nombre : |boucle − vect| ≤ 1e-8. "
             "Si l'écart est grand, une des deux fonctions tronque ou change la donnée.")
_msg_vide = ("Sur un tableau vide, la somme des carrés vaut 0.0 : np.sum gère le cas "
             "tout seul ; la boucle doit démarrer avec s = 0.0.")

try:
    xs100 = np.arange(1.0, 101.0)
    b100 = float(np.asarray(carres_boucle(xs100), dtype=float))
    _chk("carres_boucle(1..100) = 338350.0 exactement", abs(b100 - 338350.0) <= 1e-9, _msg_boucle)

    v100 = float(np.asarray(carres_vect(xs100), dtype=float))
    _chk("carres_vect(1..100) = 338350.0 exactement", abs(v100 - 338350.0) <= 1e-9, _msg_vect)

    _chk("les deux renvoient des nombres (pas des tableaux)",
         np.asarray(carres_boucle(xs100)).shape == () and np.asarray(carres_vect(xs100)).shape == (),
         _msg_type)

    grand = np.linspace(-1.0, 1.0, 4001)
    bg = float(np.asarray(carres_boucle(grand), dtype=float))
    vg = float(np.asarray(carres_vect(grand), dtype=float))
    _chk("grille réelle : |boucle − vect| ≤ 1e-8 (4001 points)",
         abs(bg - vg) <= 1e-8, _msg_egal)

    vide = np.array([])
    zo = float(np.asarray(carres_boucle(vide), dtype=float))
    zv = float(np.asarray(carres_vect(vide), dtype=float))
    _chk("tableau vide : les deux renvoient 0.0", zo == 0.0 and zv == 0.0, _msg_vide)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
