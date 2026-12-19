# --- Suite de validation Ch.8/L3 « Le postulat de la mesure : les probabilités de Born » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def probabilites(psi)` puis `def apres_mesure(psi, k)` "
              ": la suite ne peut pas s'exécuter.")
_msg_5050 = ("L'état |+> = (|0>+|1>)/√2 mesure 50-50 : P₀ = P₁ = 0.5 "
             "(mesuré 0.5000000000000001). La règle de Born P(k) = "
             "|⟨k|ψ⟩|² dort ici : si ton tableau décolle de (0.5, 0.5), "
             "c'est la conjugaison de l'amplitude (leçon 1) qui déraille."
             )
_msg_345 = ("L'état 3-4-5 imposé : P₀ = |0.6|² = 0.36 ET P₁ = |0.8|² = "
            "0.6400000000000001, et la SOMME vaut 1.0 PILE (mesuré "
            "somme − 1 = 0.0). C'est l'ancre du chapitre : un P₁ à 0.64 "
            "rond trahit un arrondi au lieu du calcul flottant honnête — "
            "renvoie bien le résultat de abs(...)², pas une valeur cousue.")
_msg_glob = ("La phase GLOBALE est invisible à Born : multiplier TOUT "
             "l'état par e^(iπ/3) ne change RIEN aux probabilités "
             "(écart mesuré 1.1e-16) — c'est le postulat qui l'exige : "
             "P(k) = |⟨k|ψ⟩|² ignore les phases communes, le module écrase "
             "e^(iφ)·conj(e^(iφ)) = 1. Si tes probabilités bougent, tu "
             "sommes probablement parti d'un produit non conjugué.")
_msg_eff = ("L'effondrement est une CONSTRUCTION : apres_mesure(psi, k) "
            "renvoie le vecteur de base |k> — (1, 0) pour k = 0, (0, 1) pour "
            "k = 1, au bit près (mesuré [1.+0j, 0.+0.j]). La mesure CONSULTE "
            "les probabilités de Born et la fonction RENVOIT |k> : ici AUCUN "
            "tirage, AUCUNE graine — si tu appelles un module aléatoire ou "
            "renvoies le ket inchangé, relis le postulat.")
_msg_norm = ("La normalisation : |Σ P(k) − 1| ≤ 1e-12 pour les CINQ états "
             "figés (mesuré ≤ 2.9e-16). Σ P(k) = ⟨ψ|ψ⟩ = 1 est le postulat "
             "de normalisation d'un état correct ; si une des cinq sommes "
             "décolle, l'état correspondant n'est pas normalisé OU ta règle "
             "de Born oublie le conjugué.")
_msg_rel = ("La phase RELATIVE est le contraire de la globale : tourner "
            "SEULEMENT l'amplitude de |1> (e^(iπ/3)) laisse Born IDENTIQUE "
            "(écart mesuré 1.1e-16) mais déplace le KET de 0.8 (mesuré "
            "0.7999999999999999 ≥ 0.5). Mêmes probabilités, état différent : "
            "c'est exactement la longitude de la sphère de Bloch de la "
            "leçon 5. Si ton écart de kets vaut ~0, tu n'as tourné que la "
            "phase globale.")


def _abs2(psi, ket):
    """Born indépendant du harnais."""
    return abs(complex(np.vdot(ket, np.asarray(psi, dtype=complex)))) ** 2


K0 = np.array([1.0 + 0j, 0.0 + 0j])
K1 = np.array([0.0 + 0j, 1.0 + 0j])
KP = (K0 + K1) / math.sqrt(2.0)
KY = (K0 + 1j * K1) / math.sqrt(2.0)

try:
    p50 = np.asarray(probabilites(KP), dtype=float)
    _chk("50-50 : probabilites(|+>) == (0.5, 0.5) à atol 1e-12 près",
         p50.shape == (2,)
         and abs(float(p50[0]) - 0.5) <= 1e-12
         and abs(float(p50[1]) - 0.5) <= 1e-12,
         _msg_5050)

    P34 = np.asarray(probabilites(np.array([0.6 + 0j, 0.8 + 0j])), dtype=float)
    _chk("état 3-4-5 : P₀ == 0.36 ET P₁ == 0.6400000000000001 "
         "(|Σ − 1| mesuré 0.0)",
         P34.shape == (2,)
         and abs(float(P34[0]) - 0.36) <= 1e-12
         and abs(float(P34[1]) - 0.6400000000000001) <= 1e-12
         and abs(float(P34[0] + P34[1]) - 1.0) <= 1e-12,
         _msg_345)

    PSI = np.array([0.6 + 0j, 0.8 + 0j])
    PSI_G = np.exp(1j * math.pi / 3.0) * PSI
    pg = np.asarray(probabilites(PSI_G), dtype=float)
    _chk("phase globale invisible : probabilites(e^(iπ/3)·ψ) == "
         "probabilités de l'état (écart ≤ 1e-12, mesuré 1.1e-16)",
         pg.shape == (2,)
         and abs(float(pg[0]) - float(P34[0])) <= 1e-12
         and abs(float(pg[1]) - float(P34[1])) <= 1e-12,
         _msg_glob)

    e0 = np.asarray(apres_mesure(PSI, 0), dtype=complex)
    e1 = np.asarray(apres_mesure(PSI, 1), dtype=complex)
    _chk("effondrement exact : apres_mesure(ψ, 0) == (1, 0) et "
         "apres_mesure(ψ, 1) == (0, 1) au bit près (aucune graine)",
         e0.shape == (2,) and e1.shape == (2,)
         and bool(np.allclose(e0, K0, rtol=0.0, atol=1e-15))
         and bool(np.allclose(e1, K1, rtol=0.0, atol=1e-15)),
         _msg_eff)

    PSI_R = 0.6 * K0 + 0.8 * np.exp(1j * math.pi / 3.0) * K1
    etats = (PSI, PSI_G, PSI_R, KP, KY)
    norm_ok = True
    for et in etats:
        ps = np.asarray(probabilites(et), dtype=float)
        norm_ok = norm_ok and ps.shape == (2,) \
            and abs(float(ps[0] + ps[1]) - 1.0) <= 1e-12
    _chk("normalisation : |Σ P(k) − 1| ≤ 1e-12 sur CINQ états figés",
         norm_ok, _msg_norm)

    pr = np.asarray(probabilites(PSI_R), dtype=float)
    ecart_ket = float(np.abs(PSI_R - PSI).max())
    _chk("phase relative visible : mêmes Born (écart ≤ 1e-12) ET ket "
         "déplacé de ≥ 0.5 (mesuré 0.8)",
         pr.shape == (2,)
         and abs(float(pr[0]) - float(P34[0])) <= 1e-12
         and abs(float(pr[1]) - float(P34[1])) <= 1e-12
         and ecart_ket >= 0.5,
         _msg_rel)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
