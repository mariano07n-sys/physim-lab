# --- Suite de validation Ch.3/L4 « Un pas de la chaleur explicite » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def pas_diffusion(u, r)` : la suite ne peut pas s'exécuter.")
_msg_coeur = ("Le cœur du pas : u_new[j] = u[j] + r·(u[j+1] − 2·u[j] + u[j−1]). À r = 0 "
              "c'est une identité ; une grille constante est invariante (laplacien nul "
              "par symétrie).")
_msg_bords = ("Les bords doivent rester FIGÉS (conditions aux limites u = 0) : "
              "u_new[0] = u[0] et u_new[-1] = u[-1]. Commence par u_new = u.copy(), "
              "puis mets à jour le cœur u_new[1:-1] en une seule ligne.")
_msg_convex = ("Pour 0 ≤ r ≤ ½ le pas est un MÉLANGE CONVEXE (poids 1−2r, r, r ≥ 0) : "
               "le max ne peut pas augmenter. S'il augmente, un poids ou un signe est "
               "faux — reprends le cœur du schéma.")

bosse = np.sin(np.pi * np.linspace(0.0, 1.0, 61)) ** 2

try:
    new0 = np.asarray(pas_diffusion(bosse, 0.0), dtype=float)
    _chk("r = 0 : le pas est une identité exacte (np.array_equal)",
         np.array_equal(new0, bosse), _msg_coeur)

    const = np.full(9, 4.2)
    newC = np.asarray(pas_diffusion(const, 1.0), dtype=float)
    _chk("invariant constant : 4.2 partout avec r = 1.0 (atol 1e-14)",
         np.allclose(newC, const, rtol=0.0, atol=1e-14), _msg_coeur)

    u5 = np.array([0.0, 0.0, 1.0, 0.0, 0.0])
    new5 = np.asarray(pas_diffusion(u5, 0.5), dtype=float)
    cible5 = np.array([0.0, 0.5, 0.0, 0.5, 0.0])
    _chk("cas 5 points vérifiable à la main : [0,0,1,0,0], r = 0.5 → [0, 0.5, 0, 0.5, 0]",
         np.allclose(new5, cible5, rtol=0.0, atol=1e-15), _msg_coeur)

    u7 = np.array([0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0])
    new7 = np.asarray(pas_diffusion(u7, 0.25), dtype=float)
    cible7 = np.array([0.0, 0.5, 0.25, 0.0, 0.0, 0.0, 0.0])
    _chk("cas 7 points vérifiable à la main : pic en j=1, r = 0.25 → [0, 0.5, 0.25, 0, …]",
         np.allclose(new7, cible7, rtol=0.0, atol=1e-15), _msg_coeur)

    u0 = bosse.copy()
    newB = np.asarray(pas_diffusion(u0, 0.7), dtype=float)
    _chk("bords figés : new[0] = u[0] et new[−1] = u[−1] (exact)",
         newB[0] == u0[0] and newB[-1] == u0[-1], _msg_bords)

    newM = np.asarray(pas_diffusion(bosse, 0.25), dtype=float)
    _chk("principe du maximum : max|new| ≤ max|u| + 1e-12 (r = 0.25)",
         float(np.abs(newM).max()) <= float(np.abs(bosse).max()) + 1e-12, _msg_convex)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
