# --- Suite de validation Ch.8/L4 « Hadamard : la porte qui mélange » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def hadamard()` puis `def double_h(psi)` : la suite "
              "ne peut pas s'exécuter.")
_msg_forme = ("La forme exacte : H = (1/√2)·[[1, 1], [1, −1]] — les entrées "
              "±0.7071067811865475 mesurées. Le facteur 1/√2 est "
              "OBLIGATOIRE pour que H soit une matrice UNITAIRE (H†H = I) : "
              "sans lui H@H vaut 2·I (diagonale mesurée 2.0 sur la version "
              "non normalisée) et la porte ne conserve pas la norme — "
              "garde le divisionnaire.")
_msg_h0 = ("H|0> = |+> EXACTEMENT : (0.7071067811865475, 0.7071067811865475) "
           "mesuré au bit près (C'EST la définition de |+>), et H|1> = |−> "
           "= (0.7071067811865475, −0.7071067811865475). Hadamard FABRIQUE "
           "les superpositions : si tes deux composantes diffèrent (ou se "
           "renversent), ta matrice a un signe ou un 1/√2 en travers.")
_msg_dbl = ("Une double Hadamard est l'identité : max|H@H − I| ≤ 1e-12 "
            "(mesuré 2.220446049250313e-16, diagonale 0.9999999999999998). "
            "Si ton produit décolle (en partic. si la diagonale vaut ~2), "
            "ton facteur 1/√2 a disparu : (1)·[[1, 1], [1, −1]] carrée "
            "vaut 2·I, pas I. La porte doit rester UNITAIRE.")
_msg_hzh = ("L'identité de l'interféromètre : H@Z@H == X (écart mesuré "
            "2.220446049250313e-16). Hadamard change le repère des deux "
            "axes : Z (l'axe 0/1) devient X (l'axe +/−) — c'est toute la "
            "mécanique du Mach-Zehnder, trois produits matriciels. Vérifie "
            "ton H ET le Z du harnais (recopié exact des Pauli).")
_msg_unit = ("L'unitarité : H†@H == I à 1e-12 près (mesuré 0.0), les "
             "COLONNES orthonormales via np.vdot (vdot(c0, c0) = "
             "0.9999999999999998, vdot(c0, c1) = 0 exactement) et "
             "|det(H)| = 1 (mesuré 1.1e-16 d'écart). Une matrice qui n'est "
             "pas UNITAIRE n'est pas une porte quantique : reviens à la "
             "forme (1/√2)·[[1, 1], [1, −1]] — sans le facteur, les colonnes "
             "ont chacune une norme √2.")
_msg_retour = ("L'aller-retour : double_h(psi) == psi à 1e-12 près (mesuré "
               "2.220446049250313e-16 sur (0.6, 0.8) et sur |−>). Une "
               "double Hadamard ne laisse RIEN : le qubit repasse par les "
               "deux bases et retrouve son état. Si ton retour vaut ~2× "
               "l'état (mais ±2×), le facteur 1/√2 manque encore.")

K0 = np.array([1.0 + 0j, 0.0 + 0j])
K1 = np.array([0.0 + 0j, 1.0 + 0j])
KP = (K0 + K1) / math.sqrt(2.0)
KM = (K0 - K1) / math.sqrt(2.0)
REF_Z = np.array([[1, 0], [0, -1]], dtype=complex)
REF_X = np.array([[0, 1], [1, 0]], dtype=complex)
PSI34 = np.array([0.6 + 0j, 0.8 + 0j])

try:
    H = np.asarray(hadamard(), dtype=complex)
    ref = np.array([[1, 1], [1, -1]], dtype=complex) / math.sqrt(2.0)
    _chk("forme : H == (1/√2)·[[1, 1], [1, −1]] à atol 1e-15 près "
         "(entrées ±0.7071067811865475)",
         H.shape == (2, 2) and bool(np.allclose(H, ref, rtol=0.0, atol=1e-15)),
         _msg_forme)

    h0 = H @ K0
    h1 = H @ K1
    _chk("H|0> = |+> et H|1> = |−> au bit près (mesuré (0.7071067811865475, "
         "±0.7071067811865475))",
         h0.shape == (2,) and h1.shape == (2,)
         and bool(np.allclose(h0, KP, rtol=0.0, atol=1e-15))
         and bool(np.allclose(h1, KM, rtol=0.0, atol=1e-15)),
         _msg_h0)

    ecart_dbl = float(np.abs(H @ H - np.eye(2, dtype=complex)).max())
    _chk("double H = I : max|H@H − I| ≤ 1e-12 (mesuré 2.220446049250313e-16)",
         ecart_dbl <= 1e-12, _msg_dbl)

    ecart_hzh = float(np.abs(H @ REF_Z @ H - REF_X).max())
    _chk("HZH = X : max|H@Z@H − X| ≤ 1e-12 (mesuré 2.220446049250313e-16)",
         ecart_hzh <= 1e-12, _msg_hzh)

    unit_ok = (float(np.abs(H.conj().T @ H - np.eye(2, dtype=complex)).max()) <= 1e-12
               and abs(complex(np.vdot(H[:, 0], H[:, 1]))) <= 1e-15
               and abs(abs(complex(np.vdot(H[:, 0], H[:, 0]))) - 1.0) <= 1e-12
               and abs(abs(complex(np.linalg.det(H))) - 1.0) <= 1e-12)
    _chk("unitarité : H†H == I, colonnes orthonormales via np.vdot "
         "(vdot(c0, c1) = 0 exactement) et |det(H)| = 1", unit_ok, _msg_unit)

    r34 = np.asarray(double_h(PSI34), dtype=complex)
    rkm = np.asarray(double_h(KM), dtype=complex)
    _chk("aller-retour : double_h((0.6, 0.8)) == l'état et double_h(|−>) == "
         "|−> à 1e-12 près (mesuré 2.2e-16)",
         r34.shape == (2,) and rkm.shape == (2,)
         and bool(np.allclose(r34, PSI34, rtol=0.0, atol=1e-12))
         and bool(np.allclose(rkm, KM, rtol=0.0, atol=1e-12)),
         _msg_retour)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
