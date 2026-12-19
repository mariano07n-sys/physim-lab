# --- Suite de validation Ch.11/L2 « La Hadamard : fabriquer la superposition » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def porte_H()` (recopies l1 attendues : norme, "
              "porte_X, porte_Z, unitaire) : la suite ne peut pas s'exécuter.")
_msg_sup = ("Les deux superpositions : porte_H() @ |0⟩ == (s, s) AU BIT et "
            "porte_H() @ |1⟩ == (s, −s) AU BIT (array_equal, "
            "s = 0.7071067811865476) — les deux amplitudes équilibrées. Si tes "
            "composantes valent (1, 1) ou (1, −1), tu as oublié le facteur de "
            "LA RACINE CARREE 1/√2 : il doit multiplier CHAQUE entrée de la "
            "matrice (H = [[s, s], [s, −s]]).")
_msg_norme = ("La norme pile : norme(H|0⟩) == 1.0 EXACTEMENT (== au bit) et "
              "norme(H|1⟩) == 1.0 — sqrt(2·s²) = sqrt(1.0000000000000002) = "
              "1.0 : la racine retombe PILE sur l'unité. Si ta norme vaut "
              "1.4142135623730951 (√2), il manque le facteur de LA RACINE "
              "CARREE 1/√2 dans les entrées de la matrice.")
_msg_hh = ("H@H à l'ulp : max|H@H − I| == 2.220446049250313e-16 à 1e-15 près, "
           "≤ 1e-12 ET STRICTEMENT > 0 — la Hadamard n'est PAS involutive au "
           "bit exact (un ulp de flottant sur la diagonale, mesuré "
           "1.0000000000000002) : l'identité tient à 1e-12 près, pas au bit. "
           "Si ton écart vaut 0.0, tu compares mal ; s'il vaut 1.0 (H@H = "
           "2·I), il manque le facteur de LA RACINE CARREE 1/√2.")
_msg_hxh = ("La conjugaison HXH : max|H@X@H − Z| == 2.220446049250313e-16 à "
            "1e-15 près ET ≤ 1e-12 — Hadamard, X, Hadamard équivaut à Z (la "
            "Hadamard échange les bases) : les trois matrices se tiennent à "
            "l'ulp près. Si ton écart vaut 1.0, la conjugaison par un H SANS "
            "le facteur de LA RACINE CARREE 1/√2 double Z.")
_msg_retour = ("Le retour : porte_H() @ (porte_H() @ |1⟩) == (0, "
               "1.0000000000000002) AU BIT (array_equal : la composante vaut "
               "exactement 1.0000000000000002) — appliquer H deux fois à |1⟩ "
               "redonne |1⟩ à un ulp. Si ta composante vaut 1.4142135623730951 "
               "ou 2.0, le facteur de LA RACINE CARREE 1/√2 est absent des "
               "entrées.")
_msg_conv = ("La convention bit : porte_H()[0, 0] == 0.7071067811865476 "
             "EXACTEMENT (comparaison ==) et porte_H()[1, 1] == "
             "−0.7071067811865476 — la convention du chapitre est "
             "np.sqrt(0.5), la RACINE CARREE de 0.5 (exactement arrondie, "
             "bit-identique des deux côtés du pont). Si ta valeur vaut "
             "0.7071067811865475, tu as calculé 1/np.sqrt(2) : l'AUTRE ulp "
             "(1/√2 ≠ √(1/2) en float64) ; si elle vaut 1.0, il manque le "
             "facteur de la RACINE.")


try:
    k0 = np.array([1.0, 0.0], dtype=complex)
    k1 = np.array([0.0, 1.0], dtype=complex)
    H = np.asarray(porte_H(), dtype=complex)
    s = np.sqrt(0.5)
    plus, moins = H @ k0, H @ k1
    sup_ok = np.array_equal(plus, np.array([s, s], dtype=complex)) \
        and np.array_equal(moins, np.array([s, -s], dtype=complex))
    _chk("les deux superpositions : H|0⟩ == (s, s) et H|1⟩ == (s, −s) au bit",
         sup_ok, _msg_sup)

    n_ok = norme(plus) == 1.0 and norme(moins) == 1.0
    _chk("norme pile : norme(H|0⟩) == 1.0 exactement (== au bit) et "
         "norme(H|1⟩) == 1.0", n_ok, _msg_norme)

    ecart_hh = float(np.abs(H @ H - np.eye(2)).max())
    hh_ok = 0.0 < ecart_hh <= 1e-12 and abs(ecart_hh - 2.220446049250313e-16) \
        <= 1e-15
    _chk("H@H à l'ulp : max|H@H − I| == 2.220446049250313e-16 (≤ 1e-12, "
         "> 0 — PAS au bit)", hh_ok, _msg_hh)

    ecart_hxh = float(np.abs(H @ np.asarray(porte_X(), dtype=complex)
                             @ H - np.asarray(porte_Z(), dtype=complex)).max())
    hxh_ok = abs(ecart_hxh - 2.220446049250313e-16) <= 1e-15 \
        and ecart_hxh <= 1e-12
    _chk("la conjugaison HXH : max|H@X@H − Z| == 2.220446049250313e-16 "
         "(≤ 1e-12)", hxh_ok, _msg_hxh)

    retour = H @ moins
    r_ok = np.array_equal(retour, np.array([0.0, 1.0000000000000002],
                                           dtype=complex))
    _chk("le retour : H|−⟩ == (0, 1.0000000000000002) au bit", r_ok,
         _msg_retour)

    c_ok = H[0, 0] == 0.7071067811865476 and H[1, 1] == -0.7071067811865476
    _chk("la convention bit : porte_H()[0, 0] == 0.7071067811865476 exact "
         "(PAS 0.7071067811865475)", c_ok, _msg_conv)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
