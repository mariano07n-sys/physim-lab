# --- Suite de validation Ch.8/L2 « Les matrices de Pauli : les flips du qubit » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def pauli_x()`, `def pauli_y()`, `def pauli_z()` puis "
              "`def anticommute(A, B)` : la suite ne peut pas s'exécuter.")
_msg_xz = ("Les formes exactes : X = [[0, 1], [1, 0]] et Z = [[1, 0], [0, −1]] "
           "(en complexes). Ce sont les DEUX seuls flips à signe réel : X "
           "échange les kets, Z renverse le signe du second. Un 0 ou un 1 "
           "mal placé se voit au bit près — compare à la matrice du test.")
_msg_y = ("Y est la seule Pauli COMPLEXE : Y = [[0, −i], [i, 0]] — le −i en "
          "haut-droit, le +i en bas-gauche. Ces signes ne sont pas un choix "
          "esthétique : Y|0> = i·|1> ET Y hermitienne (Y† == Y) ne tiennent "
          "QUE avec eux ; un −i ↔ +i échangé casse la conjugaison.")
_msg_actions = ("Les actions au bit près : X@(1, 0) == (0, 1), Z@(1, 0) == "
                "(1, 0), Z@(0, 1) == (0, −1) et Y@(1, 0) == (0, i) — mesuré "
                "[0j, 1j] exactement. Si ton Y@(1, 0) vaut (0, −i), tes "
                "signes est inversés : l'entrée (1, 0) de Y porte +i, pas −i.")
_msg_carre = ("Chaque Pauli carrée vaut I : max|P@P − I| ≤ 1e-15 (mesuré 0.0 "
              "EXACT pour les trois). C'est la propriété d'unitarité des "
              "rotations d'un demi-tour : si ton P@P décolle de I, ta matrice "
              "contient une coquille de signe (reviens aux formes exactes).")
_msg_herm = ("Hermitiennes et de trace nulle : max|P − P†| ≤ 1e-15 (mesuré "
             "0.0) ET |tr(P)| ≤ 1e-15 (mesuré 0.0) pour X, Y, Z. Si Y refuse "
             "l'hermiticité, tes deux signes imaginaires sont inversés : "
             "Y† == Y exige −i en (0, 1) et +i en (1, 0).")
_msg_antico = ("L'anticommutateur {X, Z} = XZ + ZX doit être la matrice NULLE "
               "EXACTEMENT (mesuré 0.0), et idem {X, Y} et {Y, Z} — la "
               "relation {σ_i, σ_j} = 2·δ_ij·I ne laisse RIEN aux paires "
               "différentes. anticommute(A, B) = A @ B + B @ A : si ton "
               "résultat décolle de zéro, ta matrice A ou B est fausse (ou "
               "ton addition est en trop/inversée).")

KET0 = np.array([1.0 + 0j, 0.0 + 0j])
KET1 = np.array([0.0 + 0j, 1.0 + 0j])
IDENT = np.eye(2, dtype=complex)
REF_X = np.array([[0, 1], [1, 0]], dtype=complex)
REF_Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
REF_Z = np.array([[1, 0], [0, -1]], dtype=complex)

try:
    mx = np.asarray(pauli_x(), dtype=complex)
    mz = np.asarray(pauli_z(), dtype=complex)
    _chk("formes exactes : X == [[0, 1], [1, 0]] et Z == [[1, 0], [0, −1]]",
         mx.shape == (2, 2) and mz.shape == (2, 2)
         and bool(np.allclose(mx, REF_X, rtol=0.0, atol=1e-15))
         and bool(np.allclose(mz, REF_Z, rtol=0.0, atol=1e-15)),
         _msg_xz)

    my = np.asarray(pauli_y(), dtype=complex)
    _chk("Y complexe : Y == [[0, −i], [i, 0]] au bit près",
         my.shape == (2, 2)
         and bool(np.allclose(my, REF_Y, rtol=0.0, atol=1e-15)),
         _msg_y)

    acts_ok = (bool(np.allclose(mx @ KET0, KET1, rtol=0.0, atol=1e-15))
               and bool(np.allclose(mz @ KET0, KET0, rtol=0.0, atol=1e-15))
               and bool(np.allclose(mz @ KET1, -KET1, rtol=0.0, atol=1e-15))
               and bool(np.allclose(my @ KET0, 1j * KET1, rtol=0.0, atol=1e-15)))
    _chk("actions au bit près : X|0> = |1>, Z|1> = −|1>, Y|0> = i|1> "
         "(mesuré [0j, 1j] exactement)", acts_ok, _msg_actions)

    carre_ok = True
    for m in (mx, my, mz):
        carre_ok = carre_ok and float(np.abs(m @ m - IDENT).max()) <= 1e-15
    _chk("carrés = I : max|P@P − I| ≤ 1e-15 pour X, Y, Z (mesuré 0.0 EXACT)",
         carre_ok, _msg_carre)

    herm_ok = True
    tr_ok = True
    for m in (mx, my, mz):
        herm_ok = herm_ok and float(np.abs(m - m.conj().T).max()) <= 1e-15
        tr_ok = tr_ok and abs(complex(np.trace(m))) <= 1e-15
    _chk("hermitiennes de trace nulle : max|P − P†| ≤ 1e-15 ET |tr(P)| ≤ 1e-15 "
         "(mesurés 0.0)", herm_ok and tr_ok, _msg_herm)

    anti_ok = (float(np.abs(np.asarray(anticommute(mx, mz), dtype=complex)).max()) <= 1e-15
               and float(np.abs(np.asarray(anticommute(mx, my), dtype=complex)).max()) <= 1e-15
               and float(np.abs(np.asarray(anticommute(my, mz), dtype=complex)).max()) <= 1e-15)
    _chk("anticommutateur : {X, Z} = {X, Y} = {Y, Z} = 0 EXACTEMENT "
         "({σ_i, σ_j} = 2δ_ij·I)", anti_ok, _msg_antico)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
