# --- Suite de validation Ch.3/L5 « La limite CFL par le rayon spectral » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `matrice_laplacien`, `rayon_amplification`, `est_stable` "
              "(leçon 5) — et recopie ta `pas_diffusion` (leçon 4) pour les contrôles "
              "empiriques.")
_msg_mA = ("Construis A de taille J×J : −2 sur la diagonale, +1 sur les deux "
           "sur-diagonales. A est symétrique : compare avec np.linalg.eigvalsh.")
_msg_rayon = ("Le rayon spectral est le MAX EN VALEUR ABSOLUE : max|eigvals(I + r·A)| — "
              "pas la moyenne, pas la trace, pas la partie réelle seule.")
_msg_seuil = ("Critère : rayon ≤ 1 + tol ⇒ stable. Le mode rapide vaut g ≈ 1 − 4r et "
              "franchit |g| = 1 au voisinage de ½ — compare bien le MAX ABSOLU.")
_msg_explo = ("Ton pas_diffusion (leçon 4) doit reproduire l'explosion au-delà de ½ : "
              "si le max reste petit à r = 0.6, reprends la leçon 4 d'abord.")
_msg_borne = ("À r = 0.45 ≤ ½ le pas est un mélange convexe : le max ne peut qu'être "
              "inférieur ou égal à celui du départ (principe du maximum).")

# Valeurs propres théoriques du laplacien J×J : λ_k = −4·sin²(kπ/(2(J+1)))
def _spectre_theorique(J):
    ks = np.arange(1, J + 1)
    return -4.0 * np.sin(ks * np.pi / (2.0 * (J + 1))) ** 2

try:
    A = np.asarray(matrice_laplacien(41), dtype=float)
    lam = np.linalg.eigvalsh(A)
    e_spec = float(np.abs(np.sort(lam) - np.sort(_spectre_theorique(41))).max())
    _chk("spectre A (J = 41) = −4·sin²(kπ/84), k = 1..41 (atol 1e-9)",
         e_spec <= 1e-9, _msg_mA)

    ray25 = float(np.asarray(rayon_amplification(0.25, 41), dtype=float))
    cible25 = 1.0 - 4.0 * 0.25 * np.sin(np.pi / 84.0) ** 2
    _chk("rayon(0.25) = 1 − 0.25·4·sin²(π/84) ≈ 0.998601 (atol 1e-9)",
         abs(ray25 - cible25) <= 1e-9, _msg_rayon)

    ray60 = float(np.asarray(rayon_amplification(0.6, 41), dtype=float))
    cible60 = 4.0 * 0.6 * np.sin(41.0 * np.pi / 84.0) ** 2 - 1.0
    _chk("rayon(0.6) = 0.6·4·sin²(41π/84) − 1 ≈ 1.396643 (atol 1e-9)",
         abs(ray60 - cible60) <= 1e-9, _msg_rayon)

    ray70 = float(np.asarray(rayon_amplification(0.7, 41), dtype=float))
    _chk("monotonie : rayon(0.7) ≈ 1.796 > rayon(0.6) ≈ 1.397", ray70 > ray60, _msg_rayon)

    _chk("est_stable(0.25) → True", bool(est_stable(0.25)), _msg_seuil)
    _chk("est_stable(0.5) → True (cas limite : le rayon vaut ≈ 0.9972)", bool(est_stable(0.5)), _msg_seuil)
    _chk("est_stable(0.55) → False", not bool(est_stable(0.55)), _msg_seuil)
    _chk("est_stable(0.6) → False", not bool(est_stable(0.6)), _msg_seuil)
    _chk("est_stable(0.9) → False", not bool(est_stable(0.9)), _msg_seuil)

    bosse = np.sin(np.pi * np.linspace(0.0, 1.0, 61)) ** 2
    u = bosse.copy()
    for _ in range(250):
        u = pas_diffusion(u, 0.6)
    explo = float(np.abs(np.asarray(u, dtype=float)).max())
    _chk("explosion empirique : 250 pas à r = 0.6 → max|u| > 1e5",
         explo > 1e5, _msg_explo)

    u2 = bosse.copy()
    for _ in range(250):
        u2 = pas_diffusion(u2, 0.45)
    borne = float(np.abs(np.asarray(u2, dtype=float)).max())
    _chk("stabilité empirique : 250 pas à r = 0.45 → max|u| ≤ max u₀ + 1e-9",
         borne <= float(bosse.max()) + 1e-9, _msg_borne)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
