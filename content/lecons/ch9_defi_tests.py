# --- Suite de validation Ch.9/défi « Le diagnostic CFL complet : deux schémas, une seule loi » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Recopie `pas_diffusion` (Ch. 3), `pas_onde`, `rho_onde` et "
              "`energie_onde` (leçon 4), puis définis "
              "`def diagnostic_cfl(r=R_DEFI, C=C_DEFI, n_pas=N_PAS_DEFI)` : "
              "la suite ne peut pas s'exécuter.")
_msg_struct = ("La structure : le dictionnaire doit avoir EXACTEMENT les dix "
               "clés {\"r\", \"C\", \"n_pas\", \"g_pire_chaleur\", "
               "\"g_pire_onde\", \"amplitude_chaleur\", \"amplitude_onde\", "
               "\"energie_onde\", \"verdict_chaleur\", \"verdict_onde\"}, "
               "toutes remplies, et les deux verdicts de type str. Une clé "
               "manquante ou un None, c'est un rapport incomplet : le "
               "diagnostic se lit d'un seul coup d'œil, pas en deux appels.")
_msg_echo = ("L'écho des paramètres : res[\"r\"] == 0.45, res[\"C\"] == 0.9 et "
             "res[\"n_pas\"] == 200 — le rapport RENVOIE ce qu'on lui demande "
             "(écho direct des arguments, pas des constantes recalculées). "
             "Si ton écho glisse, l'appel diagnostic_cfl(0.51, 0.9, 200) "
             "serait indistingable du défaut.")
_msg_gch = ("Le g_pire de la chaleur : max_k |1 − 4·0.45·sin²(kπ/49)| sur la "
            "plage COMPLÈTE k = 1..48 vaut 0.9981508534753027 — strictement "
            "inférieur à 1 (r = 0.45 ≤ 1/2, dedans avec de la marge). Si tu "
            "ne balayes que k = 1, tu rates le pire mode (k = 48, β proche de "
            "π) et ton g_pire est trop optimiste.")
_msg_gon = ("Le g_pire de l'onde : max_k rho_onde(0.9, kπ/49) sur k = 1..48 "
            "vaut 1.0 EXACT — C = 0.9 ≤ 1 met |a| ≤ 2 pour tout β : la "
            "frontière rend rho = 1 PILE sur toute la plage. Si ton g_pire "
            "décolle de 1, ta rho_onde a perdu sa branche (ou son |a| ≤ 2 "
            "est strict).")
_msg_amp = ("Les amplitudes racontent les deux destins : la CHALEUR "
            "s'aplanit (amplitude 0.2201342535454952 — 22 % du pic initial, "
            "max 0.21709796748567706 resté au centre, fin_chaleur[41] = "
            "0.09298359912833389) et l'ONDE se translate (amplitude "
            "0.5020217357794143, pic ARRIVÉ à l'index 41 : fin_onde[41] = "
            "0.4950974085857923, fin_onde[24] = 3.5832102532630896e-05 — le "
            "centre d'origine est VIDE). Si ton onde reste au centre, tes "
            "niveaux u_avant/u_actuel sont inversés ou tu as fait n_pas + 1 "
            "pas.")
_msg_verd = ("Énergie et verdicts : E_fin/E₀ = 1.0000000000000009 (l'invariant "
             "du sauteur, à 1e-9 près) et les verdicts sont les CHAÎNES "
             "exactes \"stable\"/\"stable\" — stable si r ≤ 0.5 pour la "
             "chaleur, si C ≤ 1.0 pour l'onde. Pas d'autre formulation : le "
             "miroir C = 1.05 du test suivant retourne l'onde, pas la "
             "chaleur. Le mot CFL désigne ces deux seuils de Courant.")
_msg_mir = ("Le miroir C = 1.05 (mêmes 200 pas) : g_pire_onde = "
            "1.8709944668355825 (> 1 : +87 % par pas), amplitude 1.48e+37 "
            "(mesuré 1.4827336511552984e+37), verdict \"instable\" — et la "
            "CHALEUR n'a RIEN vu : g_pire_chaleur immuable "
            "0.9981508534753027, verdict \"stable\". Les deux conditions NE "
            "SE CONTAMINENT PAS. Si ton onde reste \"stable\" à C = 1.05, "
            "ton seuil est élargi (C ≤ 1.05 ?) ou ton g_pire_onde a été "
            "écrasé à 1.0 : le mot CFL désigne la vraie frontière.")
_msg_crois = ("La réciproque r = 0.51 (C = 0.9 inchangé) : g_pire_chaleur = "
              "1.037904300605343 (> 1), verdict \"instable\" — pendant que "
              "l'onde reste \"stable\" (g_pire_onde = 1.0). Chaque schéma a "
              "SA condition : r ≤ 1/2 pour la parabole, C ≤ 1 pour "
              "l'hyperbole — le diagnostic CFL complet les affiche côte à "
              "côte, sans jamais les mélanger.")


