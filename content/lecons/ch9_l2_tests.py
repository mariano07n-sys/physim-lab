# --- Suite de validation Ch.9/L2 « Un pas de chaleur : le schéma qui lisse et qui fuit » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Recopie `pas_diffusion` du Chapitre 3 puis définis "
              "`def evolue_diffusion(u0, r, n)` et `def perte_bord(u, r)` : "
              "la suite ne peut pas s'exécuter.")
_msg_pas = ("Le pas à la main : pas_diffusion([0, 1, 2, 1, 0], 0.25) = "
            "(0.0, 1.0, 1.5, 1.0, 0.0) — le pic 2 s'aplanit vers 1.5 (la "
            "chaleur coule du chaud vers le froid), les bords restent FIGÉS. "
            "Si tes bords bougent, tu as oublié la copie ; si l'intérieur "
            "glisse, ton r multiplie autre chose que (u[j−1] − 2u[j] + u[j+1]).")
_msg_evolue = ("L'évolution EST la composition : evolue_diffusion(u0, r, n) "
               "doit coïncider avec n applications successives de "
               "pas_diffusion à 0.0 près (mesuré 0.0) — pas de raccourci "
               "analytique, c'est le schéma qui travaille pas à pas. "
               "Un décalage d'un pas (n+1 ou n−1) se voit immédiatement.")
_msg_bilan = ("Le bilan de masse est EXACT : sur la bosse décentrée (x₀ = 12, "
              "σ = 3, r = 0.45), ΔS = S(u_nouveau) − S(u_avant) doit valoir "
              "−perte_bord(u_avant, r) à 1e-12 près (mesuré "
              "1.8839096949108125e-15 sur 60 pas). La somme ne change QUE par "
              "les bords : le stencil conserve la masse à l'epsilon machine. "
              "Si ton écart décolle, ta perte_bord prend les mauvaises cases "
              "(u[0]/u[-1] au lieu de u[1]/u[-2]) ou ton pas touche les bords.")
_msg_fuite = ("La fuite chiffrée : S₀ = 7.519442532077428 → S₆₀/S₀ = "
              "0.8687027566830655 (mesuré S₆₀ = 6.532160456335552) — 13 % de "
              "la chaleur fuient par les bords en 60 pas à r = 0.45. Une bosse "
              "DÉCENTRÉE touche vite son cadre ; la même bosse CENTRÉE ne "
              "perd que 0.4 % (S₆₀/S₀ = 0.996163074406081). Si ton rapport "
              "vaut 1 pile, tes bords ne fuient pas (bords recopiés "
              "doublement ? perte_bord jamais appelée ?).")
_msg_bord = ("La chaleur ARRIVE au bord avant de sortir : u[1] monte de "
             "0.001203859994828203 à 0.04594191582534107 en 60 pas (×38) et "
             "u[48] = 6.750755190357521e-06 — le bord gauche reçoit d'abord, "
             "puis laisse partir. Si ton u[1] décroît, ton schéma tourne à "
             "l'envers (r négatif ?) ou ta bosse est déjà partie.")
_msg_max = ("Le principe du maximum : sur 60 pas, max(u) est non-croissant et "
            "min(u) non-décroissant à CHAQUE pas (mesuré monotone True/True) — "
            "le schéma lisse sans jamais créer de nouveau pic. Et la bosse "
            "centrée fuit MOINS : S₆₀/S₀ = 0.996163074406081 à 1e-9 près. Si "
            "ton max monte, ton schéma n'est plus FTCS (ou r > 1/2 : leçon 3).")


def _pas_diffusion(u, r):
    """pas_diffusion de référence du harnais (indépendante de la solution)."""
    s = np.array(u, dtype=float).copy()
    s[1:-1] = u[1:-1] + r * (u[:-2] - 2.0 * u[1:-1] + u[2:])
    return s


def _bosse(x0):
    u = np.exp(-0.5 * ((np.arange(50) - x0) ** 2) / 9.0)
    u[0] = 0.0
    u[-1] = 0.0
    return u


try:
    u0 = np.array([0.0, 1.0, 2.0, 1.0, 0.0])
    p = np.asarray(pas_diffusion(u0, 0.25), dtype=float)
    attendu = np.array([0.0, 1.0, 1.5, 1.0, 0.0])
    _chk("pas à la main : pas_diffusion([0, 1, 2, 1, 0], 0.25) == "
         "(0.0, 1.0, 1.5, 1.0, 0.0) au bit près",
         p.shape == (5,) and bool(np.allclose(p, attendu, rtol=0.0, atol=1e-15)),
         _msg_pas)

    g = _bosse(24.5)
    boucle = g.copy()
    for _ in range(40):
        boucle = _pas_diffusion(boucle, 0.45)
    evol = np.asarray(evolue_diffusion(g, 0.45, 40), dtype=float)
    _chk("évolution == boucle : evolue_diffusion(u0, 0.45, 40) == 40 "
         "pas_diffusion successifs à 0.0 près",
         evol.shape == (50,)
         and bool(np.allclose(evol, boucle, rtol=0.0, atol=1e-15)),
         _msg_evolue)

    ud = _bosse(12.0)
    pire_bilan = 0.0
    for _ in range(60):
        avant = ud.copy()
        ud = np.asarray(pas_diffusion(ud, 0.45), dtype=float)
        ds = float(np.sum(ud)) - float(np.sum(avant))
        pb = float(perte_bord(avant, 0.45))
        pire_bilan = max(pire_bilan, abs(ds + pb))
    _chk("bilan de masse exact : max|ΔS − (−perte_bord)| ≤ 1e-12 sur 60 pas "
         "(mesuré 1.8839096949108125e-15)", pire_bilan <= 1e-12, _msg_bilan)

    u60 = np.asarray(evolue_diffusion(_bosse(12.0), 0.45, 60), dtype=float)
    s0 = 7.519442532077428
    rapport = float(np.sum(u60)) / s0
    _chk("fuite chiffrée : S₀ == 7.519442532077428 et S₆₀/S₀ == "
         "0.8687027566830655 à 1e-9 près (13 % fuient)",
         abs(float(np.sum(_bosse(12.0))) - s0) <= 1e-12
         and abs(rapport - 0.8687027566830655) <= 1e-9,
         _msg_fuite)

    bord_ok = abs(float(u60[1]) - 0.04594191582534107) <= 1e-9 \
        and abs(float(u60[48]) - 6.750755190357521e-06) <= 1e-12
    _chk("chaleur au bord : u[1] après 60 pas == 0.04594191582534107 "
         "(départ 0.001203859994828203) et u[48] == 6.750755190357521e-06",
         bord_ok, _msg_bord)

    max_ok, min_ok = True, True
    uu = _bosse(12.0)
    for _ in range(60):
        avant = uu.copy()
        uu = np.asarray(pas_diffusion(uu, 0.45), dtype=float)
        max_ok = max_ok and float(uu.max()) <= float(avant.max())
        min_ok = min_ok and float(uu.min()) >= float(avant.min())
    uc = np.asarray(evolue_diffusion(_bosse(24.5), 0.45, 60), dtype=float)
    rc = float(np.sum(uc)) / float(np.sum(_bosse(24.5)))
    _chk("principe du maximum : max non-croissant et min non-décroissant "
         "sur 60 pas ET bosse centrée S₆₀/S₀ == 0.996163074406081",
         max_ok and min_ok and abs(rc - 0.996163074406081) <= 1e-9, _msg_max)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
