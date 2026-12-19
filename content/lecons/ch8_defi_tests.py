# --- Suite de validation Ch.8/défi « Le qubit observé de bout en bout » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def qubit_observe(theta=THETA_DEFI, phi=PHI_DEFI)` "
              "(et recopie pauli_x/pauli_y/pauli_z de la leçon 2 + "
              "etat_bloch de la leçon 5) : la suite ne peut pas s'exécuter.")
_msg_structure = ("Le dictionnaire a EXACTEMENT les 9 clés {\"ket\", \"p0\", "
                  "\"p1\", \"x\", \"y\", \"z\", \"norme\", \"mesure0\", "
                  "\"mesure1\"} — toutes non None. C'est le tableau de bord "
                  "complet : une clé manquante et une partie du qubit reste "
                  "dans l'ombre.")
_msg_ket = ("Le ket de θ = π/3, φ = π/4 : α = cos(π/6) = 0.8660254037844387, "
            "β = e^(iπ/4)·sin(π/6) = 0.35355339059327373 + "
            "0.3535533905932737i — mesuré au bit. Si ton β n'a PAS de partie "
            "imaginaire, ta phase e^(iφ) a sauté ; si α ≠ cos(θ/2), ton θ/2 "
            "est devenu θ.")
_msg_born = ("Les probabilités de Born : P₀ = 0.7500000000000001, P₁ = "
             "0.24999999999999994 et la somme vaut 1.0 PILE (mesuré "
             "somme − 1 = 0.0). P₀ = cos²(π/6) — un 0.75 rond trahit une "
             "valeur cousue au lieu du calcul abs(...)² honnête : renvoie "
             "bien le produit flottant.")
_msg_sigma = ("Les coordonnées de Bloch : x = sin(π/3)·cos(π/4) = √6/4 = "
              "0.6123724356957945, y = sin(π/3)·sin(π/4) = √6/4 "
              "(x == y : la longitude π/4 est la DIAGONALE du secteur), "
              "z = cos(π/3) = 0.5000000000000002. Si ton (x, y) n'a pas les "
              "DEUX mêmes, ta longitude défile ; si ton z n'est pas ~0.5, "
              "ton cos θ est parti du mauvais demi-angle.")
_msg_suture = ("La SUTURE Born-Bloch ne tient pas : norme ‖(x, y, z)‖ == 1 "
               "(mesuré 0.0 d'écart) ET P₀ − (1 + z)/2 == 0.0 EXACTEMENT "
               "(P₀ = cos²(θ/2), z = cos θ — les deux récits décrivent le "
               "MÊME qubit). Si ton z vaut ~0.4 ou si ton dictionnaire a "
               "été ÉCRASÉ à la main au lieu d'être calculé, cette suture "
               "saute : passe par etat_bloch(THETA_DEFI, PHI_DEFI) puis "
               "calcule x/y/z et P₀ DEPUIS le même ket — les valeurs "
               "découlent l'une de l'autre, elles ne se recopient pas.")
_msg_eff = ("L'effondrement est CONSTRUIT, jamais tiré : mesure0 == "
            "(1 + 0j, 0j) et mesure1 == (0j, 1 + 0j) AU BIT près (mesuré), "
            "tous deux de norme ⟨m|m⟩ = 1. La mesure CONSULTE les "
            "probabilités de Born et RENVOIT le vecteur de base : ici "
            "AUCUNE graine, AUCUN module aléatoire — si tu renvoies le ket "
            "inchangé comme état d'effondrement, la mesure ne s'est jamais "
            "produite.")
_msg_oracle = ("Les coordonnées ne se recoupent pas avec ⟨ψ|σ|ψ⟩ : "
               "re-calculées depuis LE KET de TON dict (np.vdot(ket, "
               "P@ket).real avec les Pauli recopiées) — écart max ≤ 1e-12 "
               "(mesuré 1.1e-16). Si l'écart décolle, ton ket et ton (x, y, "
               "z) racontent DEUX états différents : calcule les deux depuis "
               "la même racine etat_bloch.")
_msg_miroir = ("Le miroir φ + π : x et y se RENVERSENT (|x_m + x| et "
               "|y_m + y| mesurés 1.1e-16/0.0) contre z IMMUABLE et P₀ "
               "IMMUABLE (≤ 1e-12). La phase RELATIVE déplace le point SUR "
               "l'équateur sans toucher aux probabilités de Born — le "
               "miroir géométrique de la leçon 3. Si ton second appel "
               "redonne la même chose, ta fonction ignore ses arguments : "
               "branche phi dedans, ne le fixe pas.")


def _paulis():
    x = np.array([[0, 1], [1, 0]], dtype=complex)
    y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    z = np.array([[1, 0], [0, -1]], dtype=complex)
    return x, y, z


