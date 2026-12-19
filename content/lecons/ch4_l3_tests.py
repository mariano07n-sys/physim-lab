# --- Suite de validation Ch.4/L3 « Allocation : les temporaires » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = "Définis `def ajoute(a, b, out=None)` : la suite ne peut pas s'exécuter."
_msg_valeurs = ("ajoute(a, b) doit calculer a + b : avec out=None, alloue "
                "np.empty_like(a) puis np.add(a, b, out=out).")
_msg_nouveau = ("Avec out=None, ajoute doit renvoyer un NOUVEAU tableau (pas a, pas "
                "b) : une fonction qui renvoie `a` modifié ou `b` casse l'aliasing.")
_msg_identite = ("Le contrat « out » : ajoute(a, b, out=c) écrit dans c et renvoie C "
                 "LUI-MÊME (c is c). Implémente avec np.add(a, b, out=out) — cette "
                 "fonction renvoie précisément le buffer out.")
_msg_contenu = ("Le buffer out fourni doit CONTENIR a + b après l'appel : si tu "
                "recrées un autre tableau sans écrire dans out, la mutation est perdue.")
_msg_incompat = ("Des formes incompatibles doivent lever l'erreur NumPy (ValueError) : "
                 "np.add la lève tout seul — ne l'attrape pas et ne fabrique pas un "
                 "résultat de secours.")

try:
    a = np.array([1.0, 2.0, 3.0, 4.0])
    b = np.array([10.0, 20.0, 30.0, 40.0])

    r1 = ajoute(a, b)
    _chk("out=None : valeurs = a + b (atol 1e-12)",
         bool(np.allclose(np.asarray(r1, dtype=float), a + b, rtol=0.0, atol=1e-12)),
         _msg_valeurs)

    _chk("out=None : retour = un NOUVEAU tableau (n'est ni a ni b)",
         not (r1 is a) and not (r1 is b), _msg_nouveau)

    c = np.zeros_like(a)
    r2 = ajoute(a, b, out=c)
    _chk("out fourni : le RENVOI est l'objet out (identité `is`)", r2 is c, _msg_identite)

    _chk("out fourni : c contient a + b après l'appel",
         bool(np.allclose(c, a + b, rtol=0.0, atol=1e-12)), _msg_contenu)

    leve = False
    try:
        ajoute(np.zeros(4), np.zeros(5), out=np.zeros(4))
    except Exception:
        leve = True
    _chk("formes incompatibles (4) + (5) : exception levée", leve, _msg_incompat)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
