# --- Suite de validation Ch.11/défi « Le diagnostic de circuit complet » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

# ---- ORACLE local (indépendant du code de l'apprenant) : matrices 4×4
# explicites, applique par colonnes, circuit inversé.
_s = np.sqrt(0.5)
_OX = np.array([[0, 1], [1, 0]], dtype=complex)
_OZ = np.array([[1, 0], [0, -1]], dtype=complex)
_OH = np.array([[_s, _s], [_s, -_s]], dtype=complex)
_OY = np.array([[0, -1j], [1j, 0]], dtype=complex)
_OS = np.array([[1, 0], [0, 1j]], dtype=complex)
_OSd = np.array([[1, 0], [0, -1j]], dtype=complex)
_I2 = np.eye(2, dtype=complex)
_OC01 = np.zeros((4, 4), dtype=complex)
_OC01[0, 0] = _OC01[1, 1] = _OC01[2, 3] = _OC01[3, 2] = 1.0
_OC10 = np.zeros((4, 4), dtype=complex)
_OC10[0, 0] = _OC10[2, 2] = _OC10[1, 3] = _OC10[3, 1] = 1.0
_E4 = np.eye(4, dtype=complex)
_E0 = _E4[0].copy()


def _applique_o(ops, psi):
    for op in ops:
        if op.startswith("C:"):
            c, t = int(op[2]), int(op[4])
            mat = _OC01 if (c, t) == (0, 1) else _OC10
            psi = mat @ psi
        elif op.startswith("Sd:"):
            full = np.kron(_OSd, _I2) if int(op[3]) == 0 \
                else np.kron(_I2, _OSd)
            psi = full @ psi
        else:
            g = {"X": _OX, "Z": _OZ, "H": _OH, "Y": _OY, "S": _OS}[op[0]]
            q = int(op[2])
            full = np.kron(g, _I2) if q == 0 else np.kron(_I2, g)
            psi = full @ psi
    return psi


def _unitaire_max_o(ops):
    cols = [_applique_o(ops, _E4[k]) for k in range(4)]
    U = np.array(cols).T
    return float(np.abs(U @ U.conj().T - np.eye(4)).max())


def _retour_o(ops):
    back = []
    for op in reversed(ops):
        if op.startswith("C:"):
            back.append(op)
        elif op[0] == "S":
            back.append("Sd:" + op[2])
        else:
            back.append(op)
    etat_o = _applique_o(ops, _E0)
    psi_r = _applique_o(back, etat_o)
    return float(np.abs(psi_r - _E0).max())


# ---- ancres mesurées (verify_defi_ch11.py, NumPy == noyau manuel au bit)
_s_anc = 0.7071067811865476

_msg_undef = ("Recopie tes briques (norme, porte_X, porte_Z, porte_H, probs, "
              "porte_S, porte_Y, base, kron, porte_sur, probs4, marginales, "
              "cnot01, cnot10, intrication, bell) puis définis `def "
              "diagnostic_circuit(ops)` : la suite ne peut pas s'exécuter.")
_msg_struct = ("La structure : le dictionnaire doit avoir EXACTEMENT les dix "
               "clés {\"etat\", \"norme\", \"probs\", \"marginales\", "
               "\"concurrence\", \"intriquee\", \"unitaire\", \"retour\", "
               "\"ecart_bell\", \"nb_portes\"}, toutes remplies, "
               "\"intriquee\" et \"unitaire\" de type bool, et \"nb_portes\" "
               "== len(ops) (2 pour le défaut, 4 pour le circuit long). Un "
               "rapport incomplet ou mal typé, c'est un diagnostic qui ne se "
               "lit pas d'un coup d'œil.")
_msg_bell = ("Le défaut [\"H:0\", \"C:0>1\"] produit Bell Φ⁺ : etat == (s, 0, "
             "0, s) AU BIT (re ET im), norme == 1.0 à 1e-12, probs == "
             "(0.5000000000000001, 0, 0, 0.5000000000000001) AU BIT, "
             "marginales == (0.5000000000000001, 0.5000000000000001) AU BIT, "
             "concurrence == 1.0000000000000002 à 1e-12, intriquee == True, "
             "ecart_bell == 0.0 EXACTEMENT (c'est LUI), nb_portes == 2. Si "
             "ton etat vaut (s, 0, s, 0), tu as oublié le CNOT (ou posé "
             "C:1>0 : le contrôle q1 vaut 0, il ne fait RIEN) ; si ton "
             "ecart_bell n'est pas 0.0, tu compares au mauvais bell().")