PX, PY, PZ = _paulis()
THETA = math.pi / 3
PHI = math.pi / 4

try:
    res = qubit_observe(THETA, PHI)
    attendu = {"ket", "p0", "p1", "x", "y", "z", "norme", "mesure0", "mesure1"}
    _chk("structure : dict avec EXACTEMENT les 9 clés, toutes non None",
         isinstance(res, dict) and set(res.keys()) == attendu
         and all(res[k] is not None for k in attendu),
         _msg_structure)

    ket = np.asarray(res["ket"], dtype=complex)
    ref_ket = np.array([math.cos(math.pi / 6.0) + 0j,
                        np.exp(1j * math.pi / 4.0) * math.sin(math.pi / 6.0)])
    _chk("ket exact : α == 0.8660254037844387 et β == "
         "0.35355339059327373 + 0.3535533905932737i (atol 1e-12)",
         ket.shape == (2,)
         and abs(complex(ket[0]) - ref_ket[0]) <= 1e-12
         and abs(complex(ket[1]) - ref_ket[1]) <= 1e-12,
         _msg_ket)

    p0 = float(res["p0"])
    p1 = float(res["p1"])
    _chk("Born : p0 == 0.7500000000000001, p1 == 0.24999999999999994, "
         "|p0+p1 − 1| ≤ 1e-12 (mesuré 0.0)",
         abs(p0 - 0.7500000000000001) <= 1e-12
         and abs(p1 - 0.24999999999999994) <= 1e-12
         and abs(p0 + p1 - 1.0) <= 1e-12,
         _msg_born)

    xval = float(res["x"])
    yval = float(res["y"])
    zval = float(res["z"])
    _chk("sigma : x == √6/4 == 0.6123724356957945, y identique, "
         "z == 0.5 à atol 1e-12 près (mesuré 0.5000000000000002)",
         abs(xval - math.sqrt(6.0) / 4.0) <= 1e-12
         and abs(yval - math.sqrt(6.0) / 4.0) <= 1e-12
         and abs(zval - 0.5) <= 1e-12,
         _msg_sigma)

    norme = float(res["norme"])
    _chk("norme + suture Born-Bloch : |norme − 1| ≤ 1e-12 (mesuré 0.0) ET "
         "|p0 − (1+z)/2| ≤ 1e-12 (mesuré 0.0 EXACTEMENT)",
         abs(norme - 1.0) <= 1e-12
         and abs(p0 - (1.0 + zval) / 2.0) <= 1e-12,
         _msg_suture)

    m0 = np.asarray(res["mesure0"], dtype=complex)
    m1 = np.asarray(res["mesure1"], dtype=complex)
    eff_ok = (m0.shape == (2,) and m1.shape == (2,)
              and bool(np.allclose(m0, np.array([1.0 + 0j, 0.0 + 0j]),
                                   rtol=0.0, atol=1e-15))
              and bool(np.allclose(m1, np.array([0.0 + 0j, 1.0 + 0j]),
                                   rtol=0.0, atol=1e-15))
              and abs(abs(complex(np.vdot(m0, m0))) - 1.0) <= 1e-12
              and abs(abs(complex(np.vdot(m1, m1))) - 1.0) <= 1e-12)
    _chk("effondrement : mesure0 == (1, 0) et mesure1 == (0, 1) au bit près, "
         "normes = 1 (construits, aucune graine)", eff_ok, _msg_eff)

    sig_rep = (float(np.vdot(ket, PX @ ket).real),
               float(np.vdot(ket, PY @ ket).real),
               float(np.vdot(ket, PZ @ ket).real))
    ecart = max(abs(sig_rep[0] - xval), abs(sig_rep[1] - yval),
                abs(sig_rep[2] - zval))
    _chk("oracle croisé via np.vdot : ⟨ψ|σ|ψ⟩ re-calculé depuis TON ket == "
         "ton (x, y, z) à 1e-12 près (mesuré 1.1e-16)",
         ecart <= 1e-12, _msg_oracle)

    rm = qubit_observe(THETA, PHI + math.pi)
    xm = float(rm["x"])
    ym = float(rm["y"])
    zm = float(rm["z"])
    p0m = float(rm["p0"])
    _chk("miroir φ+π : (x, y) renversés (mesuré 1.1e-16/0.0), z immuable, "
         "p0 immuable — la phase relative déplace SUR l'équateur, Born "
         "reste IMMUABLE",
         abs(xm + xval) <= 1e-12
         and abs(ym + yval) <= 1e-12
         and abs(zm - zval) <= 1e-12
         and abs(p0m - p0) <= 1e-12,
         _msg_miroir)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