def _pas_diffusion(u, r):
    s = np.array(u, dtype=float).copy()
    s[1:-1] = u[1:-1] + r * (u[:-2] - 2.0 * u[1:-1] + u[2:])
    return s


def _pas_onde(u_avant, u_actuel, C):
    s = np.array(u_actuel, dtype=float).copy()
    s[1:-1] = (2.0 * u_actuel[1:-1] - u_avant[1:-1]
               + C ** 2 * (u_actuel[:-2] - 2.0 * u_actuel[1:-1] + u_actuel[2:]))
    return s


def _rho_onde(C, beta):
    a = 2.0 - 4.0 * C * C * math.sin(beta / 2.0) ** 2
    if abs(a) <= 2.0:
        return 1.0
    return abs(a) / 2.0 + math.sqrt(a * a / 4.0 - 1.0)


def _energie_onde(u_avant, u_actuel, dx, dt, C):
    v = (np.asarray(u_actuel, dtype=float) - np.asarray(u_avant, dtype=float)) / dt
    cin = 0.5 * dx * float(np.sum(v * v))
    pot = (C * C * dx / (2.0 * dt * dt)) * float(
        np.sum(np.diff(u_actuel) * np.diff(u_avant)))
    return cin + pot


def _bosse():
    u = np.exp(-0.5 * ((np.arange(50) - 24.5) ** 2) / 9.0)
    u[0] = 0.0
    u[-1] = 0.0
    return u


CLEFS = {"r", "C", "n_pas", "g_pire_chaleur", "g_pire_onde",
         "amplitude_chaleur", "amplitude_onde", "energie_onde",
         "verdict_chaleur", "verdict_onde"}

try:
    res = dict(diagnostic_cfl())
    _chk("structure : dict avec exactement les 10 clés du diagnostic, "
         "toutes non None, verdicts de type str",
         set(res.keys()) == CLEFS and all(res[k] is not None for k in CLEFS)
         and isinstance(res["verdict_chaleur"], str)
         and isinstance(res["verdict_onde"], str),
         _msg_struct)

    _chk("écho des paramètres : r == 0.45, C == 0.9, n_pas == 200 (exact)",
         res["r"] == 0.45 and res["C"] == 0.9 and res["n_pas"] == 200,
         _msg_echo)

    _chk("g_pire chaleur : == 0.9981508534753027 à 1e-12 près "
         "(max_k |1 − 4·0.45·sin²(kπ/49)|, k = 1..48)",
         abs(float(res["g_pire_chaleur"]) - 0.9981508534753027) <= 1e-12,
         _msg_gch)

    _chk("g_pire onde : == 1.0 à 1e-12 près (rho_onde(0.9, kπ/49) = 1.0 "
         "pour tout k : C ≤ 1)", abs(float(res["g_pire_onde"]) - 1.0) <= 1e-12,
         _msg_gon)

    _chk("amplitudes : chaleur == 0.2201342535454952 à 1e-9 près, "
         "onde == 0.5020217357794143 à 1e-9 près (translation, pic à "
         "l'index 41)",
         abs(float(res["amplitude_chaleur"]) - 0.2201342535454952) <= 1e-9
         and abs(float(res["amplitude_onde"]) - 0.5020217357794143) <= 1e-9,
         _msg_amp)

    _chk("énergie + verdicts : E_fin/E₀ == 1.0000000000000009 à 1e-9 près, "
         "verdicts == \"stable\" et \"stable\" (chaînes exactes)",
         abs(float(res["energie_onde"]) - 1.0000000000000009) <= 1e-9
         and res["verdict_chaleur"] == "stable"
         and res["verdict_onde"] == "stable",
         _msg_verd)

    resm = dict(diagnostic_cfl(0.45, 1.05, 200))
    mir_ok = abs(float(resm["g_pire_onde"]) - 1.8709944668355825) <= 1e-9 \
        and float(resm["amplitude_onde"]) > 1e30 \
        and resm["verdict_onde"] == "instable" \
        and abs(float(resm["g_pire_chaleur"]) - 0.9981508534753027) <= 1e-9 \
        and resm["verdict_chaleur"] == "stable"
    _chk("miroir C = 1.05 : onde g_pire == 1.8709944668355825, amplitude "
         "> 1e30 (mesuré 1.4827336511552984e+37), verdict \"instable\" ; "
         "chaleur IMMUABLE (0.9981508534753027, \"stable\")", mir_ok, _msg_mir)

    resc = dict(diagnostic_cfl(0.51, 0.9, 200))
    crois_ok = abs(float(resc["g_pire_chaleur"]) - 1.037904300605343) <= 1e-9 \
        and resc["verdict_chaleur"] == "instable" \
        and resc["verdict_onde"] == "stable"
    _chk("croisement r = 0.51 : chaleur g_pire == 1.037904300605343, "
         "verdict \"instable\", onde \"stable\" — chaque schéma a SA "
         "condition", crois_ok, _msg_crois)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