_msg_unitaire = ("L'unitarité : unitaire == True pour [\"H:0\", \"C:0>1\"] ET "
                 "pour [\"X:0\", \"H:1\", \"S:1\", \"C:0>1\"], et l'oracle du "
                 "harnais (matrices 4×4 explicites, U PAR COLONNES) rend "
                 "max|UU† − I| ≤ 1e-12 (mesuré 2.220446049250313e-16) sur les "
                 "DEUX — tout circuit de portes unitaires est unitaire : si "
                 "tu rapportes False, ton U n'est pas construit sur les "
                 "QUATRE vecteurs de base (cols = applique(ops, e) pour e₀…e₃, "
                 "U = np.array(cols).T) ou ton seuil est trop strict.")
_msg_retour = ("Le retour : retour ≤ 1e-12 pour [\"H:0\", \"C:0>1\"] ET pour "
               "[\"X:0\", \"H:1\", \"S:1\", \"C:0>1\"] (mesuré "
               "2.220446049250313e-16 des deux côtés), et le circuit vide "
               "[] rend retour == 0.0 — le circuit INVERSÉ (reversed(ops), "
               "S → \"Sd:q\", les autres auto-adjointes) appliqué DEPUIS "
               "l'état final ramène pile à |00⟩. Si ton retour dépasse "
               "1e-12, tu as inversé SANS adjointe (S n'est PAS auto-adjointe "
               ": son inverse est S† = diag(1, −i)) ou tu es reparti de |00⟩ "
               "au lieu de l'état final.")
_msg_h = ("Le miroir [\"H:0\"] : etat == (s, 0, s, 0) AU BIT, concurrence == "
          "0.0 EXACTEMENT, intriquee == False, ecart_bell == "
          "0.7071067811865476 à 1e-12 (la distance à Bell vaut exactement "
          "une amplitude), nb_portes == 1 — la superposition SEULE est "
          "séparable : H ne fait pas l'intrication, il prépare le contrôle.")
_msg_inv_prod = ("Les miroirs inopérant et produit : [\"H:0\", \"C:1>0\"] "
                 "rend AU BIT le MÊME vecteur que [\"H:0\"] (array_equal), "
                 "concurrence 0.0, intriquee False, nb_portes 2 — le CNOT à "
                 "rôles inversés est INOPÉRANT ici : le CONTROLE est le "
                 "PREMIER chiffre (C:1>0 = contrôle q1), et q1 vaut 0 sur les "
                 "deux amplitudes non nulles ; [\"H:0\", \"X:1\"] rend "
                 "(0, s, 0, s) AU BIT, marginales == (0.5000000000000001, "
                 "0.0) AU BIT (q1 DÉTERMINISTE), concurrence 0.0, "
                 "intriquee False — un état produit, jamais intriqué.")
_msg_hsh_vide = ("Les miroirs interférence et vide : [\"H:0\", \"S:0\", "
                 "\"H:0\"] rend probs == (0.5000000000000002, 0, "
                 "0.5000000000000002, 0) à 1e-12, norme == "
                 "1.0000000000000002 à 1e-12, intriquee False — "
                 "l'interférence sans intrication (l'annulation est LOCALE "
                 "à chaque qubit) ; [] rend probs == (1.0, 0, 0, 0) AU BIT, "
                 "marginales == (1.0, 1.0) AU BIT, unitaire == True "
                 "(l'identité est unitaire), ecart_bell == "
                 "0.7071067811865476 à 1e-12, nb_portes == 0 — sans porte, "
                 "l'état reste |00⟩.")
