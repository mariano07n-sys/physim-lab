# --- Suite de validation Ch.4/L5 « La matrice qui remplace la boucle » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def pas_matrice(u, r)` et recopie `matrice_laplacien` (leçon 5) "
              "et `pas_diffusion` (leçon 4) du Chapitre 3 : la suite ne peut pas "
              "s'exécuter.")
_msg_G = ("Construis G = np.eye(J) + r * matrice_laplacien(J) avec J = u.size − 2 : "
          "la matrice agit sur les points INTÉRIEURS uniquement (cette forme "
          "suppose des bords figés à zéro — le cas de la bosse sin²).")
_msg_bords = ("Les bords sont FIGÉS : v = u.copy() d'abord, puis mets à jour seulement "
              "v[1:-1] = G @ u[1:-1].")
_msg_identite = ("À r = 0 : G = I, donc v[1:-1] = G @ u[1:-1] = u[1:-1] — ton pas doit "
                 "reproduire la bosse EXACTEMENT (np.array_equal).")
_msg_egal = ("Le pas matriciel et le pas vectorisé calculent le MÊME pas de diffusion "
             "(à 1e-12 près) : si tu t'éloignes, reprends G (r sur la bonne matrice ?) "
             "et les bords figés.")
_msg_dix = ("10 pas consécutifs doivent rester équivalents (atol 1e-11) : passe-toi le "
            "pas matriciel en boucle ET le pas vectorisé en boucle, puis compare.")

bosse = np.sin(np.pi * np.linspace(0.0, 1.0, 61)) ** 2

try:
    pm = np.asarray(pas_matrice(bosse, 0.35), dtype=float)
    pd = np.asarray(pas_diffusion(bosse, 0.35), dtype=float)
    _chk("égalité du cœur, r = 0.35 : |pas_matrice − pas_diffusion| ≤ 1e-12",
         bool(np.abs(pm - pd).max() <= 1e-12), _msg_egal)

    _chk("bords figés exacts (v[0] = u[0], v[-1] = u[-1])",
         bool(pm[0] == bosse[0] and pm[-1] == bosse[-1]), _msg_bords)

    pm0 = np.asarray(pas_matrice(bosse, 0.0), dtype=float)
    _chk("r = 0 : identité exacte (np.array_equal)",
         bool(np.array_equal(pm0, bosse)), _msg_identite)

    plateau = np.array([0.0, 4.2, 4.2, 4.2, 4.2, 0.0])
    ppl = np.asarray(pas_matrice(plateau, 1.0), dtype=float)
    pps = np.asarray(pas_diffusion(plateau, 1.0), dtype=float)
    _chk("plateau intérieur, bords nuls : matrice == stride, r = 1.0 (atol 1e-12)",
         bool(np.abs(ppl - pps).max() <= 1e-12), _msg_G)

    u5 = np.array([0.0, 0.0, 1.0, 0.0, 0.0])
    pm5 = np.asarray(pas_matrice(u5, 0.5), dtype=float)
    _chk("cas 5 points : [0,0,1,0,0], r = 0.5 → [0, 0.5, 0, 0.5, 0]",
         bool(np.allclose(pm5, [0.0, 0.5, 0.0, 0.5, 0.0], rtol=0.0, atol=1e-15)), _msg_bords)

    m_b = bosse.copy()
    s_b = bosse.copy()
    for _ in range(10):
        m_b = pas_matrice(m_b, 0.25)
        s_b = pas_diffusion(s_b, 0.25)
    _chk("10 pas consécutifs : matrice == vectorisé (atol 1e-11)",
         bool(np.abs(np.asarray(m_b, dtype=float) - np.asarray(s_b, dtype=float)).max() <= 1e-11),
         _msg_dix)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
