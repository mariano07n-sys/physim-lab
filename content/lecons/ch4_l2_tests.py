# --- Suite de validation Ch.4/L2 « Broadcasting : la règle des tailles » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def centrer_colonnes(g)` et `def ajouter_profils(g, v)` : "
              "la suite ne peut pas s'exécuter.")
_msg_centrer = ("Centrer chaque colonne : g − g.mean(axis=0) — la moyenne est prise "
                "PAR COLONNE (axis=0), et la soustraction diffuse (M,) sur les N rangées.")
_msg_residu = ("Après centrage, la moyenne de chaque colonne est ~0 : si elle ne l'est "
               "pas, ta moyenne est prise sur le mauvais axe (axis=1 ?) ou tu centres "
               "par la moyenne globale.")
_msg_profil = ("Ajouter v à chaque rangée : g + v[None, :] — le v[None, :] rend la "
               "forme (1, M) pour que la diffusion s'applique. Sans lui, NumPy refuse "
               "ou distribue le mauvais axe.")
_msg_shape = ("La forme du résultat doit rester (N, M) : NumPy ne doit ni déplier ni "
              "transposer ton tableau.")
_msg_incompat = ("Une forme incompatible DOIT lever une erreur (ValueError de NumPy) : "
               "(4, 3) + (4,) n'est pas diffusable (alignement par la droite : 3 ≠ 4). "
               "Si ton code renvoie un tableau, tu as contourne la règle des tailles — "
               "c'est justement ce qu'on veut éviter.")

g = np.arange(12, dtype=float).reshape(4, 3)

try:
    gc = np.asarray(centrer_colonnes(g), dtype=float)

    # Oracle par boucles explicites : moyenne de chaque colonne retranchée
    orac = g.copy()
    for j in range(g.shape[1]):
        orac[:, j] = g[:, j] - g[:, j].mean()
    _chk("centrer_colonnes : valeurs exactes (oracle par boucles)",
         gc.shape == g.shape and bool(np.allclose(gc, orac, rtol=0.0, atol=1e-12)),
         _msg_centrer)

    residus = gc.mean(axis=0)
    _chk("centrer_colonnes : moyenne résiduelle de chaque colonne ≈ 0 (1e-12)",
         bool(np.abs(residus).max() <= 1e-12), _msg_residu)

    v = np.array([100.0, 200.0, 300.0])
    ga = np.asarray(ajouter_profils(g, v), dtype=float)
    _chk("ajouter_profils : g[i, j] + v[j] (oracle), shape (4, 3)",
         ga.shape == g.shape and bool(np.allclose(ga, g + v[None, :], rtol=0.0, atol=1e-12)),
         _msg_profil)

    ga2 = np.asarray(ajouter_profils(g, v.reshape(1, 3)), dtype=float)
    _chk("ajouter_profils accepte aussi v de forme (1, M), résultat (4, 3)",
         bool(ga2.shape == g.shape and np.allclose(ga2, ga, rtol=0.0, atol=1e-12)),
         _msg_shape)

    leve = False
    try:
        ajouter_profils(g, np.array([1.0, 2.0, 3.0, 4.0]))   # (4,) contre (4, 3) : incompatible
    except Exception:
        leve = True
    _chk("forme incompatible (4,3)+(4,) : une exception est levée", leve, _msg_incompat)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
