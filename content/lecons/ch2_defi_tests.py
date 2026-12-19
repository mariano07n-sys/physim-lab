# --- Suite de validation du défi Ch.2 « Le meilleur compromis » ---
import numpy as np
from math import factorial

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

# --- Oracle INDÉPENDANT : reconstruction par boucles (voie autre que la leçon 5) ---
def _poly_cos(pts, n):
    s = np.zeros_like(pts)
    for j in range(0, int(n) // 2 + 1):
        k = 2 * j
        signe = -1.0 if j % 2 else 1.0
        s = s + signe * pts ** k / float(factorial(k))
    return s

def _oracle_E():
    xs_o = np.array([float(x) for x in np.linspace(-3.0, 3.0, 61)])
    les_e = []
    for n in range(0, 41):
        P_n = _poly_cos(xs_o, n)
        les_e.append(max(abs(float(np.cos(x)) - float(px)) for x, px in zip(xs_o, P_n)))
    return np.array(les_e)

E_o = _oracle_E()
n_min_oracle = int(np.argmax(E_o < 1e-4))
E_min_oracle = float(E_o.min())

_msg_struct = ('Le dictionnaire requis est meilleur = {"n_min": int, "n_etoile": int, '
               '"erreur_min": float} — remplis-le avant de vérifier.')
_msg_types = "Types attendus : n_min et n_etoile entiers (ou NumPy entier), erreur_min flottant."
_msg_nmin = ("Ton n_min est différent du premier ordre où E(n) < 1e-4 (oracle : "
             + str(n_min_oracle) + "). Ton poly(n) pour cos — utilises-tu le signe "
             "(−1)^j sur les termes pairs (2j) seulement, avec un cumul PARTIEL "
             "jusqu'à l'ordre n (lignes = sommes partielles) ?")
_msg_plateau = ("Ton n_etoile ne touche pas le plancher machine : E(n_etoile) est resté "
                "au-dessus de 10× le minimum oracle (plancher ≈ ε_machine ≈ 2.2e-16). "
                "Cherche le minimum de TON tableau d'erreurs : n_etoile = int(np.argmin(E)).")
_msg_err = ("erreur_min doit être E(n_etoile) — ordre grand, plancher machine "
            "(quelques ε ≈ 1e-16..1e-15). Vérifie le max sur la grille : "
            "E = np.abs(P - np.cos(xs)).max(axis=1).")
_msg_coh = "cohérence : n_etoile (plancher) doit venir après n_min (seuil 1e-4)."

_cles = ("n_min", "n_etoile", "erreur_min")
struct = (isinstance(meilleur, dict)
          and all(c in meilleur for c in _cles)
          and all(meilleur[c] is not None for c in _cles))
_chk("structure du dictionnaire « meilleur »", struct, _msg_struct)

if struct:
    try:
        ni = int(meilleur["n_min"])
        ne = int(meilleur["n_etoile"])
        fer = float(meilleur["erreur_min"])
        conv_ok = True
    except (TypeError, ValueError):
        conv_ok = False

    estint = (isinstance(meilleur["n_min"], (int, np.integer))
              and isinstance(meilleur["n_etoile"], (int, np.integer))
              and not isinstance(meilleur["n_min"], bool)
              and not isinstance(meilleur["n_etoile"], bool))
    estfloat = isinstance(meilleur["erreur_min"], (float, np.floating))
    _chk("types conformes (int, int, float)",
         bool(conv_ok and estint and estfloat), _msg_types)

    if conv_ok and estint and estfloat:
        _chk("n_min = premier ordre avec E(n) < 1e-4 (oracle : " + str(n_min_oracle) + ")",
             bool(ni == n_min_oracle), _msg_nmin)

        _chk("cohérence : n_etoile ≥ n_min", bool(ne >= ni), _msg_coh)

        dans_la_fenetre = 0 <= ne <= 40
        _chk("n_etoile dans le plateau du plancher : E_oracle(n_etoile) ≤ 10 × min",
             bool(dans_la_fenetre and E_o[min(max(ne, 0), 40)] <= 10.0 * E_min_oracle),
             _msg_plateau)

        _chk("erreur_min ≈ plancher oracle (atol 1e-9)",
             bool(np.allclose(fer, E_min_oracle, rtol=0.0, atol=1e-9)), _msg_err)
    else:
        _chk("n_min = premier ordre avec E(n) < 1e-4 (oracle : " + str(n_min_oracle) + ")",
             False, _msg_types)
        _chk("cohérence : n_etoile ≥ n_min", False, _msg_types)
        _chk("n_etoile dans le plateau du plancher : E_oracle(n_etoile) ≤ 10 × min",
             False, _msg_types)
        _chk("erreur_min ≈ plancher oracle (atol 1e-9)", False, _msg_types)