_msg_long_psip = ("Les miroirs long et Ψ⁺ : [\"X:0\", \"H:1\", \"S:1\", "
                  "\"C:0>1\"] rend etat re == (0, 0, 0, s) AU BIT ET im == "
                  "(0, 0, s, 0) AU BIT (la paire q1 vit aux indices 2-3 "
                  "puisque q0 = 1, puis le CNOT échange 2 ↔ 3 : i·s en e₂, s "
                  "en e₃), marginales == (0.0, 0.5000000000000001) AU BIT "
                  "(q0 DÉTERMINISTE à 0 !), concurrence 0.0, intriquee "
                  "False ; [\"X:1\", \"H:0\", \"C:0>1\"] rend Ψ⁺ == (0, s, s, "
                  "0) AU BIT, concurrence == 1.0000000000000002 à 1e-12, "
                  "intriquee True, ecart_bell == 0.7071067811865476 à 1e-12 "
                  "— le deuxième état de Bell, intriqué lui aussi.")


try:
    d = diagnostic_circuit(["H:0", "C:0>1"])
    dl = diagnostic_circuit(["X:0", "H:1", "S:1", "C:0>1"])
    cles = ["etat", "norme", "probs", "marginales", "concurrence",
            "intriquee", "unitaire", "retour", "ecart_bell", "nb_portes"]
    struct_ok = (isinstance(d, dict) and sorted(d.keys()) == sorted(cles)
                 and all(d.get(c) is not None for c in cles)
                 and isinstance(d["intriquee"], bool)
                 and isinstance(d["unitaire"], bool)
                 and d["nb_portes"] == 2
                 and dl["nb_portes"] == 4)
    _chk("structure : EXACTEMENT les dix clés, remplies, booléens bool, "
         "nb_portes == len(ops)", struct_ok, _msg_struct)

    etat_ok = np.array_equal(np.asarray(d["etat"], dtype=complex),
                             np.array([_s_anc, 0.0, 0.0, _s_anc],
                                      dtype=complex))
    pb = np.asarray(d["probs"], dtype=float)
    mg = np.asarray(d["marginales"], dtype=float)
    bell_ok = etat_ok and abs(float(d["norme"]) - 1.0) <= 1e-12 \
        and np.array_equal(pb, np.array([0.5000000000000001, 0.0, 0.0,
                                         0.5000000000000001])) \
        and np.array_equal(mg, np.array([0.5000000000000001,
                                         0.5000000000000001])) \
        and abs(float(d["concurrence"]) - 1.0000000000000002) <= 1e-12 \
        and d["intriquee"] == True and d["ecart_bell"] == 0.0 \
        and d["nb_portes"] == 2
    _chk("défaut = Bell : etat (s, 0, 0, s) au bit, norme 1.0, probs et "
         "marginales au bit, concurrence 1.0000000000000002, ecart_bell 0.0 "
         "exact, nb 2", bell_ok, _msg_bell)

    max_d = _unitaire_max_o(["H:0", "C:0>1"])
    max_l = _unitaire_max_o(["X:0", "H:1", "S:1", "C:0>1"])
    u_ok = d["unitaire"] == True and dl["unitaire"] == True \
        and max_d <= 1e-12 and max_l <= 1e-12
    _chk("l'unitarité : unitaire == True sur défaut et long (oracle : "
         "max|UU† − I| ≤ 1e-12, mesuré 2.220446049250313e-16)", u_ok,
         _msg_unitaire)

    r_d = _retour_o(["H:0", "C:0>1"])
    r_l = _retour_o(["X:0", "H:1", "S:1", "C:0>1"])
    dv = diagnostic_circuit([])
    r_ok = float(d["retour"]) <= 1e-12 and float(dl["retour"]) <= 1e-12 \
        and r_d <= 1e-12 and r_l <= 1e-12 and float(dv["retour"]) == 0.0
    _chk("le retour : ≤ 1e-12 sur défaut et long (mesuré 2.220446049250313e-16 "
         "des deux côtés), [] → 0.0 exact", r_ok, _msg_retour)

    d1 = diagnostic_circuit(["H:0"])
    etat1 = np.asarray(d1["etat"], dtype=complex)
    h_ok = np.array_equal(etat1, np.array([_s_anc, 0.0, _s_anc, 0.0],
                                          dtype=complex)) \
        and float(d1["concurrence"]) == 0.0 \
        and d1["intriquee"] == False \
        and abs(float(d1["ecart_bell"]) - 0.7071067811865476) <= 1e-12 \
        and d1["nb_portes"] == 1
    _chk("miroir [\"H:0\"] : etat (s, 0, s, 0) au bit, concurrence 0.0 pile, "
         "intriquee False, ecart_bell = s, nb 1", h_ok, _msg_h)

    d2 = diagnostic_circuit(["H:0", "C:1>0"])
    d3 = diagnostic_circuit(["H:0", "X:1"])
    etat3 = np.asarray(d3["etat"], dtype=complex)
    mg3 = np.asarray(d3["marginales"], dtype=float)
    ip_ok = np.array_equal(np.asarray(d2["etat"], dtype=complex), etat1) \
        and float(d2["concurrence"]) == 0.0 \
        and d2["intriquee"] == False and d2["nb_portes"] == 2 \
        and np.array_equal(etat3, np.array([0.0, _s_anc, 0.0, _s_anc],
                                           dtype=complex)) \
        and np.array_equal(mg3, np.array([0.5000000000000001, 0.0])) \
        and float(d3["concurrence"]) == 0.0 \
        and d3["intriquee"] == False
    _chk("miroirs inopérant et produit : [\"H:0\", \"C:1>0\"] == AU BIT le "
         "même état que [\"H:0\"] ; [\"H:0\", \"X:1\"] == (0, s, 0, s) au bit, "
         "marginales (0.5000000000000001, 0.0) au bit", ip_ok, _msg_inv_prod)

    d4 = diagnostic_circuit(["H:0", "S:0", "H:0"])
    pb4 = np.asarray(d4["probs"], dtype=float)
    hv_ok = np.array_equal(pb4, np.array([0.5000000000000002, 0.0,
                                          0.5000000000000002, 0.0])) \
        and abs(float(d4["norme"]) - 1.0000000000000002) <= 1e-12 \
        and d4["intriquee"] == False \
        and np.array_equal(np.asarray(dv["probs"], dtype=float),
                           np.array([1.0, 0.0, 0.0, 0.0])) \
        and np.array_equal(np.asarray(dv["marginales"], dtype=float),
                           np.array([1.0, 1.0])) \
        and dv["unitaire"] == True \
        and abs(float(dv["ecart_bell"]) - 0.7071067811865476) <= 1e-12 \
        and dv["nb_portes"] == 0
    _chk("miroirs interférence et vide : [\"H:0\", \"S:0\", \"H:0\"] probs "
         "(0.5000000000000002, 0, 0.5000000000000002, 0), norme "
         "1.0000000000000002, séparable ; [] probs (1, 0, 0, 0), marginales "
         "(1, 1), unitaire True", hv_ok, _msg_hsh_vide)

    etatl = np.asarray(dl["etat"], dtype=complex)
    mgl = np.asarray(dl["marginales"], dtype=float)
    d5 = diagnostic_circuit(["X:1", "H:0", "C:0>1"])
    etat5 = np.asarray(d5["etat"], dtype=complex)
    lp_ok = np.array_equal(etatl.real, np.array([0.0, 0.0, 0.0, _s_anc])) \
        and np.array_equal(etatl.imag, np.array([0.0, 0.0, _s_anc, 0.0])) \
        and np.array_equal(mgl, np.array([0.0, 0.5000000000000001])) \
        and float(dl["concurrence"]) == 0.0 and dl["intriquee"] == False \
        and np.array_equal(etat5, np.array([0.0, _s_anc, _s_anc, 0.0],
                                           dtype=complex)) \
        and abs(float(d5["concurrence"]) - 1.0000000000000002) <= 1e-12 \
        and d5["intriquee"] == True \
        and abs(float(d5["ecart_bell"]) - 0.7071067811865476) <= 1e-12
    _chk("miroirs long et Ψ⁺ : long re (0, 0, 0, s) / im (0, 0, s, 0) au bit, "
         "marginales (0.0, 0.5000000000000001) ; Ψ⁺ (0, s, s, 0) au bit, "
         "concurrence 1.0000000000000002, intriquee True", lp_ok,
         _msg_long_psip)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
