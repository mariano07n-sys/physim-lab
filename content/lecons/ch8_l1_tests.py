# --- Suite de validation Ch.8/L1 « La notation de Dirac : conjuguer avant de mesurer » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def ket(nom)` puis `def braket(a, b)` : la suite ne "
              "peut pas s'exécuter.")
_msg_base = ("Les kets de base sont EXACTS : ket(\"0\") = [1, 0] et "
             "ket(\"1\") = [0, 1] — deux nombres complexes, norme 1. Ce sont "
             "eux qui fabriquent toutes les superpositions : s'ils glissent, "
             "tout le chapitre glisse.")
_msg_sup = ("Les superpositions ont une recette exacte : |+> = (|0>+|1>)/√2 "
            "= (0.7071067811865475, 0.7071067811865475), |-> = (|0>−|1>)/√2, "
            "|y+> = (|0> + i·|1>)/√2 = (0.7071067811865475, 0.7071067811865475 "
            "IMAGINAIRE PUR). Le +i est sur la SECONDE amplitude : un −i là "
            "(ou un i sur la première) change l'état — compare composante par "
            "composante.")
_msg_conj = ("La conjugaison du PREMIER argument : <y+|+> doit valoir "
             "0.4999999999999999 − 0.4999999999999999i, et <+|y+> vaut "
             "0.4999999999999999 + 0.4999999999999999i — DEUX nombres "
             "différents, c'est toute la règle ⟨a|b⟩ = Σ conj(aᵢ)·bᵢ. Si tes "
             "deux valeurs coïncident (ou si ton signe imaginaire est "
             "inversé), tu as transposé SANS conjuguer : np.dot n'est PAS le "
             "produit scalaire des vecteurs complexes, np.vdot l'est.")
_msg_norme = ("La norme de |y+> : ⟨y+|y+⟩ doit valoir 1 (mesuré "
              "0.9999999999999998). Si tu obtiens 0, tu as fait np.dot "
              "SANS conjugué : i·i = −1 fait s'annuler les deux termes, "
              "là où i·conj(i) = |i|² = 1. Une norme qui disparaît, c'est "
              "un produit scalaire complexe raté : passe à np.vdot.")
_msg_ortho = ("L'orthonormalité : ⟨0|1⟩ = 0 ET ⟨+|−⟩ = 0 ET ⟨ψ|ψ⟩ = 1 pour "
              "les CINQ kets (mesurés ≤ 2.2e-16 d'écart). Une base "
              "orthonormale est le socle du postulat de la mesure (leçon 3) : "
              "si tes produits décollent de 0 ou ta norme de 1, vérifie la "
              "conjugaison (vdot) et la construction des superpositions.")
_msg_sym = ("La symétrie conjuguée : ⟨a|b⟩ = conj(⟨b|a⟩) — mesurée 0.0 exact "
            "d'écart sur les paires (0,1), (+, y+), (y+, −). Si ton écart "
            "est non nul, ta méthode reverse la conjugaison du mauvais côté : "
            "braket(a, b) = np.vdot(a, b) conjugue a, pas b.")


def _ket(nom):
    """Kets de référence du harnais (indépendants de la solution)."""
    base = {
        "0": np.array([1.0 + 0j, 0.0 + 0j]),
        "1": np.array([0.0 + 0j, 1.0 + 0j]),
    }
    base["+"] = (base["0"] + base["1"]) / math.sqrt(2.0)
    base["-"] = (base["0"] - base["1"]) / math.sqrt(2.0)
    base["y+"] = (base["0"] + 1j * base["1"]) / math.sqrt(2.0)
    return base[nom]


try:
    g0 = np.asarray(ket("0"), dtype=complex)
    g1 = np.asarray(ket("1"), dtype=complex)
    _chk("kets de base : ket(\"0\") == (1, 0) et ket(\"1\") == (0, 1) au bit près",
         g0.shape == (2,) and g1.shape == (2,)
         and bool(np.allclose(g0, _ket("0"), rtol=0.0, atol=1e-15))
         and bool(np.allclose(g1, _ket("1"), rtol=0.0, atol=1e-15)),
         _msg_base)

    gp = np.asarray(ket("+"), dtype=complex)
    gm = np.asarray(ket("-"), dtype=complex)
    gy = np.asarray(ket("y+"), dtype=complex)
    sup_ok = (gp.shape == (2,) and gm.shape == (2,) and gy.shape == (2,)
              and bool(np.allclose(gp, _ket("+"), rtol=0.0, atol=1e-15))
              and bool(np.allclose(gm, _ket("-"), rtol=0.0, atol=1e-15))
              and bool(np.allclose(gy, _ket("y+"), rtol=0.0, atol=1e-15)))
    _chk("superpositions : |+>, |-> et |y+> == les recettes /√2 (le i sur la "
         "seconde amplitude de |y+>)", sup_ok, _msg_sup)

    vypp = complex(braket(np.asarray(ket("y+"), dtype=complex),
                          np.asarray(ket("+"), dtype=complex)))
    vpyy = complex(braket(np.asarray(ket("+"), dtype=complex),
                          np.asarray(ket("y+"), dtype=complex)))
    _chk("produit conjugué : <y+|+> == 0.5−0.5i ET <+|y+> == 0.5+0.5i "
         "(deux valeurs distinctes)",
         abs(vypp - (0.4999999999999999 - 0.4999999999999999j)) <= 1e-12
         and abs(vpyy - (0.4999999999999999 + 0.4999999999999999j)) <= 1e-12
         and abs(vypp - vpyy) > 1e-12,
         _msg_conj)

    vyy = braket(np.asarray(ket("y+"), dtype=complex),
                 np.asarray(ket("y+"), dtype=complex))
    _chk("piège de la norme : |⟨y+|y+⟩ − 1| ≤ 1e-12 (mesuré 2.2e-16 ; "
         "np.dot brut rendrait 0)",
         abs(abs(complex(vyy)) - 1.0) <= 1e-12,
         _msg_norme)

    ortho_ok = abs(complex(braket(g0, g1))) <= 1e-12
    ortho_ok = ortho_ok and abs(complex(braket(_ket("+"), _ket("-")))) <= 1e-12
    normes_ok = True
    for nom in ("0", "1", "+", "-", "y+"):
        v = complex(braket(_ket(nom), _ket(nom)))
        normes_ok = normes_ok and abs(abs(v) - 1.0) <= 1e-12
    _chk("orthonormalité : ⟨0|1⟩ = 0, ⟨+|−⟩ = 0, ⟨ψ|ψ⟩ = 1 pour les 5 kets",
         ortho_ok and normes_ok, _msg_ortho)

    sym_ok = True
    for a, b in (("0", "1"), ("+", "y+"), ("y+", "-")):
        ea, eb = _ket(a), _ket(b)
        vab = complex(braket(ea, eb))
        vba = complex(braket(eb, ea))
        sym_ok = sym_ok and abs(vab - np.conj(vba)) <= 1e-12
    _chk("symétrie conjuguée : ⟨a|b⟩ == conj(⟨b|a⟩) sur 3 paires (mesuré 0.0)",
         sym_ok, _msg_sym)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
