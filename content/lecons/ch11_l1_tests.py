# --- Suite de validation Ch.11/L1 « Le qubit : un vecteur de norme 1 » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def norme(psi)` puis `def porte_X()`, `def porte_Z()` "
              "et `def unitaire(M)` : la suite ne peut pas s'exécuter.")
_msg_normes = ("Les normes de base : norme([1, 0]) et norme([0, 1]) doivent "
               "valoir 1.0 EXACTEMENT (== au bit sur les deux) — un qubit est "
               "un vecteur de norme 1. Si ta norme vaut autre chose, tu as "
               "peut-être calculé le MODULE d'une seule composante (np.abs) "
               "au lieu de la racine de la SOMME des carrés.")
_msg_norme34 = ("La normalisation 3-4-5 : norme([3, 4]) == 5.0 à 1e-12 près "
                "(Pythagore 3-4-5 au bit), le vecteur (3, 4)/5.0 a pour "
                "composantes (0.6, 0.8) à 1e-12 près, et SA norme vaut 1.0 "
                "PILE (== au bit). Précision mesurée : la division COMPLEXE "
                "de NumPy rend 0.6000000000000001 (un ulp au-dessus de 0.6), "
                "la division réelle rend 0.6 exact — d'où la comparaison à "
                "1e-12 sur les composantes ; dans les DEUX cas la norme "
                "finale vaut 1.0 pile (0.36 + 0.6400000000000001 = "
                "1.0000000000000002 → sqrt = 1.0). Si tu divises par autre "
                "chose que norme(...), le vecteur dérive.")
_msg_x = ("X renverse : porte_X() @ |0⟩ == [0, 1] AU BIT (array_equal), "
          "porte_X() @ porte_X() == I AU BIT, et X|1⟩ == |0⟩ au bit — le "
          "renversement et son aller-retour. Si X|0⟩ te rend |0⟩, ta matrice "
          "est l'identité (à l'envers) ; si X@X ≠ I, tu as une diagonale "
          "fausse.")
_msg_z = ("Z est une phase : porte_Z() @ |1⟩ == [0, −1] AU BIT (la composante "
          "−1.0 exacte : le SIGNE change), Z@Z == I au bit, Z|0⟩ == |0⟩ au "
          "bit, et norme(Z|1⟩) == 1.0 — la phase ne touche QUE le signe. Si "
          "ta composante vaut +1, tu as oublié le −1 de la diagonale.")
_msg_m = ("Le contre-exemple : sur M = [[1, 1], [1, 1]] (toutes entrées à 1), "
          "‖M|0⟩‖ == 1.4142135623730951 à 1e-12 près (= √2 : la norme a "
          "GROSSI) et unitaire(M) doit renvoyer False — une belle matrice "
          "carrée n'est pas une porte : une matrice non unitaire crée ou "
          "détruit de la probabilité, elle ne peut pas être une porte "
          "physique.")
_msg_u = ("Les portes réelles passent le filtre : unitaire(I) == True, "
          "unitaire(X) == True, unitaire(Z) == True ET unitaire(U) == True "
          "pour U = [[0.6, 0.8], [0.8, −0.6]] (colonnes de norme 1 : 0.36 + "
          "0.64 = 1.0 exactement) — si unitaire(I) renvoie False, ton test "
          "compare trop strictement (exige == 1.0 au bit au lieu d'une "
          "tolérance 1e-12) ; s'il renvoie True pour M = [[1, 1], [1, 1]], "
          "tu ne testes qu'UNE colonne.")


try:
    n0 = norme(np.array([1.0, 0.0], dtype=complex))
    n1 = norme(np.array([0.0, 1.0], dtype=complex))
    _chk("normes de base : norme(|0⟩) == 1.0 et norme(|1⟩) == 1.0 au bit",
         n0 == 1.0 and n1 == 1.0, _msg_normes)

    v = np.array([3.0, 4.0], dtype=complex)
    n34 = norme(v)
    vnorm = v / n34
    nfin = norme(vnorm)
    _chk("la normalisation 3-4-5 : norme((3, 4)) == 5.0, normalisé = "
         "(0.6, 0.8) à 1e-12, norme finale == 1.0 PILE",
         abs(n34 - 5.0) <= 1e-12 and abs(vnorm[0] - 0.6) <= 1e-12
         and abs(vnorm[1] - 0.8) <= 1e-12 and nfin == 1.0, _msg_norme34)

    k0 = np.array([1.0, 0.0], dtype=complex)
    k1 = np.array([0.0, 1.0], dtype=complex)
    X = np.asarray(porte_X(), dtype=complex)
    x_ok = np.array_equal(X @ k0, k1) and np.array_equal(X @ X, np.eye(2)) \
        and np.array_equal(X @ k1, k0)
    _chk("X renverse : X|0⟩ == |1⟩ au bit, X@X == I au bit, X|1⟩ == |0⟩",
         x_ok, _msg_x)

    Z = np.asarray(porte_Z(), dtype=complex)
    moins_un = np.array([0.0, -1.0], dtype=complex)
    z_ok = np.array_equal(Z @ k1, moins_un) and np.array_equal(Z @ Z, np.eye(2)) \
        and np.array_equal(Z @ k0, k0) and norme(Z @ k1) == 1.0
    _chk("Z est une phase : Z|1⟩ == (0, −1) au bit, Z@Z == I, Z|0⟩ == |0⟩, "
         "norme(Z|1⟩) == 1.0", z_ok, _msg_z)

    M = np.array([[1.0, 1.0], [1.0, 1.0]], dtype=complex)
    nm0 = norme(M @ k0)
    m_ok = abs(nm0 - 1.4142135623730951) <= 1e-12 and unitaire(M) == False
    _chk("le contre-exemple M = [[1, 1], [1, 1]] : ‖M|0⟩‖ == 1.4142135623730951 "
         "(√2, la norme a grossi) ET unitaire(M) == False", m_ok, _msg_m)

    U = np.array([[0.6, 0.8], [0.8, -0.6]], dtype=complex)
    u_ok = unitaire(np.eye(2, dtype=complex)) == True \
        and unitaire(X) == True and unitaire(Z) == True \
        and unitaire(U) == True
    _chk("les portes réelles passent : unitaire(I/X/Z) == True et "
         "unitaire([[0.6, 0.8], [0.8, −0.6]]) == True (colonnes 0.36 + 0.64 = 1.0)",
         u_ok, _msg_u)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
